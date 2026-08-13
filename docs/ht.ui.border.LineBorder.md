# ht.ui.border.LineBorder(width, color, radius)

- URL: https://www.hightopo.com/guide/doc/ht.ui.border.LineBorder.html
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

### `drawBorder`

**Signature:** `drawBorder (x, y, width, height, view, dom) → {void}`

绘制 border，如果自定义 border，都需要重写此函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number |  |
| `y` | number |  |
| `width` | number |  |
| `height` | number |  |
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

### `getBottom`

**Signature:** `getBottom () → {number}`

返回边框底部的高度

**Returns:** `number`

### `getColor`

**Signature:** `getColor () → {string}`

返回边框颜色

**Returns:** `string`

### `getLeft`

**Signature:** `getLeft () → {number}`

返回边框左侧的宽度

**Returns:** `number`

### `getRadius`

**Signature:** `getRadius () → {number|Array.<number>}`

返回边框圆角半径

**Returns:** `number`

### `getRight`

**Signature:** `getRight () → {number}`

返回边框右侧的宽度

**Returns:** `number`

### `getSerializableProperties`

**Signature:** `getSerializableProperties () → {any}`

获取可序列化的属性

**Returns:** `any`

### `getTop`

**Signature:** `getTop () → {number}`

返回边框顶部的高度

**Returns:** `number`

### `getWidth`

**Signature:** `getWidth () → {number}`

返回边框宽度

**Returns:** `number`

### `isCSSBorder`

**Signature:** `isCSSBorder () → {boolean}`

此边框是否使用 CSS 设置 border

**Returns:** `boolean`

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

### `setColor`

**Signature:** `setColor (color) → {void}`

设置边框颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 边框颜色值，默认为 'black' |

**Returns:** `void`

### `setRadius`

**Signature:** `setRadius (radius) → {void}`

设置边框圆角半径

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `radius` | number
\|

Array.<number> | 边框圆角半径，如果为数组则表示：[左上角圆角, 右上角圆角, 右下角圆角, 左下角圆角] |

**Returns:** `void`

### `setWidth`

**Signature:** `setWidth (width) → {void}`

设置边框宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 边框宽度，默认为 1 |

**Returns:** `void`

### `tearDownBorder`

**Signature:** `tearDownBorder (x, y, width, height, view, dom) → {void}`

border 被卸载时调用，只有 CSS border 才需要重写这个函数将 CSS 清除，一般用 canvas 绘制的 border 无需重写此函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number |  |
| `y` | number |  |
| `width` | number |  |
| `height` | number |  |
| `view` | [ht.ui.View](ht.ui.View.md) |  |
| `dom` | HTMLElement | <optional> |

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
