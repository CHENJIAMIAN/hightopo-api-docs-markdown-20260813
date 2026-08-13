# ht.ui.TreeGridView(dataModel)

- URL: https://www.hightopo.com/guide/doc/ht.ui.TreeGridView.html
- Version: v8.1.5
- Kind: api

## Methods

### `a`

**Signature:** `a (name, value) → {any}`

设置 attr 属性, 有两个参数时相当于 setAttr

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `value` | any | <optional> |

**Returns:** `any`

### `acceptDrop`

**Signature:** `acceptDrop (event) → {void}`

接受拖拽数据；可重写此函数，根据拖拽事件加业务判断是否接受拖拽数据

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | Object |  |

**Returns:** `void`

### `addBottomPainter`

**Signature:** `addBottomPainter (painter) → {void}`

增加底层绘制器

开发者可以使用 Canvas 的画笔对象自由绘制任意形状，底层绘制器绘制在组件最下面

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `painter` | Object | 绘制器函数 |

**Returns:** `void`

### `addColumns`

**Signature:** `addColumns (columns) → {void}`

以 json 的方式配置表格中的列(新增)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `columns` | Array.<any> | json 列 |

**Returns:** `void`

### `addPropertyChangeListener`

**Signature:** `addPropertyChangeListener (listener, scope, ahead) → {void}`

增加属性事件变化监听函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | Object |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `addStyleProperty`

**Signature:** `addStyleProperty (property) → {void}`

追加样式属性，将参数属性加入到样式属性列表中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string | 属性名 |

**Returns:** `void`

### `addToDOM`

**Signature:** `addToDOM (dom, rect) → {void}`

将组件加到页面的 DOM 树中；如果没有任何参数，或者只指定第一个参数并且第一个参数为 window，则组件会填满整个浏览器窗口，

并且浏览器窗口大小变化时也会自动刷新组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `dom` | HTMLElement | <optional> |
| `rect` | Object | <optional> |

**Returns:** `void`

### `addTopPainter`

**Signature:** `addTopPainter (painter) → {void}`

增加顶层绘制器

开发者可以使用 Canvas 的画笔对象自由绘制任意形状，顶层绘制器绘制在组件最上面

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `painter` | Object | 绘制器函数 |

**Returns:** `void`

### `addViewListener`

**Signature:** `addViewListener (listener, scope, ahead) → {void}`

增加 View 事件监听器，如 invalidate(无效事件)、beginValidate 等事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | Object |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `adjustTranslateX`

**Signature:** `adjustTranslateX (value) → {number}`

调用 setTranslateX 之前调用此函数确保滚动值是合理范围内，如果滚动值不合理，将会被调整并返回

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number | 调整之前的滚动值 |

**Returns:** `number`

### `adjustTranslateY`

**Signature:** `adjustTranslateY (value) → {number}`

调用 setTranslateY 之前调用此函数确保滚动值是合理范围内，如果滚动值不合理，将会被调整并返回

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number | 调整之前的滚动值 |

**Returns:** `number`

### `beginEdit`

**Signature:** `beginEdit (data, column, editor) → {void}`

开始编辑数据，可以调用这个函数手动启动编辑

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |
| `column` | any | 事件对象或 Column 实例 |
| `editor` | string
\|

function
\|

[ht.ui.editor.Editor](ht.ui.editor.Editor.md) | 编辑器类或类名或实例 |

**Returns:** `void`

### `checkData`

**Signature:** `checkData (data) → {void}`

模拟鼠标点击勾选一个节点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 节点 |

**Returns:** `void`

### `checkDatas`

**Signature:** `checkDatas (datas) → {void}`

模拟鼠标点击勾选一批节点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `datas` | Array.<[ht.Data](ht.Data.md)> | 节点数组 |

**Returns:** `void`

### `checkHitTest`

**Signature:** `checkHitTest (e, data) → {boolean}`

判断在 check 模式下，是否点击中了 check 区域

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | any |  |
| `data` | [ht.Data](ht.Data.md) | <optional> |

**Returns:** `boolean`

### `checkPreferredSize`

**Signature:** `checkPreferredSize (property) → {void}`

检查首选尺寸，在某个属性变化后，是否需要更新

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string | 属性名 |

**Returns:** `void`

### `collapse`

**Signature:** `collapse (data) → {void}`

合并数据元素(如果数据元素有子元素并处于展开状态)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `void`

### `collapseAll`

**Signature:** `collapseAll () → {void}`

合并所有数据元素

**Returns:** `void`

### `containsEvent`

**Signature:** `containsEvent (e) → {boolean}`

判断交互事件对象位置是否在组件区域

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | UIEvent | 事件对象或者坐标点 |

**Returns:** `boolean`

### `createDragImage`

**Signature:** `createDragImage (data, selection) → {any}`

生成拖拽图片

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 开始拖拽的节点 |
| `selection` | [ht.List](ht.List.md) | 开始拖拽时选中的节点列表 |

**Returns:** `any`

### `disableToolTip`

**Signature:** `disableToolTip () → {void}`

禁用工具提示，同 setToolTipEnabled

**Returns:** `void`

### `dm`

**Signature:** `dm (dataModel) → { ht.DataModel }`

获取或设置数据模型，没有参数时相当于 [getDataModel](ht.ui.TreeTableView.md#getDataModel)，有参数时相当于 [setDataModel](ht.ui.TreeTableView.md#setDataModel)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `dataModel` | [ht.DataModel](ht.DataModel.md) | <optional> |

**Returns:** `[ht.DataModel](ht.DataModel.md)`

### `drawBackground`

**Signature:** `drawBackground (background, x, y, width, height, dom) → {void}`

绘制背景

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | <optional> |
| `x` | number | <optional> |
| `y` | number | <optional> |
| `width` | number | <optional> |
| `height` | number | <optional> |
| `dom` | HTMLElement | <optional> |

**Returns:** `void`

### `drawBorder`

**Signature:** `drawBorder (border, x, y, width, height, dom) → {void}`

绘制边框

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `border` | [ht.ui.border.Border](ht.ui.border.Border.md) | <optional> |
| `x` | number | <optional> |
| `y` | number | <optional> |
| `width` | number | <optional> |
| `height` | number | <optional> |
| `dom` | HTMLElement | <optional> |

**Returns:** `void`

### `drawCell`

**Signature:** `drawCell (g, data, selected, column, x, y, width, height) → {void|HTMLElement| ht.ui.View }`

绘制单元格，可重写自定义单元格渲染，如果返回值为 DOM 对象，则使用该 DOM 元素作为渲染器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |
| `selected` | boolean | 数据元素是否选中 |
| `column` | [ht.ui.Column](ht.ui.Column.md) | 列 |
| `x` | number | 左上角 x 坐标 |
| `y` | number | 左上角 y 坐标 |
| `width` | number | 绘制的宽度 |
| `height` | number | 绘制的高度 |

**Returns:** `void`

### `drawCellValue`

**Signature:** `drawCellValue (g, value, column, font, color, x, y, width, height, data, view, align, vAlign) → {void}`

绘制单元格的值内容

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `value` | any | 值 |
| `column` | [ht.ui.Column](ht.ui.Column.md) | 所在列 |
| `font` | string | 字体 |
| `color` | string | 颜色值 |
| `x` | number | 绘制范围 x 坐标 |
| `y` | number | 绘制范围 y 坐标 |
| `width` | number | 绘制范围的宽度 |
| `height` | number | 绘制范围的高度 |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |
| `view` | [ht.ui.View](ht.ui.View.md) | 所在组件 |
| `align` | string | 水平对齐 |
| `vAlign` | string | 垂直对齐 |

**Returns:** `void`

### `drawData`

**Signature:** `drawData (g, data, index, y, h) → {void}`

绘制行

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |
| `index` | number | 行下标 |
| `y` | number | 绘制范围 y 坐标 |
| `h` | number | 绘制范围的高度 |

**Returns:** `void`

### `drawDataColumn`

**Signature:** `drawDataColumn (g, data, index, y, h, fixed) → {void}`

绘制行数据每列内容

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |
| `index` | number | 行下标 |
| `y` | number | 绘制范围 y 坐标 |
| `h` | number | 绘制范围的高度 |
| `fixed` | string | 固定方向 |

**Returns:** `void`

### `drawIcon`

**Signature:** `drawIcon (g, data, x, y, width, height) → {void}`

绘制数据元素的图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |
| `x` | number | 绘制范围 x 坐标 |
| `y` | number | 绘制范围 y 坐标 |
| `width` | number | 绘制范围的宽度 |
| `height` | number | 绘制范围的高度 |

**Returns:** `void`

### `drawLabel`

**Signature:** `drawLabel (g, data, x, y, height) → {void}`

绘制数据元素的文本；注意：label 没有 width 参数限制

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |
| `x` | number | 绘制范围 x 坐标 |
| `y` | number | 绘制范围 y 坐标 |
| `height` | number | 绘制范围的高度 |

**Returns:** `void`

### `drawRowBackground`

**Signature:** `drawRowBackground (drawable, x, y, width, height, data) → {void}`

绘制行背景，默认仅在选中行时填充选中背景以及 hover 时填充 hover 背景，可重写自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | Drawable 对象 |
| `x` | number | 绘制范围 x 坐标 |
| `y` | number | 绘制范围 y 坐标 |
| `width` | number | 绘制范围的宽度 |
| `height` | number | 绘制范围的高度 |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `void`

### `enableToolTip`

**Signature:** `enableToolTip () → {void}`

启用工具提示，同 setToolTipEnabled

**Returns:** `void`

### `endEdit`

**Signature:** `endEdit (setValue) → {void}`

结束编辑数据，可以调用这个函数手动结束编辑

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `setValue` | boolean | 是否将 Editor 中的值同步到模型中，如果为 false，Editor 中的值被丢弃 |

**Returns:** `void`

### `endEditImpl`

**Signature:** `endEditImpl (value, saveValue, data, column) → {void}`

结束编辑数据，可以调用这个函数手动结束编辑，重写此函数可以实现编辑数据验证

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | any | 单元格的值 |
| `saveValue` | boolean | 是否保存值 |
| `data` | [ht.Data](ht.Data.md) | 正在编辑的数据行 |
| `column` | [ht.ui.Column](ht.ui.Column.md) | 正在编辑的数列 |

**Returns:** `void`

### `expand`

**Signature:** `expand (data) → {void}`

展开数据元素(如果数据元素有子元素并且处于合并状态)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `void`

### `expandAll`

**Signature:** `expandAll (data) → {void}`

展开所有数据元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | <optional> |

**Returns:** `void`

### `figureMaxSize`

**Signature:** `figureMaxSize () → {Object}`

计算 maxSize，maxSize 表示组件的最大尺寸，布局器布局时会考虑此尺寸；

**Returns:** `Object`

### `figureMinSize`

**Signature:** `figureMinSize () → {Object}`

计算 minSize，minSize 表示组件的最小尺寸，布局器布局时会考虑此尺寸；

**Returns:** `Object`

### `figurePreferredSize`

**Signature:** `figurePreferredSize () → {Object}`

计算 preferredSize，preferredSize 表示组件自身最合适的尺寸，布局器布局时会考虑此尺寸；

如果自定义组件一般需要重写此函数

**Returns:** `Object`

### `fireViewEvent`

**Signature:** `fireViewEvent (event) → {void}`

派发 View 事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | string
\|

Object | 事件对象；如果是字符串，表示事件类型，函数内自动组装一个事件对象并派发示例：view.fireViewEvent('myevent') 等同于 view.fireViewEvent({kind: 'myevent'}) |

**Returns:** `void`

### `fp`

**Signature:** `fp (property, oldValue, newValue, compareFunc) → {boolean}`

派发属性变化事件，firePropertyChange 的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string |  |
| `oldValue` | any |  |
| `newValue` | any |  |
| `compareFunc` | Object | <optional> |

**Returns:** `boolean`

### `getAllRowDatas`

**Signature:** `getAllRowDatas () → { ht.List }`

获取所有可显示的数据元素集合，该集合已被排序和过滤(与 rowDatas 相比，此属性包含被折叠暂时不显示的数据元素)

**Returns:** `[ht.List](ht.List.md)`

### `getAttr`

**Signature:** `getAttr (name) → {any}`

获取 attr 属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 属性名 |

**Returns:** `any`

### `getAttrObject`

**Signature:** `getAttrObject () → { IndefiniteQuantityConfig }`

获取 attr 属性对象，该属性默认为空，用于存储用户业务信息

**Returns:** `[IndefiniteQuantityConfig](global.md#IndefiniteQuantityConfig)`

### `getBackground`

**Signature:** `getBackground () → {any}`

获取组件的背景，可以是颜色或者图片等

**Returns:** `any`

### `getBackgroundDrawable`

**Signature:** `getBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取组件背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getBodyColor`

**Signature:** `getBodyColor (data) → {string}`

获取数据元素图标的染色，可重写自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `string`

### `getBorder`

**Signature:** `getBorder () → { ht.ui.border.Border }`

获取组件的边框

**Returns:** `[ht.ui.border.Border](ht.ui.border.Border.md)`

### `getBorderBottom`

**Signature:** `getBorderBottom () → {number}`

获取组件边框的底部高度

**Returns:** `number`

### `getBorderColor`

**Signature:** `getBorderColor (data) → {string}`

获取数据元素图标的边框色，可重写自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `string`

### `getBorderLeft`

**Signature:** `getBorderLeft () → {number}`

获取组件边框的左侧宽度

**Returns:** `number`

### `getBorderRadius`

**Signature:** `getBorderRadius () → {number|Array.<number>}`

获取 CSS 边框圆角

**Returns:** `number`

### `getBorderRight`

**Signature:** `getBorderRight () → {number}`

获取组件边框的右侧宽度

**Returns:** `number`

### `getBorderTop`

**Signature:** `getBorderTop () → {number}`

获取组件边框的顶部高度

**Returns:** `number`

### `getBoxShadow`

**Signature:** `getBoxShadow () → {string}`

获取 CSS 阴影值

**Returns:** `string`

### `getCellBackground`

**Signature:** `getCellBackground (data, column, value, selected) → {string}`

获取单元格背景，可重写自定义单元格背景色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据行对象 |
| `column` | [ht.ui.Column](ht.ui.Column.md) | 数据列对象 |
| `value` | any | 单元格的值 |
| `selected` | boolean | 单元格是否被选中 |

**Returns:** `string`

### `getCheckIcon`

**Signature:** `getCheckIcon () → {any}`

获取选中状态的多选图标，可以是颜色或者图片等

**Returns:** `any`

### `getCheckIconDrawable`

**Signature:** `getCheckIconDrawable (data, column) → { ht.ui.drawable.Drawable }`

获取选中状态的多选图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `column` | [ht.ui.Column](ht.ui.Column.md) |  |

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getCheckMode`

**Signature:** `getCheckMode () → {string}`

获取 check 模式

- null：默认值，不启用 check 选择模式

- default：check 模式的默认选择方式，即单击选中或取消选中，只影响当前点击中的数据元素

- children：该 check 模式将同时影响点击中的数据元素及其孩子元素

- descendant：该 check 模式将同时影响点击中的数据元素及其所有子孙元素

- all：该 check 模式将同时影响点击中的数据元素及其所有父辈和子孙元素

**Returns:** `string`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类名

**Returns:** `string`

### `getCollapseIcon`

**Signature:** `getCollapseIcon () → {any}`

获取合并图标，可以是颜色或者图片等

**Returns:** `any`

### `getCollapseIconDrawable`

**Signature:** `getCollapseIconDrawable () → { ht.ui.drawable.Drawable }`

获取合并图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getColorMode`

**Signature:** `getColorMode () → {string}`

获取组件颜色模式

**Returns:** `string`

### `getColspan`

**Signature:** `getColspan (data, column) → {number}`

获取指定单元格共跨几列

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |
| `column` | [ht.ui.Column](ht.ui.Column.md) | 列 |

**Returns:** `number`

### `getColumnAt`

**Signature:** `getColumnAt (e) → { ht.ui.Column }`

获取交互事件所在的列

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | MouseEvent
\|

TouchEvent | 鼠标或 Touch 事件 |

**Returns:** `[ht.ui.Column](ht.ui.Column.md)`

### `getColumnIndex`

**Signature:** `getColumnIndex (column) → {number}`

获取指定列的下标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `column` | [ht.ui.Column](ht.ui.Column.md) | 列 |

**Returns:** `number`

### `getColumnLineColor`

**Signature:** `getColumnLineColor () → {string}`

获取列线颜色

**Returns:** `string`

### `getColumnModel`

**Signature:** `getColumnModel () → { ht.DataModel }`

获取列模型，列模型用于存储 Column 列对象信息

**Returns:** `[ht.DataModel](ht.DataModel.md)`

### `getColumnPaddingLeft`

**Signature:** `getColumnPaddingLeft () → {number}`

获取列左侧内边距

**Returns:** `number`

### `getColumnPaddingRight`

**Signature:** `getColumnPaddingRight () → {number}`

判断列右侧内边距

**Returns:** `number`

### `getContentBottom`

**Signature:** `getContentBottom () → {number}`

获取内容底部距离，即底部边框高度加底部内边距高度

**Returns:** `number`

### `getContentDiv`

**Signature:** `getContentDiv () → {HTMLElement}`

获取内容 div；对于普通组件，contentDiv 里放置了 canvas 画布；对于容器组件，contentDiv 里除了画布，还有所有的子组件

**Returns:** `HTMLElement`

### `getContentHeight`

**Signature:** `getContentHeight () → {number}`

获取内容高度，即组件高度减去边框高度和上下内边距高度

**Returns:** `number`

### `getContentLeft`

**Signature:** `getContentLeft () → {number}`

获取内容左侧距离，即左侧边框宽度加左侧内边距宽度

**Returns:** `number`

### `getContentPoint`

**Signature:** `getContentPoint (event) → {Object}`

获取内容坐标点；此坐标与内边距和边框无关，是从内容区域左上角开始计算

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any | 交互事件对象(如鼠标事件对象) |

**Returns:** `Object`

### `getContentRight`

**Signature:** `getContentRight () → {number}`

获取内容右侧距离，即右侧边框宽度加右侧内边距宽度

**Returns:** `number`

### `getContentTop`

**Signature:** `getContentTop () → {number}`

获取内容顶部距离，即顶部边框高度加顶部内边距高度

**Returns:** `number`

### `getContentWidth`

**Signature:** `getContentWidth () → {number}`

获取内容宽度，即组件宽度减去边框宽度和左右内边距宽度

**Returns:** `number`

### `getContextMenu`

**Signature:** `getContextMenu () → { ht.ui.ContextMenu }`

获取绑定的右键菜单

**Returns:** `[ht.ui.ContextMenu](ht.ui.ContextMenu.md)`

### `getCurrentLabelColor`

**Signature:** `getCurrentLabelColor (data) → {string}`

获取数据元素的文本颜色，默认实现根据选中状态返回 labelColor 或 hoverLabelColor 或 selectLabelColor，可重写自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `string`

### `getCurrentSortFunc`

**Signature:** `getCurrentSortFunc () → {Object}`

默认返回 sortFunc 函数，当 sortColumn 不为空时将返回其对应的排序函数

**Returns:** `Object`

### `getCursor`

**Signature:** `getCursor () → {string}`

获取鼠标样式(CSS 格式)

**Returns:** `string`

### `getDataAt`

**Signature:** `getDataAt (pointOrEvent) → { ht.Data }`

传入逻辑坐标点或者交互事件对象，返回坐标下的数据元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pointOrEvent` | MouseEvent
\|

TouchEvent
\|

Object | 逻辑坐标点或交互事件对象(如鼠标事件对象) |

**Returns:** `[ht.Data](ht.Data.md)`

### `getDataModel`

**Signature:** `getDataModel () → { ht.DataModel }`

获取绑定的数据模型

**Returns:** `[ht.DataModel](ht.DataModel.md)`

### `getDisabledBackground`

**Signature:** `getDisabledBackground () → {any}`

组件被禁用时，遮罩的背景；这个值被设置到遮罩 div 的 background 样式上，因此可以使用所有 CSS 支持的 background 类型

**Returns:** `any`

### `getDOMProperties`

**Signature:** `getDOMProperties () → {any}`

获取 DOM 属性映射表，格式为：{'width': true ...}；这些属性发生变化才会更新 DOM 结构，否则只需要绘制内容即可

**Returns:** `any`

### `getDropLineColor`

**Signature:** `getDropLineColor () → {string}`

获取拖拽提示线颜色

**Returns:** `string`

### `getEditor`

**Signature:** `getEditor () → { ht.ui.editor.Editor }`

获取编辑器

**Returns:** `[ht.ui.editor.Editor](ht.ui.editor.Editor.md)`

### `getEditorClass`

**Signature:** `getEditorClass (data) → {string|function}`

获取编辑器，可重写根据不同的数据元素返回不同的编辑器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | <optional> |

**Returns:** `string`

### `getEditorValidator`

**Signature:** `getEditorValidator () → {function}`

获取编辑器验证函数

**Returns:** `function`

### `getEditorViewProperties`

**Signature:** `getEditorViewProperties (data, column) → {void}`

获取编辑组件的属性，默认返回 column.s('editorViewProperties')

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |
| `column` | [ht.ui.Column](ht.ui.Column.md) | 列 |

**Returns:** `void`

### `getEmptyDatasIcon`

**Signature:** `getEmptyDatasIcon () → {any}`

获取无数据图标

**Returns:** `any`

### `getEndRowIndex`

**Signature:** `getEndRowIndex () → {number}`

获取当前可见区域的结束行索引

**Returns:** `number`

### `getErrorMessage`

**Signature:** `getErrorMessage () → {string}`

获取错误信息

**Returns:** `string`

### `getExpandIcon`

**Signature:** `getExpandIcon () → {any}`

获取展开图标，可以是颜色或者图片等

**Returns:** `any`

### `getExpandIconDrawable`

**Signature:** `getExpandIconDrawable () → { ht.ui.drawable.Drawable }`

获取展开图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getFixedBackground`

**Signature:** `getFixedBackground () → {any}`

获取固定列背景；可以是颜色或者图片等

**Returns:** `any`

### `getFixedBackgroundDrawable`

**Signature:** `getFixedBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取固定列背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getFixedShadow`

**Signature:** `getFixedShadow () → {string}`

获取锁定列的阴影颜色

**Returns:** `string`

### `getFocusCell`

**Signature:** `getFocusCell () → {Array.<any>}`

获取处于 focus 状态的单元格

**Returns:** `Array.<any>`

### `getFocusData`

**Signature:** `getFocusData () → { ht.Data }`

在 check 模式下，点击一个数据元素使其背景变化但并不选中它，此时它处于 focus 状态

此函数获取 focus 状态数据元素

**Returns:** `[ht.Data](ht.Data.md)`

### `getFocusIconTint`

**Signature:** `getFocusIconTint () → {string}`

获取 check 模式下，点击行的图标染色

**Returns:** `string`

### `getFocusRowBackground`

**Signature:** `getFocusRowBackground () → {any}`

获取 check 模式下，点击行的背景；可以是颜色或者图片等

**Returns:** `any`

### `getFocusRowBackgroundDrawable`

**Signature:** `getFocusRowBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取 check 模式下，点击行背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getFont`

**Signature:** `getFont () → {string}`

获取单元格文字的字体

**Returns:** `string`

### `getFontSize`

**Signature:** `getFontSize () → {string}`

获取单元格文字的字体尺寸

**Returns:** `string`

### `getFormDataName`

**Signature:** `getFormDataName () → {string}`

获取组件在表单中的名称

**Returns:** `string`

### `getFormDataProperties`

**Signature:** `getFormDataProperties () → { IndefiniteQuantityConfig }`

获取影响表单值的属性映射表；这些属性发生变化会使表单工具重新从此组件取值

**Returns:** `[IndefiniteQuantityConfig](global.md#IndefiniteQuantityConfig)`

### `getFormDataValue`

**Signature:** `getFormDataValue () → {any}`

获取组件在表单中的值

**Returns:** `any`

### `getHeight`

**Signature:** `getHeight () → {number}`

获取组件的高度

**Returns:** `number`

### `getHoverCellBackground`

**Signature:** `getHoverCellBackground () → {string}`

获取 hover 状态下单元格的背景颜色

**Returns:** `string`

### `getHoverCollapseIcon`

**Signature:** `getHoverCollapseIcon () → {any}`

获取 hover 状态的合并图标，可以是颜色或者图片等

**Returns:** `any`

### `getHoverCollapseIconDrawable`

**Signature:** `getHoverCollapseIconDrawable () → { ht.ui.drawable.Drawable }`

获取 hover 状态的合并图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getHoverData`

**Signature:** `getHoverData () → { ht.Data }`

获取 hover 状态的数据元素

**Returns:** `[ht.Data](ht.Data.md)`

### `getHoverExpandIcon`

**Signature:** `getHoverExpandIcon () → {any}`

获取 hover 状态的展开图标，可以是颜色或者图片等

**Returns:** `any`

### `getHoverExpandIconDrawable`

**Signature:** `getHoverExpandIconDrawable () → { ht.ui.drawable.Drawable }`

获取 hover 状态的展开图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getHoverIconTint`

**Signature:** `getHoverIconTint () → {string}`

获取 hover 状态行数据图标染色

**Returns:** `string`

### `getHoverLabelColor`

**Signature:** `getHoverLabelColor () → {string}`

获取 hover 状态下文本的颜色

**Returns:** `string`

### `getHoverRowBackground`

**Signature:** `getHoverRowBackground () → {any}`

获取 hover 状态下的行背景；可以是颜色或者图片等

**Returns:** `any`

### `getHoverRowBackgroundDrawable`

**Signature:** `getHoverRowBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取 hover 状态下行选中背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getIcon`

**Signature:** `getIcon (data) → {any}`

获取数据元素对应的图标，默认返回 data.getIcon()，可重写自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `any`

### `getIconGap`

**Signature:** `getIconGap () → {number}`

返回图标之间的距离

**Returns:** `number`

### `getIconHeight`

**Signature:** `getIconHeight () → {number}`

返回数据元素的图标高度

**Returns:** `number`

### `getIconTint`

**Signature:** `getIconTint () → {string}`

获取行数据图标染色

**Returns:** `string`

### `getIconWidth`

**Signature:** `getIconWidth () → {number}`

返回数据元素的图标宽度

**Returns:** `number`

### `getId`

**Signature:** `getId () → {any}`

获取唯一标识，根据标识可快速查找到组件

**Returns:** `any`

### `getIndent`

**Signature:** `getIndent () → {number}`

返回不同层次之间的缩进值

**Returns:** `number`

### `getIndeterminateIcon`

**Signature:** `getIndeterminateIcon () → {any}`

获取半选中状态的图标，可以是颜色或者图片等

**Returns:** `any`

### `getIndeterminateIconDrawable`

**Signature:** `getIndeterminateIconDrawable () → { ht.ui.drawable.Drawable }`

获取半选中状态的图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getInteractorClasses`

**Signature:** `getInteractorClasses () → {Array.<string>}`

获取交互器类名数组

**Returns:** `Array.<string>`

### `getLabel`

**Signature:** `getLabel (data) → {string}`

获取数据元素显示的文本，默认返回 data.toLabel()，可重写自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `string`

### `getLabelColor`

**Signature:** `getLabelColor () → {string}`

获取数据元素的文本颜色

**Returns:** `string`

### `getLabelFont`

**Signature:** `getLabelFont () → {string}`

获取数据元素的文本字体，可重写自定义

**Returns:** `string`

### `getLayoutParams`

**Signature:** `getLayoutParams (key) → {any}`

获取布局参数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `key` | string | <optional> |

**Returns:** `any`

### `getLevel`

**Signature:** `getLevel (data) → {number}`

获取数据元素的缩减层次，一般结合 indent 参数用于绘制

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `number`

### `getListDatas`

**Signature:** `getListDatas () → {Array.<any>}`

获取当前排序下，行数据集合

**Returns:** `Array.<any>`

### `getLoader`

**Signature:** `getLoader () → {Object}`

获取延迟加载器

**Returns:** `Object`

### `getMargin`

**Signature:** `getMargin () → {number|Array.<number>}`

获取组件外边距，如果是数字，说明四边使用相同的外边距；如果是数组，则格式为：[上边距, 右边距, 下边距, 左边距]

**Returns:** `number`

### `getMarginBottom`

**Signature:** `getMarginBottom () → {number}`

获取组件底部外边距高度

**Returns:** `number`

### `getMarginRight`

**Signature:** `getMarginRight () → {number}`

获取组件右侧外边距宽度

**Returns:** `number`

### `getMarginTop`

**Signature:** `getMarginTop () → {number}`

获取组件顶部外边距高度

**Returns:** `number`

### `getMarignLeft`

**Signature:** `getMarignLeft () → {number}`

获取组件左侧外边距宽度

**Returns:** `number`

### `getMatchedStyles`

**Signature:** `getMatchedStyles () → {any}`

获取组件匹配到的样式

**Returns:** `any`

### `getMaxSize`

**Signature:** `getMaxSize () → {Object}`

获取组件最大尺寸

**Returns:** `Object`

### `getMaxSize1`

**Signature:** `getMaxSize () → {Object}`

获取 maxSize，maxSize 表示组件自身最合适的尺寸；

如果用户没有设置，则调用 figureMaxSize 计算

**Returns:** `Object`

### `getMaxSizeProperties`

**Signature:** `getMaxSizeProperties () → {any}`

获取 maxSize 属性映射表，格式为：{'border': true ...}；这些属性变化会重新计算 maxSize

**Returns:** `any`

### `getMinSize`

**Signature:** `getMinSize () → {Object}`

获取组件最小尺寸

**Returns:** `Object`

### `getMinSize1`

**Signature:** `getMinSize () → {Object}`

获取 minSize，minSize 表示组件的最小尺寸；

如果用户没有设置，则调用 figureMinSize 计算

**Returns:** `Object`

### `getMinSizeProperties`

**Signature:** `getMinSizeProperties () → {any}`

获取 minSize 属性映射表，格式为：{'border': true ...}；这些属性变化会重新计算 minSize

**Returns:** `any`

### `getPadding`

**Signature:** `getPadding () → {number|Array.<number>}`

获取组件内边距，如果是数字，说明四边使用相同的内边距；如果是数组，则格式为：[上边距, 右边距, 下边距, 左边距]

**Returns:** `number`

### `getPaddingBottom`

**Signature:** `getPaddingBottom () → {number}`

获取组件底部内边距高度

**Returns:** `number`

### `getPaddingLeft`

**Signature:** `getPaddingLeft () → {number}`

获取组件左侧内边距宽度

**Returns:** `number`

### `getPaddingRight`

**Signature:** `getPaddingRight () → {number}`

获取组件右侧内边距宽度

**Returns:** `number`

### `getPaddingTop`

**Signature:** `getPaddingTop () → {number}`

获取组件顶部内边距高度

**Returns:** `number`

### `getParent`

**Signature:** `getParent () → { ht.ui.ViewGroup }`

获取父容器

**Returns:** `[ht.ui.ViewGroup](ht.ui.ViewGroup.md)`

### `getPopover`

**Signature:** `getPopover () → { ht.ui.Popover }`

获取弹框组件

**Returns:** `[ht.ui.Popover](ht.ui.Popover.md)`

### `getPopoverPlacements`

**Signature:** `getPopoverPlacements () → {Array.<string>}`

获取弹框组件的弹出位置

**Returns:** `Array.<string>`

### `getPopoverTrigger`

**Signature:** `getPopoverTrigger () → {string}`

获取弹框触发器

**Returns:** `string`

### `getPreferredSize`

**Signature:** `getPreferredSize () → {Object}`

获取 preferredSize，preferredSize 表示组件自身最合适的尺寸，布局器布局时会考虑此尺寸；

如果用户没有设置，则调用 figurePreferredSize 计算

**Returns:** `Object`

### `getPreferredSizeProperties`

**Signature:** `getPreferredSizeProperties () → {any}`

获取 preferredSize 属性映射表，格式为：{'border': true ...}；这些属性变化会重新计算 preferredSize

**Returns:** `any`

### `getPreferredSizeRowCountLimit`

**Signature:** `getPreferredSizeRowCountLimit () → {number}`

获取计算 preferredSize 时要限制的数据行数

**Returns:** `number`

### `getPropertyValue`

**Signature:** `getPropertyValue (name) → {any}`

取组件的某个属性的原始值；

不要直接去取私有变量，例如 padding，不要直接取 _padding 私有变量，而是应该使用此函数取值；

此函数取值顺序：

先取 _padding 私有变量

如果为 undefind，再去取样式表中取值

如果为 undefied，再取 __padding 私有变量

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 属性名 |

**Returns:** `any`

### `getRadioOffIcon`

**Signature:** `getRadioOffIcon () → {any}`

获取非选中状态的单选图标，可以是颜色或者图片等

**Returns:** `any`

### `getRadioOffIconDrawable`

**Signature:** `getRadioOffIconDrawable () → { ht.ui.drawable.Drawable }`

获取非选中状态的单选图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getRadioOnIcon`

**Signature:** `getRadioOnIcon () → {any}`

获取选中状态的单选图标，可以是颜色或者图片等

**Returns:** `any`

### `getRadioOnIconDrawable`

**Signature:** `getRadioOnIconDrawable () → { ht.ui.drawable.Drawable }`

获取选中状态的单选图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getRootCanvas`

**Signature:** `getRootCanvas () → {HTMLCanvasElement}`

获取根 Canvas，这个 Canvas 用来绘制背景、边框、内容等

**Returns:** `HTMLCanvasElement`

### `getRootContext`

**Signature:** `getRootContext (dom, ignoreCache) → {CanvasRenderingContext2D}`

获取默认的 canvas 画布的画笔对象，或者获取参数 DOM 对象的画笔；

此函数在绘制背景、边框和自定义组件的情况下经常使用

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `dom` | HTMLElement | <optional> |
| `ignoreCache` | boolean | <optional> |

**Returns:** `CanvasRenderingContext2D`

### `getRootData`

**Signature:** `getRootData () → { ht.Data }`

获取根节点，默认为空，从DataModel#getRoots() 的对象开始展示

**Returns:** `[ht.Data](ht.Data.md)`

### `getRowBackground`

**Signature:** `getRowBackground () → {any}`

获取行背景；可以是颜色或者图片等

**Returns:** `any`

### `getRowBackgroundDrawable`

**Signature:** `getRowBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取行背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getRowDatas`

**Signature:** `getRowDatas () → { ht.List }`

获取当前显示的数据元素集合，该集合已被排序和过滤

**Returns:** `[ht.List](ht.List.md)`

### `getRowHeight`

**Signature:** `getRowHeight () → {number}`

获取行高

**Returns:** `number`

### `getRowHeightFunc`

**Signature:** `getRowHeightFunc () → {Object}`

获取行高函数，函数内可以根据不同的数据元素返回不同的高度值

**Returns:** `Object`

### `getRowIndex`

**Signature:** `getRowIndex (data) → {number}`

获取数据元素的索引

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `number`

### `getRowLineColor`

**Signature:** `getRowLineColor () → {string}`

获取行线颜色

**Returns:** `string`

### `getRowLineSize`

**Signature:** `getRowLineSize () → {number}`

获取行线尺寸

**Returns:** `number`

### `getRowSize`

**Signature:** `getRowSize () → {number}`

返回总行数

**Returns:** `number`

### `getRowspan`

**Signature:** `getRowspan (data, column) → {number}`

获取指定单元格共跨几行

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |
| `column` | [ht.ui.Column](ht.ui.Column.md) | 列 |

**Returns:** `number`

### `getScrollBarActiveSize`

**Signature:** `getScrollBarActiveSize () → {number}`

获取滚动条感应区域的大小

**Returns:** `number`

### `getScrollBarColor`

**Signature:** `getScrollBarColor () → {string}`

获取滚动条颜色

**Returns:** `string`

### `getScrollBarMinLength`

**Signature:** `getScrollBarMinLength () → {number}`

获取滚动条最小长度

**Returns:** `number`

### `getScrollBarMode`

**Signature:** `getScrollBarMode () → {string}`

获取滚动条模式，支持 'on'|'off'|'auto'

**Returns:** `string`

### `getScrollBarSize`

**Signature:** `getScrollBarSize () → {number}`

获取滚动条大小(横向滚动条的高度，纵向滚动条的宽度)

**Returns:** `number`

### `getScrollBarTimeout`

**Signature:** `getScrollBarTimeout () → {number}`

获取滚动条显示时间，超过时间后滚动条将隐藏

**Returns:** `number`

### `getScrollRect`

**Signature:** `getScrollRect () → {Object}`

获取滚动范围，即内容区域

**Returns:** `Object`

### `getSelectableFunc`

**Signature:** `getSelectableFunc () → {Object}`

获取选择过滤器函数

**Returns:** `Object`

### `getSelectCellBackground`

**Signature:** `getSelectCellBackground () → {string}`

获取选中单元格的背景颜色

**Returns:** `string`

### `getSelectCellBorderColor`

**Signature:** `getSelectCellBorderColor () → {string}`

获取选中单元格的边框颜色

**Returns:** `string`

### `getSelectCells`

**Signature:** `getSelectCells () → {Array.<any>}`

获选选中的单元格

**Returns:** `Array.<any>`

### `getSelectCollapseIcon`

**Signature:** `getSelectCollapseIcon () → {any}`

获取 select 状态的合并图标，可以是颜色或者图片等

**Returns:** `any`

### `getSelectCollapseIconDrawable`

**Signature:** `getSelectCollapseIconDrawable () → { ht.ui.drawable.Drawable }`

获取 select 状态的合并图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getSelectDataColumns`

**Signature:** `getSelectDataColumns () → {Array.<any>}`

获取选中的单元格

**Returns:** `Array.<any>`

### `getSelectExpandIcon`

**Signature:** `getSelectExpandIcon () → {any}`

获取 select 状态的展开图标，可以是颜色或者图片等

**Returns:** `any`

### `getSelectExpandIconDrawable`

**Signature:** `getSelectExpandIconDrawable () → { ht.ui.drawable.Drawable }`

获取 select 状态的展开图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getSelectIconTint`

**Signature:** `getSelectIconTint () → {string}`

获取选中行数据图标染色

**Returns:** `string`

### `getSelectionModel`

**Signature:** `getSelectionModel () → { ht.SelectionModel }`

获取选中模型

**Returns:** `[ht.SelectionModel](ht.SelectionModel.md)`

### `getSelectLabelColor`

**Signature:** `getSelectLabelColor () → {string}`

获取选中状态下文本的颜色

**Returns:** `string`

### `getSelectRowBackground`

**Signature:** `getSelectRowBackground () → {any}`

获取行选中背景；可以是颜色或者图片等

**Returns:** `any`

### `getSelectRowBackgroundDrawable`

**Signature:** `getSelectRowBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取行选中背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getSortColumn`

**Signature:** `getSortColumn () → { ht.ui.Column }`

获取当前排序列

**Returns:** `[ht.ui.Column](ht.ui.Column.md)`

### `getSortFunc`

**Signature:** `getSortFunc () → {Object}`

获取排序函数

**Returns:** `Object`

### `getSortMode`

**Signature:** `getSortMode () → {string}`

获取排序方式

- none: 不允许排序

- bistate: 点击表头时正序和倒序两种方式之间切换

- tristate: 点击表头时正序、倒序、不排序三种方式之间切换

**Returns:** `string`

### `getStartRowIndex`

**Signature:** `getStartRowIndex () → {number}`

获取当前可见区域的起始行索引

**Returns:** `number`

### `getStripeRowBackground`

**Signature:** `getStripeRowBackground () → {any}`

获取斑马线式行背景；可以是颜色或者图片等

**Returns:** `any`

### `getStripeRowBackgroundDrawable`

**Signature:** `getStripeRowBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取斑马线式行背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getStripeRowIconTint`

**Signature:** `getStripeRowIconTint () → {string}`

获取斑马线样式行数据图标染色

**Returns:** `string`

### `getStyle`

**Signature:** `getStyle () → {string}`

获取组件的样式名；如果有多个样式名，以空格分开，如：'header title'；注意此样式是指 HT 的样式，而非 CSS 样式

**Returns:** `string`

### `getStyleProperties`

**Signature:** `getStyleProperties () → {any}`

获取样式属性映射表，格式为：{'padding': true, 'border': true ...}

**Returns:** `any`

### `getStyleValue`

**Signature:** `getStyleValue (property) → {any}`

获取样式属性对应的样式值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string | 属性名 |

**Returns:** `any`

### `getToolTip`

**Signature:** `getToolTip (e) → {string}`

获取工具提示文本内容，默认取出鼠标下的数据元素 data，然后返回 data.getToolTip()

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | any | 事件对象 |

**Returns:** `string`

### `getToolTipPlacements`

**Signature:** `getToolTipPlacements () → {Array.<string>}`

获取提示工具可显示位置

**Returns:** `Array.<string>`

### `getTranslateX`

**Signature:** `getTranslateX () → {number}`

获取水平滚动值

**Returns:** `number`

### `getTranslateY`

**Signature:** `getTranslateY () → {number}`

获取垂直滚动值

**Returns:** `number`

### `getTreeColumn`

**Signature:** `getTreeColumn () → { ht.ui.Column }`

返回树表组件默认插入的树列，该列显示树层次结构

**Returns:** `[ht.ui.Column](ht.ui.Column.md)`

### `getUITheme`

**Signature:** `getUITheme () → { IndefiniteQuantityConfig }`

获取组件主题配置

**Returns:** `[IndefiniteQuantityConfig](global.md#IndefiniteQuantityConfig)`

### `getUncheckIcon`

**Signature:** `getUncheckIcon () → {any}`

获取非选中状态的多选图标，可以是颜色或者图片等

**Returns:** `any`

### `getUncheckIconDrawable`

**Signature:** `getUncheckIconDrawable (data, column) → { ht.ui.drawable.Drawable }`

获取非选中状态的多选图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `column` | [ht.ui.Column](ht.ui.Column.md) |  |

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getView`

**Signature:** `getView () → {HTMLElement}`

获取组件最根层的 div

**Returns:** `HTMLElement`

### `getViewPoint`

**Signature:** `getViewPoint (event) → {Object}`

获取组件坐标点；从组件的左上角开始计算

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any | 交互事件对象(如鼠标事件对象) |

**Returns:** `Object`

### `getViewRect`

**Signature:** `getViewRect () → {Object}`

获取视窗范围，即可视区域

**Returns:** `Object`

### `getVisibleFunc`

**Signature:** `getVisibleFunc () → {Object}`

获取可见过滤器函数

**Returns:** `Object`

### `getWidth`

**Signature:** `getWidth () → {number}`

获取组件的宽度

**Returns:** `number`

### `getX`

**Signature:** `getX () → {number}`

获取组件的 x 坐标

**Returns:** `number`

### `getY`

**Signature:** `getY () → {number}`

获取组件的 y 坐标

**Returns:** `number`

### `getZIndex`

**Signature:** `getZIndex () → {number}`

获取组件的堆叠顺序

**Returns:** `number`

### `getZoom`

**Signature:** `getZoom () → {number}`

获取缩放值

**Returns:** `number`

### `getZoomAnchor`

**Signature:** `getZoomAnchor () → {Array.<number>}`

获取缩放锚点

**Returns:** `Array.<number>`

### `handleDrop`

**Signature:** `handleDrop (dragEvent, datas, refType, refData) → {void}`

处理拖拽数据

如果数据来自自身，则调整节点顺序

如果数据来自其它列表了类组件，则将节点移动到本组件中（其它列表中删除）

如果来自其它类型的组件，需要重写此函数处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `dragEvent` | Object |  |
| `datas` | [ht.Data](ht.Data.md)
\|

Array.<[ht.Data](ht.Data.md)> | 节点列表或拖拽数据 |
| `refType` | "append"
\|

"up"
\|

"parent"
\|

"down" | 拖拽目标相对在 refData 的位置(up、down、append)，一般无需关心此参数 |
| `refData` | [ht.Data](ht.Data.md) | 拖拽目标相对定位的节点，一般无需关心此参数 |

**Returns:** `void`

### `handleSelect`

**Signature:** `handleSelect (e, data) → {void}`

当用户点击鼠标时，会调用此函数将数据行选中；可重写此函数实现选中过滤功能，比如点击在某些区域不要选中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | MouseEvent
\|

TouchEvent | 鼠标事件对象 |
| `data` | [ht.Data](ht.Data.md) | 要选中的数据行 |

**Returns:** `void`

### `hasContentCanvas`

**Signature:** `hasContentCanvas () → {boolean}`

判断组件是否有私有 canvas

**Returns:** `boolean`

### `hasFocus`

**Signature:** `hasFocus () → {boolean}`

判断焦点是否在组件上

**Returns:** `boolean`

### `hidePopover`

**Signature:** `hidePopover () → {void}`

隐藏弹框组件

**Returns:** `void`

### `hideToolTip`

**Signature:** `hideToolTip () → {void}`

隐藏 toolTip

**Returns:** `void`

### `initView`

**Signature:** `initView (canvas) → {void}`

初始化组件的 DOM 结构

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `canvas` | boolean | <optional> |

**Returns:** `void`

### `invalidate`

**Signature:** `invalidate (forceLayoutChildren) → {void}`

使组件无效化

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `forceLayoutChildren` | boolean | <optional> |

**Returns:** `void`

### `invalidateDOM`

**Signature:** `invalidateDOM () → {void}`

设置重新布局 DOM 标记并调用 invalidate, 组件下次刷新时会强制更新 DOM

**Returns:** `void`

### `invalidateModel`

**Signature:** `invalidateModel () → {void}`

无效模型，下次刷新时会重新构建 rowDatas

**Returns:** `void`

### `isAutoMakeVisible`

**Signature:** `isAutoMakeVisible () → {boolean}`

选中数据元素时，是否自动平移组件以确保该元素出现在可见区域内

**Returns:** `boolean`

### `isBatchEditable`

**Signature:** `isBatchEditable () → {boolean}`

是否启用批量编辑

**Returns:** `boolean`

### `isCellSelectEnabled`

**Signature:** `isCellSelectEnabled () → {boolean}`

是否启用单元格选中

**Returns:** `boolean`

### `isChildrenSortable`

**Signature:** `isChildrenSortable (parent) → {boolean}`

判断是否允许对数据元素的子元素排序，默认返回 true，可重写屏蔽孩子排序

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `parent` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `boolean`

### `isClipLastRowLine`

**Signature:** `isClipLastRowLine () → {boolean}`

判断是否不显示最后一行行线

**Returns:** `boolean`

### `isCloseToHScrollBar`

**Signature:** `isCloseToHScrollBar (e) → {void}`

事件的坐标是否接近水平滚动条(接近的范围由 scrollBarActiveSize 决定)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | [ht.Data](ht.Data.md) | 鼠标或 Touch 事件对象 |

**Returns:** `void`

### `isCloseToVScrollBar`

**Signature:** `isCloseToVScrollBar (e) → {void}`

事件的坐标是否接近垂直滚动条(接近的范围由 scrollBarActiveSize 决定)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | [ht.Data](ht.Data.md) | 鼠标或 Touch 事件对象 |

**Returns:** `void`

### `isColumnLineVisible`

**Signature:** `isColumnLineVisible () → {boolean}`

判断列线是否可见

**Returns:** `boolean`

### `isDataEditable`

**Signature:** `isDataEditable (e, data) → {boolean}`

判断数据元素是否可编辑

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | any |  |
| `data` | [ht.Data](ht.Data.md) | <optional> |

**Returns:** `boolean`

### `isDescendantOf`

**Signature:** `isDescendantOf (viewGroup) → {boolean}`

判断当前组件是否是参数容器的子孙组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `viewGroup` | [ht.ui.ViewGroup](ht.ui.ViewGroup.md) | 容器 |

**Returns:** `boolean`

### `isDisabled`

**Signature:** `isDisabled () → {boolean}`

组件是否被禁用

**Returns:** `boolean`

### `isDragEnabled`

**Signature:** `isDragEnabled () → {boolean}`

是否启用拖拽

**Returns:** `boolean`

### `isDropEnabled`

**Signature:** `isDropEnabled () → {boolean}`

是否接受拖拽

**Returns:** `boolean`

### `isDroppable`

**Signature:** `isDroppable (datas, refType, refData) → {boolean}`

判断当前拖放是否被接受

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `datas` | Array.<[ht.Data](ht.Data.md)> | 节点列表或拖拽数据 |
| `refType` | "append"
\|

"up"
\|

"parent"
\|

"down" | 拖拽目标相对在 refData 的位置(up、down、parent、append) |
| `refData` | [ht.Data](ht.Data.md) | 拖拽目标相对定位的节点 |

**Returns:** `boolean`

### `isEditing`

**Signature:** `isEditing () → {boolean}`

是否正在编辑数据

**Returns:** `boolean`

### `isEmptyDatasIconVisible`

**Signature:** `isEmptyDatasIconVisible () → {boolean}`

判断无数据图标是否可见

**Returns:** `boolean`

### `isExpanded`

**Signature:** `isExpanded (data) → {boolean}`

判断数据元素是否展开

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `boolean`

### `isFixedShadowVisible`

**Signature:** `isFixedShadowVisible (scrollBarIndent, translateX) → {void}`

锁定列的阴影是否可见，可重写实现自定义的阴影是否可见逻辑

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `scrollBarIndent` | number | 滚动条缩进 |
| `translateX` | number | 水平滚动值 |

**Returns:** `void`

### `isFloatLayout`

**Signature:** `isFloatLayout () → {boolean}`

获取组件是否浮动布局

**Returns:** `boolean`

### `isFocusable`

**Signature:** `isFocusable () → {boolean}`

组件是否可以获取焦点

**Returns:** `boolean`

### `isHScrollable`

**Signature:** `isHScrollable () → {boolean}`

判断组件是否可以水平滚动(即 scrollRect.width > viewRect.width)

**Returns:** `boolean`

### `isIndeterminateSelected`

**Signature:** `isIndeterminateSelected (data) → {boolean}`

判断数据元素是否处于半选中状态

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `boolean`

### `isInDOM`

**Signature:** `isInDOM () → {boolean}`

判断组件是否在 DOM 树中

**Returns:** `boolean`

### `isLoading`

**Signature:** `isLoading () → {boolean}`

判断组件是否处于 loading 状态

**Returns:** `boolean`

### `isMaxSizeSet`

**Signature:** `isMaxSizeSet () → {boolean}`

判断 maxSize 是否被设置(如果为 true, 组件不再调用 figureMaxSize 自动计算)

**Returns:** `boolean`

### `isMemoryValidate`

**Signature:** `isMemoryValidate () → {boolean}`

判断组件不在 dom 中时，属性变化后是否刷新组件

**Returns:** `boolean`

### `isMinSizeSet`

**Signature:** `isMinSizeSet () → {boolean}`

判断 minSize 是否被设置(如果为 true, 组件不再调用 figureMinSize 自动计算)

**Returns:** `boolean`

### `isPannable`

**Signature:** `isPannable () → {boolean}`

是否允许拖拽平移

**Returns:** `boolean`

### `isPreferredSizeSet`

**Signature:** `isPreferredSizeSet () → {boolean}`

判断 preferredSize 是否被设置(如果为 true, 组件不再调用 figurePreferredSize 自动计算)

**Returns:** `boolean`

### `isRedrawOnFocus`

**Signature:** `isRedrawOnFocus () → {boolean}`

判断组件获取或失去焦点时，是否重绘自身

**Returns:** `boolean`

### `isRootVisible`

**Signature:** `isRootVisible () → {boolean}`

判断根节点是否可见

**Returns:** `boolean`

### `isRowLineVisible`

**Signature:** `isRowLineVisible () → {boolean}`

判断行线是否可见，默认为 true

**Returns:** `boolean`

### `isSelectable`

**Signature:** `isSelectable (data) → {boolean}`

判断数据元素是否可被选中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `boolean`

### `isSelected`

**Signature:** `isSelected (data) → {boolean}`

判断数据元素是否被选中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `boolean`

### `isSelectedById`

**Signature:** `isSelectedById (id) → {boolean}`

根据 id 判断数据元素是否被选中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string
\|

number | 数据元素 id |

**Returns:** `boolean`

### `isSelectionModelShared`

**Signature:** `isSelectionModelShared () → {boolean}`

当前组件是否共享选中模型

**Returns:** `boolean`

### `isSelfViewEvent`

**Signature:** `isSelfViewEvent (event) → {boolean}`

判断鼠标事件是否发生在组件自身上，例如容器的 div 上监听到一个原生的鼠标点击事件，此事件可能来自容器，也可能来自子组件的冒泡传播；

如果自定义组件，并且改变了组件的 DOM 结构，需要重写此函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any | 事件对象 |

**Returns:** `boolean`

### `isStyleProperty`

**Signature:** `isStyleProperty (property) → {boolean}`

判断属性是否是样式属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string | 属性名 |

**Returns:** `boolean`

### `isToggleIconVisible`

**Signature:** `isToggleIconVisible () → {boolean}`

判断是否显示展开收起图标

**Returns:** `boolean`

### `isToolTipEnabled`

**Signature:** `isToolTipEnabled () → {boolean}`

是否启用工具提示

**Returns:** `boolean`

### `isVisible`

**Signature:** `isVisible (data) → {boolean}`

判断数据元素是否可见；如果参数为空，表示当前组件是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | <optional> |

**Returns:** `boolean`

### `isVScrollable`

**Signature:** `isVScrollable () → {boolean}`

判断组件是否可以垂直滚动(即 scrollRect.height > viewRect.height)

**Returns:** `boolean`

### `iv`

**Signature:** `iv (forceLayoutChildren) → {void}`

使组件无效化

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `forceLayoutChildren` | boolean | <optional> |

**Returns:** `void`

### `ivm`

**Signature:** `ivm () → {void}`

无效模型，下次刷新时会重新构建 rowDatas，[invalidateModel](ht.ui.TreeTableView.md#invalidateModel) 的缩写

**Returns:** `void`

### `layoutDOM`

**Signature:** `layoutDOM (x, y, width, height) → {void}`

重新调整组件的 DOM 结构布局，设置坐标、宽高以及内边距等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number |  |
| `y` | number | <optional> |
| `width` | number | <optional> |
| `height` | number | <optional> |

**Returns:** `void`

### `lp`

**Signature:** `lp (e) → { Point }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | any |  |

**Returns:** `[Point](global.md#Point)`

### `makeColumnVisible`

**Signature:** `makeColumnVisible (column) → {void}`

平移组件以确保数据列在可见区域内

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `column` | [ht.ui.Column](ht.ui.Column.md) | 列对象 |

**Returns:** `void`

### `makeDisabled`

**Signature:** `makeDisabled (disabled, disabledDiv) → {void}`

设置禁用组件样式，默认会将 disabedDiv 插入到组件内部

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `disabled` | boolean | 是否禁用 |
| `disabledDiv` | HTMLElement | 遮罩 div |

**Returns:** `void`

### `makeVisible`

**Signature:** `makeVisible (data) → {void}`

平移组件以确保数据元素在可见区域内

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `void`

### `mergeCells`

**Signature:** `mergeCells (cells) → {void}`

合并单元格

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `cells` | Array.<any> |  |

**Returns:** `void`

### `mp`

**Signature:** `mp (listener, scope, ahead) → {void}`

增加属性事件变化监听函数，addPropertyChangeListener 的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | Object |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `off`

**Signature:** `off (name, listener, scope) → {void}`

删除事件监听

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `listener` | Object |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `on`

**Signature:** `on (name, listener, scope, ahead) → {void}`

增加事件监听

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `listener` | Object |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `onCollapsed`

**Signature:** `onCollapsed (data) → {void}`

合并数据元素时调用，可重写做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `void`

### `onDataClicked`

**Signature:** `onDataClicked (data, e) → {void}`

数据元素被点击时回调，可重写做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 被点击的数据元素 |
| `e` | any | 事件对象 |

**Returns:** `void`

### `onDataDoubleClicked`

**Signature:** `onDataDoubleClicked (data, e) → {void}`

数据元素被双击时回调，可重写做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 双击的数据元素 |
| `e` | any | 事件对象 |

**Returns:** `void`

### `onExpanded`

**Signature:** `onExpanded (data) → {void}`

展开数据元素时调用，可重写做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `void`

### `onOnce`

**Signature:** `onOnce (name, listener, scope, ahead) → {void}`

增加一次性事件监听(监听器执行一次，然后马上被删除)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `listener` | Object |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `onPropertyChanged`

**Signature:** `onPropertyChanged (e) → {void}`

属性变化回调

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Object |  |

**Returns:** `void`

### `processValidate`

**Signature:** `processValidate () → {void}`

绘制组件边框、背景及调用 validateImpl；此函数在 validate 中被调用

**Returns:** `void`

### `redraw`

**Signature:** `redraw (forceLayoutChildren) → {void}`

设置所有的重绘标记包括重绘 canvas 标记、重绘 border 标记和重新布局 DOM 标记 并调用 iv

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `forceLayoutChildren` | boolean | <optional> |

**Returns:** `void`

### `removeBottomPainter`

**Signature:** `removeBottomPainter (painter) → {void}`

删除底层绘制器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `painter` | Object | 绘制器函数 |

**Returns:** `void`

### `removeFromDOM`

**Signature:** `removeFromDOM () → {void}`

将组件从页面的 DOM 树中删除；如果要删除通过 addToDOM 添加到页面的组件，应使用此函数，以免内存泄漏

**Returns:** `void`

### `removePropertyChangeListener`

**Signature:** `removePropertyChangeListener (listener, scope) → {void}`

删除属性事件变化监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | Object |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `removeSelection`

**Signature:** `removeSelection () → {void}`

删除所有选中的数据元素

**Returns:** `void`

### `removeStyleProperty`

**Signature:** `removeStyleProperty (property) → {void}`

删除样式属性，将参数属性从样式属性列表中移除

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string | 属性名 |

**Returns:** `void`

### `removeTopPainter`

**Signature:** `removeTopPainter (painter) → {void}`

删除顶层绘制器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `painter` | Object | 绘制器函数 |

**Returns:** `void`

### `removeViewListener`

**Signature:** `removeViewListener (listener, scope) → {void}`

删除 View 事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | Object |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `requestFocus`

**Signature:** `requestFocus () → {void}`

请求获取焦点

**Returns:** `void`

### `scrollToIndex`

**Signature:** `scrollToIndex (index) → {void}`

平移(滚动)组件至指定的行

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `index` | number | 行索引 |

**Returns:** `void`

### `selectAll`

**Signature:** `selectAll () → {void}`

选中所有数据元素

**Returns:** `void`

### `selectDown`

**Signature:** `selectDown (cell) → {void}`

选择指定单元格或当前选中单元格，下方的单元格

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `cell` | Array.<any> | <optional> |

**Returns:** `void`

### `selectLeft`

**Signature:** `selectLeft (cell) → {void}`

选择指定单元格或当前选中单元格，左侧的单元格

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `cell` | Array.<any> | <optional> |

**Returns:** `void`

### `selectNext`

**Signature:** `selectNext (view) → {void}`

选中指定数据元素的后一个数据元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `view` | [ht.Data](ht.Data.md) |  |

**Returns:** `void`

### `selectPrevious`

**Signature:** `selectPrevious (view) → {void}`

选中指定数据元素的前一个数据元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `view` | [ht.Data](ht.Data.md) |  |

**Returns:** `void`

### `selectRight`

**Signature:** `selectRight (cell) → {void}`

选择指定单元格或当前选中单元格，右侧的单元格

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `cell` | Array.<any> | <optional> |

**Returns:** `void`

### `selectUp`

**Signature:** `selectUp (cell) → {void}`

选择指定单元格或当前选中单元格，上方的单元格

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `cell` | Array.<any> | <optional> |

**Returns:** `void`

### `set`

**Signature:** `set (properties) → {void}`

批量设置组件属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `properties` | any | 格式示范：{ background: 'red', border: new ht.ui.border.LineBorder(1, 'red'), padding: 20 } |

**Returns:** `void`

### `setAttr`

**Signature:** `setAttr (name, value) → {void}`

设置 attr 属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 属性名 |
| `value` | any | 属性值 |

**Returns:** `void`

### `setAutoMakeVisible`

**Signature:** `setAutoMakeVisible (v) → {void}`

设置当选中数据元素，是否自动平移(滚动)组件以确保该数据元素出现在可见区域内

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean | 是否自动显示选中的数据元素 |

**Returns:** `void`

### `setBackground`

**Signature:** `setBackground (background) → {void}`

设置组件的背景，可以是颜色或者图片等；此值最终会被转换为 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 颜色值、图片名、图片路径、矢量对象等 |

**Returns:** `void`

### `setBackgroundDrawable`

**Signature:** `setBackgroundDrawable (drawable) → {void}`

设置组件的背景 Drawable 对象；组件渲染时优先使用此 Drawable 对象，如果为空，再用 background 转换

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | Drawable 对象 |

**Returns:** `void`

### `setBatchEditable`

**Signature:** `setBatchEditable (batchEditable) → {void}`

设置是否启用批量编辑

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `batchEditable` | boolean | 是否启用批量编辑 |

**Returns:** `void`

### `setBorder`

**Signature:** `setBorder (border) → {void}`

设置组件的边框

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `border` | [ht.ui.border.Border](ht.ui.border.Border.md) | 组件边框 |

**Returns:** `void`

### `setBorderRadius`

**Signature:** `setBorderRadius (radius) → {void}`

设置 CSS 边框圆角

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `radius` | number
\|

Array.<number> | 边框圆角；如果是数组，则表示[左上角圆角、右上角圆角、右下角圆角、左下角圆角] |

**Returns:** `void`

### `setBoxShadow`

**Signature:** `setBoxShadow (boxShadow) → {void}`

设置 CSS 阴影值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `boxShadow` | string | 阴影值 |

**Returns:** `void`

### `setCellSelectEnabled`

**Signature:** `setCellSelectEnabled (enabled) → {void}`

设置是否启用单元格选中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `enabled` | boolean | 是否启用 |

**Returns:** `void`

### `setCheckIcon`

**Signature:** `setCheckIcon (icon) → {void}`

设置选中状态的多选图标，可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标 |

**Returns:** `void`

### `setCheckIconDrawable`

**Signature:** `setCheckIconDrawable (drawable) → {void}`

设置选中状态的多选图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setCheckMode`

**Signature:** `setCheckMode (checkMode) → {void}`

设置 check 模式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `checkMode` | string | null：默认值，不启用 check 选择模式

default：check 模式的默认选择方式，即单击选中或取消选中，只影响当前点击中的数据元素

children：该 check 模式将同时影响点击中的数据元素及其孩子元素

descendant：该 check 模式将同时影响点击中的数据元素及其所有子孙元素

all：该 check 模式将同时影响点击中的数据元素及其所有父辈和子孙元素 |

**Returns:** `void`

### `setClipLastRowLine`

**Signature:** `setClipLastRowLine (clipLastRowLine) → {void}`

设置是否不显示最后一行行线

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `clipLastRowLine` | boolean | 是否不显示最后一行行线 |

**Returns:** `void`

### `setCollapseIcon`

**Signature:** `setCollapseIcon (icon) → {void}`

设置合并图标图标，可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标 |

**Returns:** `void`

### `setCollapseIconDrawable`

**Signature:** `setCollapseIconDrawable (drawable) → {void}`

设置合并图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setColorMode`

**Signature:** `setColorMode (mode) → {void}`

设置组件颜色模式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `mode` | string | 颜色模式 |

**Returns:** `void`

### `setColumnLineColor`

**Signature:** `setColumnLineColor (color) → {void}`

设置列线颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setColumnLineVisible`

**Signature:** `setColumnLineVisible (visible) → {void}`

设置列线是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `visible` | boolean | 是否可见 |

**Returns:** `void`

### `setColumnModel`

**Signature:** `setColumnModel (model) → {void}`

设置列模型，列模型用于存储 Column 列对象信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `model` | [ht.DataModel](ht.DataModel.md) | 列模型 |

**Returns:** `void`

### `setColumnPaddingLeft`

**Signature:** `setColumnPaddingLeft (padding) → {void}`

设置列左侧内边距

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `padding` | number | 内边距 |

**Returns:** `void`

### `setColumnPaddingRight`

**Signature:** `setColumnPaddingRight (padding) → {void}`

设置列右侧内边距

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `padding` | number | 内边距 |

**Returns:** `void`

### `setColumns`

**Signature:** `setColumns (columns) → {void}`

以 json 的方式配置表格中的列

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `columns` | Array.<any> | json 列 |

**Returns:** `void`

### `setContextMenu`

**Signature:** `setContextMenu (contextMenu) → {void}`

设置绑定的右键菜单

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `contextMenu` | [ht.ui.ContextMenu](ht.ui.ContextMenu.md) | 右键菜单 |

**Returns:** `void`

### `setCursor`

**Signature:** `setCursor (cursor) → {void}`

设置鼠标样式(CSS 格式)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `cursor` | string | 鼠标样式 |

**Returns:** `void`

### `setDataModel`

**Signature:** `setDataModel (dataModel) → {void}`

设置绑定的数据模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `dataModel` | [ht.DataModel](ht.DataModel.md) | 数据模型 |

**Returns:** `void`

### `setDatas`

**Signature:** `setDatas (datas) → {void}`

将参数 datas 转成 ht.Data 类型并添加到 dataModel 中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `datas` | Array.<any> | 格式：[{name: 'data1'}, {name: 'data2'}] 或者 { name: 'Root', children: [ {name: 'Child1'} ]} |

**Returns:** `void`

### `setDisabled`

**Signature:** `setDisabled (disabled) → {void}`

设置组件是否被禁用

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `disabled` | string
\|

boolean | 是否被禁用；如果为字符串，组件除了被禁用，disabledDiv 还会被设置相应的 CSS 样式名 |

**Returns:** `void`

### `setDisabledBackground`

**Signature:** `setDisabledBackground (background) → {void}`

设置组件被禁用时，遮罩的背景；这个值被设置到遮罩 div 的 background 样式上，因此可以使用所有 CSS 支持的 background 类型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | string | 遮罩背景 |

**Returns:** `void`

### `setDragEnabled`

**Signature:** `setDragEnabled (enabled) → {void}`

设置是否启用拖拽

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `enabled` | boolean | 是否启用拖拽 |

**Returns:** `void`

### `setDropEnabled`

**Signature:** `setDropEnabled (enabled) → {void}`

设置是否接受拖拽

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `enabled` | boolean | 是否接受拖拽 |

**Returns:** `void`

### `setDropLineColor`

**Signature:** `setDropLineColor (color) → {void}`

设置拖拽提示线颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setEditable`

**Signature:** `setEditable (editable) → {void}`

设置是否可编辑

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `editable` | boolean | 是否可编辑 |

**Returns:** `void`

### `setEditorClass`

**Signature:** `setEditorClass (editorClass) → {void}`

设置编辑器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `editorClass` | string
\|

function | 编辑器类或类名 |

**Returns:** `void`

### `setEditorValidator`

**Signature:** `setEditorValidator (validator) → {void}`

设置编辑器验证函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `validator` | Object | 数据验证函数，格式为：function(olodValue, newValue, data, [column], editor, editorView, endEdit) {}

其中最后一个参数 endEdit 表示是否要结束编辑，为 false 表示用户不打算结束编辑(比如假设 StringEditor 中文本框的 instant 为 true，每输入一个字符都会用 validator 验证且 endEdit 参数为 fale)

返回值为 true 表示 newValue 格式合法

返回值为 false 表示 newValue 格式不合法，同时阻止默认的停止编辑行为(让用户继续编辑)

返回值为 end 表示 newValue 不合法，同时结束编辑(仅在 endEdit 为 true 时起作用) |

**Returns:** `void`

### `setEmptyDatasIcon`

**Signature:** `setEmptyDatasIcon (icon) → {void}`

设置无数据图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标 |

**Returns:** `void`

### `setEmptyDatasIconVisible`

**Signature:** `setEmptyDatasIconVisible (visible) → {void}`

设置无数据图标是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `visible` | boolean | 可见 |

**Returns:** `void`

### `setErrorMessage`

**Signature:** `setErrorMessage (message, params) → { ht.ui.Popover }`

设置错误信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `message` | string | 错误信息 |
| `params` | any | ErrorMessagePopover 组件的属性配置，如 { placements: ['top'] } 将错误提示显示在上方 |

**Returns:** `[ht.ui.Popover](ht.ui.Popover.md)`

### `setExpandIcon`

**Signature:** `setExpandIcon (icon) → {void}`

设置展开图标图标，可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标 |

**Returns:** `void`

### `setExpandIconDrawable`

**Signature:** `setExpandIconDrawable (drawable) → {void}`

设置展开图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setFixedBackground`

**Signature:** `setFixedBackground (background) → {void}`

设置固定列背景；可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景 |

**Returns:** `void`

### `setFixedBackgroundDrawable`

**Signature:** `setFixedBackgroundDrawable (drawable) → {void}`

设置固定列背景的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setFixedShadow`

**Signature:** `setFixedShadow (color) → {void}`

设置锁定列的阴影颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setFloatLayout`

**Signature:** `setFloatLayout (floatLayout) → {void}`

设置组件是否浮动布局（主要用于 dialog 放到布局器中）

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `floatLayout` | boolean | 是否浮动布局 |

**Returns:** `void`

### `setFocusable`

**Signature:** `setFocusable (focusable) → {void}`

设置组件是否可以获取焦点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `focusable` | boolean | 是否可获取焦点 |

**Returns:** `void`

### `setFocusCell`

**Signature:** `setFocusCell (cell) → {void}`

设置处于 focus 状态的单元格，格式为：[行数据 id, 列数据 id]

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `cell` | Array.<any> | 单元格 |

**Returns:** `void`

### `setFocusData`

**Signature:** `setFocusData (data) → {void}`

在 check 模式下，点击一个数据元素使其背景变化但并不选中它，此时它处于 focus 状态

此函数设置 focus 状态数据元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `void`

### `setFocusDataById`

**Signature:** `setFocusDataById (id) → {void}`

根据 id 设置 focus 的数据元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string
\|

number | 数据元素的id |

**Returns:** `void`

### `setFocusIconTint`

**Signature:** `setFocusIconTint (iconTint) → {void}`

设置 check 模式下，点击行的图标染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconTint` | string | 图标染色 |

**Returns:** `void`

### `setFocusRowBackground`

**Signature:** `setFocusRowBackground (background) → {void}`

设置 check 模式下，点击行的背景；可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景 |

**Returns:** `void`

### `setFocusRowBackgroundDrawable`

**Signature:** `setFocusRowBackgroundDrawable (drawable) → {void}`

设置 check 模式下，点击行背景的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setFont`

**Signature:** `setFont (font) → {void}`

设置单元格文字的字体，例：sans-serif

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `font` | string | 字体 |

**Returns:** `void`

### `setFontSize`

**Signature:** `setFontSize (fontSize) → {void}`

设置单元格文字的字体尺寸，例：14px

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `fontSize` | string | 字体尺寸 |

**Returns:** `void`

### `setFormDataName`

**Signature:** `setFormDataName (name) → {void}`

设置组件在表单中的名称

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 名称 |

**Returns:** `void`

### `setFormDataValue`

**Signature:** `setFormDataValue (value) → {void}`

设置组件在表单中的值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | any | 值 |

**Returns:** `void`

### `setFormRules`

**Signature:** `setFormRules (rules) → {void}`

设置表单验证规则

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `rules` | Array.<Object> |  |

**Returns:** `void`

### `setHeight`

**Signature:** `setHeight (height) → {void}`

设置组件的高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 组件高度 |

**Returns:** `void`

### `setHoverCellBackground`

**Signature:** `setHoverCellBackground (color) → {void}`

设置 hover 状态下单元格的背景颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色 |

**Returns:** `void`

### `setHoverCollapseIcon`

**Signature:** `setHoverCollapseIcon (icon) → {void}`

设置 hover 状态的合并图标图标，可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标 |

**Returns:** `void`

### `setHoverCollapseIconDrawable`

**Signature:** `setHoverCollapseIconDrawable (drawable) → {void}`

设置 hover 状态的合并图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setHoverExpandIcon`

**Signature:** `setHoverExpandIcon (icon) → {void}`

设置 hover 状态的展开图标图标，可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标 |

**Returns:** `void`

### `setHoverExpandIconDrawable`

**Signature:** `setHoverExpandIconDrawable (drawable) → {void}`

设置 hover 状态的展开图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setHoverIconTint`

**Signature:** `setHoverIconTint (iconTint) → {void}`

设置 hover 状态行数据图标染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconTint` | string | 图标染色 |

**Returns:** `void`

### `setHoverLabelColor`

**Signature:** `setHoverLabelColor (color) → {void}`

设置 hover 状态下的文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setHoverRowBackground`

**Signature:** `setHoverRowBackground (background) → {void}`

设置 hover 状态下的行背景；可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景 |

**Returns:** `void`

### `setHoverRowBackgroundDrawable`

**Signature:** `setHoverRowBackgroundDrawable (drawable) → {void}`

设置 hover 状态下行选中背景的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setIconGap`

**Signature:** `setIconGap (gap) → {void}`

设置图标之间的距离

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gap` | number | 距离值 |

**Returns:** `void`

### `setIconHeight`

**Signature:** `setIconHeight (height) → {void}`

设置数据元素的图标高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 高度值 |

**Returns:** `void`

### `setIconTint`

**Signature:** `setIconTint (iconTint) → {void}`

设置行数据图标染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconTint` | string | 图标染色 |

**Returns:** `void`

### `setIconWidth`

**Signature:** `setIconWidth (width) → {void}`

设置数据元素的图标宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 宽度值 |

**Returns:** `void`

### `setId`

**Signature:** `setId (id) → {void}`

设置唯一标识，根据标识可快速查找到组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string
\|

number | 唯一标识 |

**Returns:** `void`

### `setIndent`

**Signature:** `setIndent (indent) → {void}`

设置不同层次的缩进值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `indent` | number | 缩进值 |

**Returns:** `void`

### `setIndeterminateIcon`

**Signature:** `setIndeterminateIcon (icon) → {void}`

设置半选中状态的图标，可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标 |

**Returns:** `void`

### `setIndeterminateIconDrawable`

**Signature:** `setIndeterminateIconDrawable (drawable) → {void}`

设置半选中状态的图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setLabelColor`

**Signature:** `setLabelColor (color) → {void}`

设置数据元素的文本颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setLabelFont`

**Signature:** `setLabelFont (font) → {void}`

设置数据元素的文字字体

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `font` | string | 字体 |

**Returns:** `void`

### `setLayoutParams`

**Signature:** `setLayoutParams (layoutParams, value) → {void}`

设置布局参数；这个函数有两种使用方式：

- view.setLayoutParams({ marginLeft: 20, marginRight: 20 }) 指定布局参数对象

- view.setLayoutParams('marginLeft', 20) 传入两个参数设置布局参数对象中的属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `layoutParams` | any | <optional> |
| `value` | any | <optional> |

**Returns:** `void`

### `setLoader`

**Signature:** `setLoader (loader) → {void}`

设置延迟加载器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `loader` | Object | 延迟加载器 |

**Returns:** `void`

### `setLoading`

**Signature:** `setLoading (loading) → {void}`

设置组件处于 loading 状态

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `loading` | boolean |  |

**Returns:** `void`

### `setMargin`

**Signature:** `setMargin (margin) → {void}`

设置组件外边距，如果是数字，说明四边使用相同的外边距；如果是数组，则格式为：[上边距, 右边距, 下边距, 左边距]

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `margin` | number
\|

Array.<number> | 外边距；父容器布局时，会动态将此参数填充到 layoutParams 中(优先级低于 layoutParams，如果 layoutParams 参数中没有指定相应的 margin 才会从组件上取值) |

**Returns:** `void`

### `setMaxSize`

**Signature:** `setMaxSize (width, height) → {void}`

设置组件最大尺寸

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | <optional> |
| `height` | number | <optional> |

**Returns:** `void`

### `setMaxSize1`

**Signature:** `setMaxSize (width, height) → {void}`

计算 maxSize，maxSize 表示组件的最大尺寸，布局器布局时会考虑此尺寸，尽量不让组件的布局宽高大于此尺寸；

如果设置过 maxSize，就不会再调用 figureMaxSize 计算；

如果要清空设置过的 maxSize，可以调用 setMaxSize(undefined, undefined);

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 最大宽度 |
| `height` | number | 最大高度 |

**Returns:** `void`

### `setMemoryValidate`

**Signature:** `setMemoryValidate (validate) → {void}`

设置组件不在 dom 中时，属性变化后是否刷新组件（默认为 false，性能上会更好）

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `validate` | boolean | 是否刷新组件 |

**Returns:** `void`

### `setMinSize`

**Signature:** `setMinSize (width, height) → {void}`

设置组件最小尺寸

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | <optional> |
| `height` | number | <optional> |

**Returns:** `void`

### `setMinSize1`

**Signature:** `setMinSize (width, height) → {void}`

计算 minSize，minSize 表示组件的最小尺寸，布局器布局时会考虑此尺寸，尽量不让组件的布局宽高小于此尺寸；

如果设置过 minSize，就不会再调用 figureMinSize 计算；

如果要清空设置过的 minSize，可以调用 setMinSize(undefined, undefined);

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 最小宽度 |
| `height` | number | 最小高度 |

**Returns:** `void`

### `setPadding`

**Signature:** `setPadding (padding) → {void}`

设置组件内边距，如果是数字，说明四边使用相同的内边距；如果是数组，则格式为：[上边距, 右边距, 下边距, 左边距]

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `padding` | number
\|

Array.<Number> | 内边距 |

**Returns:** `void`

### `setPannable`

**Signature:** `setPannable (pannable) → {void}`

设置是否允许拖拽平移

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pannable` | boolean | 是否允许拖拽平移 |

**Returns:** `void`

### `setPopover`

**Signature:** `setPopover (popover, trigger, delay) → {void}`

设置弹框组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `popover` | string
\|

[ht.ui.Popover](ht.ui.Popover.md) |  |
| `trigger` | string | <optional> |
| `delay` | number | <optional> |

**Returns:** `void`

### `setPopoverPlacements`

**Signature:** `setPopoverPlacements (placements) → {void}`

设置弹框组件的弹出位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `placements` | Array.<string> | 位置数组 |

**Returns:** `void`

### `setPopoverTrigger`

**Signature:** `setPopoverTrigger (trigger, delay) → {void}`

设置弹框触发器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `trigger` | string |  |
| `delay` | number | <optional> |

**Returns:** `void`

### `setPreferredSize`

**Signature:** `setPreferredSize (width, height) → {void}`

设置 preferredSize，preferredSize 表示组件自身最合适的尺寸，布局器布局时会考虑此尺寸作为布局尺寸；

如果设置过 preferredSize，就不会再调用 figurePreferredSize 计算；

如果要清空设置过的 preferredSize，可以调用 setPreferredSize(undefined, undefined);

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number
\|

[Size2d](global.md#Size2d) | <optional> |
| `height` | number | <optional> |

**Returns:** `void`

### `setPreferredSizeRowCountLimit`

**Signature:** `setPreferredSizeRowCountLimit (limit) → {void}`

设置计算 preferredSize 时要限制的数据行数；例如参数为 10，表示根据前 10 行数据的高度计算 preferredHeight

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `limit` | number | 限制行数 |

**Returns:** `void`

### `setPropertyValue`

**Signature:** `setPropertyValue (name, value) → {void}`

设置属性值并派发事件，自定义 set 函数内部应该调用此函数设值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 属性名 |
| `value` | any | 属性值 |

**Returns:** `void`

### `setRadioOffIcon`

**Signature:** `setRadioOffIcon (icon) → {void}`

设置非选中状态的单选图标，可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标 |

**Returns:** `void`

### `setRadioOffIconDrawable`

**Signature:** `setRadioOffIconDrawable (drawable) → {void}`

设置非选中状态的单选图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setRadioOnIcon`

**Signature:** `setRadioOnIcon (icon) → {void}`

设置选中状态的单选图标，可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标 |

**Returns:** `void`

### `setRadioOnIconDrawable`

**Signature:** `setRadioOnIconDrawable (drawable) → {void}`

设置选中状态的单选图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setRedrawOnFocus`

**Signature:** `setRedrawOnFocus (redrawOnFocus) → {void}`

设置组件获取或失去焦点时，是否重绘自身

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `redrawOnFocus` | boolean | 是否重绘自身 |

**Returns:** `void`

### `setRootData`

**Signature:** `setRootData (root) → {void}`

指定根节点，默认为空，从 DataModel#getRoots() 的对象开始展示

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `root` | [ht.Data](ht.Data.md) | 根节点 |

**Returns:** `void`

### `setRootVisible`

**Signature:** `setRootVisible (visible) → {void}`

设置根节点是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `visible` | boolean | 是否可见 |

**Returns:** `void`

### `setRowBackground`

**Signature:** `setRowBackground (background) → {void}`

设置行背景；可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景 |

**Returns:** `void`

### `setRowBackgroundDrawable`

**Signature:** `setRowBackgroundDrawable (drawable) → {void}`

设置行背景的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setRowHeight`

**Signature:** `setRowHeight (height) → {void}`

设置行高

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 高度值 |

**Returns:** `void`

### `setRowHeightFunc`

**Signature:** `setRowHeightFunc (func) → {void}`

设置行高函数，函数内可以根据不同的数据元素返回不同的高度值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | Object | 行高函数 |

**Returns:** `void`

### `setRowLineColor`

**Signature:** `setRowLineColor (color) → {void}`

设置行线颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setRowLineSize`

**Signature:** `setRowLineSize (size) → {void}`

设置行线尺寸

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `size` | number | 尺寸 |

**Returns:** `void`

### `setRowLineVisible`

**Signature:** `setRowLineVisible (visible) → {void}`

设置行线是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `visible` | boolean | 是否可见 |

**Returns:** `void`

### `setScrollBarActiveSize`

**Signature:** `setScrollBarActiveSize (activeSize) → {void}`

设置滚动条感应区域的大小

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `activeSize` | number | 滚动条感应区域的大小 |

**Returns:** `void`

### `setScrollBarColor`

**Signature:** `setScrollBarColor (color) → {void}`

设置滚动条颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setScrollBarMinLength`

**Signature:** `setScrollBarMinLength (length) → {void}`

设置滚动条最小长度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `length` | number | 滚动条最小长度 |

**Returns:** `void`

### `setScrollBarMode`

**Signature:** `setScrollBarMode (mode) → {void}`

设置滚动条模式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `mode` | string | 滚动条模式，可选值为：'on'\|'off'\|'auto' |

**Returns:** `void`

### `setScrollBarSize`

**Signature:** `setScrollBarSize (size) → {void}`

设置滚动条大小(横向滚动条的高度，纵向滚动条的宽度)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `size` | number | 滚动条大小 |

**Returns:** `void`

### `setScrollBarTimeout`

**Signature:** `setScrollBarTimeout (timeout) → {void}`

设置滚动条显示时间，超过时间后滚动条将隐藏

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `timeout` | number | 滚动条显示时间 |

**Returns:** `void`

### `setSelectableFunc`

**Signature:** `setSelectableFunc (func) → {void}`

设置选择过滤器函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | Object | 过滤器函数 |

**Returns:** `void`

### `setSelectCellBackground`

**Signature:** `setSelectCellBackground (color) → {void}`

设置选中单元格的背景颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色 |

**Returns:** `void`

### `setSelectCellBorderColor`

**Signature:** `setSelectCellBorderColor (color) → {void}`

设置选中单元格的边框颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色 |

**Returns:** `void`

### `setSelectCells`

**Signature:** `setSelectCells (cells) → {void}`

设置选中的单元格

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `cells` | Array.<any> | 选中的单元格数组，格式为：[[data1Id, column1Id], [data2Id, column1Id] ...] |

**Returns:** `void`

### `setSelectCollapseIcon`

**Signature:** `setSelectCollapseIcon (icon) → {void}`

设置 select 状态的合并图标图标，可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标 |

**Returns:** `void`

### `setSelectCollapseIconDrawable`

**Signature:** `setSelectCollapseIconDrawable (drawable) → {void}`

设置 select 状态的合并图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setSelectExpandIcon`

**Signature:** `setSelectExpandIcon (icon) → {void}`

设置 select 状态的展开图标图标，可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标 |

**Returns:** `void`

### `setSelectExpandIconDrawable`

**Signature:** `setSelectExpandIconDrawable (drawable) → {void}`

设置 select 状态的展开图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setSelectIconTint`

**Signature:** `setSelectIconTint (iconTint) → {void}`

设置选中行数据图标染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconTint` | string | 图标染色 |

**Returns:** `void`

### `setSelectionModelShared`

**Signature:** `setSelectionModelShared (v) → {void}`

设置组件是否共享选中模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean | 是否共享选中模型 |

**Returns:** `void`

### `setSelectLabelColor`

**Signature:** `setSelectLabelColor (color) → {void}`

设置行label文字选中颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setSelectRowBackground`

**Signature:** `setSelectRowBackground (background) → {void}`

设置行选中背景；可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景 |

**Returns:** `void`

### `setSelectRowBackgroundDrawable`

**Signature:** `setSelectRowBackgroundDrawable (drawable) → {void}`

设置行选中背景的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setSortColumn`

**Signature:** `setSortColumn (column) → {void}`

设置排序列

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `column` | [ht.ui.Column](ht.ui.Column.md) | 排序列 |

**Returns:** `void`

### `setSortFunc`

**Signature:** `setSortFunc (func) → {void}`

设置排序函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | Object | 排序函数 |

**Returns:** `void`

### `setSortMode`

**Signature:** `setSortMode (mode) → {void}`

设置排序方式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `mode` | string | none: 不允许排序 
 bistate: 点击表头时正序和倒序两种方式之间切换 
 tristate: 点击表头时正序、倒序、不排序三种方式之间切换 |

**Returns:** `void`

### `setStripeRowBackground`

**Signature:** `setStripeRowBackground (background) → {void}`

设置斑马线式行背景；可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景 |

**Returns:** `void`

### `setStripeRowBackgroundDrawable`

**Signature:** `setStripeRowBackgroundDrawable (drawable) → {void}`

设置斑马线式行背景的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setStripeRowIconTint`

**Signature:** `setStripeRowIconTint (iconTint) → {void}`

设置斑马线样式行数据图标染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconTint` | string | 图标染色 |

**Returns:** `void`

### `setStyle`

**Signature:** `setStyle (styleName) → {void}`

设置组件的样式名；如果有多个样式名，以空格分开，如：'header title'；注意此样式是指 HT 的样式，而非 CSS 样式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `styleName` | string | 样式名 |

**Returns:** `void`

### `setToggleIconVisible`

**Signature:** `setToggleIconVisible (visible) → {void}`

设置是否显示展开收起图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `visible` | boolean | 可见 |

**Returns:** `void`

### `setToolTipEnabled`

**Signature:** `setToolTipEnabled (enabled) → {void}`

设置是否启用工具提示

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `enabled` | boolean | 是否启用工具提示 |

**Returns:** `void`

### `setToolTipPlacements`

**Signature:** `setToolTipPlacements (placements) → {void}`

设置提示工具可显示位置，可选值：'topLeft', 'top', 'topRight', 'rightTop', 'right', 'rightBottom',

'bottomRight', 'bottom', 'bottomLeft', 'leftBottom', 'left', 'leftTop'

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `placements` | Array.<string> | 可显示位置 |

**Returns:** `void`

### `setTranslate`

**Signature:** `setTranslate (translateX, translateY, anim) → {void}`

水平滚动值增加 x，垂直滚动值增加 y

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `translateX` | number |  |
| `translateY` | number | <optional> |
| `anim` | boolean | <optional> |

**Returns:** `void`

### `setTranslateX`

**Signature:** `setTranslateX (translateX) → {void}`

设置水平滚动值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `translateX` | number | 水平滚动值 |

**Returns:** `void`

### `setTranslateX1`

**Signature:** `setTranslateX (tx) → {void}`

设置横向滚动偏移

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `tx` | number |  |

**Returns:** `void`

### `setTranslateY`

**Signature:** `setTranslateY (translateY) → {void}`

设置垂直滚动值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `translateY` | number | 垂直滚动值 |

**Returns:** `void`

### `setTranslateY1`

**Signature:** `setTranslateY (ty) → {void}`

设置横向纵向偏移

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `ty` | number |  |

**Returns:** `void`

### `setUITheme`

**Signature:** `setUITheme (uiTheme) → {void}`

设置组件主题配置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `uiTheme` | [IndefiniteQuantityConfig](global.md#IndefiniteQuantityConfig) | 主题配置 |

**Returns:** `void`

### `setUncheckIcon`

**Signature:** `setUncheckIcon (icon) → {void}`

设置非选中状态的多选图标，可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标 |

**Returns:** `void`

### `setUncheckIconDrawable`

**Signature:** `setUncheckIconDrawable (drawable) → {void}`

设置非选中状态的多选图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setVisible`

**Signature:** `setVisible (visible) → {void}`

设置组件是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `visible` | boolean | 组件是否可见 |

**Returns:** `void`

### `setVisibleFunc`

**Signature:** `setVisibleFunc (func) → {void}`

设置可见过滤器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | Object | 过滤器函数 |

**Returns:** `void`

### `setWidth`

**Signature:** `setWidth (width) → {void}`

设置组件的宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 组件宽度 |

**Returns:** `void`

### `setX`

**Signature:** `setX (x) → {void}`

设置组件的 x 坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number | x 坐标 |

**Returns:** `void`

### `setY`

**Signature:** `setY (y) → {void}`

设置组件的 y 坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `y` | number | y 坐标 |

**Returns:** `void`

### `setZIndex`

**Signature:** `setZIndex (zIndex) → {void}`

设置组件的堆叠顺序

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `zIndex` | number | 堆叠顺序 |

**Returns:** `void`

### `setZoom`

**Signature:** `setZoom (zoom) → {void}`

设置缩放

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `zoom` | number | 缩放值 |

**Returns:** `void`

### `setZoomAnchor`

**Signature:** `setZoomAnchor (anchor) → {void}`

设置缩放锚点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `anchor` | Array.<number> | 横向和纵向锚点数组，如右上角为：[1, 0] |

**Returns:** `void`

### `showHScrollBar`

**Signature:** `showHScrollBar () → {void}`

显示水平滚动条

**Returns:** `void`

### `showPopover`

**Signature:** `showPopover () → {void}`

显示弹框组件

**Returns:** `void`

### `showScrollBar`

**Signature:** `showScrollBar () → {void}`

显示滚动条，内部会调用 showVScrollBar() 和 showHScrollBar()

**Returns:** `void`

### `showToolTip`

**Signature:** `showToolTip (moveEvent) → {void}`

显示 toolTip

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `moveEvent` | MouseEvent
\|

TouchEvent | 鼠标事件对象 |

**Returns:** `void`

### `showVScrollBar`

**Signature:** `showVScrollBar () → {void}`

显示垂直滚动条

**Returns:** `void`

### `sm`

**Signature:** `sm () → { ht.SelectionModel }`

获取选中模型，[getSelectionModel](ht.ui.TreeTableView.md#getSelectionModel) 的缩写

**Returns:** `[ht.SelectionModel](ht.SelectionModel.md)`

### `tearDownBorder`

**Signature:** `tearDownBorder (border, x, y, width, height, dom) → {void}`

卸载边框；只有 CSS 类型的边框才需要此函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `border` | [ht.ui.border.Border](ht.ui.border.Border.md) | <optional> |
| `x` | number | <optional> |
| `y` | number | <optional> |
| `width` | number | <optional> |
| `height` | number | <optional> |
| `dom` | HTMLElement | <optional> |

**Returns:** `void`

### `toggle`

**Signature:** `toggle (data) → {void}`

展开或合并数据元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `void`

### `toggleHitTest`

**Signature:** `toggleHitTest (e, data) → {boolean}`

判断是否点击中了展开合并图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | any |  |
| `data` | [ht.Data](ht.Data.md) | <optional> |

**Returns:** `boolean`

### `translate`

**Signature:** `translate (x, y, anim) → {void}`

水平滚动值增加 x，垂直滚动值增加 y

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number |  |
| `y` | number | <optional> |
| `anim` | boolean | <optional> |

**Returns:** `void`

### `tx`

**Signature:** `tx (value) → {number|void}`

获取或设置水平滚动值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number | <optional> |

**Returns:** `number`

### `ty`

**Signature:** `ty (value) → {number|void}`

获取或设置垂直滚动值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number | <optional> |

**Returns:** `number`

### `ump`

**Signature:** `ump (listener, scope) → {void}`

删除属性事件变化监听器，removePropertyChangeListener 的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | Object |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `unmergeCells`

**Signature:** `unmergeCells (cells) → {void}`

取消单元格合并

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `cells` | Array.<any> | 单元格数组，格式为：[[data1, column1], [data2, column1], [data3, column1]] |

**Returns:** `void`

### `validate`

**Signature:** `validate () → {void}`

重绘组件；此函数负责重新布局组件 DOM、设置层叠关系、加载需要的图片资源、派发 validate 事件等

如果自定义组件，不要重写此函数，而是重写 validateImpl 函数

**Returns:** `void`

### `validateImpl`

**Signature:** `validateImpl (x, y, width, height) → {void}`

绘制组件内容；如果自定义组件，一般要重写此函数，通过 getRootContext() 获取画笔然后绘制

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number | <optional> |
| `y` | number | <optional> |
| `width` | number | <optional> |
| `height` | number | <optional> |

**Returns:** `void`
