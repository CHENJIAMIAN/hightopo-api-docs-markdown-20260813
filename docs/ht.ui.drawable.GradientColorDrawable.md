# ht.ui.drawable.GradientColorDrawable(startColor, endColor, gradientType, radius)

- URL: https://www.hightopo.com/guide/doc/ht.ui.drawable.GradientColorDrawable.html
- Version: v8.1.5
- Kind: api

## Methods

### `addPropertyChangeListener`

**Signature:** `addPropertyChangeListener (listener, scope, ahead) → {void}`

增加属性事件变化监听函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | Object |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `draw`

**Signature:** `draw (x, y, width, height, data, view, dom) → {void}`

绘制内容

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number |  |
| `y` | number |  |
| `width` | number |  |
| `height` | number |  |
| `data` | [ht.Data](ht.Data.md)
\|

[ht.ui.View](ht.ui.View.md) |  |
| `view` | [ht.ui.View](ht.ui.View.md) |  |
| `dom` | HTMLElement | <optional> |

**Returns:** `void`

### `firePropertyChange`

**Signature:** `firePropertyChange (property, oldValue, newValue, compareFunc) → {boolean}`

派发属性变化事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string |  |
| `oldValue` | any |  |
| `newValue` | any |  |
| `compareFunc` | Object | <optional> |

**Returns:** `boolean`

### `fp`

**Signature:** `fp (property, oldValue, newValue, compareFunc) → {boolean}`

派发属性变化事件，[firePropertyChange](ht.ui.drawable.Drawable.md#firePropertyChange) 的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string |  |
| `oldValue` | any |  |
| `newValue` | any |  |
| `compareFunc` | Object | <optional> |

**Returns:** `boolean`

### `getEndColor`

**Signature:** `getEndColor () → {string}`

获取结束渐变色

**Returns:** `string`

### `getGradientType`

**Signature:** `getGradientType () → {string}`

获取渐变类型

**Returns:** `string`

### `getRadius`

**Signature:** `getRadius () → {number|Array.<number>}`

获取圆角

**Returns:** `number`

### `getSerializableProperties`

**Signature:** `getSerializableProperties () → {any}`

获取可序列化的属性

**Returns:** `any`

### `getStartColor`

**Signature:** `getStartColor () → {string}`

获取开始渐变色

**Returns:** `string`

### `mp`

**Signature:** `mp (listener, scope, ahead) → {void}`

增加属性事件变化监听函数，[addPropertyChangeListener](ht.ui.drawable.Drawable.md#addPropertyChangeListener) 的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | Object |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `removePropertyChangeListener`

**Signature:** `removePropertyChangeListener (listener, scope) → {void}`

删除属性事件变化监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | Object |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `setEndColor`

**Signature:** `setEndColor (endColor) → {void}`

设置结束渐变色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `endColor` | string | 结束渐变色 |

**Returns:** `void`

### `setGradientType`

**Signature:** `setGradientType (gradientType) → {void}`

设置渐变类型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gradientType` | string | 渐变类型，例：linear.southwest |

**Returns:** `void`

### `setRadius`

**Signature:** `setRadius (radius) → {void}`

设置绘制范围的圆角半径，配合此参数可绘制圆角矩形

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `radius` | number
\|

Array.<number> | 圆角半径；如果是数组，则表示[左上圆角半径, 右上圆角半径, 左下圆角半径, 右下圆角半径] |

**Returns:** `void`

### `setStartColor`

**Signature:** `setStartColor (startColor) → {void}`

设置开始渐变色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `startColor` | string | 开始渐变色 |

**Returns:** `void`

### `ump`

**Signature:** `ump (listener, scope) → {void}`

删除属性事件变化监听器，[removePropertyChangeListener](ht.ui.drawable.Drawable.md#removePropertyChangeListener) 的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | Object |  |
| `scope` | any | <optional> |

**Returns:** `void`
