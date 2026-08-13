# ht.ui.router.App(config)

- URL: https://www.hightopo.com/guide/doc/ht.ui.router.App.html
- Version: v8.1.5
- Kind: api

## Methods

### `addToDOM`

**Signature:** `addToDOM (dom, rect) → {void}`

将组件加到页面的 DOM 树中；如果没有任何参数，或者只指定第一个参数并且第一个参数为 window，则组件会填满整个浏览器窗口，

并且浏览器窗口大小变化时也会自动刷新组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `dom` | HTMLElement | <optional> |
| `rect` | Object | <optional> |

**Returns:** `void`

### `getContext`

**Signature:** `getContext () → {any}`

**Returns:** `any`

### `getQuery`

**Signature:** `getQuery () → {string}`

url 拼接的页面参数，一般用于存储表单数据

**Returns:** `string`

### `getRootView`

**Signature:** `getRootView () → { ht.ui.View }`

**Returns:** `[ht.ui.View](ht.ui.View.md)`
