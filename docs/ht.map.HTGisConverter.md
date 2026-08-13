# ht.map.HTGisConverter()

- URL: https://www.hightopo.com/guide/doc/ht.map.HTGisConverter.html
- Version: v8.1.5
- Kind: api

## Methods

### `getLngLat`

**Signature:** `getLngLat (point, originCenter) → {Array.<number>}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `point` | [Point](global.md#Point) |  |
| `originCenter` | Array.<number> | [lng,lat]创建地图的初始坐标 |

**Returns:** `Array.<number>`

### `getXY`

**Signature:** `getXY (center, originCenter, type) → { Point }`

传入逻辑坐标点或者交互event事件参数，返回当前点下的图元，filter可进行过滤

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `center` | Array.<number> |  |
| `originCenter` | Array.<number> |  |
| `type` | string | <optional> |

**Returns:** `[Point](global.md#Point)`
