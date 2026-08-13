# ht.EdgeGroup()

- URL: https://www.hightopo.com/guide/doc/ht.EdgeGroup.html
- Version: v8.1.5
- Kind: api

## Methods

### `each`

**Signature:** `each (func, scope) → {void}`

提供一个回调函数遍历此分组的所有连线

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | Object |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `eachSiblingEdge`

**Signature:** `eachSiblingEdge (func, scope) → {void}`

提供一个回调函数遍历相同起始和目标图元之间其它分组中的连线

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | Object |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `get`

**Signature:** `get (index) → {void}`

根据索引获取分组中的连线

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `index` | number | 索引 |

**Returns:** `void`

### `getEdges`

**Signature:** `getEdges () → { ht.List }`

获取分组中所有连线

**Returns:** `[ht.List](ht.List.md)`

### `getSiblings`

**Signature:** `getSiblings () → { ht.List }`

获取相同起始和目标图元之间的其它分组

**Returns:** `[ht.List](ht.List.md)`

### `indexOf`

**Signature:** `indexOf (edge) → {number}`

获取参数连线在分组中的索引

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `edge` | [ht.Edge](ht.Edge.md) | 连线 |

**Returns:** `number`

### `size`

**Signature:** `size () → {number}`

获取分组中的连线数量

**Returns:** `number`
