# ht.cesium.TerrainClip(options)

- URL: https://www.hightopo.com/guide/doc/ht.cesium.TerrainClip.html
- Version: v8.1.5
- Kind: api

## Members

### `cesiumLayer`

**Signature:** `cesiumLayer :any`

获取 cesium 图层

### `map`

**Signature:** `map : ht.cesium.Map`

获取地图实例对象

### `property`

**Signature:** `property :TerrainClipOptions4Type`

获取数据属性

### `uuid`

**Signature:** `uuid :string`

获取唯一标识

## Methods

### `addToMap`

**Signature:** `addToMap (map, callback) → {void}`

将数据叠加到地图上

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `map` | [ht.cesium.Map](ht.cesium.Map.md) |  |
| `callback` | function | <optional> |

**Returns:** `void`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类名

**Returns:** `string`

### `getCoordinatePoints`

**Signature:** `getCoordinatePoints () → {void}`

获取地形裁剪的边界点（经纬度）

**Returns:** `void`

### `getStyle`

**Signature:** `getStyle (name) → {any}`

获取样式属性值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |

**Returns:** `any`

### `hide`

**Signature:** `hide () → {void}`

隐藏数据

**Returns:** `void`

### `remove`

**Signature:** `remove () → {void}`

移除图层

**Returns:** `void`

### `removeCesiumLayer`

**Signature:** `removeCesiumLayer () → {void}`

移除 cesium 图层

**Returns:** `void`

### `s`

**Signature:** `s (name, value) → {any}`

getStyle 和 setStyle 的简写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | any | <optional> |
| `value` | any | <optional> |

**Returns:** `any`

### `setCoordinatePoints`

**Signature:** `setCoordinatePoints (points) → {void}`

设置裁剪的边界点（经纬度）

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `points` | Array.<number> |  |

**Returns:** `void`

### `setStyle`

**Signature:** `setStyle (name, value) → {void}`

设置样式属性值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `value` | any |  |

**Returns:** `void`

### `show`

**Signature:** `show () → {void}`

显示数据

**Returns:** `void`
