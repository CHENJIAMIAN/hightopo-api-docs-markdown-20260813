# ht.ui.drawable.PaletteCheckMaskDrawable(borderColor, borderWidth, borderRadius, background, cornerIcon, cornerWidth, cornerHeight)

- URL: https://www.hightopo.com/guide/doc/ht.ui.drawable.PaletteCheckMaskDrawable.html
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

### `getBackground`

**Signature:** `getBackground () → {string}`

获取背景颜色

**Returns:** `string`

### `getBorderColor`

**Signature:** `getBorderColor () → {string}`

获取边框颜色

**Returns:** `string`

### `getBorderRadius`

**Signature:** `getBorderRadius () → {number}`

获取边框圆角

**Returns:** `number`

### `getBorderWidth`

**Signature:** `getBorderWidth () → {number}`

获取边框宽度

**Returns:** `number`

### `getCornerHeight`

**Signature:** `getCornerHeight () → {number}`

获取角标高度

**Returns:** `number`

### `getCornerIcon`

**Signature:** `getCornerIcon () → {string}`

获取角标图标

**Returns:** `string`

### `getCornerWidth`

**Signature:** `getCornerWidth () → {number}`

获取角标宽度

**Returns:** `number`

### `getSerializableProperties`

**Signature:** `getSerializableProperties () → {any}`

获取可序列化的属性

**Returns:** `any`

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

### `setBackground`

**Signature:** `setBackground (background) → {void}`

设置背景颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | string | 背景颜色 |

**Returns:** `void`

### `setBorderColor`

**Signature:** `setBorderColor (borderColor) → {void}`

设置边框颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `borderColor` | string | 边框颜色 |

**Returns:** `void`

### `setBorderRadius`

**Signature:** `setBorderRadius (borderRadius) → {void}`

设置边框圆角

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `borderRadius` | number | 边框圆角 |

**Returns:** `void`

### `setBorderWidth`

**Signature:** `setBorderWidth (borderWidth) → {void}`

设置边框宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `borderWidth` | number | 边框宽度 |

**Returns:** `void`

### `setCornerHeight`

**Signature:** `setCornerHeight (cornerHeight) → {void}`

设置角标高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `cornerHeight` | number | 角标高度 |

**Returns:** `void`

### `setCornerIcon`

**Signature:** `setCornerIcon (cornerIcon) → {void}`

设置角标图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `cornerIcon` | string | 角标图标 |

**Returns:** `void`

### `setCornerWidth`

**Signature:** `setCornerWidth (cornerWidth) → {void}`

设置角标宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `cornerWidth` | number | 角标宽度 |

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
