# ht.ui.drawable.DialogFooterBackgroundDrawable(borderSize, borderColor, startColor, endColor)

- URL: https://www.hightopo.com/guide/doc/ht.ui.drawable.DialogFooterBackgroundDrawable.html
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

### `getBorderColor`

**Signature:** `getBorderColor () → {string}`

获取边框颜色

**Returns:** `string`

### `getBorderSize`

**Signature:** `getBorderSize () → {number}`

获取边框宽度

**Returns:** `number`

### `getEndColor`

**Signature:** `getEndColor () → {string}`

获取渐进色结束颜色

**Returns:** `string`

### `getSerializableProperties`

**Signature:** `getSerializableProperties () → {any}`

获取可序列化的属性

**Returns:** `any`

### `getStartColor`

**Signature:** `getStartColor () → {string}`

获取背景颜色/渐进色起始颜色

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

### `setBorderColor`

**Signature:** `setBorderColor (borderColor) → {void}`

设置边框颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `borderColor` | string | 边框颜色 |

**Returns:** `void`

### `setBorderSize`

**Signature:** `setBorderSize (borderSize) → {void}`

设置边框宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `borderSize` | number | 边框宽度 |

**Returns:** `void`

### `setEndColor`

**Signature:** `setEndColor (endColor) → {void}`

设置渐进色结束颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `endColor` | string | 渐进色结束颜色 |

**Returns:** `void`

### `setStartColor`

**Signature:** `setStartColor (startColor) → {void}`

设置背景颜色/渐进色起始颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `startColor` | string | 背景颜色/渐进色起始颜色 |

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
