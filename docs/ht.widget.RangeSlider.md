# ht.widget.RangeSlider()

- URL: https://www.hightopo.com/guide/doc/ht.widget.RangeSlider.html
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

### `adjustValue`

**Signature:** `adjustValue (value) → {boolean}`

传入属性值，返回最终值，默认使用最大最小值进行限制，可重载限制值范围

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number | 属性值 |

**Returns:** `boolean`

### `disableToolTip`

**Signature:** `disableToolTip () → {void}`

关闭ToolTip功能

**Returns:** `void`

### `drawBackground`

**Signature:** `drawBackground (g, x, y, width, height) → {void}`

绘制背景，可重载自定义绘制

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `x` | number | 矩形左上角 x 坐标 |
| `y` | number | 矩形左上角 y 坐标 |
| `width` | number | 矩形宽度 |
| `height` | number | 矩形高度 |

**Returns:** `void`

### `drawButton`

**Signature:** `drawButton (g, x, y, width, height) → {void}`

绘制按钮，可重载自定义绘制

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `x` | number | 矩形左上角 x 坐标 |
| `y` | number | 矩形左上角 y 坐标 |
| `width` | number | 矩形宽度 |
| `height` | number | 矩形高度 |

**Returns:** `void`

### `drawLeftBackground`

**Signature:** `drawLeftBackground (g, x, y, width, height) → {void}`

绘制左边背景，可重载自定义绘制

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `x` | number | 矩形左上角 x 坐标 |
| `y` | number | 矩形左上角 y 坐标 |
| `width` | number | 矩形宽度 |
| `height` | number | 矩形高度 |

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

### `getBackground`

**Signature:** `getBackground () → {string}`

获取背景颜色

**Returns:** `string`

### `getButton`

**Signature:** `getButton () → {string|Object|HTMLCanvasElement|HTMLImageElement}`

获取滑动按钮

**Returns:** `string`

### `getButtonWidth`

**Signature:** `getButtonWidth () → {number}`

获取滑块宽度

**Returns:** `number`

### `getClass`

**Signature:** `getClass () → {function}`

获取类声明(构造函数)

**Returns:** `function`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类全名

**Returns:** `string`

### `getDisabledDiv`

**Signature:** `getDisabledDiv () → {HTMLElement}`

获取被禁用组件的div

**Returns:** `HTMLElement`

### `getHeight`

**Signature:** `getHeight () → {number}`

获取布局高度

**Returns:** `number`

### `getLeftBackground`

**Signature:** `getLeftBackground () → {string}`

获取左边背景颜色

**Returns:** `string`

### `getMax`

**Signature:** `getMax () → {number}`

获取最大值

**Returns:** `number`

### `getMin`

**Signature:** `getMin () → {number}`

获取最小值

**Returns:** `number`

### `getMinRange`

**Signature:** `getMinRange () → {number}`

获取最小范围

**Returns:** `number`

### `getPadding`

**Signature:** `getPadding () → {number}`

获取内边距

**Returns:** `number`

### `getStep`

**Signature:** `getStep () → {number}`

获取滑动步进

**Returns:** `number`

### `getSuperClass`

**Signature:** `getSuperClass () → {function}`

获取父类声明(构造函数)

**Returns:** `function`

### `getThickness`

**Signature:** `getThickness () → {number}`

获取滑动条粗细

**Returns:** `number`

### `getToolTip`

**Signature:** `getToolTip () → {string}`

获取ToolTip文字，可重载返回自定义的toolTip文字

**Returns:** `string`

### `getValue`

**Signature:** `getValue () → {string}`

获取属性值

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

### `isDisabled`

**Signature:** `isDisabled () → {boolean}`

获取滑动条是否可用

**Returns:** `boolean`

### `isInstant`

**Signature:** `isInstant () → {boolean}`

组件是否立即使用

**Returns:** `boolean`

### `isToolTipEnabled`

**Signature:** `isToolTipEnabled () → {boolean}`

获取提示功能是否可用

**Returns:** `boolean`

### `isTrackDraggable`

**Signature:** `isTrackDraggable () → {boolean}`

获取轨道是否可拖拽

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

### `onBeginValueChanged`

**Signature:** `onBeginValueChanged () → {void}`

组件值改变之前回调，可重载做后续处理

**Returns:** `void`

### `onEndValueChanged`

**Signature:** `onEndValueChanged () → {void}`

组件值改变之后回调，可重载做后续处理

**Returns:** `void`

### `onPropertyChanged`

**Signature:** `onPropertyChanged (event) → {void}`

属性变化回调函数，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | Object | 属性变化事件 |

**Returns:** `void`

### `onValueChanged`

**Signature:** `onValueChanged (oldValue, newValue) → {void}`

组件值改变函数，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `oldValue` | string | 旧值 |
| `newValue` | string | 新值 |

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

### `setBackground`

**Signature:** `setBackground (color) → {void}`

设置滑动条背景颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色 |

**Returns:** `void`

### `setButton`

**Signature:** `setButton (image) → {void}`

设置滑动按钮

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `image` | string
\|

Object
\|

HTMLCanvasElement
\|

HTMLImageElement | 滑动按钮，可以是 img对象、canvas对象、矢量对象 或 已经注册的图片名称 |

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

### `setHeight`

**Signature:** `setHeight (height) → {void}`

设置布局高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 高度值 |

**Returns:** `void`

### `setInstant`

**Signature:** `setInstant (v) → {void}`

设置组件是否立即使用

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setLeftBackground`

**Signature:** `setLeftBackground (color) → {void}`

设置滑动条左边背景颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色 |

**Returns:** `void`

### `setMax`

**Signature:** `setMax (max) → {void}`

设置滑动条最大值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `max` | number | 滑动条最大值 |

**Returns:** `void`

### `setMin`

**Signature:** `setMin (min) → {void}`

设置滑动条最小值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `min` | number | 滑动条最小值 |

**Returns:** `void`

### `setMinRange`

**Signature:** `setMinRange (v) → {void}`

设置最小范围

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number | <optional> |

**Returns:** `void`

### `setPadding`

**Signature:** `setPadding (padding) → {void}`

设置滑动条内边距

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `padding` | number | 滑动条内边距 |

**Returns:** `void`

### `setStep`

**Signature:** `setStep (step) → {void}`

设置滑动条步进

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `step` | number | 滑动条步进 |

**Returns:** `void`

### `setThickness`

**Signature:** `setThickness (thickness) → {void}`

设置滑动条厚度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `thickness` | number | 滑动条厚度 |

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

### `setTrackDraggable`

**Signature:** `setTrackDraggable (v) → {void}`

设置轨道是否可拖拽

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setValue`

**Signature:** `setValue (value) → {void}`

设置值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number |  |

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

删除自身属性变化事件监听器，[removePropertyChangeListener](ht.widget.Slider.md#removePropertyChangeListener)的缩写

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
