# ht.cesium.Light(options)

- URL: https://www.hightopo.com/guide/doc/ht.cesium.Light.html
- Version: v8.1.5
- Kind: api

## Members

### `map`

**Signature:** `map : ht.cesium.Map`

获取地图实例对象

### `property`

**Signature:** `property :LightOptions4Type`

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
| `name` | string | 属性名 |

**Returns:** `any`

### `getAttrObject`

**Signature:** `getAttrObject () → {any}`

获取用户自定义属性值

**Returns:** `any`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类名

**Returns:** `string`

### `getCoordinate`

**Signature:** `getCoordinate () → {Array.<number>}`

获取节点的经纬度和高度信息

**Returns:** `Array.<number>`

### `getElevation`

**Signature:** `getElevation () → {number}`

获取节点的海拔高度

**Returns:** `number`

### `getHeading`

**Signature:** `getHeading () → {number}`

获取节点的 heading 朝向值

**Returns:** `number`

### `getOrient`

**Signature:** `getOrient () → {Array.<number>}`

获取节点的方位角度

**Returns:** `Array.<number>`

### `getStyle`

**Signature:** `getStyle (name) → {any}`

获取样式属性值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |

**Returns:** `any`

### `getStyleMap`

**Signature:** `getStyleMap () → {any}`

获取样式属性

**Returns:** `any`

### `getTag`

**Signature:** `getTag () → {string}`

获取标签值

**Returns:** `string`

### `invalidate`

**Signature:** `invalidate () → {void}`

强制触发属性变化事件通知界面更新

**Returns:** `void`

### `iv`

**Signature:** `iv () → {void}`

invalidate 简写

**Returns:** `void`

### `remove`

**Signature:** `remove () → {void}`

移除数据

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

### `setAttrObject`

**Signature:** `setAttrObject (obj) → {void}`

设置用户自定义属性值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `obj` | any |  |

**Returns:** `void`

### `setCoordinate`

**Signature:** `setCoordinate (lng, lat, alt) → {void}`

根据经纬度和高度设置节点的位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `lng` | number
\|

Array.<number> |  |
| `lat` | number | <optional> |
| `alt` | number | <optional> |

**Returns:** `void`

### `setElevation`

**Signature:** `setElevation (altitude) → {void}`

设置节点的海拔高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `altitude` | number | 海拔高度 |

**Returns:** `void`

### `setHeading`

**Signature:** `setHeading (heading) → {void}`

设置节点的 heading 朝向

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `heading` | number | 朝向角 |

**Returns:** `void`

### `setOffset`

**Signature:** `setOffset (offset) → {void}`

设置节点的偏移

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `offset` | Array.<number> | 偏移值数组[rightValue, topValue, frontValue] |

**Returns:** `void`

### `setOrient`

**Signature:** `setOrient (orient) → {void}`

设置节点的方位角度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `orient` | Array.<number> | 方位 [heading, roll, pitch] |

**Returns:** `void`

### `setStyle`

**Signature:** `setStyle (name, value) → {void}`

设置样式属性值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 样式名 |
| `value` | any |  |

**Returns:** `void`

### `setStyleMap`

**Signature:** `setStyleMap (style) → {void}`

设置样式属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `style` | any |  |

**Returns:** `void`

### `setTag`

**Signature:** `setTag (tag) → {void}`

设置标签值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `tag` | string | 标签名 |

**Returns:** `void`
