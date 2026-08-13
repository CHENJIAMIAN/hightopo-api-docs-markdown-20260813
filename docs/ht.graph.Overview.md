# ht.graph.Overview(view)

- URL: https://www.hightopo.com/guide/doc/ht.graph.Overview.html
- Version: v8.1.5
- Kind: api

## Methods

### `addListeners`

**Signature:** `addListeners () → {void}`

添加监听

**Returns:** `void`

### `addPropertyChangeListener`

**Signature:** `addPropertyChangeListener (listener, scope, ahead) → {void}`

增加自身属性变化事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `addToDOM`

**Signature:** `addToDOM (parentNode) → {void}`

将视图插入到 dom 中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `parentNode` | HTMLDivElement | <optional> |

**Returns:** `void`

### `addViewListener`

**Signature:** `addViewListener (listener, scope, ahead) → {void}`

监听视图事件，如布局、刷新等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | object | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `center`

**Signature:** `center (pointOrEvent) → {void}`

传入逻辑坐标点或者交互 event 事件参数，移动中心的为当前点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pointOrEvent` | object
\|

Event |  |

**Returns:** `void`

### `dispose`

**Signature:** `dispose () → {void}`

销毁此组件

**Returns:** `void`

### `firePropertyChange`

**Signature:** `firePropertyChange (property, oldValue, newValue, equalFunc, params) → {void}`

派发属性变化事件，可使用fp的简写方式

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

### `getCanvas`

**Signature:** `getCanvas () → {HTMLCanvasElement}`

获取拓扑的画布

**Returns:** `HTMLCanvasElement`

### `getClass`

**Signature:** `getClass () → {function}`

获取类声明(构造函数)

**Returns:** `function`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类全名

**Returns:** `string`

### `getContentBackground`

**Signature:** `getContentBackground () → {string}`

获取内容背景颜色

**Returns:** `string`

### `getDisabledDiv`

**Signature:** `getDisabledDiv () → {HTMLElement}`

获取被禁用组件的div

**Returns:** `HTMLElement`

### `getFixToRect`

**Signature:** `getFixToRect () → {boolean| Rect }`

获取指定绘制的矩形区域

**Returns:** `boolean`

### `getGraphView`

**Signature:** `getGraphView () → { ht.graph.GraphView }`

获取显示的拓扑组件

**Returns:** `[ht.graph.GraphView](ht.graph.GraphView.md)`

### `getHeight`

**Signature:** `getHeight () → {number}`

获取布局高度

**Returns:** `number`

### `getMask`

**Signature:** `getMask () → {HTMLCanvasElement}`

获取显示可见区域的 dom 节点

**Returns:** `HTMLCanvasElement`

### `getMaskBackground`

**Signature:** `getMaskBackground () → {string}`

获取显示可见区域的背景颜色

**Returns:** `string`

### `getSuperClass`

**Signature:** `getSuperClass () → {function}`

获取父类声明(构造函数)

**Returns:** `function`

### `getView`

**Signature:** `getView () → {HTMLDivElement}`

获取组件的根层div

**Returns:** `HTMLDivElement`

### `getWidth`

**Signature:** `getWidth () → {number}`

获取布局宽度

**Returns:** `number`

### `handle_DOMMouseScroll`

**Signature:** `handle_DOMMouseScroll (e) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event |  |

**Returns:** `void`

### `handle_mousedown`

**Signature:** `handle_mousedown (e) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event |  |

**Returns:** `void`

### `handle_mousewheel`

**Signature:** `handle_mousewheel (e) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event |  |

**Returns:** `void`

### `handle_touchstart`

**Signature:** `handle_touchstart (e) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event |  |

**Returns:** `void`

### `handleGraphViewChanged`

**Signature:** `handleGraphViewChanged (obj) → {void}`

处理 graphView 变化，可重载交互

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `obj` | object |  |

**Returns:** `void`

### `handleGraphViewPropertyChanged`

**Signature:** `handleGraphViewPropertyChanged (obj) → {void}`

处理 graphView 属性变化，可重载交互

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `obj` | object |  |

**Returns:** `void`

### `handleScroll`

**Signature:** `handleScroll (e, delta) → {void}`

处理鼠标滚轮缩放，可重载重新定义缩放逻辑，一般用于禁用缩放

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | 鼠标滚轮事件 |
| `delta` | number | 滚轮增量 |

**Returns:** `void`

### `handleWindowMouseMove`

**Signature:** `handleWindowMouseMove (e) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event |  |

**Returns:** `void`

### `handleWindowMouseUp`

**Signature:** `handleWindowMouseUp (e) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event |  |

**Returns:** `void`

### `handleWindowTouchEnd`

**Signature:** `handleWindowTouchEnd (e) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event |  |

**Returns:** `void`

### `handleWindowTouchMove`

**Signature:** `handleWindowTouchMove (e) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event |  |

**Returns:** `void`

### `invalidate`

**Signature:** `invalidate (delay) → {void}`

无效组件，并调用延时刷新

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `delay` | number | 延迟刷新的间隔时间(单位:ms) |

**Returns:** `void`

### `isAutoUpdate`

**Signature:** `isAutoUpdate () → {boolean}`

获取组件是否跟随拓扑刷新

**Returns:** `boolean`

### `isDisabled`

**Signature:** `isDisabled () → {boolean}`

组件是否处于不可用状态，处于此状态时不能进行任何操作并且会遮挡一层蒙板

**Returns:** `boolean`

### `iv`

**Signature:** `iv (delay) → {void}`

无效组件，并调用延时刷新

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `delay` | number | <optional> |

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

增加自身属性变化事件监听器，addPropertyChangeListener 的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `onPropertyChanged`

**Signature:** `onPropertyChanged (event) → {void}`

属性变化回调函数，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | object | 属性变化事件 |

**Returns:** `void`

### `redraw`

**Signature:** `redraw () → {void}`

重绘

**Returns:** `void`

### `removeListeners`

**Signature:** `removeListeners () → {void}`

移除监听

**Returns:** `void`

### `removePropertyChangeListener`

**Signature:** `removePropertyChangeListener (listener, scope) → {void}`

删除自身属性变化事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | object | <optional> |

**Returns:** `void`

### `removeViewListener`

**Signature:** `removeViewListener (listener, scope) → {void}`

删除视图事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | object | <optional> |

**Returns:** `void`

### `setAutoUpdate`

**Signature:** `setAutoUpdate (auto) → {void}`

设置组件是否跟随拓扑刷新

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `auto` | boolean |  |

**Returns:** `void`

### `setContentBackground`

**Signature:** `setContentBackground (contentBackground) → {void}`

设置内容区域背景颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `contentBackground` | string | 内容区域背景颜色 |

**Returns:** `void`

### `setContentBorderColor`

**Signature:** `setContentBorderColor (borderColor) → {void}`

设置内容区域边框颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `borderColor` | string | 内容区域边框颜色 |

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

### `setFixToRect`

**Signature:** `setFixToRect (fixToRect) → {void}`

设置指定绘制的矩形区域，如果传入 true 则默认绘制 getContentRect， 传入对象格式 {x,y,width,height}

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `fixToRect` | boolean
\|

object |  |

**Returns:** `void`

### `setFocus`

**Signature:** `setFocus (value) → {void}`

根据值给组件设置焦点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | string | <optional> |

**Returns:** `void`

### `setGraphView`

**Signature:** `setGraphView (view) → {void}`

设置显示的拓扑

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `view` | [ht.graph.GraphView](ht.graph.GraphView.md) | 拓扑组件 |

**Returns:** `void`

### `setHeight`

**Signature:** `setHeight (height) → {void}`

设置布局高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 高度值 |

**Returns:** `void`

### `setMaskBackground`

**Signature:** `setMaskBackground (color) → {void}`

设置显示可见区域的背景颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 显示可见区域的背景颜色 |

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

删除自身属性变化事件监听器，[removePropertyChangeListener](ht.graph.Overview.md#removePropertyChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | object | <optional> |

**Returns:** `void`

### `validate`

**Signature:** `validate () → {void}`

立刻刷新拓扑

**Returns:** `void`

### `validateImpl`

**Signature:** `validateImpl () → {void}`

刷新

**Returns:** `void`
