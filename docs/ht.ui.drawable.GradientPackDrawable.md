# ht.ui.drawable.GradientPackDrawable(pack)

- URL: https://www.hightopo.com/guide/doc/ht.ui.drawable.GradientPackDrawable.html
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

### `getPack`

**Signature:** `getPack () → {Array.<any>}`

获取渐进集

**Returns:** `Array.<any>`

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

### `setPack`

**Signature:** `setPack (pack) → {void}`

设置渐进集

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pack` | Array.<any> | 渐进集 |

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
