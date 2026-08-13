# ht.widget.ColorPicker()

- URL: https://www.hightopo.com/guide/doc/ht.widget.ColorPicker.html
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

### `close`

**Signature:** `close () → {void}`

关闭下拉框

**Returns:** `void`

### `disableToolTip`

**Signature:** `disableToolTip () → {void}`

关闭文字提示

**Returns:** `void`

### `drawValue`

**Signature:** `drawValue (g, x, y, width, height) → {void}`

绘制值，可重载自定义绘制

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

### `getBackground`

**Signature:** `getBackground () → {string}`

获取背景颜色

**Returns:** `string`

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

### `getDropDownComponent`

**Signature:** `getDropDownComponent () → {any}`

获取下拉框模版类

**Returns:** `any`

### `getDropDownComponentInstance`

**Signature:** `getDropDownComponentInstance () → {any}`

获取下拉框模版实例

**Returns:** `any`

### `getDropDownIcon`

**Signature:** `getDropDownIcon () → {string}`

获取下拉箭头图标

**Returns:** `string`

### `getDropDownWidth`

**Signature:** `getDropDownWidth () → {number}`

获取下拉列表宽

**Returns:** `number`

### `getHeight`

**Signature:** `getHeight () → {number}`

获取布局高度

**Returns:** `number`

### `getIndent`

**Signature:** `getIndent () → {number}`

获取图标缩进

**Returns:** `number`

### `getLabelColor`

**Signature:** `getLabelColor () → {string}`

获取文本颜色

**Returns:** `string`

### `getLabelFont`

**Signature:** `getLabelFont () → {string}`

获取文本字体

**Returns:** `string`

### `getPaletteColors`

**Signature:** `getPaletteColors () → {Array.<Array.<string>>}`

获取颜色选择面板颜色配置

**Returns:** `Array.<Array.<string>>`

### `getSuperClass`

**Signature:** `getSuperClass () → {function}`

获取父类声明(构造函数)

**Returns:** `function`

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

### `isClearButtonVisible`

**Signature:** `isClearButtonVisible () → {boolean}`

获取清空按钮是否可见

**Returns:** `boolean`

### `isEditable`

**Signature:** `isEditable () → {boolean}`

获取组件是否编辑

**Returns:** `boolean`

### `isInstant`

**Signature:** `isInstant () → {boolean}`

组件是否立即使用

**Returns:** `boolean`

### `isOpened`

**Signature:** `isOpened () → {boolean}`

获取下拉框是否打开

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

### `onInputCreated`

**Signature:** `onInputCreated () → {void}`

输入框创建后，可重载监听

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

值改变，可重载监听

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `oldValue` | string | 旧值 |
| `newValue` | string | 新值 |

**Returns:** `void`

### `open`

**Signature:** `open () → {void}`

打开下拉框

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

设置背景颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色 |

**Returns:** `void`

### `setClearButtonVisible`

**Signature:** `setClearButtonVisible (visible) → {void}`

设置清空按钮是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `visible` | boolean | 按钮是否可见 |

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

### `setDropDownComponent`

**Signature:** `setDropDownComponent (component) → {void}`

设置下拉框模版类，此类要从 ht.widget.BaseDropDownTemplate 继承

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `component` | Object | 组件 |

**Returns:** `void`

### `setDropDownIcon`

**Signature:** `setDropDownIcon (icon) → {void}`

设置下拉箭头图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | string | 下拉箭头图标 |

**Returns:** `void`

### `setDropDownWidth`

**Signature:** `setDropDownWidth (width) → {void}`

设置下拉列表宽

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 下拉列表宽 |

**Returns:** `void`

### `setEditable`

**Signature:** `setEditable (editable) → {void}`

设置组件是否可编辑

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `editable` | boolean |  |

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

### `setIndent`

**Signature:** `setIndent (indent) → {void}`

设置图标缩进

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `indent` | number | 缩进 |

**Returns:** `void`

### `setInstant`

**Signature:** `setInstant (v) → {void}`

设置组件是否立即使用

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setLabelColor`

**Signature:** `setLabelColor (color) → {void}`

设置下拉文本颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 文本颜色 |

**Returns:** `void`

### `setLabelFont`

**Signature:** `setLabelFont (font) → {void}`

设置下拉文本字体

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `font` | string | 文本字体 |

**Returns:** `void`

### `setPaletteColors`

**Signature:** `setPaletteColors (colors) → {void}`

设置颜色选择面板颜色配置，格式同 [['green', 'red'],['yellow', 'pink']]

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `colors` | Array.<Array.<string>> |  |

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

### `setValue`

**Signature:** `setValue (value) → {void}`

设置值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | any |  |

**Returns:** `void`

### `setWidth`

**Signature:** `setWidth (width) → {void}`

设置布局宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 宽度值 |

**Returns:** `void`

### `toggle`

**Signature:** `toggle () → {void}`

切换下拉框打开状态

**Returns:** `void`

### `ump`

**Signature:** `ump (listener, scope) → {void}`

删除自身属性变化事件监听器，[removePropertyChangeListener](ht.widget.ComboBox.md#removePropertyChangeListener)的缩写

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
