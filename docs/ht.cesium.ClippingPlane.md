# ht.cesium.ClippingPlane(options)

- URL: https://www.hightopo.com/guide/doc/ht.cesium.ClippingPlane.html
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

**Signature:** `property :ClippingPlaneOptions4Type`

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

### `getTag`

**Signature:** `getTag () → {string}`

获取标签值

**Returns:** `string`

### `remove`

**Signature:** `remove () → {void}`

移除数据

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

### `setTag`

**Signature:** `setTag (tag) → {void}`

设置标签值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `tag` | string |  |

**Returns:** `void`
