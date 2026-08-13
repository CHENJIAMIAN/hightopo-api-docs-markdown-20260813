# ht.widget.Button()

- URL: https://www.hightopo.com/guide/doc/ht.widget.Button.html
- Version: v8.1.5
- Kind: api

## Methods

### `addPropertyChangeListener`

**Signature:** `addPropertyChangeListener (listener, scope, ahead) → {void}`

增加自身属性变化事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | Object | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `addToDOM`

**Signature:** `addToDOM (parentNode) → {void}`

将组件加入到指定的 DOM 元素底下，不指定则加入到 document.body 下

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `parentNode` | HTMLElement | <optional> |

**Returns:** `void`

### `addViewListener`

**Signature:** `addViewListener (listener, scope, ahead) → {void}`

监听视图事件，如布局、刷新等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | Object | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `disableToolTip`

**Signature:** `disableToolTip () → {void}`

关闭ToolTip功能

**Returns:** `void`

### `enableToolTip`

**Signature:** `enableToolTip () → {void}`

启用ToolTip

**Returns:** `void`

### `firePropertyChange`

**Signature:** `firePropertyChange (property, oldValue, newValue, equalFunc, params) → {void}`

派发属性变化事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string |  |
| `oldValue` | any |  |
| `newValue` | any |  |
| `equalFunc` | function | <optional> |
| `params` | any | <optional> |

**Returns:** `void`

### `fireViewEvent`

**Signature:** `fireViewEvent (kind) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `kind` | string |  |

**Returns:** `void`

### `fp`

**Signature:** `fp (property, oldValue, newValue, equalFunc, params) → {void}`

派发属性变化事件，firePropertyChange 方法的简写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string |  |
| `oldValue` | any |  |
| `newValue` | any |  |
| `equalFunc` | function | <optional> |
| `params` | any | <optional> |

**Returns:** `void`

### `getAlign`

**Signature:** `getAlign () → {"center"|"left"|"right"}`

获取水平对齐方式

**Returns:** `"center"`

### `getBackground`

**Signature:** `getBackground () → {string}`

获取按钮背景颜色

**Returns:** `string`

### `getBorderColor`

**Signature:** `getBorderColor () → {string}`

获取按钮边框色

**Returns:** `string`

### `getClass`

**Signature:** `getClass () → {function}`

获取类声明(构造函数)

**Returns:** `function`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类全名

**Returns:** `string`

### `getCurrentBackground`

**Signature:** `getCurrentBackground () → {string}`

获取按钮当前背景颜色

**Returns:** `string`

### `getCurrentBorderColor`

**Signature:** `getCurrentBorderColor () → {string}`

获取按钮当前边框颜色

**Returns:** `string`

### `getDisabledDiv`

**Signature:** `getDisabledDiv () → {HTMLElement}`

获取被禁用组件的div

**Returns:** `HTMLElement`

### `getGroupId`

**Signature:** `getGroupId () → {string}`

获取组编号

**Returns:** `string`

### `getHeight`

**Signature:** `getHeight () → {number}`

获取布局高度

**Returns:** `number`

### `getIcon`

**Signature:** `getIcon () → {string}`

获取图标

**Returns:** `string`

### `getIconColor`

**Signature:** `getIconColor () → {string}`

获取图标颜色

**Returns:** `string`

### `getLabel`

**Signature:** `getLabel () → {string}`

获取文本

**Returns:** `string`

### `getLabelColor`

**Signature:** `getLabelColor () → {string}`

获取文本颜色

**Returns:** `string`

### `getLabelFont`

**Signature:** `getLabelFont () → {string}`

获取文本字体

**Returns:** `string`

### `getLabelSelectColor`

**Signature:** `getLabelSelectColor () → {string}`

获取选择文本颜色

**Returns:** `string`

### `getOrientation`

**Signature:** `getOrientation () → {string}`

获取布局方式，v 上下布局，h 左右布局

**Returns:** `string`

### `getSelectBackground`

**Signature:** `getSelectBackground () → {string}`

获取选中背景色

**Returns:** `string`

### `getSuperClass`

**Signature:** `getSuperClass () → {function}`

获取父类声明(构造函数)

**Returns:** `function`

### `getToolTip`

**Signature:** `getToolTip () → {string}`

获取ToolTip文字，可重载返回自定义的toolTip文字

**Returns:** `string`

### `getVAlign`

**Signature:** `getVAlign () → {"top"|"bottom"|"middle"}`

获取垂直对齐方式

**Returns:** `"top"`

### `getValue`

**Signature:** `getValue () → {string}`

按钮元素值

**Returns:** `string`

### `getView`

**Signature:** `getView () → {HTMLElement}`

获取组件的根层div

**Returns:** `HTMLElement`

### `getWidth`

**Signature:** `getWidth () → {number}`

获取布局宽度

**Returns:** `number`

### `invalidate`

**Signature:** `invalidate (delay) → {void}`

无效组件，并调用延时刷新

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `delay` | number | 延迟刷新的间隔时间(单位:ms) |

**Returns:** `void`

### `isClickable`

**Signature:** `isClickable () → {boolean}`

获取按钮是否可点击

**Returns:** `boolean`

### `isDisabled`

**Signature:** `isDisabled () → {boolean}`

获取组件是否可用

**Returns:** `boolean`

### `isPressed`

**Signature:** `isPressed () → {boolean}`

获取按钮处于可按状态

**Returns:** `boolean`

### `isSelected`

**Signature:** `isSelected () → {boolean}`

获取按钮选择状态

**Returns:** `boolean`

### `isTogglable`

**Signature:** `isTogglable () → {boolean}`

获取按钮是否打开开关

**Returns:** `boolean`

### `isToolTipEnabled`

**Signature:** `isToolTipEnabled () → {boolean}`

获取提示功能是否可用

**Returns:** `boolean`

### `iv`

**Signature:** `iv (delay) → {void}`

无效组件，并调用延时刷新

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `delay` | number | 延迟刷新的间隔时间(单位:ms) |

**Returns:** `void`

### `layout`

**Signature:** `layout (x, y, width, height) → {void}`

执行布局

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number | 视图左上角布局 x 点位置 |
| `y` | number | 视图左上角布局 y 点位置 |
| `width` | number | 视图宽度 |
| `height` | number | 视图高度 |

**Returns:** `void`

### `mp`

**Signature:** `mp (listener, scope, ahead) → {void}`

增加自身属性变化事件监听器的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `onClicked`

**Signature:** `onClicked () → {void}`

按钮点击事件，可重载监听

**Returns:** `void`

### `onPropertyChanged`

**Signature:** `onPropertyChanged (event) → {void}`

属性变化回调函数，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | Object | 属性变化事件 |

**Returns:** `void`

### `onSelectedChanged`

**Signature:** `onSelectedChanged () → {void}`

按钮选择事件，可重载监听

**Returns:** `void`

### `removePropertyChangeListener`

**Signature:** `removePropertyChangeListener (listener, scope) → {void}`

删除自身属性变化事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | Object | <optional> |

**Returns:** `void`

### `removeViewListener`

**Signature:** `removeViewListener (listener, scope) → {void}`

删除视图事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | Object | <optional> |

**Returns:** `void`

### `setAlign`

**Signature:** `setAlign (align) → {void}`

设置水平对齐方式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `align` | "center"
\|

"left"
\|

"right" |  |

**Returns:** `void`

### `setBackground`

**Signature:** `setBackground (color) → {void}`

设置按钮背景颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色 |

**Returns:** `void`

### `setBorderColor`

**Signature:** `setBorderColor (color) → {void}`

设置按钮边框颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色 |

**Returns:** `void`

### `setClickable`

**Signature:** `setClickable (v) → {void}`

设置按钮是否可点击

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setCursor`

**Signature:** `setCursor (style) → {void}`

设置 css 的鼠标样式，cursor

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `style` | string | css 的鼠标样式 |

**Returns:** `void`

### `setDisabled`

**Signature:** `setDisabled (value, iconUrl) → {void}`

设置组件是否处于不可用状态，处于不可用状态时不能进行任何操作并且会遮挡一层蒙板

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | boolean |  |
| `iconUrl` | string | <optional> |

**Returns:** `void`

### `setFocus`

**Signature:** `setFocus (value) → {void}`

根据值给组件设置焦点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | string | <optional> |

**Returns:** `void`

### `setGroupId`

**Signature:** `setGroupId (groupId) → {void}`

设置组编号

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `groupId` | string | 组编号 |

**Returns:** `void`

### `setHeight`

**Signature:** `setHeight (height) → {void}`

设置布局高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 高度值 |

**Returns:** `void`

### `setIcon`

**Signature:** `setIcon (icon) → {void}`

设置按钮图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | string | 按钮图标 |

**Returns:** `void`

### `setIconColor`

**Signature:** `setIconColor (color) → {void}`

设置按钮图标颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 图标颜色 |

**Returns:** `void`

### `setLabel`

**Signature:** `setLabel (text) → {void}`

设置按钮文字

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `text` | string | 按钮文字 |

**Returns:** `void`

### `setLabelColor`

**Signature:** `setLabelColor (Color) → {void}`

设置按钮文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Color` | string | 文字颜色 |

**Returns:** `void`

### `setLabelFont`

**Signature:** `setLabelFont (font) → {void}`

设置按钮文字字体

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `font` | string | 字体 |

**Returns:** `void`

### `setLabelSelectColor`

**Signature:** `setLabelSelectColor (color) → {void}`

设置按钮选中文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setOrientation`

**Signature:** `setOrientation (v) → {void}`

设置布局方式，默认为 vertical 或 v，可设置为 horizontal 或 h

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | string | 布局方式 |

**Returns:** `void`

### `setPressed`

**Signature:** `setPressed (value) → {void}`

设置按钮是否处于按下状态

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | boolean |  |

**Returns:** `void`

### `setSelectBackground`

**Signature:** `setSelectBackground (color) → {void}`

设置按钮选中背景颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setSelected`

**Signature:** `setSelected (value) → {void}`

设置按钮是否处于选中状态

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | boolean |  |

**Returns:** `void`

### `setTogglable`

**Signature:** `setTogglable (value) → {void}`

设置按钮是否打开开关

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | boolean |  |

**Returns:** `void`

### `setToolTip`

**Signature:** `setToolTip (toolTip) → {void}`

设置文字提示信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `toolTip` | string | 文字提示 |

**Returns:** `void`

### `setToolTipEnabled`

**Signature:** `setToolTipEnabled (enable) → {void}`

设置提示是否可用

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `enable` | boolean |  |

**Returns:** `void`

### `setVAlign`

**Signature:** `setVAlign (vAlign) → {void}`

设置垂直对齐方式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `vAlign` | "top"
\|

"bottom"
\|

"middle" |  |

**Returns:** `void`

### `setValue`

**Signature:** `setValue (value) → {void}`

设置按钮的值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | string |  |

**Returns:** `void`

### `setWidth`

**Signature:** `setWidth (width) → {void}`

设置布局宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 宽度值 |

**Returns:** `void`

### `ump`

**Signature:** `ump (listener, scope) → {void}`

删除自身属性变化事件监听器，[removePropertyChangeListener](ht.widget.RadioButton.md#removePropertyChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | Object | <optional> |

**Returns:** `void`

### `validate`

**Signature:** `validate () → {void}`

立刻刷新拓扑

**Returns:** `void`

### `validateImpl`

**Signature:** `validateImpl () → {void}`

刷新

**Returns:** `void`
