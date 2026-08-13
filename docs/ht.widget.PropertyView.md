# ht.widget.PropertyView(dm)

- URL: https://www.hightopo.com/guide/doc/ht.widget.PropertyView.html
- Version: v8.1.5
- Kind: api

## Methods

### `addBottomPainter`

**Signature:** `addBottomPainter (painter) → {void}`

增加底层Painter

组件上提供 Painter 接口，开发者可以使用 Canvas 的画笔对象自由绘制任意形状，底层 Painter 绘制在组件最下面

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `painter` | Object
\|

Object | 可传递绘制函数或者对象。为对象时在 draw 属性上实现绘制函数 |

**Returns:** `void`

### `addProperties`

**Signature:** `addProperties (attributes) → {void}`

批量增加属性信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `attributes` | Array.<object> | 批量增加的属性 |

**Returns:** `void`

### `addToDOM`

**Signature:** `addToDOM (parentNode) → {void}`

将视图插入到 dom 中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `parentNode` | HTMLDivElement | <optional> |

**Returns:** `void`

### `addTopPainter`

**Signature:** `addTopPainter (painter) → {void}`

增加顶层Painter

组件上提供Painter接口，开发者可以使用Canvas的画笔对象自由绘制任意形状，顶层Painter绘制在组件最上面

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `painter` | Object
\|

Object | 可传递绘制函数或者对象。为对象时在 draw 属性上实现绘制函数 |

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

### `adjustTranslateX`

**Signature:** `adjustTranslateX (value) → {number}`

传入即将设置的水平平移值，返回最终设置值，可重载限制水平平移范围

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number | 原始水平平移值 |

**Returns:** `number`

### `adjustTranslateY`

**Signature:** `adjustTranslateY (value) → {number}`

传入即将设置的垂直平移值，返回最终设置值，可重载限制垂直平移范围

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number | 原始垂直平移值 |

**Returns:** `number`

### `beginEditing`

**Signature:** `beginEditing (obj) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `obj` | object |  |

**Returns:** `void`

### `collapse`

**Signature:** `collapse (data) → {void}`

合并data对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `void`

### `collapseAll`

**Signature:** `collapseAll () → {void}`

合并所有对象

**Returns:** `void`

### `disableToolTip`

**Signature:** `disableToolTip () → {void}`

关闭ToolTip功能

**Returns:** `void`

### `dm`

**Signature:** `dm () → { ht.DataModel }`

获取数据模型，没有参数时相当于 getDataModel 的缩写

**Returns:** `[ht.DataModel](ht.DataModel.md)`

### `drawCategoryName`

**Signature:** `drawCategoryName (g, name, rowIndex, x, y, w, h) → {void}`

绘制分组名，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `name` | string | 分组名称 |
| `rowIndex` | number | 分组名所在的行索引 |
| `x` | number | 左上角x坐标 |
| `y` | number | 左上角y坐标 |
| `w` | number |  |
| `h` | number |  |

**Returns:** `void`

### `drawPropertyName`

**Signature:** `drawPropertyName (g, property, rowIndex, x, y, w, h) → {void}`

绘制属性名，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `property` | [ht.Property](ht.Property.md) | 属性类 |
| `rowIndex` | number | 属性名所在的行索引 |
| `x` | number | 左上角x坐标 |
| `y` | number | 左上角y坐标 |
| `w` | number |  |
| `h` | number |  |

**Returns:** `void`

### `drawPropertyValue`

**Signature:** `drawPropertyValue (g, property, value, rowIndex, x, y, w, h, data) → {void}`

绘制属性值，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `property` | [ht.Property](ht.Property.md) | 属性类 |
| `value` | any | 属性值 |
| `rowIndex` | number | 属性值所在的行索引 |
| `x` | number | 左上角x坐标 |
| `y` | number | 左上角y坐标 |
| `w` | number |  |
| `h` | number |  |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `void`

### `enableToolTip`

**Signature:** `enableToolTip () → {void}`

启用ToolTip

**Returns:** `void`

### `endEditing`

**Signature:** `endEditing (obj) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `obj` | object |  |

**Returns:** `void`

### `expand`

**Signature:** `expand (data) → {void}`

展开data对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `void`

### `expandAll`

**Signature:** `expandAll () → {void}`

展开所有对象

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

### `getBackground`

**Signature:** `getBackground () → {string}`

获取边框和分组行的背景颜色

**Returns:** `string`

### `getBottomPainters`

**Signature:** `getBottomPainters () → {Array.<any>}`

获取所有底层绘制器

**Returns:** `Array.<any>`

### `getCategoryColor`

**Signature:** `getCategoryColor (categoryName) → {string}`

返回分组文本颜色，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `categoryName` | string | 分组名 |

**Returns:** `string`

### `getCategoryFont`

**Signature:** `getCategoryFont (categoryName) → {string}`

返回分组文本字体，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `categoryName` | string | 分组名 |

**Returns:** `string`

### `getCategoryName`

**Signature:** `getCategoryName () → {string}`

获取属性分类名称

**Returns:** `string`

### `getClass`

**Signature:** `getClass () → {any}`

获取类声明(构造函数)

**Returns:** `any`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类全名

**Returns:** `string`

### `getCollapseIcon`

**Signature:** `getCollapseIcon () → {string}`

获取合并图标

**Returns:** `string`

### `getColumnLineColor`

**Signature:** `getColumnLineColor () → {string}`

获取列线颜色

**Returns:** `string`

### `getColumnPosition`

**Signature:** `getColumnPosition () → {number}`

获取列线位置比例，默认值0.5，允许范围为0~1

**Returns:** `number`

### `getCurrentData`

**Signature:** `getCurrentData () → { ht.Data }`

获取当前显示对象

**Returns:** `[ht.Data](ht.Data.md)`

### `getDataModel`

**Signature:** `getDataModel () → { ht.DataModel }`

获取绑定的数据模型

**Returns:** `[ht.DataModel](ht.DataModel.md)`

### `getDisabledDiv`

**Signature:** `getDisabledDiv () → {HTMLElement}`

获取被禁用组件的div

**Returns:** `HTMLElement`

### `getExpandIcon`

**Signature:** `getExpandIcon () → {string}`

获取展开图标

**Returns:** `string`

### `getHeight`

**Signature:** `getHeight () → {number}`

获取布局高度

**Returns:** `number`

### `getIndent`

**Signature:** `getIndent () → {number}`

获取组件缩进

**Returns:** `number`

### `getLabelColor`

**Signature:** `getLabelColor (data) → {string}`

获取data对象的文本颜色，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `string`

### `getLabelFont`

**Signature:** `getLabelFont () → {string}`

获取组件 label 文本字体，可重载自定义

**Returns:** `string`

### `getLabelSelectColor`

**Signature:** `getLabelSelectColor () → {string}`

获取组件 label 选中颜色

**Returns:** `string`

### `getLogicalPoint`

**Signature:** `getLogicalPoint (event) → {object}`

传入HTML事件对象，将事件坐标转换为组件中的逻辑坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | Event | 事件对象 |

**Returns:** `object`

### `getPropertyAt`

**Signature:** `getPropertyAt (event) → { ht.Property }`

返回event事件所在的行的属性信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | Event | 事件对象 |

**Returns:** `[ht.Property](ht.Property.md)`

### `getPropertyColor`

**Signature:** `getPropertyColor (property, rowIndex) → {string}`

返回属性名文本颜色，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | [ht.Property](ht.Property.md) | 属性对象 |
| `rowIndex` | number | 行索引 |

**Returns:** `string`

### `getPropertyFont`

**Signature:** `getPropertyFont (property, rowIndex) → {string}`

返回属性名文本字体，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | [ht.Property](ht.Property.md) | 属性对象 |
| `rowIndex` | number | 行索引 |

**Returns:** `string`

### `getPropertyModel`

**Signature:** `getPropertyModel () → { ht.DataModel }`

获取 propertyModel 属性，可增删 Property 属性对象

**Returns:** `[ht.DataModel](ht.DataModel.md)`

### `getPropertyName`

**Signature:** `getPropertyName (property) → {string}`

返回显示在左列的属性名，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | [ht.Property](ht.Property.md) | 属性对象 |

**Returns:** `string`

### `getRawProperties`

**Signature:** `getRawProperties () → { ht.List }`

返回要显示的原始未过滤排序的属性集合，默认返回 propertyModel.getRoots()，可重载自定义

**Returns:** `[ht.List](ht.List.md)`

### `getRowHeight`

**Signature:** `getRowHeight () → {number}`

获取行高

**Returns:** `number`

### `getRowIndexAt`

**Signature:** `getRowIndexAt (pointOrEvent) → {number}`

获取event事件所在的行索引

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pointOrEvent` | object | 逻辑坐标点或交互事件对象(如鼠标事件对象) |

**Returns:** `number`

### `getRowLineColor`

**Signature:** `getRowLineColor () → {string}`

获取行线颜色

**Returns:** `string`

### `getRows`

**Signature:** `getRows () → { ht.List }`

返回当前显示的所有行信息的集合，集合元素为 string 类型代表分组名，{ data:d, property:p } 结构对象代表属性信息

**Returns:** `[ht.List](ht.List.md)`

### `getScrollBarColor`

**Signature:** `getScrollBarColor () → {string}`

获取滚动条颜色

**Returns:** `string`

### `getScrollBarSize`

**Signature:** `getScrollBarSize () → {number}`

获取滚动条宽度

**Returns:** `number`

### `getSelectableFunc`

**Signature:** `getSelectableFunc () → {function}`

获取选择过滤器函数

**Returns:** `function`

### `getSelectBackground`

**Signature:** `getSelectBackground () → {string}`

获取行选中背景颜色

**Returns:** `string`

### `getSelectionModel`

**Signature:** `getSelectionModel () → { ht.SelectionModel }`

获取选择模型

**Returns:** `[ht.SelectionModel](ht.SelectionModel.md)`

### `getSelectRowIndex`

**Signature:** `getSelectRowIndex () → {number}`

获取当前选中行索引

**Returns:** `number`

### `getSortFunc`

**Signature:** `getSortFunc () → {function}`

获取排序函数

**Returns:** `function`

### `getSuperClass`

**Signature:** `getSuperClass () → {any}`

获取父类声明(构造函数)

**Returns:** `any`

### `getToolTip`

**Signature:** `getToolTip (e) → {string}`

获取 ToolTip 文字，可重载返回自定义的 toolTip 文字

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | 鼠标或 Touch 事件对象 |

**Returns:** `string`

### `getTopPainters`

**Signature:** `getTopPainters () → {Array.<any>}`

获取所有顶层绘制器

**Returns:** `Array.<any>`

### `getTranslateX`

**Signature:** `getTranslateX () → {number}`

获取水平平移值

**Returns:** `number`

### `getTranslateY`

**Signature:** `getTranslateY () → {number}`

获取垂直平移值

**Returns:** `number`

### `getValue`

**Signature:** `getValue (data, column) → {object}`

获取单元格中要显示的内容

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |
| `column` | [ht.Column](ht.Column.md) | 列 |

**Returns:** `object`

### `getView`

**Signature:** `getView () → {HTMLDivElement}`

获取组件的根层div

**Returns:** `HTMLDivElement`

### `getVisibleFunc`

**Signature:** `getVisibleFunc () → {function}`

获取可见过滤器函数

**Returns:** `function`

### `getWidth`

**Signature:** `getWidth () → {number}`

获取布局宽度

**Returns:** `number`

### `handlePropertyChange`

**Signature:** `handlePropertyChange (data) → {void}`

属性变化监听

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `void`

### `handleSelectionChange`

**Signature:** `handleSelectionChange () → {void}`

监听选择改变事件，可重载做后续处理

**Returns:** `void`

### `invalidate`

**Signature:** `invalidate (delay) → {void}`

无效组件，并调用延时刷新

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `delay` | number | 延迟刷新的间隔时间(单位:ms) |

**Returns:** `void`

### `invalidateModel`

**Signature:** `invalidateModel () → {void}`

无效模型，最彻底的刷新方式

**Returns:** `void`

### `isAutoHideScrollBar`

**Signature:** `isAutoHideScrollBar () → {boolean}`

是否自动隐藏滚动条

**Returns:** `boolean`

### `isBatchEditable`

**Signature:** `isBatchEditable () → {boolean}`

是否启用批量编辑

**Returns:** `boolean`

### `isCategorizable`

**Signature:** `isCategorizable () → {boolean}`

是否分组显示，默认为 true，为 false 则忽略 Property 的 categoryName 属性

**Returns:** `boolean`

### `isColumnLineVisible`

**Signature:** `isColumnLineVisible () → {boolean}`

获取列线是否可见，默认为true

**Returns:** `boolean`

### `isDisabled`

**Signature:** `isDisabled () → {boolean}`

组件是否处于不可用状态，处于此状态时不能进行任何操作并且会遮挡一层蒙板

**Returns:** `boolean`

### `isEditable`

**Signature:** `isEditable () → {boolean}`

返回可否编辑的总开关，默认为false，每个Column列对象可再控制

**Returns:** `boolean`

### `isExpanded`

**Signature:** `isExpanded (categoryName) → {boolean}`

判断data对象是否展开

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `categoryName` | string | 分组名 |

**Returns:** `boolean`

### `isPropertyEditable`

**Signature:** `isPropertyEditable (property) → {boolean}`

判断属性是否可编辑，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | [ht.Property](ht.Property.md) | 属性对象 |

**Returns:** `boolean`

### `isRowLineVisible`

**Signature:** `isRowLineVisible () → {boolean}`

获取行线是否可见，默认为true

**Returns:** `boolean`

### `isSelectable`

**Signature:** `isSelectable (data) → {boolean}`

判断data对象是否可被选中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `boolean`

### `isSelected`

**Signature:** `isSelected (data) → {boolean}`

判断data对象是否被选中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `boolean`

### `isSelectedById`

**Signature:** `isSelectedById (id) → {boolean}`

根据id判断data对象是否被选中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string
\|

number | 数据元素id |

**Returns:** `boolean`

### `isSelectionModelShared`

**Signature:** `isSelectionModelShared () → {boolean}`

当前组件是否共享选中模型

**Returns:** `boolean`

### `isToolTipEnabled`

**Signature:** `isToolTipEnabled () → {boolean}`

返回提示功能是否可用

**Returns:** `boolean`

### `isVisible`

**Signature:** `isVisible (data) → {boolean}`

判断数据元素是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `boolean`

### `iv`

**Signature:** `iv (delay) → {void}`

无效组件，并调用延时刷新

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `delay` | number | <optional> |

**Returns:** `void`

### `ivm`

**Signature:** `ivm () → {void}`

无效模型，重新构造内部的rows数据，最彻底的刷新方式，invalidateModel的缩写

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

### `lp`

**Signature:** `lp (event) → {object}`

传入HTML事件对象，将事件坐标转换为组件中的逻辑坐标，getLogicalPoint的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | Event | 事件对象 |

**Returns:** `object`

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

### `onCollapsed`

**Signature:** `onCollapsed (categoryName) → {void}`

合并分组时调用，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `categoryName` | string | 分组名 |

**Returns:** `void`

### `onExpanded`

**Signature:** `onExpanded (categoryName) → {void}`

展开分组时调用，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `categoryName` | string | 分组名 |

**Returns:** `void`

### `onPropertyChanged`

**Signature:** `onPropertyChanged (event) → {void}`

属性变化回调函数，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | object | 属性变化事件 |

**Returns:** `void`

### `onSelectionModelSharedChanged`

**Signature:** `onSelectionModelSharedChanged () → {void}`

选择模型共享变化时回调

**Returns:** `void`

### `onTranslateEnded`

**Signature:** `onTranslateEnded () → {void}`

平移动画结束时回调，可重载做后续处理

**Returns:** `void`

### `redraw`

**Signature:** `redraw () → {void}`

重绘

**Returns:** `void`

### `removeBottomPainter`

**Signature:** `removeBottomPainter (painter) → {void}`

删除底层Painter

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `painter` | object
\|

function | Painter类 |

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

### `removeSelection`

**Signature:** `removeSelection () → {void}`

删除所有选中的图元

**Returns:** `void`

### `removeTopPainter`

**Signature:** `removeTopPainter (painter) → {void}`

删除顶层Painter

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `painter` | object
\|

function | Painter类 |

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

### `selectAll`

**Signature:** `selectAll () → {void}`

选中所有数据元素

**Returns:** `void`

### `setAutoHideScrollBar`

**Signature:** `setAutoHideScrollBar (v) → {void}`

设置是否自动隐藏滚动条，默认为true

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean | 是否自动隐藏滚动条 |

**Returns:** `void`

### `setBackground`

**Signature:** `setBackground (color) → {void}`

设置组件背景颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色 |

**Returns:** `void`

### `setBatchEditable`

**Signature:** `setBatchEditable (v) → {void}`

设置该列是否允许多选时批量编辑，默认为true

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setCategorizable`

**Signature:** `setCategorizable (v) → {void}`

设置是否分组显示，默认为true，为false则忽略Property的categoryName属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setCollapseIcon`

**Signature:** `setCollapseIcon (icon) → {void}`

设置分组合并图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | string | 合并图标 |

**Returns:** `void`

### `setColumnLineColor`

**Signature:** `setColumnLineColor (color) → {void}`

设置列线颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 列线颜色 |

**Returns:** `void`

### `setColumnLineVisible`

**Signature:** `setColumnLineVisible (v) → {void}`

设置列线是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean | 列线是否可见 |

**Returns:** `void`

### `setColumnPosition`

**Signature:** `setColumnPosition (v) → {void}`

设置列线位置比例，默认值0.5，允许范围为0~1

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number | 列线位置比例 |

**Returns:** `void`

### `setCurrentEditor`

**Signature:** `setCurrentEditor (obj) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `obj` | object |  |

**Returns:** `void`

### `setCursor`

**Signature:** `setCursor (style) → {void}`

设置 css 的鼠标样式，cursor

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `style` | string | css 的鼠标样式 |

**Returns:** `void`

### `setDataModel`

**Signature:** `setDataModel (dataModel) → {void}`

设置绑定的数据模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `dataModel` | [ht.DataModel](ht.DataModel.md) | 数据模型 |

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

### `setEditable`

**Signature:** `setEditable (editable) → {void}`

设置可否编辑的总开关，默认为 false，每个 Column 列对象可再控制

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `editable` | boolean |  |

**Returns:** `void`

### `setExpandIcon`

**Signature:** `setExpandIcon (icon) → {void}`

设置toggle的展开图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | string |  |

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

设置缩进

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `indent` | number | 缩进值 |

**Returns:** `void`

### `setLabelColor`

**Signature:** `setLabelColor (color) → {void}`

设置标签文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setLabelFont`

**Signature:** `setLabelFont (font) → {void}`

设置标签文字字体

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `font` | string | 字体 |

**Returns:** `void`

### `setLabelSelectColor`

**Signature:** `setLabelSelectColor (color) → {void}`

设置行 label 文字选中颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |

**Returns:** `void`

### `setProperties`

**Signature:** `setProperties (properties) → {void}`

以json的方式配置属性(设置)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `properties` | Array.<object> | json属性 |

**Returns:** `void`

### `setRowHeight`

**Signature:** `setRowHeight (height) → {void}`

设置行高

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number |  |

**Returns:** `void`

### `setRowLineColor`

**Signature:** `setRowLineColor (color) → {void}`

设置行线颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |

**Returns:** `void`

### `setRowLineVisible`

**Signature:** `setRowLineVisible (v) → {void}`

设置行线是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setScrollBarColor`

**Signature:** `setScrollBarColor (color) → {void}`

设置滚动条颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setScrollBarSize`

**Signature:** `setScrollBarSize (size) → {void}`

设置滚动条宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `size` | number | 宽度值 |

**Returns:** `void`

### `setSelectableFunc`

**Signature:** `setSelectableFunc (func) → {void}`

设置选择过滤器函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | function | 过滤器函数 |

**Returns:** `void`

### `setSelectBackground`

**Signature:** `setSelectBackground (color) → {void}`

设置行选中背景颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |

**Returns:** `void`

### `setSelectionModelShared`

**Signature:** `setSelectionModelShared (v) → {void}`

设置组件是否共享选中模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setSelectRowIndex`

**Signature:** `setSelectRowIndex (index) → {void}`

设置当前选中行索引

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `index` | number |  |

**Returns:** `void`

### `setSortFunc`

**Signature:** `setSortFunc (func) → {void}`

设置排序函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | function |  |

**Returns:** `void`

### `setToolTipEnabled`

**Signature:** `setToolTipEnabled (enable) → {void}`

设置提示是否可用

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `enable` | boolean |  |

**Returns:** `void`

### `setTranslate`

**Signature:** `setTranslate (x, y, anim) → {void}`

设置垂直平移值(水平平移值无效)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number |  |
| `y` | number |  |
| `anim` | boolean
\|

object | <optional> |

**Returns:** `void`

### `setTranslateX`

**Signature:** `setTranslateX (x) → {void}`

设置拓扑水平平移值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number | 水平平移值 |

**Returns:** `void`

### `setTranslateY`

**Signature:** `setTranslateY (y) → {void}`

设置拓扑垂直平移值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `y` | number | 垂直平移值 |

**Returns:** `void`

### `setValue`

**Signature:** `setValue (node, property, v) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `node` | [ht.Data](ht.Data.md) |  |
| `property` | [ht.Property](ht.Property.md) |  |
| `v` | boolean |  |

**Returns:** `void`

### `setVisibleFunc`

**Signature:** `setVisibleFunc (func) → {void}`

设置可见过滤器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | function | 过滤器函数 |

**Returns:** `void`

### `setWidth`

**Signature:** `setWidth (width) → {void}`

设置布局宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 宽度值 |

**Returns:** `void`

### `sm`

**Signature:** `sm () → { ht.SelectionModel }`

获取选中模型

**Returns:** `[ht.SelectionModel](ht.SelectionModel.md)`

### `toggle`

**Signature:** `toggle (categoryName) → {void}`

展开或合并分组

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `categoryName` | string | 分组名 |

**Returns:** `void`

### `translate`

**Signature:** `translate (x, y, anim) → {void}`

在当前值基础上增加垂直平移值(水平无效)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number |  |
| `y` | number |  |
| `anim` | boolean
\|

object | <optional> |

**Returns:** `void`

### `tx`

**Signature:** `tx (value) → {number}`

获取或设置水平平移值，没有参数时相当于[getTranslateX](ht.widget.PropertyView.md#getTranslateX)，有参数时相当于[setTranslateX](ht.widget.PropertyView.md#setTranslateX)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number | <optional> |

**Returns:** `number`

### `ty`

**Signature:** `ty (value) → {number}`

获取或设置垂直平移值，没有参数时相当于[getTranslateY](ht.widget.PropertyView.md#getTranslateY)，有参数时相当于[setTranslateY](ht.widget.PropertyView.md#setTranslateY)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number | <optional> |

**Returns:** `number`

### `ump`

**Signature:** `ump (listener, scope) → {void}`

删除自身属性变化事件监听器，[removePropertyChangeListener](ht.widget.PropertyView.md#removePropertyChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | object | <optional> |

**Returns:** `void`

### `updateCurrentData`

**Signature:** `updateCurrentData () → {void}`

更新当前节点

**Returns:** `void`

### `validate`

**Signature:** `validate () → {void}`

立刻刷新拓扑

**Returns:** `void`

### `validateImpl`

**Signature:** `validateImpl () → {void}`

刷新

**Returns:** `void`

### `validateModel`

**Signature:** `validateModel () → {void}`

刷新数据模型

**Returns:** `void`
