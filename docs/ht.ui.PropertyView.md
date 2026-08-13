# ht.ui.PropertyView(dataModel)

- URL: https://www.hightopo.com/guide/doc/ht.ui.PropertyView.html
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

### `addBottomPainter`

**Signature:** `addBottomPainter (painter) → {void}`

增加底层绘制器

开发者可以使用 Canvas 的画笔对象自由绘制任意形状，底层绘制器绘制在组件最下面

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `painter` | Object | 绘制器函数 |

**Returns:** `void`

### `addProperties`

**Signature:** `addProperties (properties) → {void}`

以 json 的方式配置属性(新增)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `properties` | Array.<any> | json 属性 |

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

**Signature:** `beginEdit (data, property, editor) → {void}`

开始编辑数据，可以调用这个函数手动启动编辑

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |
| `property` | any | 事件对象或 Property 实例 |
| `editor` | string
\|

function
\|

[ht.ui.editor.Editor](ht.ui.editor.Editor.md) | 编辑器类或类名或实例 |

**Returns:** `void`

### `checkPreferredSize`

**Signature:** `checkPreferredSize (property) → {void}`

检查首选尺寸，在某个属性变化后，是否需要更新

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string | 属性名 |

**Returns:** `void`

### `collapse`

**Signature:** `collapse (categoryName) → {void}`

合并分组

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `categoryName` | string | 分组名 |

**Returns:** `void`

### `collapseAll`

**Signature:** `collapseAll () → {void}`

合并所有分组

**Returns:** `void`

### `containsEvent`

**Signature:** `containsEvent (e) → {boolean}`

判断交互事件对象位置是否在组件区域

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | UIEvent | 事件对象或者坐标点 |

**Returns:** `boolean`

### `disableToolTip`

**Signature:** `disableToolTip () → {void}`

禁用工具提示，同 setToolTipEnabled

**Returns:** `void`

### `dm`

**Signature:** `dm (dataModel) → { ht.DataModel }`

获取或设置数据模型，没有参数时相当于 [getDataModel](ht.ui.PropertyView.md#getDataModel)，有参数时相当于 [setDataModel](ht.ui.PropertyView.md#setDataModel)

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

### `drawCategoryName`

**Signature:** `drawCategoryName (g, name, rowIndex, x, y, w, h) → {void}`

绘制分组名，可重写自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `name` | string | 分组名 |
| `rowIndex` | number | 行索引 |
| `x` | number | 左上角 x 坐标 |
| `y` | number | 左上角 y 坐标 |
| `w` | number | 绘制范围的宽度 |
| `h` | number | 绘制范围的高度 |

**Returns:** `void`

### `drawPropertyName`

**Signature:** `drawPropertyName (g, property, rowIndex, x, y, w, h) → {void}`

绘制属性名，可重写自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `property` | [ht.ui.Property](ht.ui.Property.md) | 属性对象 |
| `rowIndex` | number | 行索引 |
| `x` | number | 左上角 x 坐标 |
| `y` | number | 左上角 y 坐标 |
| `w` | number | 绘制范围的宽度 |
| `h` | number | 绘制范围的高度 |

**Returns:** `void`

### `drawPropertyValue`

**Signature:** `drawPropertyValue (g, property, value, rowIndex, x, y, w, h, data) → {void|HTMLElement| ht.graph3d.Graph3dView | ht.graph.GraphView }`

绘制属性值，可重写自定义，如果返回值为 DOM 对象，则使用该 DOM 元素作为渲染器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `property` | [ht.ui.Property](ht.ui.Property.md) | 属性对象 |
| `value` | any | 值 |
| `rowIndex` | number | 行索引 |
| `x` | number | 左上角x坐标 |
| `y` | number | 左上角y坐标 |
| `w` | number | 绘制范围的宽度 |
| `h` | number | 绘制范围的高度 |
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

**Signature:** `endEditImpl (value, saveValue, data, property) → {void}`

结束编辑数据，可以调用这个函数手动结束编辑，重写此函数可以实现编辑数据验证

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | any | 单元格的值 |
| `saveValue` | boolean | 是否保存值 |
| `data` | [ht.Data](ht.Data.md) | 正在编辑的数据行 |
| `property` | [ht.ui.Property](ht.ui.Property.md) | 正在编辑的属性 |

**Returns:** `void`

### `expand`

**Signature:** `expand (categoryName) → {void}`

展开分组

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `categoryName` | string | 分组名 |

**Returns:** `void`

### `expandAll`

**Signature:** `expandAll () → {void}`

展开所有分组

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

### `getBorder`

**Signature:** `getBorder () → { ht.ui.border.Border }`

获取组件的边框

**Returns:** `[ht.ui.border.Border](ht.ui.border.Border.md)`

### `getBorderBottom`

**Signature:** `getBorderBottom () → {number}`

获取组件边框的底部高度

**Returns:** `number`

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

### `getCategoryColor`

**Signature:** `getCategoryColor (categoryName) → {string}`

返回分组文本颜色，可重写自定义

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

### `getCellPaddingLeft`

**Signature:** `getCellPaddingLeft (property) → {number}`

获取属性名格子和属性值格子的右侧内边距

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | [ht.ui.Property](ht.ui.Property.md) | <optional> |

**Returns:** `number`

### `getCheckIcon`

**Signature:** `getCheckIcon () → {any}`

获取选中状态的多选图标，可以是颜色或者图片等

**Returns:** `any`

### `getCheckIconDrawable`

**Signature:** `getCheckIconDrawable () → { ht.ui.drawable.Drawable }`

获取选中状态的多选图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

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

### `getColumnLineColor`

**Signature:** `getColumnLineColor () → {string}`

获取列线颜色

**Returns:** `string`

### `getColumnPosition`

**Signature:** `getColumnPosition () → {number}`

获取列线位置比例，默认值 0.5，允许范围为 0 ~ 1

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

### `getCurrentData`

**Signature:** `getCurrentData () → { ht.Data }`

获取当前显示的属性所属的数据元素

**Returns:** `[ht.Data](ht.Data.md)`

### `getCurrentLabelColor`

**Signature:** `getCurrentLabelColor (property) → {string}`

返回属性值文本颜色，可重写自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | [ht.ui.Property](ht.ui.Property.md) | 属性对象 |

**Returns:** `string`

### `getCursor`

**Signature:** `getCursor () → {string}`

获取鼠标样式(CSS 格式)

**Returns:** `string`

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

### `getEditor`

**Signature:** `getEditor () → { ht.ui.editor.Editor }`

获取编辑器

**Returns:** `[ht.ui.editor.Editor](ht.ui.editor.Editor.md)`

### `getEditorValidator`

**Signature:** `getEditorValidator () → {function}`

获取编辑器验证函数

**Returns:** `function`

### `getEditorViewProperties`

**Signature:** `getEditorViewProperties (property) → {void}`

获取编辑组件的属性，默认返回 property.s('editorViewProperties')

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | [ht.ui.Property](ht.ui.Property.md) | 属性 |

**Returns:** `void`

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

### `getHoverBackgroundDrawable`

**Signature:** `getHoverBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取 hover 状态下行选中背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getHoverLabelColor`

**Signature:** `getHoverLabelColor () → {any}`

获取选中文本颜色(默认用于属性值、属性名)

**Returns:** `any`

### `getHoverProperty`

**Signature:** `getHoverProperty () → { ht.ui.Property }`

获取 hover 状态的属性

**Returns:** `[ht.ui.Property](ht.ui.Property.md)`

### `getHoverRowBackground`

**Signature:** `getHoverRowBackground () → {any}`

获取 hover 状态下的行背景；可以是颜色或者图片等

**Returns:** `any`

### `getIconHeight`

**Signature:** `getIconHeight () → {number}`

返回属性图标高度

**Returns:** `number`

### `getIconWidth`

**Signature:** `getIconWidth () → {number}`

返回属性图标宽度

**Returns:** `number`

### `getId`

**Signature:** `getId () → {any}`

获取唯一标识，根据标识可快速查找到组件

**Returns:** `any`

### `getIndent`

**Signature:** `getIndent () → {number}`

获取左侧缩进，左侧空间用于绘制分组 toggle 图标，以及属性提示图标

**Returns:** `number`

### `getIndentBackground`

**Signature:** `getIndentBackground () → {any}`

获取分组行背景和左侧 toggle 区域背景；可以是颜色或者图片等

**Returns:** `any`

### `getIndentBackgroundDrawable`

**Signature:** `getIndentBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取分组行背景和左侧 toggle 区域背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getInteractorClasses`

**Signature:** `getInteractorClasses () → {Array.<string>}`

获取交互器类名数组

**Returns:** `Array.<string>`

### `getLabelColor`

**Signature:** `getLabelColor () → {any}`

获取属性文本颜色(默认用于属性值、属性名、分组名)

**Returns:** `any`

### `getLabelFont`

**Signature:** `getLabelFont () → {string}`

返回属性值文本字体，可重写自定义

**Returns:** `string`

### `getLayoutParams`

**Signature:** `getLayoutParams (key) → {any}`

获取布局参数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `key` | string | <optional> |

**Returns:** `any`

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

### `getNameAlign`

**Signature:** `getNameAlign (property) → {string}`

获取属性名的对齐方式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | [ht.ui.Property](ht.ui.Property.md) | 属性 |

**Returns:** `string`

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

### `getPropertyAt`

**Signature:** `getPropertyAt (event) → { ht.ui.Property }`

传入交互事件对象，返回坐标下的属性对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any | 事件对象 |

**Returns:** `[ht.ui.Property](ht.ui.Property.md)`

### `getPropertyColor`

**Signature:** `getPropertyColor (property, rowIndex) → {string}`

返回属性名文本颜色，可重写自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | [ht.ui.Property](ht.ui.Property.md) | 属性对象 |
| `rowIndex` | number | 行索引 |

**Returns:** `string`

### `getPropertyFont`

**Signature:** `getPropertyFont (property, rowIndex) → {string}`

返回属性名文本字体，可重写自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | [ht.ui.Property](ht.ui.Property.md) | 属性对象 |
| `rowIndex` | number | 行索引 |

**Returns:** `string`

### `getPropertyModel`

**Signature:** `getPropertyModel () → { ht.DataModel }`

获取属性模型

**Returns:** `[ht.DataModel](ht.DataModel.md)`

### `getPropertyName`

**Signature:** `getPropertyName (property) → {string}`

返回显示在左列的属性名，可重写自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | [ht.ui.Property](ht.ui.Property.md) |  |

**Returns:** `string`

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

### `getRowBackground`

**Signature:** `getRowBackground () → {any}`

获取行背景；可以是颜色或者图片等

**Returns:** `any`

### `getRowBackgroundDrawable`

**Signature:** `getRowBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取行背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getRowHeight`

**Signature:** `getRowHeight () → {number}`

获取行高

**Returns:** `number`

### `getRowHeightFunc`

**Signature:** `getRowHeightFunc () → {Object}`

获取行高函数，函数内可以根据不同的属性返回不同的高度值

**Returns:** `Object`

### `getRowIndex`

**Signature:** `getRowIndex (property) → {number}`

获取属性对象所在的行

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | [ht.ui.Property](ht.ui.Property.md) | 属性对象 |

**Returns:** `number`

### `getRowIndexAt`

**Signature:** `getRowIndexAt (event) → {number}`

获取 event 事件所在的行索引

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any | 事件对象 |

**Returns:** `number`

### `getRowLineColor`

**Signature:** `getRowLineColor () → {string}`

获取行线颜色

**Returns:** `string`

### `getRowLineSize`

**Signature:** `getRowLineSize () → {number}`

获取行线尺寸

**Returns:** `number`

### `getRows`

**Signature:** `getRows () → { ht.List }`

返回所有属性信息的集合，集合元素为 String 类型代表分组名，{data: d, property: p} 结构代表属性对象

**Returns:** `[ht.List](ht.List.md)`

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

### `getSelectionModel`

**Signature:** `getSelectionModel () → { ht.SelectionModel }`

获取选中模型

**Returns:** `[ht.SelectionModel](ht.SelectionModel.md)`

### `getSelectLabelColor`

**Signature:** `getSelectLabelColor () → {any}`

获取选中文本颜色(默认用于属性值、属性名)

**Returns:** `any`

### `getSelectProperty`

**Signature:** `getSelectProperty () → { ht.ui.Property }`

获取选中状态的属性

**Returns:** `[ht.ui.Property](ht.ui.Property.md)`

### `getSelectRowBackground`

**Signature:** `getSelectRowBackground () → {any}`

获取行选中背景；可以是颜色或者图片等

**Returns:** `any`

### `getSelectRowBackgroundDrawable`

**Signature:** `getSelectRowBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取行选中背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getSortFunc`

**Signature:** `getSortFunc () → {Object}`

获取排序函数

**Returns:** `Object`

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

获取工具提示文本内容，默认取出鼠标下的数据元素 data 和 property，然后返回 property.getToolTip(data, isPropertyValue, propertyView)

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

### `getUITheme`

**Signature:** `getUITheme () → { IndefiniteQuantityConfig }`

获取组件主题配置

**Returns:** `[IndefiniteQuantityConfig](global.md#IndefiniteQuantityConfig)`

### `getUncheckIcon`

**Signature:** `getUncheckIcon () → {any}`

获取非选中状态的多选图标，可以是颜色或者图片等

**Returns:** `any`

### `getUncheckIconDrawable`

**Signature:** `getUncheckIconDrawable () → { ht.ui.drawable.Drawable }`

获取非选中状态的多选图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getValueAlign`

**Signature:** `getValueAlign (property) → {string}`

获取属性值的对齐方式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | [ht.ui.Property](ht.ui.Property.md) | 属性 |

**Returns:** `string`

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

无效模型，下次刷新时会重新构建 rows

**Returns:** `void`

### `isCategorizable`

**Signature:** `isCategorizable () → {boolean}`

是否分组显示，默认为 true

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
| `e` | MouseEvent
\|

TouchEvent | 鼠标或 Touch 事件对象 |

**Returns:** `void`

### `isCloseToVScrollBar`

**Signature:** `isCloseToVScrollBar (e) → {void}`

事件的坐标是否接近垂直滚动条(接近的范围由 scrollBarActiveSize 决定)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | MouseEvent
\|

TouchEvent | 鼠标或 Touch 事件对象 |

**Returns:** `void`

### `isColumnLineVisible`

**Signature:** `isColumnLineVisible () → {boolean}`

获取列线是否可见，默认为 true

**Returns:** `boolean`

### `isDataModelEditable`

**Signature:** `isDataModelEditable () → {boolean}`

判断是否可以编辑 DataModel 属性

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

### `isEditable`

**Signature:** `isEditable () → {boolean}`

是否可编辑的总开关

**Returns:** `boolean`

### `isEditing`

**Signature:** `isEditing (data, property) → {boolean}`

是否正在编辑数据；如果 data 和 property 为空，返回值表示属性页是否处于编辑状态；

如果不为空，返回值表示是否正在编辑参数指定的 data 和 property

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | <optional> |
| `property` | [ht.ui.Property](ht.ui.Property.md) | <optional> |

**Returns:** `boolean`

### `isExpanded`

**Signature:** `isExpanded (categoryName) → {boolean}`

分组是否展开

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `categoryName` | string | 分组名 |

**Returns:** `boolean`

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

### `isPropertyEditable`

**Signature:** `isPropertyEditable (e, property) → {boolean}`

判断数据元素是否可编辑

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | any |  |
| `property` | [ht.ui.Property](ht.ui.Property.md) | <optional> |

**Returns:** `boolean`

### `isRedrawOnFocus`

**Signature:** `isRedrawOnFocus () → {boolean}`

判断组件获取或失去焦点时，是否重绘自身

**Returns:** `boolean`

### `isRowLineVisible`

**Signature:** `isRowLineVisible () → {boolean}`

判断行线是否可见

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

### `isToolTipEnabled`

**Signature:** `isToolTipEnabled () → {boolean}`

是否启用工具提示

**Returns:** `boolean`

### `isVisible`

**Signature:** `isVisible (property) → {boolean}`

判断属性是否可见；如果参数为空，表示当前组件是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | [ht.ui.Property](ht.ui.Property.md) | <optional> |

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

无效模型，下次刷新时会重新构建 rows，[invalidateModel](ht.ui.PropertyView.md#invalidateModel) 的缩写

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

### `makeDisabled`

**Signature:** `makeDisabled (disabled, disabledDiv) → {void}`

设置禁用组件样式，默认会将 disabedDiv 插入到组件内部

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `disabled` | boolean | 是否禁用 |
| `disabledDiv` | HTMLElement | 遮罩 div |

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

**Signature:** `onCollapsed (categoryName) → {void}`

合并分组时调用，可重写做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `categoryName` | string | 分组名 |

**Returns:** `void`

### `onExpanded`

**Signature:** `onExpanded (categoryName) → {void}`

展开分组时调用，可重写做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `categoryName` | string | 分组名 |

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

### `setCategorizable`

**Signature:** `setCategorizable (categorizable) → {void}`

设置是否分组显示

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `categorizable` | boolean | 是否分组 |

**Returns:** `void`

### `setCellPaddingLeft`

**Signature:** `setCellPaddingLeft (padding) → {void}`

设置属性名格子和属性值格子的右侧内边距

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `padding` | number | 右侧内边距 |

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

### `setColumnPosition`

**Signature:** `setColumnPosition (position) → {void}`

设置列线位置比例，默认值 0.5，允许范围为 0 ~ 1

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `position` | number | 比例值 |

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

### `setDataModelEditable`

**Signature:** `setDataModelEditable (editable) → {void}`

设置是否可以编辑 DataModel 属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `editable` | boolean | 是否可编辑 |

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

### `setEditable`

**Signature:** `setEditable (editable) → {void}`

设置可否编辑的总开关，每个属性对象可单独再控制

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `editable` | boolean | 是否可编辑 |

**Returns:** `void`

### `setEditorValidator`

**Signature:** `setEditorValidator (validator) → {void}`

设置编辑器验证函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `validator` | Object | 数据验证函数，格式为：function(olodValue, newValue, data, property, editor, editorView, endEdit) {}

其中最后一个参数 endEdit 表示是否要结束编辑，为 false 表示用户不打算结束编辑(比如假设 StringEditor 中文本框的 instant 为 true，每输入一个字符都会用 validator 验证且 endEdit 参数为 fale)

返回值为 true 表示 newValue 格式合法

返回值为 false 表示 newValue 格式不合法，同时阻止默认的停止编辑行为(让用户继续编辑)

返回值为 end 表示 newValue 不合法，同时结束编辑(仅在 endEdit 为 true 时起作用) |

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

### `setHoverLabelColor`

**Signature:** `setHoverLabelColor (color) → {void}`

设置选中文本颜色(默认用于属性值、属性名)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setHoverProperty`

**Signature:** `setHoverProperty (property) → {void}`

设置 hover 状态的属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | [ht.ui.Property](ht.ui.Property.md) | 属性对象 |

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

### `setIconHeight`

**Signature:** `setIconHeight (height) → {void}`

设置属性图标高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 高度值 |

**Returns:** `void`

### `setIconWidth`

**Signature:** `setIconWidth (width) → {void}`

设置属性图标宽度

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

设置左侧缩进，左侧空间用于绘制分组 toggle 图标，以及属性图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `indent` | number | 缩进值 |

**Returns:** `void`

### `setIndentBackground`

**Signature:** `setIndentBackground (background) → {void}`

设置分组行背景和左侧 toggle 区域背景；可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景 |

**Returns:** `void`

### `setIndentBackgroundDrawable`

**Signature:** `setIndentBackgroundDrawable (drawable) → {void}`

设置分组行背景和左侧 toggle 区域背景的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setLabelColor`

**Signature:** `setLabelColor (color) → {void}`

设置属性文本颜色(默认用于属性值、属性名、分组名)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setLabelFont`

**Signature:** `setLabelFont (font) → {void}`

设置属性名和属性值文本字体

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

### `setNameAlign`

**Signature:** `setNameAlign (align) → {void}`

设置属性名的对齐方式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `align` | string | 对齐方式，值为：left\|center\|right |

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

### `setProperties`

**Signature:** `setProperties (properties) → {void}`

以 json 的方式配置属性(设置)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `properties` | Array.<any> | json 属性 |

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

### `setRedrawOnFocus`

**Signature:** `setRedrawOnFocus (redrawOnFocus) → {void}`

设置组件获取或失去焦点时，是否重绘自身

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `redrawOnFocus` | boolean | 是否重绘自身 |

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
| `height` | number | 行高 |

**Returns:** `void`

### `setRowHeightFunc`

**Signature:** `setRowHeightFunc (func) → {void}`

设置行高函数，函数内可以根据不同的属性返回不同的高度值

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

设置选中文本颜色(默认用于属性值、属性名)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setSelectProperty`

**Signature:** `setSelectProperty (property) → {void}`

设置选中状态的属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | [ht.ui.Property](ht.ui.Property.md) | 属性对象 |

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

### `setSortFunc`

**Signature:** `setSortFunc (func) → {void}`

设置排序函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | Object | 排序函数 |

**Returns:** `void`

### `setStyle`

**Signature:** `setStyle (styleName) → {void}`

设置组件的样式名；如果有多个样式名，以空格分开，如：'header title'；注意此样式是指 HT 的样式，而非 CSS 样式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `styleName` | string | 样式名 |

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

### `setValueAlign`

**Signature:** `setValueAlign (align) → {void}`

设置属性值的对齐方式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `align` | string | 对齐方式，值为：left\|center\|right |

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

设置可见属性过滤器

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

获取选中模型，[getSelectionModel](ht.ui.PropertyView.md#getSelectionModel) 的缩写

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

**Signature:** `toggle (categoryName) → {void}`

切换分组展开合并状态

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `categoryName` | string | 分组名 |

**Returns:** `void`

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
