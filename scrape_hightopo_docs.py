#!/usr/bin/env python3
"""把 HT for Web API 文档转换为 Markdown 和结构化 JSON。

采集过程只在内存中处理 HTML，不把原始网页写入磁盘。
"""

from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import re
import sys
import threading
import time
from pathlib import Path
from typing import Any, Iterable
from urllib.parse import urldefrag, urljoin, urlparse

import requests
from bs4 import BeautifulSoup, NavigableString, SoupStrainer, Tag


BASE_URL = "https://www.hightopo.com/guide/doc/"
TARGET_PAGE = "ht.graph3d.Interactor.html"
USER_AGENT = "Codex-Hightopo-Docs-Archiver/1.0"
HTML_SUFFIX = ".html"
_thread_state = threading.local()


def clean_text(value: str | None) -> str:
    if not value:
        return ""
    value = value.replace("\xa0", " ").replace("\r", "")
    return re.sub(r"[ \t\f\v]+", " ", value).strip()


def clean_lines(value: str) -> str:
    lines: list[str] = []
    for line in value.replace("\r", "").split("\n"):
        line = re.sub(r"[ \t\f\v]+", " ", line).strip()
        if line or (lines and lines[-1]):
            lines.append(line)
    while lines and not lines[-1]:
        lines.pop()
    return "\n".join(lines)


def unique(items: Iterable[str]) -> list[str]:
    result: list[str] = []
    seen: set[str] = set()
    for item in items:
        if item and item not in seen:
            seen.add(item)
            result.append(item)
    return result


def same_doc_host(url: str) -> bool:
    parsed = urlparse(url)
    return parsed.scheme in {"http", "https"} and parsed.netloc.lower() == "www.hightopo.com"


def page_key(url: str) -> str | None:
    """返回 guide/doc 下的相对 HTML 路径，忽略锚点和查询参数。"""
    url, _ = urldefrag(url)
    parsed = urlparse(url)
    if parsed.scheme and not same_doc_host(url):
        return None
    path = parsed.path
    if path == "/guide/doc/":
        return "index.html"
    prefix = "/guide/doc/"
    if not path.startswith(prefix) or not path.lower().endswith(HTML_SUFFIX):
        return None
    return path[len(prefix) :]


def page_url(key: str) -> str:
    return urljoin(BASE_URL, "" if key == "index.html" else key)


def discover_page_keys(soup: BeautifulSoup, current_url: str) -> set[str]:
    found: set[str] = set()
    for anchor in soup.select("a[href]"):
        href = anchor.get("href")
        if not href:
            continue
        absolute = urljoin(current_url, href)
        key = page_key(absolute)
        if key:
            found.add(key)
    return found


def decode_response(response: requests.Response) -> str:
    # 站点响应经常没有正确声明 charset；页面自身明确是 UTF-8。
    return response.content.decode("utf-8", errors="replace")


def fetch(key: str, timeout: int) -> tuple[str, int, str, str, bytes, str]:
    url = page_url(key)
    session = getattr(_thread_state, "session", None)
    if session is None:
        session = requests.Session()
        session.headers.update({"User-Agent": USER_AGENT, "Accept": "text/html,application/xhtml+xml"})
        _thread_state.session = session
    response = session.get(
        url,
        timeout=timeout,
    )
    body = response.content
    text = body.decode("utf-8", errors="replace")
    return (
        key,
        response.status_code,
        response.headers.get("content-type", ""),
        response.headers.get("etag", ""),
        body,
        text,
    )


def inline(node: Tag | NavigableString | None, page_map: dict[str, str]) -> str:
    if node is None:
        return ""
    if isinstance(node, NavigableString):
        return str(node).replace("\xa0", " ")
    if not isinstance(node, Tag):
        return ""
    name = node.name.lower()
    if name in {"script", "style", "noscript"}:
        return ""
    if name == "br":
        return "\n"
    if name == "code":
        value = clean_text(node.get_text(" ", strip=True)).replace("`", "\\`")
        return f"`{value}`" if value else ""
    if name == "a":
        label = clean_text("".join(inline(child, page_map) for child in node.children))
        href = node.get("href") or ""
        absolute = urljoin(BASE_URL, href)
        key = page_key(absolute)
        if key:
            target = page_map.get(key, key.removesuffix(".html") + ".md")
            fragment = urlparse(absolute).fragment
            if fragment:
                target += f"#{fragment}"
            return f"[{label or target}]({target})" if label else target
        if href.startswith("#"):
            return f"[{label or href}]({href})"
        return label or href
    content = "".join(inline(child, page_map) for child in node.children)
    if name in {"strong", "b"}:
        value = clean_text(content)
        return f"**{value}**" if value else ""
    if name in {"em", "i"}:
        value = clean_text(content)
        return f"*{value}*" if value else ""
    return content


def block_text(node: Tag | None, page_map: dict[str, str]) -> str:
    if node is None:
        return ""
    value = inline(node, page_map)
    return clean_lines(value)


def render_table(table: Tag, page_map: dict[str, str]) -> str:
    rows: list[list[str]] = []
    for tr in table.select("tr"):
        cells = tr.find_all(["th", "td"], recursive=False)
        if not cells:
            continue
        rows.append([clean_text(inline(cell, page_map)) for cell in cells])
    if not rows:
        return ""
    width = max(len(row) for row in rows)
    rows = [row + [""] * (width - len(row)) for row in rows]
    header = rows[0]
    lines = ["| " + " | ".join(header) + " |", "| " + " | ".join("---" for _ in header) + " |"]
    lines.extend("| " + " | ".join(row) + " |" for row in rows[1:])
    return "\n".join(lines)


def render_description(node: Tag, page_map: dict[str, str]) -> str:
    parts: list[str] = []
    for child in node.find_all(["p", "pre", "ul", "ol"], recursive=False):
        if child.name == "pre":
            code = child.get_text("\n", strip=False).strip("\n")
            if code:
                parts.append("```javascript\n" + code + "\n```")
        elif child.name in {"ul", "ol"}:
            for li in child.find_all("li", recursive=False):
                parts.append("- " + clean_text(inline(li, page_map)))
        else:
            value = block_text(child, page_map)
            if value:
                parts.append(value)
    if not parts:
        value = block_text(node, page_map)
        if value:
            parts.append(value)
    return "\n\n".join(parts)


def table_records(container: Tag | None, page_map: dict[str, str]) -> list[dict[str, str]]:
    if container is None:
        return []
    table = container.find("table", class_="params")
    if table is None:
        return []
    records: list[dict[str, str]] = []
    for tr in table.select("tbody tr"):
        cells = tr.find_all("td", recursive=False)
        if len(cells) < 2:
            continue
        records.append(
            {
                "name": clean_text(inline(cells[0], page_map)),
                "type": clean_text(inline(cells[1], page_map)),
                "description": clean_text(inline(cells[2], page_map)) if len(cells) > 2 else "",
            }
        )
    return records


def table_markdown(records: list[dict[str, str]]) -> str:
    if not records:
        return ""
    lines = ["| Name | Type | Description |", "| --- | --- | --- |"]
    for record in records:
        cells = [record.get("name", ""), record.get("type", ""), record.get("description", "")]
        lines.append("| " + " | ".join(cell.replace("|", "\\|") for cell in cells) + " |")
    return "\n".join(lines)


def heading_title(main: Tag, page_map: dict[str, str]) -> str:
    h2 = main.find("h2")
    if h2:
        ancestors = h2.select_one(".ancestors")
        prefix = clean_text(ancestors.get_text("", strip=True)) if ancestors else ""
        body = clean_text("".join(inline(child, page_map) for child in h2.children if child is not ancestors))
        body = re.sub(r"\s+", " ", body).strip()
        return (prefix + body).strip(" .") or clean_text(h2.get_text(" ", strip=True))
    return ""


def signature_text(h4: Tag, page_map: dict[str, str]) -> str:
    # 签名放在行内代码中，链接会破坏 Markdown 代码语义；类型链接仍保留在成员表或正文中。
    return clean_text(h4.get_text(" ", strip=True))


def extract_item(dt: Tag, page_map: dict[str, str]) -> dict[str, Any]:
    h4 = dt.find("h4", class_="name")
    dd = dt.find_next_sibling("dd")
    if h4 is None:
        return {}
    identifier = h4.get("id") or clean_text(h4.get_text(" ", strip=True)).split(" ", 1)[0]
    item: dict[str, Any] = {"name": identifier, "signature": signature_text(h4, page_map)}
    if dd is None:
        return item
    description = dd.find("div", class_="description")
    item["description"] = render_description(description, page_map) if description else ""
    params = table_records(dd.select_one(".container-params"), page_map)
    if params:
        item["parameters"] = params
    returns = dd.select_one(".container-returns")
    if returns:
        item["returns"] = clean_text(inline(returns.select_one(".param-type"), page_map))
    examples = dd.select_one(".container-examples")
    if examples:
        item["examples"] = render_description(examples, page_map)
    return item


def extract_page(key: str, text: str, page_map: dict[str, str]) -> tuple[dict[str, Any], str, set[str]]:
    # 每个页面都重复嵌入完整导航目录，转换时只解析正文容器，显著降低内存和 CPU 占用。
    soup = BeautifulSoup(text, "html.parser", parse_only=SoupStrainer(id="main"))
    main = soup.select_one("#main") or soup.body
    if main is None:
        raise ValueError("页面没有正文容器")
    version = clean_text(main.select_one(".version-text").get_text(" ", strip=True)) if main.select_one(".version-text") else ""
    title = heading_title(main, page_map) or clean_text(soup.title.get_text(" ", strip=True) if soup.title else key)
    article = main.find("article") or main.find("section") or main
    description_node = article.select_one(":scope > .container-overview > .description")
    if description_node:
        overview = render_description(description_node, page_map)
    elif key == "index.html":
        section = article.find("section") or article
        overview = block_text(section, page_map)
    else:
        overview = ""
    record: dict[str, Any] = {
        "path": key,
        "url": page_url(key),
        "title": title,
        "version": version,
        "kind": "namespace" if "Namespace:" in (soup.title.get_text() if soup.title else "") else ("global" if key == "global.html" else "api"),
        "overview": overview,
        "members": [],
        "methods": [],
        "properties": [],
        "types": [],
    }
    current_section = ""
    for child in article.find_all(recursive=False):
        if child.name == "h3" and "subsection-title" in (child.get("class") or []):
            current_section = clean_text(child.get_text(" ", strip=True)).lower()
            continue
        if child.name != "dl":
            continue
        for dt in child.find_all("dt", recursive=False):
            item = extract_item(dt, page_map)
            if not item:
                continue
            if current_section == "methods":
                record["methods"].append(item)
            elif current_section in {"members", "properties"}:
                record["members" if current_section == "members" else "properties"].append(item)
            elif current_section in {"type definitions", "typedefs"}:
                record["types"].append(item)
            else:
                record["members"].append(item)
    markdown = render_page_markdown(record)
    return record, markdown, discover_page_keys(soup, page_url(key))


def render_item(item: dict[str, Any], page_map: dict[str, str]) -> list[str]:
    lines = [f"### `{item.get('name', '')}`", "", f"**Signature:** `{item.get('signature', '')}`", ""]
    if item.get("description"):
        lines.extend([item["description"], ""])
    if item.get("parameters"):
        lines.extend(["**Parameters**", "", table_markdown(item["parameters"]), ""])
    if item.get("returns"):
        lines.extend([f"**Returns:** `{item['returns']}`", ""])
    if item.get("examples"):
        lines.extend(["**Examples**", "", item["examples"], ""])
    return lines


def render_page_markdown(record: dict[str, Any]) -> str:
    lines = [f"# {record['title']}", "", f"- URL: {record['url']}", f"- Version: {record['version'] or 'unknown'}", f"- Kind: {record['kind']}", ""]
    if record.get("overview"):
        lines.extend(["## Overview", "", record["overview"], ""])
    sections = [
        ("Types", record.get("types", [])),
        ("Members", record.get("members", [])),
        ("Properties", record.get("properties", [])),
        ("Methods", record.get("methods", [])),
    ]
    for heading, items in sections:
        if not items:
            continue
        lines.extend([f"## {heading}", ""])
        for item in items:
            lines.extend(render_item(item, {}))
    while lines and not lines[-1]:
        lines.pop()
    return "\n".join(lines) + "\n"


def write_json(path: Path, value: Any) -> None:
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def split_table_row(line: str) -> list[str]:
    value = line.strip().strip("|")
    cells: list[str] = []
    current: list[str] = []
    escaped = False
    for char in value:
        if char == "|" and not escaped:
            cells.append("".join(current).strip().replace("\\|", "|"))
            current = []
        else:
            current.append(char)
        escaped = char == "\\" and not escaped
        if char != "\\":
            escaped = False
    cells.append("".join(current).strip().replace("\\|", "|"))
    return cells


def parse_markdown_table(lines: list[str], start: int) -> tuple[list[dict[str, str]], int]:
    if start >= len(lines) or not lines[start].lstrip().startswith("|"):
        return [], start
    if start + 1 >= len(lines) or "---" not in lines[start + 1]:
        return [], start
    headers = split_table_row(lines[start])
    rows: list[dict[str, str]] = []
    index = start + 2
    while index < len(lines) and lines[index].lstrip().startswith("|"):
        cells = split_table_row(lines[index])
        cells += [""] * (len(headers) - len(cells))
        rows.append({headers[i].lower(): cells[i] for i in range(len(headers))})
        index += 1
    return rows, index


def parse_markdown_record(path: Path) -> dict[str, Any]:
    lines = path.read_text(encoding="utf-8").splitlines()
    title = lines[0][2:].strip() if lines and lines[0].startswith("# ") else path.stem
    metadata: dict[str, str] = {}
    for line in lines[1:8]:
        match = re.match(r"^- ([A-Za-z]+): (.*)$", line)
        if match:
            metadata[match.group(1).lower()] = match.group(2).strip()
    record: dict[str, Any] = {
        "path": "index.html" if path.stem == "index" else path.stem + ".html",
        "url": metadata.get("url", page_url("index.html" if path.stem == "index" else path.stem + ".html")),
        "title": title,
        "version": metadata.get("version", ""),
        "kind": metadata.get("kind", "api"),
        "overview": "",
        "types": [],
        "members": [],
        "properties": [],
        "methods": [],
        "markdownBytes": path.stat().st_size,
    }
    section = ""
    current: dict[str, Any] | None = None
    overview_lines: list[str] = []
    index = 1

    def flush_item() -> None:
        nonlocal current
        if current is None:
            return
        target = {"Types": "types", "Members": "members", "Properties": "properties", "Methods": "methods"}.get(section)
        if target:
            record[target].append(current)
        current = None

    while index < len(lines):
        line = lines[index]
        if line.startswith("## "):
            flush_item()
            section = line[3:].strip()
            index += 1
            continue
        if line.startswith("### `") and line.endswith("`"):
            flush_item()
            current = {"name": line[5:-1], "signature": "", "description": ""}
            index += 1
            continue
        if current is None:
            if section == "Overview":
                overview_lines.append(line)
            index += 1
            continue
        if line.startswith("**Signature:**"):
            current["signature"] = line.removeprefix("**Signature:**").strip().strip("`")
            index += 1
            continue
        if line == "**Parameters**":
            params, next_index = parse_markdown_table(lines, index + 1)
            if params:
                current["parameters"] = params
                index = next_index
                continue
        if line.startswith("**Returns:**"):
            current["returns"] = line.removeprefix("**Returns:**").strip().strip("`")
            index += 1
            continue
        if line == "**Examples**":
            example_lines: list[str] = []
            index += 1
            while index < len(lines) and not lines[index].startswith("### ") and not lines[index].startswith("## "):
                example_lines.append(lines[index])
                index += 1
            current["examples"] = clean_lines("\n".join(example_lines))
            continue
        description_lines = current.setdefault("_descriptionLines", [])
        description_lines.append(line)
        index += 1
    flush_item()
    record["overview"] = clean_lines("\n".join(overview_lines))
    for group in ("types", "members", "properties", "methods"):
        for item in record[group]:
            item["description"] = clean_lines("\n".join(item.pop("_descriptionLines", [])))
    return record


def rebuild_index(output: Path, args: argparse.Namespace) -> int:
    docs_dir = output / "docs"
    page_files = sorted(path for path in docs_dir.glob("*.md") if path.name != "README.md")
    page_map = {"index.html": "index.md"}
    page_map.update({path.stem + ".html": path.name for path in page_files if path.stem != "index"})
    records = {record["path"]: record for record in (parse_markdown_record(path) for path in page_files)}

    # 只读取首页用于重新验证发现集合，不保存首页响应正文。
    try:
        _, status, content_type, etag, body, index_text = fetch_with_retry("index.html", args.timeout, args.retries)
        if status != 200:
            raise RuntimeError(f"HTTP {status}")
        index_soup = BeautifulSoup(index_text, "html.parser")
        expected = {"index.html"} | discover_page_keys(index_soup, page_url("index.html"))
    except Exception as exc:
        print(f"首页发现集合验证失败: {exc}", file=sys.stderr)
        return 2

    actual = set(records)
    missing = sorted(expected - actual)
    unexpected = sorted(actual - expected)
    ordered_records = [records[key] for key in sorted(records)]
    write_json(output / "discovery-pages.json", {
        "baseUrl": BASE_URL,
        "pageCount": len(expected),
        "documentationPageCount": len(expected - {"index.html"}),
        "pages": sorted(expected),
        "targetPage": TARGET_PAGE,
        "targetPresent": TARGET_PAGE in expected,
        "targetConverted": TARGET_PAGE in actual,
        "missing": missing,
        "unexpected": unexpected,
        "status": status,
        "contentType": content_type,
        "etag": etag,
        "sha256": hashlib.sha256(body).hexdigest(),
    })
    with (output / "api.jsonl").open("w", encoding="utf-8", newline="\n") as handle:
        for record in ordered_records:
            handle.write(json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n")
    failures = [{"path": path, "url": page_url(path), "error": "Markdown 文件缺失"} for path in missing]
    manifest = {
        "source": BASE_URL,
        "capturedAt": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "format": {
            "documents": "Markdown",
            "index": "JSONL",
            "rawHtmlSaved": False,
            "indexBuiltFromMarkdown": True,
        },
        "pageCountDiscovered": len(expected),
        "documentationPageCountDiscovered": len(expected - {"index.html"}),
        "pageCountConverted": len(actual),
        "documentationPageCountConverted": len(actual - {"index.html"}),
        "targetPage": TARGET_PAGE,
        "targetPresentInDiscovery": TARGET_PAGE in expected,
        "targetConverted": TARGET_PAGE in actual,
        "missing": missing,
        "unexpected": unexpected,
        "failures": failures,
        "rawHtmlFiles": 0,
    }
    write_json(output / "manifest.json", manifest)
    write_json(output / "report.json", {"manifest": manifest, "pages": ordered_records})
    (docs_dir / "README.md").write_text(
        "# HT for Web API 文档（Markdown 转换版）\n\n"
        f"来源：{BASE_URL}\n\n"
        f"本目录包含 {len(actual - {'index.html'})} 个 API/命名空间文档页，另含首页介绍。原始 HTML 未保存。\n\n"
        "机器可读索引见 `../api.jsonl`，采集和完整性信息见 `../manifest.json`。\n",
        encoding="utf-8",
        newline="\n",
    )
    print(json.dumps(manifest, ensure_ascii=False, indent=2))
    return 0 if not failures and not unexpected and TARGET_PAGE in actual else 4


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).parent)
    parser.add_argument("--workers", type=int, default=6)
    parser.add_argument("--timeout", type=int, default=90)
    parser.add_argument("--retries", type=int, default=2)
    parser.add_argument("--max-pages", type=int, default=0)
    parser.add_argument("--rebuild-index", action="store_true", help="只根据已生成的 Markdown 重建索引")
    return parser.parse_args()


def fetch_with_retry(key: str, timeout: int, retries: int) -> tuple[str, int, str, str, bytes, str]:
    last: Exception | None = None
    for attempt in range(retries + 1):
        try:
            return fetch(key, timeout)
        except Exception as exc:  # 网络瞬时错误需要继续尝试
            last = exc
            if attempt < retries:
                time.sleep(1.5 * (attempt + 1))
    raise RuntimeError(f"{key}: {last}")


def convert_one(
    key: str,
    page_map: dict[str, str],
    docs_dir: Path,
    timeout: int,
    retries: int,
) -> tuple[str, dict[str, Any], set[str]]:
    """在线程内完成一个页面的下载、解析和 Markdown 写入。"""
    _, status, content_type, etag, body, text = fetch_with_retry(key, timeout, retries)
    if status != 200:
        raise RuntimeError(f"HTTP {status}")
    record, markdown, discovered_keys = extract_page(key, text, page_map)
    record.update(
        {
            "status": status,
            "contentType": content_type,
            "etag": etag,
            "bytes": len(body),
            "sha256": hashlib.sha256(body).hexdigest(),
            "markdownBytes": len(markdown.encode("utf-8")),
        }
    )
    target = docs_dir / page_map[key]
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(markdown, encoding="utf-8", newline="\n")
    # 函数返回前不再保留响应正文；调用方只接收结构化记录。
    return key, record, discovered_keys


def main() -> int:
    args = parse_args()
    output = args.output.resolve()
    if args.rebuild_index:
        return rebuild_index(output, args)
    docs_dir = output / "docs"
    docs_dir.mkdir(parents=True, exist_ok=True)
    (output / "logs").mkdir(parents=True, exist_ok=True)
    started = time.time()
    page_map: dict[str, str] = {"index.html": "index.md"}
    failures: list[dict[str, str]] = []
    discovery: set[str] = {"index.html"}
    processed: dict[str, dict[str, Any]] = {}

    # 先顺序拿首页，保证页面发现入口可审计。
    try:
        _, status, content_type, etag, body, index_text = fetch_with_retry("index.html", args.timeout, args.retries)
        if status != 200:
            raise RuntimeError(f"首页状态码为 {status}")
        index_soup = BeautifulSoup(index_text, "html.parser")
        discovery.update(discover_page_keys(index_soup, page_url("index.html")))
        write_json(output / "discovery-home.json", {
            "baseUrl": BASE_URL,
            "hrefCount": len(index_soup.select("a[href]")),
            "pageCount": len(discovery),
            "targetPresent": TARGET_PAGE in discovery,
            "targetUrl": page_url(TARGET_PAGE),
            "status": status,
            "contentType": content_type,
            "etag": etag,
            "sha256": hashlib.sha256(body).hexdigest(),
        })
    except Exception as exc:
        print(f"首页获取失败: {exc}", file=sys.stderr)
        return 2

    if TARGET_PAGE not in discovery:
        print(f"完整性断言失败：首页发现集合不含 {TARGET_PAGE}", file=sys.stderr)
        return 3
    if args.max_pages:
        discovery = set(sorted(discovery)[: args.max_pages])
    page_map.update({key: key.removesuffix(".html") + ".md" for key in discovery if key != "index.html"})

    batch = sorted(discovery)
    print(f"下载并转换 {len(batch)} 页，当前已发现 {len(discovery)} 页", flush=True)
    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, args.workers)) as executor:
        futures = {
            executor.submit(convert_one, key, page_map, docs_dir, args.timeout, args.retries): key
            for key in batch
        }
        completed = 0
        for future in concurrent.futures.as_completed(futures):
            key = futures[future]
            try:
                converted_key, record, _ = future.result()
                processed[converted_key] = record
                completed += 1
                if completed % 10 == 0 or completed == len(batch):
                    print(f"已完成 {completed}/{len(batch)} 页", flush=True)
            except Exception as exc:
                failures.append({"path": key, "url": page_url(key), "error": str(exc)})
                print(f"失败 {key}: {exc}", file=sys.stderr, flush=True)

    ordered_records = [processed[key] for key in sorted(processed)]
    manifest = {
        "source": BASE_URL,
        "capturedAt": time.strftime("%Y-%m-%dT%H:%M:%S%z"),
        "format": {"documents": "Markdown", "index": "JSONL", "rawHtmlSaved": False},
        "pageCountDiscovered": len(discovery),
        "documentationPageCountDiscovered": len([key for key in discovery if key != "index.html"]),
        "pageCountConverted": len(processed),
        "documentationPageCountConverted": len([key for key in processed if key != "index.html"]),
        "targetPage": TARGET_PAGE,
        "targetPresentInDiscovery": TARGET_PAGE in discovery,
        "targetConverted": TARGET_PAGE in processed,
        "failures": failures,
        "elapsedSeconds": round(time.time() - started, 2),
    }
    write_json(output / "manifest.json", manifest)
    write_json(output / "report.json", {"manifest": manifest, "pages": ordered_records})
    with (output / "api.jsonl").open("w", encoding="utf-8", newline="\n") as handle:
        for record in ordered_records:
            handle.write(json.dumps(record, ensure_ascii=False, separators=(",", ":")) + "\n")
    (output / "docs" / "README.md").write_text(
        "# HT for Web API 文档（Markdown 转换版）\n\n"
        f"来源：{BASE_URL}\n\n"
        f"本目录包含 {len(processed)} 个结构化转换页面。原始 HTML 未保存。\n\n"
        "机器可读索引见 `../api.jsonl`，采集和完整性信息见 `../manifest.json`。\n",
        encoding="utf-8",
        newline="\n",
    )
    print(json.dumps(manifest, ensure_ascii=False, indent=2))
    return 0 if not failures and TARGET_PAGE in processed else 4


if __name__ == "__main__":
    raise SystemExit(main())
