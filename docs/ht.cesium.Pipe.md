# ht.cesium.Pipe(options)

- URL: https://www.hightopo.com/guide/doc/ht.cesium.Pipe.html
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

**Signature:** `property :PipeOptions4Type`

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

### `getAttrObject`

**Signature:** `getAttrObject () → {any}`

获取用户自定义属性值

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
| `name` | string | 样式名 |

**Returns:** `any`

### `getStyleMap`

**Signature:** `getStyleMap () → {any}`

获取样式属性

**Returns:** `any`

### `getTag`

**Signature:** `getTag () → {string}`

获取标签值

**Returns:** `string`

### `getThickness`

**Signature:** `getThickness () → {number}`

获取墙体厚度

**Returns:** `number`

### `invalidate`

**Signature:** `invalidate () → {void}`

强制触发属性变化事件通知界面更新

**Returns:** `void`

### `isDrawByGIS`

**Signature:** `isDrawByGIS () → {boolean}`

判断图元是否使用的是 Cesium 进行绘制的

**Returns:** `boolean`

### `iv`

**Signature:** `iv () → {void}`

invalidate 简写

**Returns:** `void`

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

### `setAttrObject`

**Signature:** `setAttrObject (obj) → {void}`

设置用户自定义属性值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `obj` | any |  |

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
| `style` | any | 样式表 |

**Returns:** `void`

### `setTag`

**Signature:** `setTag (tag) → {void}`

设置标签值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `tag` | string | 标签名 |

**Returns:** `void`

### `setThickness`

**Signature:** `setThickness (thickness) → {void}`

设置墙体厚度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `thickness` | number |  |

**Returns:** `void`
