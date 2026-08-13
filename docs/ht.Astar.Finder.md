# ht.Astar.Finder(gv, option)

- URL: https://www.hightopo.com/guide/doc/ht.Astar.Finder.html
- Version: v8.1.5
- Kind: api

## Methods

### `debugOff`

**Signature:** `debugOff () → {void}`

关闭调试

**Returns:** `void`

### `debugOn`

**Signature:** `debugOn () → {void}`

开启调试

**Returns:** `void`

### `findPath`

**Signature:** `findPath (begin, end) → {Array.< Point >}`

找到两点之间的路径

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `begin` | [Point](global.md#Point) | 起始点，格式 {x,y} |
| `end` | [Point](global.md#Point) | 结束点，格式 {x,y} |

**Returns:** `Array.<[Point](global.md#Point)>`

### `refreshMap`

**Signature:** `refreshMap () → {void}`

刷新地图

**Returns:** `void`

### `simplifyPath`

**Signature:** `simplifyPath (path) → {Array.< Point >}`

简化路径

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `path` | Array.<[Point](global.md#Point)> | 路径信息 |

**Returns:** `Array.<[Point](global.md#Point)>`
