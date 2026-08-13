# ht.widget.RulerFrame(component)

- URL: https://www.hightopo.com/guide/doc/ht.widget.RulerFrame.html
- Version: v8.1.5
- Kind: api

## Methods

### `addComponentPropertyChangeListener`

**Signature:** `addComponentPropertyChangeListener (component, handler) → {void}`

为 component 增加属性变化监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `component` | any | 视图 |
| `handler` | function | 监听函数 |

**Returns:** `void`

### `addPropertyChangeListener`

**Signature:** `addPropertyChangeListener (listener, scope, ahead) → {void}`

增加自身属性变化事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | object | <optional> |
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

### `firePropertyChange1`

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

### `formatScaleText`

**Signature:** `formatScaleText (number) → {void}`

格式化缩放文本

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `number` | number | 文本 |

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

### `getBottomRulerConfig`

**Signature:** `getBottomRulerConfig () → { RulerConfig }`

获取下面刻度尺培训

**Returns:** `[RulerConfig](global.md#RulerConfig)`

### `getClass`

**Signature:** `getClass () → {function}`

获取类声明(构造函数)

**Returns:** `function`

### `getComponent`

**Signature:** `getComponent () → {any}`

获取表示刻度尺的组件

**Returns:** `any`

### `getComponentHZoom`

**Signature:** `getComponentHZoom (component) → {number}`

获取视图垂直缩放值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `component` | any | 视图 |

**Returns:** `number`

### `getComponentViewRect`

**Signature:** `getComponentViewRect (component) → {void}`

获取视图矩形区域

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `component` | any | 视图 |

**Returns:** `void`

### `getComponentVZoom`

**Signature:** `getComponentVZoom (component) → {number}`

获取视图水平缩放值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `component` | any | 视图 |

**Returns:** `number`

### `getDefaultRulerConfig`

**Signature:** `getDefaultRulerConfig () → { RulerConfig }`

获取默认刻度尺的属性

**Returns:** `[RulerConfig](global.md#RulerConfig)`

### `getDisabledDiv`

**Signature:** `getDisabledDiv () → {HTMLElement}`

获取被禁用组件的 div

**Returns:** `HTMLElement`

### `getHeight`

**Signature:** `getHeight () → {number}`

获取布局高度

**Returns:** `number`

### `getHTipText`

**Signature:** `getHTipText (pointOrEvent) → {number}`

传入逻辑坐标点或者交互 event 事件参数，返回当前点下刻度垂直值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pointOrEvent` | object
\|

Event | 逻辑坐标点或交互事件对象(如鼠标事件对象) |

**Returns:** `number`

### `getLeftRulerConfig`

**Signature:** `getLeftRulerConfig () → { RulerConfig }`

获取左侧刻度尺的属性

**Returns:** `[RulerConfig](global.md#RulerConfig)`

### `getRightRulerConfig`

**Signature:** `getRightRulerConfig () → { RulerConfig }`

获取右侧刻度尺的属性

**Returns:** `[RulerConfig](global.md#RulerConfig)`

### `getSuperClass`

**Signature:** `getSuperClass () → {function}`

获取父类声明(构造函数)

**Returns:** `function`

### `getTopRulerConfig`

**Signature:** `getTopRulerConfig () → { RulerConfig }`

获取上方刻度尺的属性

**Returns:** `[RulerConfig](global.md#RulerConfig)`

### `getView`

**Signature:** `getView () → {HTMLElement}`

获取组件的根层div

**Returns:** `HTMLElement`

### `getVTipText`

**Signature:** `getVTipText (pointOrEvent) → {number}`

传入逻辑坐标点或者交互 event 事件参数，返回当前点下刻度水平值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pointOrEvent` | object
\|

Event | 逻辑坐标点或交互事件对象(如鼠标事件对象) |

**Returns:** `number`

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
| `delay` | number | <optional> |

**Returns:** `void`

### `invalidateComponent`

**Signature:** `invalidateComponent (component) → {void}`

使 component 无效

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `component` | any | 组件 |

**Returns:** `void`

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

增加自身属性变化事件监听器的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `onPropertyChanged`

**Signature:** `onPropertyChanged () → {void}`

属性变化回调函数，可重载做后续处理

**Returns:** `void`

### `removeComponentPropertyChangeListener`

**Signature:** `removeComponentPropertyChangeListener (component, handler) → {void}`

为 component 移除属性变化监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `component` | any | 视图 |
| `handler` | any | 监听函数 |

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

### `setBottomRulerConfig`

**Signature:** `setBottomRulerConfig (config) → {void}`

设置下方刻度尺的属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `config` | [RulerConfig](global.md#RulerConfig) | 刻度尺配置 |

**Returns:** `void`

### `setComponent`

**Signature:** `setComponent (component) → {void}`

设置刻度尺表示视图

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `component` | any | 视图组件 |

**Returns:** `void`

### `setCursor`

**Signature:** `setCursor (style) → {void}`

设置 css 的鼠标样式，cursor

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `style` | string |  |

**Returns:** `void`

### `setDefaultRulerConfig`

**Signature:** `setDefaultRulerConfig (config) → {void}`

设置默认刻度尺的属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `config` | [RulerConfig](global.md#RulerConfig) | 刻度尺配置 |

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

**Signature:** `setFocus () → {void}`

设置视图聚焦

**Returns:** `void`

### `setHeight`

**Signature:** `setHeight (height) → {void}`

设置布局高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 高度值 |

**Returns:** `void`

### `setLeftRulerConfig`

**Signature:** `setLeftRulerConfig (config) → {void}`

设置左侧刻度尺的属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `config` | [RulerConfig](global.md#RulerConfig) | 刻度尺配置 |

**Returns:** `void`

### `setRightRulerConfig`

**Signature:** `setRightRulerConfig (config) → {void}`

设置右侧刻度尺的属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `config` | [RulerConfig](global.md#RulerConfig) | 刻度尺配置 |

**Returns:** `void`

### `setTopRulerConfig`

**Signature:** `setTopRulerConfig (config) → {void}`

设置上方刻度尺的属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `config` | [RulerConfig](global.md#RulerConfig) | 刻度尺配置 |

**Returns:** `void`

### `setWidth`

**Signature:** `setWidth (width) → {void}`

设置布局宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number |  |

**Returns:** `void`

### `ump`

**Signature:** `ump (listener, scope) → {void}`

删除自身属性变化事件监听器的缩写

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

### `validateComponent`

**Signature:** `validateComponent (component) → {void}`

使 component 立即生效

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `component` | any | 视图组件 |

**Returns:** `void`

### `validateImpl`

**Signature:** `validateImpl () → {void}`

刷新

**Returns:** `void`
