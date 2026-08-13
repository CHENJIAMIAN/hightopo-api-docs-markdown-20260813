# ht.widget.TreeView(dataModel)

- URL: https://www.hightopo.com/guide/doc/ht.widget.TreeView.html
- Version: v8.1.5
- Kind: api

## Methods

### `addBottomPainter`

**Signature:** `addBottomPainter (painter) → {void}`

增加底层Painter

组件上提供Painter接口，开发者可以使用Canvas的画笔对象自由绘制任意形状，底层Painter绘制在组件最下面

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `painter` | Object
\|

Object | 可传递绘制函数或者对象。为对象时在 draw 属性上实现绘制函数 |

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
| `scope` | any | <optional> |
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

### `checkData`

**Signature:** `checkData (data) → {void}`

切换节点 check 状态

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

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

获取数据模型，没有参数时相当于getDataModel的缩写

**Returns:** `[ht.DataModel](ht.DataModel.md)`

### `dm1`

**Signature:** `dm (dataModel) → {void}`

设置数据模型，有参数时相当于setDataModel的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `dataModel` | [ht.DataModel](ht.DataModel.md) |  |

**Returns:** `void`

### `drawIcon`

**Signature:** `drawIcon (g, data, x, y, width, height) → {void}`

绘制图标，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |
| `x` | number | 左上角x坐标 |
| `y` | number | 左上角y坐标 |
| `width` | number | 绘制的宽度 |
| `height` | number | 绘制的高度 |

**Returns:** `void`

### `drawLabel`

**Signature:** `drawLabel (g, data, x, y, height) → {void}`

绘制文本，可重载自定义，label一般绘制在最后因此没有width参数限制

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |
| `x` | number | 左上角x坐标 |
| `y` | number | 左上角y坐标 |
| `height` | number | 绘制的高度 |

**Returns:** `void`

### `drawRow`

**Signature:** `drawRow (g, data, selected, x, y, width, height) → {HTMLElement}`

绘制行内容，可重载自定义，默认调用drawIcon和drawLabel，如果返回值为HTML元素，则使用HTML元素当作Renderer

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |
| `selected` | boolean | 数据元素是否选中 |
| `x` | number | 左上角x坐标 |
| `y` | number | 左上角y坐标 |
| `width` | number | 绘制的宽度 |
| `height` | number | 绘制的高度 |

**Returns:** `HTMLElement`

### `drawRowBackground`

**Signature:** `drawRowBackground (g, data, selected, x, y, width, height) → {void}`

绘制行背景色，默认仅在选中该行时填充选中背景色，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |
| `selected` | boolean | 数据元素是否选中 |
| `x` | number | 左上角x坐标 |
| `y` | number | 左上角y坐标 |
| `width` | number | 绘制的宽度 |
| `height` | number | 绘制的高度 |

**Returns:** `void`

### `enableToolTip`

**Signature:** `enableToolTip () → {void}`

启用ToolTip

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

### `getBodyColor`

**Signature:** `getBodyColor (data) → {string}`

获取数据元素icon的背景色，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `string`

### `getBorderColor`

**Signature:** `getBorderColor (data) → {string}`

获取数据元素icon的边框色，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `string`

### `getCheckIcon`

**Signature:** `getCheckIcon (data) → {string}`

返回数据元素对应的check图标，可重载自定义check图标，该函数在checkMode模式下有效

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `string`

### `getCheckMode`

**Signature:** `getCheckMode () → {string}`

获取check模式

null：默认值，不启用check选择模式

default：check模式的默认选择方式，即单击选中或取消选中，只影响当前点击中的data对象

children：该check模式将同时影响点击中的data对象，以及其孩子对象

descendant：该check模式将同时影响点击中的data对象，以及其所有子孙对象

all：该check模式将同时影响点击中的data对象，以及其所有父辈和子孙对象

**Returns:** `string`

### `getCollapseIcon`

**Signature:** `getCollapseIcon () → {string}`

获取toggle的关闭图标

**Returns:** `string`

### `getDataAt`

**Signature:** `getDataAt (pointOrEvent) → { ht.Data }`

传入逻辑坐标点或者交互event事件参数，返回当前点下的数据元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pointOrEvent` | any | 逻辑坐标点或交互事件对象(如鼠标事件对象) |

**Returns:** `[ht.Data](ht.Data.md)`

### `getDataModel`

**Signature:** `getDataModel () → { ht.DataModel }`

获取绑定的数据模型

**Returns:** `[ht.DataModel](ht.DataModel.md)`

### `getEndRowIndex`

**Signature:** `getEndRowIndex () → {number}`

获取当前可见区域的结束行索引

**Returns:** `number`

### `getExpandIcon`

**Signature:** `getExpandIcon () → {string}`

获取toggle的展开图标

**Returns:** `string`

### `getFocusData`

**Signature:** `getFocusData () → { ht.Data }`

在checkMode模式下数据除了被选中有check状态外，还可以有被点击行的focus状态

此方法获取focus数据元素

**Returns:** `[ht.Data](ht.Data.md)`

### `getHeight`

**Signature:** `getHeight () → {number}`

获取布局高度

**Returns:** `number`

### `getIcon`

**Signature:** `getIcon (data) → {string}`

获取data对象对应的icon图标，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `string`

### `getIconStretch`

**Signature:** `getIconStretch () → {string}`

**Returns:** `string`

### `getIconStretch1`

**Signature:** `getIconStretch () → {"fill"|"center"|"uniform"|"centerUniform"}`

获取 icon 拉伸方式

**Returns:** `"fill"`

### `getIconWidth`

**Signature:** `getIconWidth (data) → {number}`

返回data对象对应的图标宽度，默认如果有图标则以indent值为宽度，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `number`

### `getIndent`

**Signature:** `getIndent () → {number}`

获取indent缩进，该值一般当作图标的宽度

**Returns:** `number`

### `getLabel`

**Signature:** `getLabel (data) → {string}`

获取data对象显示的文字，默认返回data.toLabel()，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `string`

### `getLabelColor`

**Signature:** `getLabelColor (data) → {string}`

获取data对象的文本颜色，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `string`

### `getLabelFont`

**Signature:** `getLabelFont (data) → {string}`

获取data对象的文本字体，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | <optional> |

**Returns:** `string`

### `getLabelSelectColor`

**Signature:** `getLabelSelectColor () → {string}`

获取选中文本的颜色

**Returns:** `string`

### `getLevel`

**Signature:** `getLevel (data) → {number}`

获取当前data的缩减层次，一般结合indent参数用于绘制

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `number`

### `getLoader`

**Signature:** `getLoader () → {any}`

获取延迟加载器

**Returns:** `any`

### `getLogicalPoint`

**Signature:** `getLogicalPoint (event) → {any}`

传入HTML事件对象，将事件坐标转换为组件中的逻辑坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | Event | 事件对象 |

**Returns:** `any`

### `getRootData`

**Signature:** `getRootData () → { ht.Data }`

获取根节点，默认为空，从DataModel#getRoots()的对象开始展示

**Returns:** `[ht.Data](ht.Data.md)`

### `getRowDatas`

**Signature:** `getRowDatas () → { ht.List }`

获取当前显示的Data对象集合，该集合已被排序和过滤

**Returns:** `[ht.List](ht.List.md)`

### `getRowHeight`

**Signature:** `getRowHeight () → {number}`

获取行高

**Returns:** `number`

### `getRowIndex`

**Signature:** `getRowIndex (data) → {number}`

获取data对象所在的行索引

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `number`

### `getRowLineColor`

**Signature:** `getRowLineColor () → {string}`

获取行线颜色

**Returns:** `string`

### `getRowSize`

**Signature:** `getRowSize () → {number}`

返回当前可见行总行数

**Returns:** `number`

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

**Signature:** `getSelectBackground (data) → {string}`

获取行选中背景颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | <optional> |

**Returns:** `string`

### `getSelectionModel`

**Signature:** `getSelectionModel () → { ht.SelectionModel }`

获取选中模型

**Returns:** `[ht.SelectionModel](ht.SelectionModel.md)`

### `getSortFunc`

**Signature:** `getSortFunc () → {function}`

获取排序函数

**Returns:** `function`

### `getStartRowIndex`

**Signature:** `getStartRowIndex () → {number}`

获取当前可见区域的起始行索引

**Returns:** `number`

### `getToggleIcon`

**Signature:** `getToggleIcon (data) → {string}`

返回当前data对象对应的展开或合并图标，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `string`

### `getToolTip`

**Signature:** `getToolTip (e) → {string}`

获取ToolTip文字，可重载返回自定义的toolTip文字

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | 鼠标或Touch事件对象 |

**Returns:** `string`

### `getTranslateY`

**Signature:** `getTranslateY () → {number}`

获取垂直平移值

**Returns:** `number`

### `getView`

**Signature:** `getView () → {HTMLDivElement}`

获取组件的根层div

**Returns:** `HTMLDivElement`

### `getViewRect`

**Signature:** `getViewRect () → {any}`

获取组件中可见区域的逻辑尺寸

**Returns:** `any`

### `getVisibleFunc`

**Signature:** `getVisibleFunc () → {function}`

获取可见过滤器函数

**Returns:** `function`

### `getWidth`

**Signature:** `getWidth () → {number}`

获取布局宽度

**Returns:** `number`

### `handleDragAndDrop`

**Signature:** `handleDragAndDrop (event, state) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | Event | 鼠标或Touch交互事件 |
| `state` | "end"
\|

"prepare"
\|

"begin"
\|

"between" |  |

**Returns:** `void`

### `invalidate`

**Signature:** `invalidate (delay) → {void}`

无效组件，并调用延时刷新

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `delay` | number | <optional> |

**Returns:** `void`

### `invalidateData`

**Signature:** `invalidateData (data) → {void}`

无效数据元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 要无效的数据元素 |

**Returns:** `void`

### `invalidateModel`

**Signature:** `invalidateModel () → {void}`

无效模型，最彻底的刷新方式

**Returns:** `void`

### `isAutoHideScrollBar`

**Signature:** `isAutoHideScrollBar () → {boolean}`

是否自动隐藏滚动条

**Returns:** `boolean`

### `isAutoMakeVisible`

**Signature:** `isAutoMakeVisible () → {boolean}`

选中数据元素时，是否自动平移组件以确保该元素出现在可见区域内

**Returns:** `boolean`

### `isCheckMode`

**Signature:** `isCheckMode () → {boolean}`

是否是check模式

**Returns:** `boolean`

### `isChildrenSortable`

**Signature:** `isChildrenSortable (parent) → {boolean}`

判断是否允许对parent对象的孩子排序，默认返回true，可重载屏蔽孩子排序

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `parent` | [ht.Data](ht.Data.md) | 父元素 |

**Returns:** `boolean`

### `isDisabled`

**Signature:** `isDisabled () → {boolean}`

组件是否处于不可用状态，处于此状态时不能进行任何操作并且会遮挡一层蒙板

**Returns:** `boolean`

### `isExpanded`

**Signature:** `isExpanded (data) → {boolean}`

判断data对象是否展开

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `boolean`

### `isRootVisible`

**Signature:** `isRootVisible () → {boolean}`

判断rootData节点是否可见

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

### `lp`

**Signature:** `lp (event) → {any}`

传入HTML事件对象，将事件坐标转换为组件中的逻辑坐标，getLogicalPoint的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | Event | 事件对象 |

**Returns:** `any`

### `makeVisible`

**Signature:** `makeVisible (data) → {void}`

平移组件以确保数据元素在可见区域内

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `void`

### `mp`

**Signature:** `mp (listener, scope, ahead) → {void}`

增加自身属性变化事件监听器，addPropertyChangeListener的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `onCollapsed`

**Signature:** `onCollapsed (data) → {void}`

合并data对象时调用，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `void`

### `onDataClicked`

**Signature:** `onDataClicked (data, e) → {void}`

数据元素被点击时回调，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 被点击的数据元素 |
| `e` | Event | 事件对象 |

**Returns:** `void`

### `onDataDoubleClicked`

**Signature:** `onDataDoubleClicked (data, e) → {void}`

数据元素被双击时回调，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 双击的数据元素 |
| `e` | Event | 事件对象 |

**Returns:** `void`

### `onExpanded`

**Signature:** `onExpanded (data) → {void}`

展开data对象时调用，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `void`

### `onTranslateEnded`

**Signature:** `onTranslateEnded () → {void}`

平移动画结束时回调，可重载做后续处理

**Returns:** `void`

### `redraw`

**Signature:** `redraw () → {void}`

重绘组件中所有行，仅次于invalidateModel的彻底刷新方式

**Returns:** `void`

### `removeBottomPainter`

**Signature:** `removeBottomPainter (painter) → {void}`

删除底层Painter

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `painter` | any | Painter类 |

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
| `painter` | any | Painter类 |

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

### `scrollToIndex`

**Signature:** `scrollToIndex (index) → {void}`

平移(滚动)组件至指定的行号

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `index` | number | 行号 |

**Returns:** `void`

### `selectAll`

**Signature:** `selectAll () → {void}`

选中所有数据元素

**Returns:** `void`

### `setAutoHideScrollBar`

**Signature:** `setAutoHideScrollBar (v) → {void}`

设置是否自动隐藏滚动条

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setAutoMakeVisible`

**Signature:** `setAutoMakeVisible (v) → {void}`

设置当选中数据元素，是否自动平移(滚动)组件以确保该数据元素出现在可见区域内

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setCheckMode`

**Signature:** `setCheckMode (v) → {void}`

设置check模式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | string | null：默认值，不启用check选择模式

default：check模式的默认选择方式，即单击选中或取消选中，只影响当前点击中的data对象

children：该check模式将同时影响点击中的data对象，以及其孩子对象

descendant：该check模式将同时影响点击中的data对象，以及其所有子孙对象

all：该check模式将同时影响点击中的data对象，以及其所有父辈和子孙对象 |

**Returns:** `void`

### `setCollapseIcon`

**Signature:** `setCollapseIcon (v) → {void}`

设置toggle的关闭图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | string | icon |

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
| `value` | boolean | 是否禁用组件 |
| `iconUrl` | string | 蒙板上显示的icon的路径 |

**Returns:** `void`

### `setExpandIcon`

**Signature:** `setExpandIcon (v) → {void}`

设置toggle的展开图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | string | icon |

**Returns:** `void`

### `setFocusData`

**Signature:** `setFocusData (data) → {void}`

在checkMode模式下数据除了被选中有check状态外，还可以有被点击行的focus状态

此方法设置focus的数据元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `void`

### `setFocusDataById`

**Signature:** `setFocusDataById (id) → {void}`

在checkMode模式下数据除了被选中有check状态外，还可以有被点击行的focus状态

此方法设置focus的数据元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string
\|

number | 数据元素的id |

**Returns:** `void`

### `setHeight`

**Signature:** `setHeight (v) → {void}`

设置布局高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number | 高度值 |

**Returns:** `void`

### `setIconStretch`

**Signature:** `setIconStretch (stretch) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `stretch` | string |  |

**Returns:** `void`

### `setIconStretch1`

**Signature:** `setIconStretch (stretch) → {void}`

设置 icon 拉伸方式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `stretch` | "fill"
\|

"center"
\|

"uniform"
\|

"centerUniform" | 拉伸方式 |

**Returns:** `void`

### `setIndent`

**Signature:** `setIndent (v) → {void}`

设置indent缩进，该值一般当作图标的宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number |  |

**Returns:** `void`

### `setLabelColor`

**Signature:** `setLabelColor (v) → {void}`

设置行label文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | string |  |

**Returns:** `void`

### `setLabelFont`

**Signature:** `setLabelFont (v) → {void}`

设置行label文字字体

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | string |  |

**Returns:** `void`

### `setLabelSelectColor`

**Signature:** `setLabelSelectColor (v) → {void}`

设置行label文字选中颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | string |  |

**Returns:** `void`

### `setLoader`

**Signature:** `setLoader (v) → {void}`

设置延迟加载器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | any |  |

**Returns:** `void`

### `setRootData`

**Signature:** `setRootData (v) → {void}`

指定根节点，默认为空，从DataModel#getRoots()的对象开始展示

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | [ht.Data](ht.Data.md) |  |

**Returns:** `void`

### `setRootVisible`

**Signature:** `setRootVisible (v) → {void}`

设置根节点是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setRowHeight`

**Signature:** `setRowHeight (v) → {void}`

设置行高

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number |  |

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

### `setSortFunc`

**Signature:** `setSortFunc (func) → {void}`

设置排序函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | function |  |

**Returns:** `void`

### `setTranslate`

**Signature:** `setTranslate (x, y, anim) → {void}`

设置垂直平移值(水平平移值无效)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number |  |
| `y` | number |  |
| `anim` | boolean | <optional> |

**Returns:** `void`

### `setTranslateY`

**Signature:** `setTranslateY (v) → {void}`

设置垂直平移值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number | 垂直平移值 |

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

**Signature:** `setWidth (v) → {void}`

设置布局宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number | 宽度值 |

**Returns:** `void`

### `showVBar`

**Signature:** `showVBar () → {void}`

显示垂直滚动条

**Returns:** `void`

### `sm`

**Signature:** `sm () → { ht.SelectionModel }`

获取选中模型，getSelectionModel的缩写

**Returns:** `[ht.SelectionModel](ht.SelectionModel.md)`

### `toggle`

**Signature:** `toggle (data) → {void}`

展开或合并data对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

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

[AnimOption](global.md#AnimOption) | <optional> |

**Returns:** `void`

### `ty`

**Signature:** `ty () → {number}`

获取垂直平移值，没有参数时相当于getTranslateY

**Returns:** `number`

### `ty1`

**Signature:** `ty (value) → {void}`

获取或设置垂直平移值，有参数时相当于setTranslateY

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number | <optional> |

**Returns:** `void`

### `ump`

**Signature:** `ump (listener, scope) → {void}`

删除自身属性变化事件监听器，removePropertyChangeListener的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `validate`

**Signature:** `validate () → {void}`

立刻刷新组件

**Returns:** `void`
