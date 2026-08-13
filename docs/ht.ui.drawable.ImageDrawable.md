# ht.ui.drawable.ImageDrawable(image, stretch, colorTint, rect)

- URL: https://www.hightopo.com/guide/doc/ht.ui.drawable.ImageDrawable.html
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

### `getColorTint`

**Signature:** `getColorTint () → {string}`

获取图片染色

**Returns:** `string`

### `getImage`

**Signature:** `getImage () → {any}`

获取要绘制的图片

**Returns:** `any`

### `getRect`

**Signature:** `getRect () → {Object}`

获取图片范围

**Returns:** `Object`

### `getSerializableProperties`

**Signature:** `getSerializableProperties () → {any}`

获取可序列化的属性

**Returns:** `any`

### `getStretch`

**Signature:** `getStretch () → {string}`

获取拉伸方式，默认为 'centerUniform'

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

### `setColorTint`

**Signature:** `setColorTint (color) → {void}`

设置图片染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setImage`

**Signature:** `setImage (image) → {void}`

设置要绘制的图片

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `image` | any | 要绘制的图片，可以是注册的图片名或图片路径或者矢量对象 |

**Returns:** `void`

### `setRect`

**Signature:** `setRect (rect) → {void}`

设置图片范围

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `rect` | Object | 矩形范围，格式为：{

x: 'left'\|'right'\|'center'\|Number,

y: 'top'\|'bottom'\|'middle'\|Number,

width: 'wrap_content'\|'match_parent'\|Number,

height: 'wrap_content'\|'match_parent'\|Number

} |

**Returns:** `void`

### `setStretch`

**Signature:** `setStretch (stretch) → {void}`

设置拉伸方式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `stretch` | string | 拉伸方式，可选值为：'fill'\|'uniform'\|'centerUniform'\|'center'\|null(等同于 'centerUniform') |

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
