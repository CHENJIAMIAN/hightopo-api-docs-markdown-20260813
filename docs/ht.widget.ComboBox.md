# ht.widget.ComboBox()

- URL: https://www.hightopo.com/guide/doc/ht.widget.ComboBox.html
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

### `drawRow`

**Signature:** `drawRow (g, data, isSelected, x, y, width, height) → {void}`

绘制下拉框行，可重载自定义绘制

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `data` | [ht.Data](ht.Data.md) | 行对象 |
| `isSelected` | boolean | 行是否选中 |
| `x` | number | 矩形左上角 x 坐标 |
| `y` | number | 矩形左上角 y 坐标 |
| `width` | number | 矩形宽度 |
| `height` | number | 矩形高度 |

**Returns:** `void`

### `drawValue`

**Signature:** `drawValue (g, data, isSelected, x, y, width, height) → {void}`

绘制下拉框行文本，可重载自定义绘制

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `data` | [ht.Data](ht.Data.md) | 行对象 |
| `isSelected` | boolean | 行是否选中 |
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

获取按钮背景颜色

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

### `getDropDownBackground`

**Signature:** `getDropDownBackground () → {string}`

获取下拉背景颜色

**Returns:** `string`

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

### `getIcons`

**Signature:** `getIcons () → {Array.<string>}`

获取下拉可选值对应图标列表

**Returns:** `Array.<string>`

### `getIndent`

**Signature:** `getIndent () → {number}`

获取图标缩进

**Returns:** `number`

### `getInput`

**Signature:** `getInput () → {HTMLElement}`

获取输入框，需要开启可编辑 [setEditable](ht.widget.ComboBox.md#setEditable)

**Returns:** `HTMLElement`

### `getLabelColor`

**Signature:** `getLabelColor (label, isSelected) → {string}`

获取下拉文本颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `label` | string | 文本 |
| `isSelected` | boolean | 是否选中 |

**Returns:** `string`

### `getLabelFont`

**Signature:** `getLabelFont (label, isSelected) → {string}`

获取下拉文本字体

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `label` | string | 文本 |
| `isSelected` | boolean | 是否选中 |

**Returns:** `string`

### `getLabels`

**Signature:** `getLabels () → {Array.<string>}`

获取下拉可选值对应文本

**Returns:** `Array.<string>`

### `getLabelSelectColor`

**Signature:** `getLabelSelectColor () → {string}`

获取下拉选中项文本颜色

**Returns:** `string`

### `getListView`

**Signature:** `getListView () → { ht.widget.ListView }`

获取下拉列表视图组件

**Returns:** `[ht.widget.ListView](ht.widget.ListView.md)`

### `getMaxHeight`

**Signature:** `getMaxHeight () → {number}`

获取组件下拉框最大高度

**Returns:** `number`

### `getSelectBackground`

**Signature:** `getSelectBackground () → {string}`

获取选中元素的背景色，可重载自定义

**Returns:** `string`

### `getSuperClass`

**Signature:** `getSuperClass () → {function}`

获取父类声明(构造函数)

**Returns:** `function`

### `getToolTip`

**Signature:** `getToolTip () → {string}`

获取ToolTip文字，可重载返回自定义的toolTip文字

**Returns:** `string`

### `getValue`

**Signature:** `getValue () → {any}`

获取属性值

**Returns:** `any`

### `getValues`

**Signature:** `getValues () → {Array.<any>}`

获取下拉可选值

**Returns:** `Array.<any>`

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

获取组件是否可用

**Returns:** `boolean`

### `isEditable`

**Signature:** `isEditable () → {boolean}`

获取组件是否编辑

**Returns:** `boolean`

### `isEqual`

**Signature:** `isEqual (label1, label2) → {boolean}`

判断值是否相等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `label1` | any | 值1 |
| `label2` | any | 值2 |

**Returns:** `boolean`

### `isOpened`

**Signature:** `isOpened () → {boolean}`

获取下拉框是否打开

**Returns:** `boolean`

### `isSearchable`

**Signature:** `isSearchable () → {boolean}`

获取是否可以搜索

**Returns:** `boolean`

### `isStrict`

**Signature:** `isStrict () → {boolean}`

获取组件是否精确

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

### `setDropDownBackground`

**Signature:** `setDropDownBackground (color) → {void}`

设置下拉框背景颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色 |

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

### `setIcons`

**Signature:** `setIcons (icons) → {void}`

设置下拉可选值对应图标列表，数组长度需与values一致

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icons` | Array.<any> | 图标列表 |

**Returns:** `void`

### `setIndent`

**Signature:** `setIndent (indent) → {void}`

设置图标缩进

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `indent` | number | 缩进 |

**Returns:** `void`

### `setInputValue`

**Signature:** `setInputValue (value) → {void}`

设置输入框值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | string
\|

number | 值 |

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

### `setLabels`

**Signature:** `setLabels (labels) → {void}`

设置下拉可选值对应文本，数组长度需与values一致

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `labels` | Array.<string> | 下拉文本列表 |

**Returns:** `void`

### `setLabelSelectColor`

**Signature:** `setLabelSelectColor (color) → {void}`

设置下拉选中项文本颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 下拉文本颜色 |

**Returns:** `void`

### `setMaxHeight`

**Signature:** `setMaxHeight (height) → {void}`

设置组件下拉框最大高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 组件下拉框最大高度 |

**Returns:** `void`

### `setSearchable`

**Signature:** `setSearchable (able) → {void}`

设置是否可以搜索

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `able` | boolean | 是否可以搜索 |

**Returns:** `void`

### `setSelectBackground`

**Signature:** `setSelectBackground (color) → {void}`

设置选中元素的背景色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 背景颜色 |

**Returns:** `void`

### `setStrict`

**Signature:** `setStrict (strict) → {void}`

设置组件是否精确

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `strict` | boolean |  |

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

### `setValues`

**Signature:** `setValues (values) → {void}`

获取和设置下拉可选值，其值类型需与 value 一致

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `values` | Array.<any> |  |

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

### `toIcon`

**Signature:** `toIcon (value) → {string}`

根据 value 值在 icons 中获取对应的 icon

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | any |  |

**Returns:** `string`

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
