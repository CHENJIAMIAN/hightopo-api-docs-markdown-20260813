# ht.cesium.Wall(options)

- URL: https://www.hightopo.com/guide/doc/ht.cesium.Wall.html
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

**Signature:** `property :WallOptions4Type`

获取数据属性

### `uuid`

**Signature:** `uuid :string`

获取唯一标识

## Methods

### `a`

**Signature:** `a (name, value) → {any}`

getAttr 和 setAttr 的简写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | any | <optional> |
| `value` | any | <optional> |

**Returns:** `any`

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

**Signature:** `flyToLayer (options) → {void}`

飞行定位到节点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `options` | any |  |

**Returns:** `void`

### `getAttr`

**Signature:** `getAttr (name) → {any}`

获取样式属性值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |

**Returns:** `any`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类名

**Returns:** `string`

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

隐藏墙面

**Returns:** `void`

### `remove`

**Signature:** `remove () → {void}`

移除数据

**Returns:** `void`

### `s`

**Signature:** `s (name, value) → {any}`

getStyle 和 getStyle 的简写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | any | <optional> |
| `value` | any | <optional> |

**Returns:** `any`

### `setAttr`

**Signature:** `setAttr (name, value) → {void}`

设置样式属性值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `value` | any |  |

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

显示墙面

**Returns:** `void`
