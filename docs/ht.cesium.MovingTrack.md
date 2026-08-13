# ht.cesium.MovingTrack(options)

- URL: https://www.hightopo.com/guide/doc/ht.cesium.MovingTrack.html
- Version: v8.1.5
- Kind: api

## Members

### `cesiumLayer`

**Signature:** `cesiumLayer :any`

获取 cesium 图层

### `entities`

**Signature:** `entities :any`

获取所有实体对象

### `listenerCallback`

**Signature:** `listenerCallback :any`

获取监听回调函数，即 action

### `map`

**Signature:** `map : ht.cesium.Map`

获取地图实例对象

### `property`

**Signature:** `property :MovingTrackOptions4Type`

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

### `getEntitiesPosition`

**Signature:** `getEntitiesPosition (id) → {void}`

获取路径实体的位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string | 路径唯一标识 |

**Returns:** `void`

### `remove`

**Signature:** `remove () → {void}`

移除数据

**Returns:** `void`

### `removeCesiumLayer`

**Signature:** `removeCesiumLayer () → {void}`

移除 cesium 图层

**Returns:** `void`

### `setEntitiesPosition`

**Signature:** `setEntitiesPosition (id, positions) → {void}`

设置实体位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string | 路径唯一标识 |
| `positions` | any | 位置，Cesium.Cartesian3 类型 |

**Returns:** `void`
