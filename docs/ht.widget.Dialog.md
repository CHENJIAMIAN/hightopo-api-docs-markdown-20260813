# ht.widget.Dialog(config)

- URL: https://www.hightopo.com/guide/doc/ht.widget.Dialog.html
- Version: v8.1.5
- Kind: api

## Methods

### `addEventListener`

**Signature:** `addEventListener (listener, scope, ahead) → {void}`

增加事件监听器，参数为监听函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | Object | <optional> |
| `ahead` | Boolean | <optional> |

**Returns:** `void`

### `addPropertyChangeListener`

**Signature:** `addPropertyChangeListener (listener, scope, ahead) → {void}`

增加自身属性变化事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | Object | <optional> |
| `ahead` | Boolean | <optional> |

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
| `ahead` | Boolean | <optional> |

**Returns:** `void`

### `adjustPosition`

**Signature:** `adjustPosition (pos, viewSize, parentSize) → {any}`

对话框位置回调函数，可重载，返回对话框最终位置信息，格式为：{ x: Number, y: Number }

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pos` | object | 位置 |
| `viewSize` | object | 视图尺寸 |
| `parentSize` | object | 父节点尺寸 |

**Returns:** `any`

### `clearNodes`

**Signature:** `clearNodes (d) → {void}`

清空所有子节点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `d` | HTMLElement |  |

**Returns:** `void`

### `DOM`

**Signature:** `DOM (listener, scope) → {void}`

删除自身属性变化事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | Object | <optional> |

**Returns:** `void`

### `firePropertyChange`

**Signature:** `firePropertyChange (property, oldValue, newValue, equalFunc, params) → {void}`

派发属性变化事件，可使用 [fp](ht.widget.Dialog.md#fp) 的简写方式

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

### `getClass`

**Signature:** `getClass () → {function}`

获取类声明(构造函数)

**Returns:** `function`

### `getConfig`

**Signature:** `getConfig () → { DialogConfig }`

获取对话框配置信息

**Returns:** `[DialogConfig](global.md#DialogConfig)`

### `getDisabledDiv`

**Signature:** `getDisabledDiv () → {HTMLElement}`

获取被禁用组件的div

**Returns:** `HTMLElement`

### `getHeight`

**Signature:** `getHeight () → {number}`

获取布局高度

**Returns:** `number`

### `getOverlayDiv`

**Signature:** `getOverlayDiv () → {HTMLElement}`

获取遮罩层

**Returns:** `HTMLElement`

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

### `hide`

**Signature:** `hide () → {void}`

隐藏对话框

**Returns:** `void`

### `invalidate`

**Signature:** `invalidate (delay) → {void}`

无效组件，并调用延时刷新

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `delay` | number | <optional> |

**Returns:** `void`

### `isDisabled`

**Signature:** `isDisabled () → {boolean}`

组件是否处于不可用状态，处于此状态时不能进行任何操作并且会遮挡一层蒙板

**Returns:** `boolean`

### `isModal`

**Signature:** `isModal () → {boolean}`

是否是模态框

**Returns:** `boolean`

### `isShowing`

**Signature:** `isShowing () → {boolean}`

返回此对话框是否显示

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

### `maximize`

**Signature:** `maximize () → {void}`

最大化对话框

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

### `removeEventListener`

**Signature:** `removeEventListener (listener, scope) → {void}`

移除事件监听器，参数为监听函数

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

### `restore`

**Signature:** `restore () → {void}`

与 maximize 对应，恢复对话框

**Returns:** `void`

### `setConfig`

**Signature:** `setConfig (config) → {void}`

配置对话框属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `config` | [DialogConfig](global.md#DialogConfig) |  |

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

### `setModal`

**Signature:** `setModal (v) → {void}`

设置模态框，开启后遮罩可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setPosition`

**Signature:** `setPosition (position) → {void}`

指定对话框的的位置，默认为字符串 center，也可以通过一个对象格式指定x、y坐标：{x: 0, y: 0}

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `position` | string
\|

Object |  |

**Returns:** `void`

### `setSize`

**Signature:** `setSize (width, height) → {void}`

设置对话框尺寸

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 宽 |
| `height` | number | 高 |

**Returns:** `void`

### `setTitle`

**Signature:** `setTitle (title) → {void}`

设置对话框标题

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `title` | string | 标题 |

**Returns:** `void`

### `setWidth`

**Signature:** `setWidth (width) → {void}`

设置布局宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 宽度值 |

**Returns:** `void`

### `show`

**Signature:** `show () → {void}`

显示对话框

**Returns:** `void`

### `ump`

**Signature:** `ump (listener, scope) → {void}`

删除自身属性变化事件监听器，[DOM](ht.widget.Dialog.md#DOM)的缩写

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
