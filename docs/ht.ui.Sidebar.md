# ht.ui.Sidebar

- URL: https://www.hightopo.com/guide/doc/ht.ui.Sidebar.html
- Version: v8.1.5
- Kind: api

## Members

### `AccordionTree`

**Signature:** `AccordionTree ht.ui.Sidebar.AccordionTree`

### `PopupTree`

**Signature:** `PopupTree ht.ui.Sidebar.PopupTree`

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

### `addView`

**Signature:** `addView (view, params, index) → {void}`

将子组件加到容器中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `view` | [ht.ui.View](ht.ui.View.md)
\|

[ht.ui.TableRow](ht.ui.TableRow.md) |  |
| `params` | any | <optional> |
| `index` | number | <optional> |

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

### `adjustChildHeight`

**Signature:** `adjustChildHeight (child, height) → {number}`

布局器计算出子组件的高度，传入此函数进行验证，确保其不会大于 maxSize.height 或小于 minSize.height

返回值会被用于布局子组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `child` | [ht.ui.View](ht.ui.View.md) | 子组件 |
| `height` | number | 验证之前的高度 |

**Returns:** `number`

### `adjustChildWidth`

**Signature:** `adjustChildWidth (child, width) → {number}`

布局器计算出子组件的宽度，传入此函数进行验证，确保其不会大于 maxSize.width 或小于 minSize.width；

返回值会被用于布局子组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `child` | [ht.ui.View](ht.ui.View.md) | 子组件 |
| `width` | number | 验证之前的宽度 |

**Returns:** `number`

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

### `appendChildDOM`

**Signature:** `appendChildDOM (view, index) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `view` | [ht.ui.View](ht.ui.View.md) |  |
| `index` | number | <optional> |

**Returns:** `void`

### `checkPreferredSize`

**Signature:** `checkPreferredSize (property) → {void}`

检查首选尺寸，在某个属性变化后，是否需要更新

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string | 属性名 |

**Returns:** `void`

### `clear`

**Signature:** `clear () → {void}`

删除所有子组件

**Returns:** `void`

### `closeChildrenPopup`

**Signature:** `closeChildrenPopup () → {void}`

关闭所有子孙组件的弹出组件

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

获取或设置数据模型，没有参数时相当于 [getDataModel](ht.ui.Sidebar.md#getDataModel)，有参数时相当于 [setDataModel](ht.ui.Sidebar.md#setDataModel)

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

### `enableToolTip`

**Signature:** `enableToolTip () → {void}`

启用工具提示，同 setToolTipEnabled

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

### `findViewById`

**Signature:** `findViewById (id, recursive, skip) → { ht.ui.View }`

遍历子组件列表根据 id 查找匹配的子组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string
\|

number |  |
| `recursive` | boolean | <optional> |
| `skip` | boolean | <optional> |

**Returns:** `[ht.ui.View](ht.ui.View.md)`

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

### `getAccordionTree`

**Signature:** `getAccordionTree () → { ht.ui.Sidebar.AccordionTree }`

获取展开状态下内部的树组件

**Returns:** `[ht.ui.Sidebar.AccordionTree](ht.ui.Sidebar.AccordionTree.md)`

### `getAlign`

**Signature:** `getAlign () → {string}`

获取子组件在水平方向相对于容器的对齐方式

**Returns:** `string`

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

### `getChildAt`

**Signature:** `getChildAt (event) → { ht.ui.View }`

获取鼠标事件下的子组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | number
\|

MouseEvent
\|

TouchEvent
\|

Object |  |

**Returns:** `[ht.ui.View](ht.ui.View.md)`

### `getChildLayoutParams`

**Signature:** `getChildLayoutParams (child) → {any}`

获取子组件的 layoutParams

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `child` | [ht.ui.View](ht.ui.View.md) |  |

**Returns:** `any`

### `getChildren`

**Signature:** `getChildren () → { ht.List }`

获取子组件列表

**Returns:** `[ht.List](ht.List.md)`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类名

**Returns:** `string`

### `getColorMode`

**Signature:** `getColorMode () → {string}`

获取组件颜色模式

**Returns:** `string`

### `getContentBorderRadius`

**Signature:** `getContentBorderRadius () → {number}`

获取 contentDiv 圆角半径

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

### `getCursor`

**Signature:** `getCursor () → {string}`

获取鼠标样式(CSS 格式)

**Returns:** `string`

### `getDataIdAt`

**Signature:** `getDataIdAt (e) → {string|number}`

合并模式下，根据鼠标事件获取节点 id

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | MouseEvent
\|

TouchEvent | 鼠标或 Touch 事件对象 |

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

### `getEqualMode`

**Signature:** `getEqualMode () → {string}`

获取平分间距模式

**Returns:** `string`

### `getErrorMessage`

**Signature:** `getErrorMessage () → {string}`

获取错误信息

**Returns:** `string`

### `getExpandedHeaderBackground`

**Signature:** `getExpandedHeaderBackground () → {any}`

获取展开状态的标题行背景

**Returns:** `any`

### `getExpandedHeaderBackgroundDrawable`

**Signature:** `getExpandedHeaderBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取展开状态的标题行背景 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getExpandedHeaderIconTint`

**Signature:** `getExpandedHeaderIconTint () → {string}`

获取展开的 header 图标染色

**Returns:** `string`

### `getExpandedHeaderLabelColor`

**Signature:** `getExpandedHeaderLabelColor () → {string}`

获取展开状态的标题行文字颜色

**Returns:** `string`

### `getExpandedRowBackground`

**Signature:** `getExpandedRowBackground () → {any}`

获取展开状态的普通行背景

**Returns:** `any`

### `getExpandedRowBackgroundDrawable`

**Signature:** `getExpandedRowBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取展开状态的普通行背景 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getExpandedRowIconTint`

**Signature:** `getExpandedRowIconTint () → {string}`

获取展开的行图标染色

**Returns:** `string`

### `getExpandedRowLabelColor`

**Signature:** `getExpandedRowLabelColor () → {string}`

获取展开状态的普通行文字颜色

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

### `getGap`

**Signature:** `getGap () → {number}`

获取子组件之间的间距

**Returns:** `number`

### `getHeaderBackground`

**Signature:** `getHeaderBackground () → {any}`

获取标题行背景

**Returns:** `any`

### `getHeaderBackgroundDrawable`

**Signature:** `getHeaderBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取标题行背景 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getHeaderCollapseIcon`

**Signature:** `getHeaderCollapseIcon () → {any}`

获取标题行合并图标

**Returns:** `any`

### `getHeaderCollapseIconDrawable`

**Signature:** `getHeaderCollapseIconDrawable () → { ht.ui.drawable.Drawable }`

获取标题行合并图标 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getHeaderExpandIcon`

**Signature:** `getHeaderExpandIcon () → {any}`

获取标题行展开图标

**Returns:** `any`

### `getHeaderExpandIconDrawable`

**Signature:** `getHeaderExpandIconDrawable () → { ht.ui.drawable.Drawable }`

获取标题行展开图标 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getHeaderHeight`

**Signature:** `getHeaderHeight () → {number}`

获取标题行高度

**Returns:** `number`

### `getHeaderIconHeight`

**Signature:** `getHeaderIconHeight () → {number}`

获取 header 图标的高度

**Returns:** `number`

### `getHeaderIconTint`

**Signature:** `getHeaderIconTint () → {string}`

获取 header 图标染色

**Returns:** `string`

### `getHeaderIconWidth`

**Signature:** `getHeaderIconWidth () → {number}`

获取 header 图标的宽度

**Returns:** `number`

### `getHeaderLabelColor`

**Signature:** `getHeaderLabelColor () → {string}`

获取标题行文字颜色

**Returns:** `string`

### `getHeaderLabelFont`

**Signature:** `getHeaderLabelFont () → {string}`

获取标题行文字字体

**Returns:** `string`

### `getHeaderSeparatorColor`

**Signature:** `getHeaderSeparatorColor () → {string}`

获取标题行之间分割线的颜色

**Returns:** `string`

### `getHeaderSeparatorSize`

**Signature:** `getHeaderSeparatorSize () → {number}`

获取标题行之间的分割线的高度

**Returns:** `number`

### `getHeight`

**Signature:** `getHeight () → {number}`

获取组件的高度

**Returns:** `number`

### `getHoverDataId`

**Signature:** `getHoverDataId () → {string|number}`

合并模式下，获取 hover 状态下 data 的 id

**Returns:** `string`

### `getHoverHeaderBackground`

**Signature:** `getHoverHeaderBackground () → {any}`

获取 hover 状态的标题行背景

**Returns:** `any`

### `getHoverHeaderBackgroundDrawable`

**Signature:** `getHoverHeaderBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取 hover 状态的标题行背景 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getHoverHeaderCollapseIcon`

**Signature:** `getHoverHeaderCollapseIcon () → {any}`

获取 hover 状态的标题行合并图标

**Returns:** `any`

### `getHoverHeaderCollapseIconDrawable`

**Signature:** `getHoverHeaderCollapseIconDrawable () → { ht.ui.drawable.Drawable }`

获取 hover 状态的标题行合并图标 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getHoverHeaderExpandIcon`

**Signature:** `getHoverHeaderExpandIcon () → {any}`

获取 hover 状态的标题行展开图标

**Returns:** `any`

### `getHoverHeaderExpandIconDrawable`

**Signature:** `getHoverHeaderExpandIconDrawable () → { ht.ui.drawable.Drawable }`

获取 hover 状态的标题行展开图标 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getHoverHeaderIconTint`

**Signature:** `getHoverHeaderIconTint () → {string}`

获取 hover 状态 header 图标染色

**Returns:** `string`

### `getHoverHeaderLabelColor`

**Signature:** `getHoverHeaderLabelColor () → {string}`

获取 hover 状态的标题行文字颜色

**Returns:** `string`

### `getHoverRowBackground`

**Signature:** `getHoverRowBackground () → {any}`

获取 hover 状态的普通行背景

**Returns:** `any`

### `getHoverRowBackgroundDrawable`

**Signature:** `getHoverRowBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取 hover 状态的普通行背景 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getHoverRowCollapseIcon`

**Signature:** `getHoverRowCollapseIcon () → {any}`

获取 hover 状态的普通行合并图标

**Returns:** `any`

### `getHoverRowCollapseIconDrawable`

**Signature:** `getHoverRowCollapseIconDrawable () → { ht.ui.drawable.Drawable }`

获取 hover 状态的普通行合并图标 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getHoverRowExpandIcon`

**Signature:** `getHoverRowExpandIcon () → {any}`

获取 hover 状态的普通行展开图标

**Returns:** `any`

### `getHoverRowExpandIconDrawable`

**Signature:** `getHoverRowExpandIconDrawable () → { ht.ui.drawable.Drawable }`

获取 hover 状态的普通行展开图标 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getHoverRowIconTint`

**Signature:** `getHoverRowIconTint () → {string}`

获取 hover 状态行图标染色

**Returns:** `string`

### `getHoverRowLabelColor`

**Signature:** `getHoverRowLabelColor () → {string}`

获取 hover 状态的普通行文字颜色

**Returns:** `string`

### `getIconGap`

**Signature:** `getIconGap () → {number}`

获取图标和文字之间的间距

**Returns:** `number`

### `getId`

**Signature:** `getId () → {any}`

获取唯一标识，根据标识可快速查找到组件

**Returns:** `any`

### `getIndent`

**Signature:** `getIndent () → {number}`

获取行缩进

**Returns:** `number`

### `getInteractorClasses`

**Signature:** `getInteractorClasses () → {Array.<string>}`

获取交互器类名数组

**Returns:** `Array.<string>`

### `getLayoutParams`

**Signature:** `getLayoutParams (key) → {any}`

获取布局参数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `key` | string | <optional> |

**Returns:** `any`

### `getListDatas`

**Signature:** `getListDatas () → {Array.<any>}`

获取当前排序下，行数据集合

**Returns:** `Array.<any>`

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

### `getMessageGap`

**Signature:** `getMessageGap () → {number}`

获取消息气泡之间的间距

**Returns:** `number`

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

### `getOverflow`

**Signature:** `getOverflow () → {"auto"|"clip"|"hidden"|"visible"|"scroll"}`

获取 overflow

**Returns:** `"auto"`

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

### `getPopupDirection`

**Signature:** `getPopupDirection () → {string}`

获取合并状态下的弹出树的弹出方向

**Returns:** `string`

### `getPopupOffsetX`

**Signature:** `getPopupOffsetX () → {number}`

获取弹出树组件显示位置 x 方向偏移值

**Returns:** `number`

### `getPopupOffsetY`

**Signature:** `getPopupOffsetY () → {number}`

获取弹出树组件显示位置 y 方向偏移值

**Returns:** `number`

### `getPopupRowBackground`

**Signature:** `getPopupRowBackground () → {any}`

获取弹出树组件行背景

**Returns:** `any`

### `getPopupRowBackgroundDrawable`

**Signature:** `getPopupRowBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取弹出树组件行背景 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getPopupSeparatorColor`

**Signature:** `getPopupSeparatorColor () → {string}`

获取弹出树组件与 Sidebar 组件之间的分隔线的颜色

**Returns:** `string`

### `getPopupTree`

**Signature:** `getPopupTree () → { ht.ui.Sidebar.PopupTree }`

获取合并状态下的弹出树组件

**Returns:** `[ht.ui.Sidebar.PopupTree](ht.ui.Sidebar.PopupTree.md)`

### `getPreferredSize`

**Signature:** `getPreferredSize () → {Object}`

获取 preferredSize，preferredSize 表示组件自身最合适的尺寸，布局器布局时会考虑此尺寸；

如果用户没有设置，则调用 figurePreferredSize 计算

**Returns:** `Object`

### `getPreferredSizeProperties`

**Signature:** `getPreferredSizeProperties () → {any}`

获取 preferredSize 属性映射表，格式为：{'border': true ...}；这些属性变化会重新计算 preferredSize

**Returns:** `any`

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

获取普通行背景

**Returns:** `any`

### `getRowBackgroundDrawable`

**Signature:** `getRowBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取普通行背景 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getRowCollapseIcon`

**Signature:** `getRowCollapseIcon () → {any}`

获取普通行合并图标

**Returns:** `any`

### `getRowCollapseIconDrawable`

**Signature:** `getRowCollapseIconDrawable () → { ht.ui.drawable.Drawable }`

获取普通行合并图标 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getRowExpandIcon`

**Signature:** `getRowExpandIcon () → {any}`

获取普通行展开图标

**Returns:** `any`

### `getRowExpandIconDrawable`

**Signature:** `getRowExpandIconDrawable () → { ht.ui.drawable.Drawable }`

获取普通行展开图标 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getRowHeight`

**Signature:** `getRowHeight () → {number}`

获取普通行高度

**Returns:** `number`

### `getRowIconHeight`

**Signature:** `getRowIconHeight () → {number}`

获取行图标的高度

**Returns:** `number`

### `getRowIconTint`

**Signature:** `getRowIconTint () → {string}`

获取行图标染色

**Returns:** `string`

### `getRowIconWidth`

**Signature:** `getRowIconWidth () → {number}`

获取行图标的宽度

**Returns:** `number`

### `getRowLabelColor`

**Signature:** `getRowLabelColor () → {string}`

获取普通行文字颜色

**Returns:** `string`

### `getRowLabelFont`

**Signature:** `getRowLabelFont () → {string}`

获取普通行文字字体

**Returns:** `string`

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

获取滚动条模式，支持 'on'|'off'|'auto'|'hidden'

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

### `getSelectHeaderBackground`

**Signature:** `getSelectHeaderBackground () → {any}`

获取选中的标题行背景

**Returns:** `any`

### `getSelectHeaderBackgroundDrawable`

**Signature:** `getSelectHeaderBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取选中的标题行背景 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getSelectHeaderCollapseIcon`

**Signature:** `getSelectHeaderCollapseIcon () → {any}`

获取选中状态的标题行合并图标

**Returns:** `any`

### `getSelectHeaderCollapseIconDrawable`

**Signature:** `getSelectHeaderCollapseIconDrawable () → { ht.ui.drawable.Drawable }`

获取选中状态的标题行合并图标 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getSelectHeaderExpandIcon`

**Signature:** `getSelectHeaderExpandIcon () → {any}`

获取选中状态的标题行展开图标

**Returns:** `any`

### `getSelectHeaderExpandIconDrawable`

**Signature:** `getSelectHeaderExpandIconDrawable () → { ht.ui.drawable.Drawable }`

获取选中状态的标题行展开图标 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getSelectHeaderIconTint`

**Signature:** `getSelectHeaderIconTint () → {string}`

获取选中的 header 图标染色

**Returns:** `string`

### `getSelectHeaderLabelColor`

**Signature:** `getSelectHeaderLabelColor () → {string}`

获取选中状态的标题行文字颜色

**Returns:** `string`

### `getSelectRowBackground`

**Signature:** `getSelectRowBackground () → {any}`

获取选中的普通行背景

**Returns:** `any`

### `getSelectRowBackgroundDrawable`

**Signature:** `getSelectRowBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取选中的普通行背景 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getSelectRowCollapseIcon`

**Signature:** `getSelectRowCollapseIcon () → {any}`

获取选中状态的普通行合并图标

**Returns:** `any`

### `getSelectRowCollapseIconDrawable`

**Signature:** `getSelectRowCollapseIconDrawable () → { ht.ui.drawable.Drawable }`

获取选中状态的普通行合并图标 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getSelectRowExpandIcon`

**Signature:** `getSelectRowExpandIcon () → {any}`

获取选中状态的普通行展开图标

**Returns:** `any`

### `getSelectRowExpandIconDrawable`

**Signature:** `getSelectRowExpandIconDrawable () → { ht.ui.drawable.Drawable }`

获取选中状态的普通行展开图标 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getSelectRowIconTint`

**Signature:** `getSelectRowIconTint () → {string}`

获取选中的行图标染色

**Returns:** `string`

### `getSelectRowLabelColor`

**Signature:** `getSelectRowLabelColor () → {string}`

获取选中状态的普通行文字颜色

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

**Signature:** `getToolTip (event) → {string}`

获取工具提示文本内容

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any | <optional> |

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

### `getVAlign`

**Signature:** `getVAlign () → {string}`

获取子组件相对容器的垂直方向方式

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

### `getVisibleChildren`

**Signature:** `getVisibleChildren () → { ht.List }`

获取可见的子组件列表

**Returns:** `[ht.List](ht.List.md)`

### `getVisibleFunc`

**Signature:** `getVisibleFunc () → {Object}`

设置可见过滤器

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

### `hidePopup`

**Signature:** `hidePopup () → {void}`

隐藏弹出树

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

### `isCollapsedMode`

**Signature:** `isCollapsedMode () → {boolean}`

判断是否为合并模式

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

### `isFloatLayout`

**Signature:** `isFloatLayout () → {boolean}`

获取组件是否浮动布局

**Returns:** `boolean`

### `isFocusable`

**Signature:** `isFocusable () → {boolean}`

组件是否可以获取焦点

**Returns:** `boolean`

### `isHeaderSeparatorVisible`

**Signature:** `isHeaderSeparatorVisible () → {boolean}`

标题行之间的分割线是否可见

**Returns:** `boolean`

### `isHScrollable`

**Signature:** `isHScrollable () → {boolean}`

判断容器是否可以水平滚动(即 scrollRect.width > viewRect.width)

**Returns:** `boolean`

### `isInDOM`

**Signature:** `isInDOM () → {boolean}`

判断组件是否在 DOM 树中

**Returns:** `boolean`

### `isLazyValidate`

**Signature:** `isLazyValidate () → {boolean}`

判断组件是否延迟刷新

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

### `isPopupHeaderVisible`

**Signature:** `isPopupHeaderVisible () → {boolean}`

判断弹出树组件 header 是否可见

**Returns:** `boolean`

### `isPopupSeparatorVisible`

**Signature:** `isPopupSeparatorVisible () → {boolean}`

判断弹出树组件与 Sidebar 组件之间的分隔线是否可见

**Returns:** `boolean`

### `isPreferredSizeSet`

**Signature:** `isPreferredSizeSet () → {boolean}`

判断 preferredSize 是否被设置(如果为 true, 组件不再调用 figurePreferredSize 自动计算)

**Returns:** `boolean`

### `isRedrawOnFocus`

**Signature:** `isRedrawOnFocus () → {boolean}`

判断组件获取或失去焦点时，是否重绘自身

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

### `isShowing`

**Signature:** `isShowing () → {boolean}`

弹出树是否处于弹出状态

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

### `isUseChildSelectStateForParent`

**Signature:** `isUseChildSelectStateForParent () → {boolean}`

当子节点被选中时，父节点是否显示选中背景、图标

**Returns:** `boolean`

### `isVisible`

**Signature:** `isVisible () → {boolean}`

判断组件是否可见

**Returns:** `boolean`

### `isVScrollable`

**Signature:** `isVScrollable () → {boolean}`

判断容器是否可以垂直滚动(即 scrollRect.height > viewRect.height)

**Returns:** `boolean`

### `iv`

**Signature:** `iv (forceLayoutChildren) → {void}`

使组件无效化

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `forceLayoutChildren` | boolean | <optional> |

**Returns:** `void`

### `layoutChild`

**Signature:** `layoutChild (child, x, y, width, height) → {void}`

布局子组件，设置组件的 x、y 坐标以及宽高并调用子组件的 validate；

如果自定义布局器，一般需要在 validateImpl 函数中调用此函数对子组件进行布局

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `child` | [ht.ui.View](ht.ui.View.md) | 要布局的子组件 |
| `x` | number | 组件的 x 坐标 |
| `y` | number | 组件的 y 坐标 |
| `width` | number | 组件的宽度 |
| `height` | number | 组件的高度 |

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

### `removeView`

**Signature:** `removeView (view) → {void}`

将子组件从容器中删除

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `view` | [ht.ui.View](ht.ui.View.md) | 要删除的子组件 |

**Returns:** `void`

### `removeViewAt`

**Signature:** `removeViewAt (index) → {void}`

删除容器子组件列表中对应下标为 index 的子组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `index` | number | 子组件下标 |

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

### `setAlign`

**Signature:** `setAlign (vAlign) → {void}`

设置子组件在水平方向相对于容器的对齐方式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `vAlign` | string | 对齐方式：'left'\|'center'\|'right' |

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

### `setChildren`

**Signature:** `setChildren (children) → {void}`

设置子组件，会覆盖容器原有子组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `children` | Array.<any> | 子组件集合 |

**Returns:** `void`

### `setCollapsedMode`

**Signature:** `setCollapsedMode (mode) → {void}`

设置是否为合并模式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `mode` | boolean | 是否为合并模式 |

**Returns:** `void`

### `setColorMode`

**Signature:** `setColorMode (mode) → {void}`

设置组件颜色模式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `mode` | string | 颜色模式 |

**Returns:** `void`

### `setContentBorderRadius`

**Signature:** `setContentBorderRadius (borderRadius) → {void}`

设置 contentDiv 圆角半径

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `borderRadius` | number | contentDiv 圆角半径 |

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

设置数据模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `dataModel` | [ht.DataModel](ht.DataModel.md) | 数据模型 |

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

### `setEqualMode`

**Signature:** `setEqualMode (mode) → {void}`

设置平分间距模式；在这种模式下，子组件之间使用相同的间距

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `mode` | string | 平分间距模式，可选值有：'space-between'\|'space-around'\|'space-evenly' |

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

### `setExpandedHeaderBackground`

**Signature:** `setExpandedHeaderBackground (background) → {void}`

设置展开状态的标题行背景

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景，值为任意 Drawable 值(颜色值、图片名、图片路径等，参考 UI 产品包入门手册) |

**Returns:** `void`

### `setExpandedHeaderBackgroundDrawable`

**Signature:** `setExpandedHeaderBackgroundDrawable (drawable) → {void}`

设置展开状态的标题行背景 Drawable

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) |  |

**Returns:** `void`

### `setExpandedHeaderIconTint`

**Signature:** `setExpandedHeaderIconTint (iconTint) → {void}`

设置展开的 header 图标染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconTint` | string | 图标染色 |

**Returns:** `void`

### `setExpandedHeaderLabelColor`

**Signature:** `setExpandedHeaderLabelColor (color) → {void}`

设置展开状态的标题行文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setExpandedRowBackground`

**Signature:** `setExpandedRowBackground (background) → {void}`

设置展开状态的普通行背景

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景，值为任意 Drawable 值(颜色值、图片名、图片路径等，参考 UI 产品包入门手册) |

**Returns:** `void`

### `setExpandedRowBackgroundDrawable`

**Signature:** `setExpandedRowBackgroundDrawable (drawable) → {void}`

设置展开状态的普通行背景 Drawable

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) |  |

**Returns:** `void`

### `setExpandedRowIconTint`

**Signature:** `setExpandedRowIconTint (iconTint) → {void}`

设置展开的行图标染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconTint` | string | 图标染色 |

**Returns:** `void`

### `setExpandedRowLabelColor`

**Signature:** `setExpandedRowLabelColor (color) → {void}`

设置展开状态的普通行文字颜色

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

### `setGap`

**Signature:** `setGap (gap) → {void}`

设置子组件之间的间距

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gap` | number | 距离值 |

**Returns:** `void`

### `setHeaderBackground`

**Signature:** `setHeaderBackground (background) → {void}`

设置标题行背景

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景，值为任意 Drawable 值(颜色值、图片名、图片路径等，参考 UI 产品包入门手册) |

**Returns:** `void`

### `setHeaderBackgroundDrawable`

**Signature:** `setHeaderBackgroundDrawable (drawable) → {void}`

设置标题行背景 Drawable

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) |  |

**Returns:** `void`

### `setHeaderCollapseIcon`

**Signature:** `setHeaderCollapseIcon (icon) → {void}`

设置标题行合并图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any |  |

**Returns:** `void`

### `setHeaderCollapseIconDrawable`

**Signature:** `setHeaderCollapseIconDrawable (drawable) → {void}`

设置标题行合并图标 Drawable

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setHeaderExpandIcon`

**Signature:** `setHeaderExpandIcon (icon) → {void}`

设置标题行展开图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any |  |

**Returns:** `void`

### `setHeaderExpandIconDrawable`

**Signature:** `setHeaderExpandIconDrawable (drawable) → {void}`

设置标题行展开图标 Drawable

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setHeaderHeight`

**Signature:** `setHeaderHeight (height) → {void}`

设置标题行高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 高度值 |

**Returns:** `void`

### `setHeaderIconHeight`

**Signature:** `setHeaderIconHeight (height) → {void}`

设置 header 图标的高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number |  |

**Returns:** `void`

### `setHeaderIconTint`

**Signature:** `setHeaderIconTint (iconTint) → {void}`

设置 header 图标染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconTint` | string | 图标染色 |

**Returns:** `void`

### `setHeaderIconWidth`

**Signature:** `setHeaderIconWidth (width) → {void}`

设置 header 图标的宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 图标宽度 |

**Returns:** `void`

### `setHeaderLabelColor`

**Signature:** `setHeaderLabelColor (color) → {void}`

设置标题行文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setHeaderLabelFont`

**Signature:** `setHeaderLabelFont (font) → {void}`

设置标题行文字字体

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `font` | string | 字体 |

**Returns:** `void`

### `setHeaderSeparatorColor`

**Signature:** `setHeaderSeparatorColor (color) → {void}`

设置标题行之间分割线的颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setHeaderSeparatorSize`

**Signature:** `setHeaderSeparatorSize (size) → {void}`

设置标题行之间的分割线的高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `size` | number | 高度值 |

**Returns:** `void`

### `setHeaderSeparatorVisible`

**Signature:** `setHeaderSeparatorVisible (visible) → {void}`

设置标题行之间的分割线是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `visible` | boolean | 是否可见 |

**Returns:** `void`

### `setHeight`

**Signature:** `setHeight (height) → {void}`

设置组件的高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 组件高度 |

**Returns:** `void`

### `setHoverDataId`

**Signature:** `setHoverDataId (id) → {void}`

合并模式下，通过 id 设置 hover 状态下的 data

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string
\|

number | 节点 id |

**Returns:** `void`

### `setHoverHeaderBackground`

**Signature:** `setHoverHeaderBackground (background) → {void}`

设置 hover 状态的标题行背景

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景，值为任意 Drawable 值(颜色值、图片名、图片路径等，参考 UI 产品包入门手册) |

**Returns:** `void`

### `setHoverHeaderBackgroundDrawable`

**Signature:** `setHoverHeaderBackgroundDrawable (drawable) → {void}`

设置 hover 状态的标题行背景 Drawable

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) |  |

**Returns:** `void`

### `setHoverHeaderCollapseIcon`

**Signature:** `setHoverHeaderCollapseIcon (icon) → {void}`

设置 hover 状态的标题行合并图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any |  |

**Returns:** `void`

### `setHoverHeaderCollapseIconDrawable`

**Signature:** `setHoverHeaderCollapseIconDrawable (drawable) → {void}`

设置 hover 状态的标题行合并图标 Drawable

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setHoverHeaderExpandIcon`

**Signature:** `setHoverHeaderExpandIcon (icon) → {void}`

设置 hover 状态的标题行展开图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any |  |

**Returns:** `void`

### `setHoverHeaderExpandIconDrawable`

**Signature:** `setHoverHeaderExpandIconDrawable (drawable) → {void}`

设置 hover 状态的标题行展开图标 Drawable

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setHoverHeaderIconTint`

**Signature:** `setHoverHeaderIconTint (iconTint) → {void}`

设置 hover 状态 header 图标染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconTint` | string | 图标染色 |

**Returns:** `void`

### `setHoverHeaderLabelColor`

**Signature:** `setHoverHeaderLabelColor (color) → {void}`

设置 hover 状态的标题行文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setHoverRowBackground`

**Signature:** `setHoverRowBackground (background) → {void}`

设置 hover 状态的普通行背景

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景，值为任意 Drawable 值(颜色值、图片名、图片路径等，参考 UI 产品包入门手册) |

**Returns:** `void`

### `setHoverRowBackgroundDrawable`

**Signature:** `setHoverRowBackgroundDrawable (drawable) → {void}`

设置 hover 状态的普通行背景 Drawable

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) |  |

**Returns:** `void`

### `setHoverRowCollapseIcon`

**Signature:** `setHoverRowCollapseIcon (icon) → {void}`

设置 hover 状态的普通行合并图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any |  |

**Returns:** `void`

### `setHoverRowCollapseIconDrawable`

**Signature:** `setHoverRowCollapseIconDrawable (drawable) → {void}`

设置 hover 状态的普通行合并图标 Drawable

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setHoverRowExpandIcon`

**Signature:** `setHoverRowExpandIcon (icon) → {void}`

设置 hover 状态的普通行展开图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any |  |

**Returns:** `void`

### `setHoverRowExpandIconDrawable`

**Signature:** `setHoverRowExpandIconDrawable (drawable) → {void}`

设置 hover 状态的普通行展开图标 Drawable

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setHoverRowIconTint`

**Signature:** `setHoverRowIconTint (iconTint) → {void}`

设置 hover 状态行图标染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconTint` | string | 图标染色 |

**Returns:** `void`

### `setHoverRowLabelColor`

**Signature:** `setHoverRowLabelColor (color) → {void}`

设置 hover 状态的普通行文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setIconGap`

**Signature:** `setIconGap (gap) → {void}`

设置图标和文字之间的间距

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gap` | number | 间距值 |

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

设置行缩进

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `indent` | number | 缩进值 |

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

### `setLazyValidate`

**Signature:** `setLazyValidate (lazyValidate) → {void}`

设置组件是否延迟刷新

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `lazyValidate` | boolean | 是否延迟刷新 |

**Returns:** `void`

### `setListDatas`

**Signature:** `setListDatas (datas) → {void}`

设置数据集合

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `datas` | Array.<any> | 数据集合 |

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

### `setMessageGap`

**Signature:** `setMessageGap (gap) → {void}`

设置消息气泡之间的间距

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gap` | number | 间距 |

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

### `setOverflow`

**Signature:** `setOverflow (overflow) → {void}`

设置 overflow

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `overflow` | "auto"
\|

"clip"
\|

"hidden"
\|

"visible"
\|

"scroll" |  |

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

### `setPopupDirection`

**Signature:** `setPopupDirection (direction) → {void}`

设置合并状态下的弹出树的弹出方向

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `direction` | string | 弹出方向，值为 'left'\|'right' |

**Returns:** `void`

### `setPopupHeaderVisible`

**Signature:** `setPopupHeaderVisible (visible) → {void}`

设置弹出树组件 header 是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `visible` | boolean | 是否可见 |

**Returns:** `void`

### `setPopupOffsetX`

**Signature:** `setPopupOffsetX (offset) → {void}`

设置弹出树组件显示位置 x 方向偏移值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `offset` | number | 偏移值 |

**Returns:** `void`

### `setPopupOffsetY`

**Signature:** `setPopupOffsetY (offset) → {void}`

设置弹出树组件显示位置 y 方向偏移值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `offset` | number | 偏移值 |

**Returns:** `void`

### `setPopupRowBackground`

**Signature:** `setPopupRowBackground (background) → {void}`

设置弹出树组件行背景

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景，值为任意 Drawable 值(颜色值、图片名、图片路径等，参考 UI 产品包入门手册) |

**Returns:** `void`

### `setPopupRowBackgroundDrawable`

**Signature:** `setPopupRowBackgroundDrawable (drawable) → {void}`

设置弹出树组件行背景 Drawable

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) |  |

**Returns:** `void`

### `setPopupSeparatorColor`

**Signature:** `setPopupSeparatorColor (color) → {void}`

设置弹出树组件与 Sidebar 组件之间的分隔线的颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setPopupSeparatorVisible`

**Signature:** `setPopupSeparatorVisible (visible) → {void}`

设置弹出树组件与 Sidebar 组件之间的分隔线是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `visible` | boolean | 是否可见 |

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

设置普通行背景

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景，值为任意 Drawable 值(颜色值、图片名、图片路径等，参考 UI 产品包入门手册) |

**Returns:** `void`

### `setRowBackgroundDrawable`

**Signature:** `setRowBackgroundDrawable (drawable) → {void}`

设置普通行背景 Drawable

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) |  |

**Returns:** `void`

### `setRowCollapseIcon`

**Signature:** `setRowCollapseIcon (icon) → {void}`

设置普通行合并图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any |  |

**Returns:** `void`

### `setRowCollapseIconDrawable`

**Signature:** `setRowCollapseIconDrawable (drawable) → {void}`

设置普通行合并图标 Drawable

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setRowExpandIcon`

**Signature:** `setRowExpandIcon (icon) → {void}`

设置普通行展开图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any |  |

**Returns:** `void`

### `setRowExpandIconDrawable`

**Signature:** `setRowExpandIconDrawable (drawable) → {void}`

设置普通行展开图标 Drawable

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setRowHeight`

**Signature:** `setRowHeight (height) → {void}`

设置普通行高度值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 高度值 |

**Returns:** `void`

### `setRowIconHeight`

**Signature:** `setRowIconHeight (height) → {void}`

设置行图标的高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number |  |

**Returns:** `void`

### `setRowIconTint`

**Signature:** `setRowIconTint (iconTint) → {void}`

设置行图标染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconTint` | string | 图标染色 |

**Returns:** `void`

### `setRowIconWidth`

**Signature:** `setRowIconWidth (width) → {void}`

设置行图标的宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 图标宽度 |

**Returns:** `void`

### `setRowLabelColor`

**Signature:** `setRowLabelColor (color) → {void}`

设置普通行文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setRowLabelFont`

**Signature:** `setRowLabelFont (font) → {void}`

设置普通行文字字体

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `font` | string | 字体 |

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
| `mode` | string | 滚动条模式，可选值为：'on'\|'off'\|'auto'\|'hidden' |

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

### `setSelectHeaderBackground`

**Signature:** `setSelectHeaderBackground (background) → {void}`

设置选中的标题行背景

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景，值为任意 Drawable 值(颜色值、图片名、图片路径等，参考 UI 产品包入门手册) |

**Returns:** `void`

### `setSelectHeaderBackgroundDrawable`

**Signature:** `setSelectHeaderBackgroundDrawable (drawable) → {void}`

设置选中的标题行背景 Drawable

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) |  |

**Returns:** `void`

### `setSelectHeaderCollapseIcon`

**Signature:** `setSelectHeaderCollapseIcon (icon) → {void}`

设置选中状态的标题行合并图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any |  |

**Returns:** `void`

### `setSelectHeaderCollapseIconDrawable`

**Signature:** `setSelectHeaderCollapseIconDrawable (drawable) → {void}`

设置选中状态的标题行合并图标 Drawable

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setSelectHeaderExpandIcon`

**Signature:** `setSelectHeaderExpandIcon (icon) → {void}`

设置选中状态的标题行展开图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any |  |

**Returns:** `void`

### `setSelectHeaderExpandIconDrawable`

**Signature:** `setSelectHeaderExpandIconDrawable (drawable) → {void}`

设置选中状态的标题行展开图标 Drawable

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setSelectHeaderIconTint`

**Signature:** `setSelectHeaderIconTint (iconTint) → {void}`

设置选中的 header 图标染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconTint` | string | 图标染色 |

**Returns:** `void`

### `setSelectHeaderLabelColor`

**Signature:** `setSelectHeaderLabelColor (color) → {void}`

设置选中状态的标题行文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setSelectRowBackground`

**Signature:** `setSelectRowBackground (background) → {void}`

设置选中的普通行背景

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景，值为任意 Drawable 值(颜色值、图片名、图片路径等，参考 UI 产品包入门手册) |

**Returns:** `void`

### `setSelectRowBackgroundDrawable`

**Signature:** `setSelectRowBackgroundDrawable (drawable) → {void}`

设置选中的普通行背景 Drawable

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) |  |

**Returns:** `void`

### `setSelectRowCollapseIcon`

**Signature:** `setSelectRowCollapseIcon (icon) → {void}`

设置选中状态的普通行合并图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any |  |

**Returns:** `void`

### `setSelectRowCollapseIconDrawable`

**Signature:** `setSelectRowCollapseIconDrawable (drawable) → {void}`

设置选中状态的普通行合并图标 Drawable

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setSelectRowExpandIcon`

**Signature:** `setSelectRowExpandIcon (icon) → {void}`

设置选中状态的普通行展开图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any |  |

**Returns:** `void`

### `setSelectRowExpandIconDrawable`

**Signature:** `setSelectRowExpandIconDrawable (drawable) → {void}`

设置选中状态的普通行展开图标 Drawable

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setSelectRowIconTint`

**Signature:** `setSelectRowIconTint (iconTint) → {void}`

设置选中的行图标染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconTint` | string | 图标染色 |

**Returns:** `void`

### `setSelectRowLabelColor`

**Signature:** `setSelectRowLabelColor (color) → {void}`

设置选中状态的普通行文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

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

设置水平和垂直滚动值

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

### `setUseChildSelectStateForParent`

**Signature:** `setUseChildSelectStateForParent (use) → {void}`

设置当子节点被选中时，父节点是否显示选中背景、图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `use` | boolean |  |

**Returns:** `void`

### `setVAlign`

**Signature:** `setVAlign (vAlign) → {void}`

设置子组件相对容器的垂直对齐方式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `vAlign` | string | 垂直对齐方式，可选值有：'top'\|'middle'\|'bottom' |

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

获取可见过滤器函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | Object |  |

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

### `updateScrollBar`

**Signature:** `updateScrollBar (width, height, scrollWidth, scrollHeight) → {void}`

更新滚动条；如果布局器需要滚动条，应该在 validateImpl 函数的末尾调用此函数更新滚动条

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 组件布局宽度 |
| `height` | number | 组件布局高度 |
| `scrollWidth` | number | 组件内容宽度 |
| `scrollHeight` | number | 组件内容高度 |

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
