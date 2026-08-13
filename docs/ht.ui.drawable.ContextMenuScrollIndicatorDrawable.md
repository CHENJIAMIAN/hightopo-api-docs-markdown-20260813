# ht.ui.drawable.ContextMenuScrollIndicatorDrawable(direction, backgroundColor, foregroundColor)

- URL: https://www.hightopo.com/guide/doc/ht.ui.drawable.ContextMenuScrollIndicatorDrawable.html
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

### `getBackgroundColor`

**Signature:** `getBackgroundColor () → {string}`

获取背景颜色

**Returns:** `string`

### `getDirection`

**Signature:** `getDirection () → {string}`

获取绘制方向

**Returns:** `string`

### `getForegroundColor`

**Signature:** `getForegroundColor () → {string}`

获取前景颜色

**Returns:** `string`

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

### `setBackgroundColor`

**Signature:** `setBackgroundColor (backgroundColor) → {void}`

设置背景颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `backgroundColor` | string |  |

**Returns:** `void`

### `setDirection`

**Signature:** `setDirection (direction) → {void}`

设置绘制方向

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `direction` | string | 值为 up\|down |

**Returns:** `void`

### `setForegroundColor`

**Signature:** `setForegroundColor (foregroundColor) → {void}`

设置前景颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `foregroundColor` | string |  |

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
