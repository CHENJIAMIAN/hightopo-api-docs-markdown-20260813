# ht.cesium.SuperMapLayer(options)

- URL: https://www.hightopo.com/guide/doc/ht.cesium.SuperMapLayer.html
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

**Signature:** `property :ArcGISOptions4Type`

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

### `remove`

**Signature:** `remove () → {void}`

移除数据

**Returns:** `void`

### `removeCesiumLayer`

**Signature:** `removeCesiumLayer () → {void}`

移除 cesium 图层

**Returns:** `void`

### `sendToBottom`

**Signature:** `sendToBottom () → {void}`

图层置底

**Returns:** `void`

### `sendToDown`

**Signature:** `sendToDown () → {void}`

图层下移

**Returns:** `void`

### `sendToTop`

**Signature:** `sendToTop () → {void}`

图层置顶

**Returns:** `void`

### `sendToUp`

**Signature:** `sendToUp () → {void}`

图层上移

**Returns:** `void`
