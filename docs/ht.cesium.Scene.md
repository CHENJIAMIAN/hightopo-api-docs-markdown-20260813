# ht.cesium.Scene(options)

- URL: https://www.hightopo.com/guide/doc/ht.cesium.Scene.html
- Version: v8.1.5
- Kind: api

## Members

### `map`

**Signature:** `map : ht.cesium.Map`

获取地图实例对象

### `property`

**Signature:** `property :SceneOptions4Type`

获取数据属性

### `sceneRootNode`

**Signature:** `sceneRootNode : ht.Block`

获取场景的根节点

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

### `flyToLayer`

**Signature:** `flyToLayer (callback, options) → {void}`

定位场景

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `callback` | function |  |
| `options` | any | <optional> |

**Returns:** `void`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类名

**Returns:** `string`

### `getCoordinate`

**Signature:** `getCoordinate () → {Array.<number>}`

获取场景的经纬度和高度信息

**Returns:** `Array.<number>`

### `getHeading`

**Signature:** `getHeading () → {number}`

获取场景的 heading 朝向值

**Returns:** `number`

### `getPosition3d`

**Signature:** `getPosition3d () → {Array.<number>}`

获取场景的世界位置

**Returns:** `Array.<number>`

### `getScale3d`

**Signature:** `getScale3d () → {Array.<number>}`

获取场景比例

**Returns:** `Array.<number>`

### `hide`

**Signature:** `hide () → {void}`

隐藏场景

**Returns:** `void`

### `remove`

**Signature:** `remove () → {void}`

移除数据

**Returns:** `void`

### `setCoordinate`

**Signature:** `setCoordinate (lng, lat) → {void}`

根据经纬度设置场景的位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `lng` | number
\|

Array.<number> |  |
| `lat` | number | <optional> |

**Returns:** `void`

### `setHeading`

**Signature:** `setHeading (heading) → {void}`

设置场景的 heading 朝向

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `heading` | number | 朝向角 |

**Returns:** `void`

### `setPosition3d`

**Signature:** `setPosition3d (x, y, z) → {void}`

设置场景的世界位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number
\|

Array.<number> |  |
| `y` | number | <optional> |
| `z` | number | <optional> |

**Returns:** `void`

### `setScale3d`

**Signature:** `setScale3d (scaleX, scaleY, scaleZ) → {void}`

设置场景比例

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `scaleX` | number
\|

Array.<number> |  |
| `scaleY` | number | <optional> |
| `scaleZ` | number | <optional> |

**Returns:** `void`

### `show`

**Signature:** `show () → {void}`

显示场景

**Returns:** `void`
