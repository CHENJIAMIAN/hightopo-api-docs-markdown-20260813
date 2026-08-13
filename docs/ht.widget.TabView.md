# ht.widget.TabView()

- URL: https://www.hightopo.com/guide/doc/ht.widget.TabView.html
- Version: v8.1.5
- Kind: api

## Methods

### `add`

**Signature:** `add (name, view, selected) → { ht.Tab }`

添加组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `view` | any |  |
| `selected` | boolean | <optional> |

**Returns:** `[ht.Tab](ht.Tab.md)`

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

将组件加入到指定的DOM元素底下，不指定则加入到 document.body 下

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
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `drawCloseIcon`

**Signature:** `drawCloseIcon (s, g, color, closeRect) → {void}`

绘制文本，可重载自定义，label一般绘制在最后因此没有width参数限制

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `s` | any |  |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `color` | string | 图标颜色 |
| `closeRect` | [Rect](global.md#Rect) |  |

**Returns:** `void`

### `drawTab`

**Signature:** `drawTab (g, data, selected, x, y, width, height) → {void}`

绘制行内容，可重载自定义，默认调用drawIcon和drawLabel，如果返回值为HTML元素，则使用HTML元素当作Renderer

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `data` | [ht.Tab](ht.Tab.md) | 数据元素 |
| `selected` | boolean | 数据元素是否选中 |
| `x` | number | 左上角x坐标 |
| `y` | number | 左上角y坐标 |
| `width` | number | 绘制的宽度 |
| `height` | number | 绘制的高度 |

**Returns:** `void`

### `firePropertyChange`

**Signature:** `firePropertyChange (property, oldValue, newValue) → {void}`

派发改变事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string | 属性 |
| `oldValue` | any | 旧值 |
| `newValue` | any | 新值 |

**Returns:** `void`

### `fireViewEvent`

**Signature:** `fireViewEvent (kind) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `kind` | string |  |

**Returns:** `void`

### `fp`

**Signature:** `fp (property, oldValue, newValue) → {void}`

派发改变事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string | 属性 |
| `oldValue` | any | 旧值 |
| `newValue` | any | 新值 |

**Returns:** `void`

### `get`

**Signature:** `get (nameOrIndex) → {void}`

获取指定的Tab对象，参数可为Tab的标签文字或索引

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `nameOrIndex` | string
\|

number | 标签文字或索引 |

**Returns:** `void`

### `getClass`

**Signature:** `getClass () → {function}`

获取类声明(构造函数)

**Returns:** `function`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类全名

**Returns:** `string`

### `getContentDiv`

**Signature:** `getContentDiv () → {HTMLDivElement}`

获取组件的内容区域Div

**Returns:** `HTMLDivElement`

### `getCurrentTab`

**Signature:** `getCurrentTab () → { ht.Tab }`

获取当前选中的Tab对象

**Returns:** `[ht.Tab](ht.Tab.md)`

### `getDisabledDiv`

**Signature:** `getDisabledDiv () → {HTMLElement}`

获取被禁用组件的div

**Returns:** `HTMLElement`

### `getHeight`

**Signature:** `getHeight () → {number}`

获取布局高度

**Returns:** `number`

### `getInsertColor`

**Signature:** `getInsertColor () → {string}`

获取提示插入位置颜色

**Returns:** `string`

### `getLabel`

**Signature:** `getLabel (tab) → {string}`

获取tab对象显示的文字，默认返回tab.toLabel()，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `tab` | [ht.Tab](ht.Tab.md) | 标签文字或索引 |

**Returns:** `string`

### `getLabelColor`

**Signature:** `getLabelColor (tab) → {string}`

获取页签文字颜色，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `tab` | [ht.Tab](ht.Tab.md) | 标签文字或索引 |

**Returns:** `string`

### `getLabelFont`

**Signature:** `getLabelFont () → {string}`

获取页签文字字体，可重载自定义

**Returns:** `string`

### `getLogicalPoint`

**Signature:** `getLogicalPoint (event) → {any}`

传入HTML事件对象，将事件坐标转换为组件中的逻辑坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any | 数据模型 |

**Returns:** `any`

### `getMoveBackground`

**Signature:** `getMoveBackground () → {string}`

获取移动时的页签背景色

**Returns:** `string`

### `getSelectBackground`

**Signature:** `getSelectBackground () → {string}`

获取页签选中线条背景色

**Returns:** `string`

### `getSelectWidth`

**Signature:** `getSelectWidth () → {number}`

获取页签选中的线条宽度，默认值为3

**Returns:** `number`

### `getSuperClass`

**Signature:** `getSuperClass () → {function}`

获取父类声明(构造函数)

**Returns:** `function`

### `getTabAt`

**Signature:** `getTabAt (pointOrEvent) → { ht.Tab }`

传入逻辑坐标点或交互事件对象，返回当前点下 tab 页签

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pointOrEvent` | UIEvent
\|

[Point](global.md#Point) | 逻辑坐标点或交互事件对象 |

**Returns:** `[ht.Tab](ht.Tab.md)`

### `getTabBackground`

**Signature:** `getTabBackground () → {string}`

获取页签背景色

**Returns:** `string`

### `getTabGap`

**Signature:** `getTabGap () → {number}`

获取页签间隔，默认值为1

**Returns:** `number`

### `getTabHeight`

**Signature:** `getTabHeight () → {number}`

获取页签高度

**Returns:** `number`

### `getTabHPadding`

**Signature:** `getTabHPadding () → {number}`

设置tab左边和右边与组件内容的间距，默认值为0

**Returns:** `number`

### `getTabModel`

**Signature:** `getTabModel () → { ht.DataModel }`

获取页签模型容器，用于增删Tab页签

**Returns:** `[ht.DataModel](ht.DataModel.md)`

### `getTabPosition`

**Signature:** `getTabPosition () → {string}`

获取页签位置，可用值有：top|bottom|left|right|left-vertical|right-vertical，默认值为top

**Returns:** `string`

### `getTabWidth`

**Signature:** `getTabWidth (tab) → {number}`

获取页签宽度，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `tab` | [ht.Tab](ht.Tab.md) | 标签文字或索引 |

**Returns:** `number`

### `getTitleDiv`

**Signature:** `getTitleDiv () → {HTMLDivElement}`

获取页签的div容器

**Returns:** `HTMLDivElement`

### `getTranslateX`

**Signature:** `getTranslateX () → {number}`

获取水平平移值

**Returns:** `number`

### `getTranslateY`

**Signature:** `getTranslateY () → {number}`

获取垂直平移值

**Returns:** `number`

### `getView`

**Signature:** `getView () → {HTMLElement}`

获取组件的根层div

**Returns:** `HTMLElement`

### `getWidth`

**Signature:** `getWidth () → {number}`

获取布局宽度

**Returns:** `number`

### `handleSelectionChange`

**Signature:** `handleSelectionChange (event) → {void}`

监听tabView 选择改变事件，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | Object | 事件 |

**Returns:** `void`

### `hideTabView`

**Signature:** `hideTabView () → {void}`

**Returns:** `void`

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

组件是否处于不可用状态，处于此状态时不能进行任何操作并且会遮挡一层蒙板

**Returns:** `boolean`

### `isMovable`

**Signature:** `isMovable () → {boolean}`

获取页签是否可拖拽移动改变显示顺序，默认值为true

**Returns:** `boolean`

### `isScrollable`

**Signature:** `isScrollable () → {boolean}`

获取页签是否可滚动，默认值为fasle

**Returns:** `boolean`

### `iv`

**Signature:** `iv (delay) → {void}`

无效组件，并调用延时刷新

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `delay` | number | 延迟刷新的间隔时间(单位:ms) |

**Returns:** `void`

### `lp`

**Signature:** `lp (event) → {any}`

传入HTML事件对象，将事件坐标转换为组件中的逻辑坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any | 数据模型 |

**Returns:** `any`

### `mp`

**Signature:** `mp (listener, scope, ahead) → {void}`

增加自身属性变化事件监听器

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
| `event` | any | 属性变化事件 |

**Returns:** `void`

### `onTabChanged`

**Signature:** `onTabChanged (Func) → {void}`

当前选中Tab对象变化时回调，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Func` | function |  |

**Returns:** `void`

### `onTabClosed`

**Signature:** `onTabClosed (Func) → {void}`

关闭Tab页签回调函数，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Func` | function |  |

**Returns:** `void`

### `onTabClosing`

**Signature:** `onTabClosing (Func) → {void}`

关闭Tab页签时回调函数，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Func` | function |  |

**Returns:** `void`

### `remove`

**Signature:** `remove (tab) → {void}`

删除指定的Tab

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `tab` | string
\|

number
\|

[ht.Tab](ht.Tab.md) | tab Tab对象，或整数类型的索引，或页签文字 |

**Returns:** `void`

### `removeFromDOM`

**Signature:** `removeFromDOM () → {void}`

将组件从父节点中移除

**Returns:** `void`

### `removePropertyChangeListener`

**Signature:** `removePropertyChangeListener (listener, scope) → {void}`

删除自身属性变化事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `removeViewListener`

**Signature:** `removeViewListener (listener, scope) → {void}`

删除视图事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `select`

**Signature:** `select (tab) → {void}`

选中指定的Tab

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `tab` | string
\|

number
\|

[ht.Tab](ht.Tab.md) | Tab对象，或整数类型的索引，或页签文字 |

**Returns:** `void`

### `select1`

**Signature:** `select (index) → {void}`

根据索引选中指定的Tab

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `index` | number | 索引 |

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

**Signature:** `setFocus (tab) → {void}`

根据标题找到组件设置焦点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `tab` | [ht.Tab](ht.Tab.md) | Tab对象 |

**Returns:** `void`

### `setHeight`

**Signature:** `setHeight (v) → {void}`

设置布局高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number | 高度值 |

**Returns:** `void`

### `setInsertColor`

**Signature:** `setInsertColor (color) → {void}`

设置提示插入位置颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |

**Returns:** `void`

### `setLabelColor`

**Signature:** `setLabelColor (color) → {void}`

设置页签文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |

**Returns:** `void`

### `setLabelFont`

**Signature:** `setLabelFont (font) → {void}`

设置页签文字字体

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `font` | string |  |

**Returns:** `void`

### `setMovable`

**Signature:** `setMovable (v) → {void}`

设置页签是否可拖拽移动改变显示顺序，默认值为true

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setMoveBackground`

**Signature:** `setMoveBackground (color) → {void}`

设置移动时的页签背景色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |

**Returns:** `void`

### `setSelectBackground`

**Signature:** `setSelectBackground (color) → {void}`

设置页签选中线条背景色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |

**Returns:** `void`

### `setSelectWidth`

**Signature:** `setSelectWidth (width) → {void}`

设置页签选中的线条宽度，默认值为3

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number |  |

**Returns:** `void`

### `setTabBackground`

**Signature:** `setTabBackground (color) → {void}`

设置页签背景色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |

**Returns:** `void`

### `setTabGap`

**Signature:** `setTabGap (v) → {void}`

设置页签间隔，默认值为1

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number |  |

**Returns:** `void`

### `setTabGap1`

**Signature:** `setTabGap (v) → {void}`

设置页签间隔，默认值为1

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number |  |

**Returns:** `void`

### `setTabHeight`

**Signature:** `setTabHeight (v) → {void}`

设置页签高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number |  |

**Returns:** `void`

### `setTabPosition`

**Signature:** `setTabPosition (v) → {void}`

设置页签位置，可用值有：top|bottom|left|right|left-vertical|right-vertical，默认值为top

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | string |  |

**Returns:** `void`

### `setTranslateX`

**Signature:** `setTranslateX (x) → {void}`

设置组件水平平移(滚动)值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number | 水平平移(滚动)值 |

**Returns:** `void`

### `setTranslateY`

**Signature:** `setTranslateY (y) → {void}`

设置组件垂直平移(滚动)值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `y` | number | 垂直平移(滚动)值 |

**Returns:** `void`

### `setWidth`

**Signature:** `setWidth (width) → {void}`

设置布局宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number |  |

**Returns:** `void`

### `tx`

**Signature:** `tx (value) → {number}`

获取水平平移值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number | <optional> |

**Returns:** `number`

### `tx1`

**Signature:** `tx (value) → {void}`

获取或设置水平平移(滚动)值，没有参数时相当于[getTranslateX](ht.widget.TabView.md#getTranslateX)，有参数时相当于[setTranslateX](ht.widget.TabView.md#setTranslateX)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number | <optional> |

**Returns:** `void`

### `ty`

**Signature:** `ty (value) → {number}`

获取垂直平移值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number | <optional> |

**Returns:** `number`

### `ty1`

**Signature:** `ty (value) → {void}`

获取或设置垂直平移(滚动)值，没有参数时相当于[getTranslateY](ht.widget.TabView.md#getTranslateY)，有参数时相当于[setTranslateY](ht.widget.TabView.md#setTranslateY)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number | <optional> |

**Returns:** `void`

### `ump`

**Signature:** `ump (listener, scope) → {void}`

删除自身属性变化事件监听器，[removePropertyChangeListener](ht.widget.TabView.md#removePropertyChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `validate`

**Signature:** `validate () → {void}`

刷新组件

**Returns:** `void`
