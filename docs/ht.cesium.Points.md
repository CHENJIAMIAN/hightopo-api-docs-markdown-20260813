# ht.cesium.Points(options)

- URL: https://www.hightopo.com/guide/doc/ht.cesium.Points.html
- Version: v8.1.5
- Kind: api

## Members

### `map`

**Signature:** `map : ht.cesium.Map`

获取地图实例对象

### `property`

**Signature:** `property :PointsOptions4Type`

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

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类名

**Returns:** `string`

### `getCoordinatePoints`

**Signature:** `getCoordinatePoints () → {any}`

获取点云的所有点位（经纬度）

**Returns:** `any`

### `getPoints`

**Signature:** `getPoints () → { ht.List }`

获取点云的所有点

**Returns:** `[ht.List](ht.List.md)`

### `getSize`

**Signature:** `getSize () → {number}`

获取点云点的大小

**Returns:** `number`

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
| `name` | string | 属性名 |
| `value` | any | 属性值 |

**Returns:** `void`

### `setCoordinatePoints`

**Signature:** `setCoordinatePoints (points) → {void}`

设置点云点位（经纬度）

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `points` | Array.<number> |  |

**Returns:** `void`

### `setPoints`

**Signature:** `setPoints (points) → {void}`

设置点云点位

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `points` | Array.<number> |  |

**Returns:** `void`

### `setSize`

**Signature:** `setSize (size) → {void}`

设置点云点的大小

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `size` | number | 尺寸大小 |

**Returns:** `void`

### `setStyle`

**Signature:** `setStyle (name, value) → {void}`

设置样式属性值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 样式名 |
| `value` | any | 样式值 |

**Returns:** `void`

### `setStyleMap`

**Signature:** `setStyleMap (style) → {void}`

设置样式属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `style` | any | 样式属性表 |

**Returns:** `void`

### `setTag`

**Signature:** `setTag (tag) → {void}`

设置标签值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `tag` | string | 标签名 |

**Returns:** `void`
