# ht.ui.BorderLayout(properties)

- URL: https://www.hightopo.com/guide/doc/ht.ui.BorderLayout.html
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

### `getActiveSplitter`

**Signature:** `getActiveSplitter () → {any}`

获取 active 状态的分隔条的背景，可以是颜色或者图片等

**Returns:** `any`

### `getActiveSplitterDrawable`

**Signature:** `getActiveSplitterDrawable () → { ht.ui.drawable.Drawable }`

获取 active 状态的分隔条的背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getActiveToggle`

**Signature:** `getActiveToggle () → {any}`

获取 active 状态的展开合并图标，可以是颜色或者图片等

**Returns:** `any`

### `getActiveToggleDrawable`

**Signature:** `getActiveToggleDrawable () → { ht.ui.drawable.Drawable }`

获取 active 状态的展开合并图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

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

### `getBottomHeight`

**Signature:** `getBottomHeight () → {number}`

获取底部区域高度

**Returns:** `number`

### `getBottomSplitterHitSize`

**Signature:** `getBottomSplitterHitSize () → {number}`

获取下分隔条交互高度

**Returns:** `number`

### `getBottomSplitterSize`

**Signature:** `getBottomSplitterSize () → {number}`

获取下分隔条显示高度

**Returns:** `number`

### `getBottomTogglePosition`

**Signature:** `getBottomTogglePosition () → {number}`

获取下展开合并图标的位置

**Returns:** `number`

### `getBottomToggleSize`

**Signature:** `getBottomToggleSize () → {number}`

获取下展开合并图标的宽度

**Returns:** `number`

### `getBottomView`

**Signature:** `getBottomView () → { ht.ui.View }`

获取底部区域内的子组件

**Returns:** `[ht.ui.View](ht.ui.View.md)`

### `getBoxShadow`

**Signature:** `getBoxShadow () → {string}`

获取 CSS 阴影值

**Returns:** `string`

### `getCenterView`

**Signature:** `getCenterView () → { ht.ui.View }`

获取中间区域内的子组件

**Returns:** `[ht.ui.View](ht.ui.View.md)`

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

### `getChildByRegion`

**Signature:** `getChildByRegion (region) → { ht.ui.View }`

获取指定区域内的子组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `region` | string | 区域，可选值为：'top'\|'right'\|'bottom'\|'left'\|'center' |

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

### `getDisabledBackground`

**Signature:** `getDisabledBackground () → {any}`

组件被禁用时，遮罩的背景；这个值被设置到遮罩 div 的 background 样式上，因此可以使用所有 CSS 支持的 background 类型

**Returns:** `any`

### `getDOMProperties`

**Signature:** `getDOMProperties () → {any}`

获取 DOM 属性映射表，格式为：{'width': true ...}；这些属性发生变化才会更新 DOM 结构，否则只需要绘制内容即可

**Returns:** `any`

### `getErrorMessage`

**Signature:** `getErrorMessage () → {string}`

获取错误信息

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

### `getHoverSplitter`

**Signature:** `getHoverSplitter () → {any}`

获取 hover 状态的分隔条的背景，可以是颜色或者图片等

**Returns:** `any`

### `getHoverSplitterDrawable`

**Signature:** `getHoverSplitterDrawable () → { ht.ui.drawable.Drawable }`

获取 hover 状态的分隔条的背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getHoverToggle`

**Signature:** `getHoverToggle () → {any}`

获取 hover 状态的展开合并图标，可以是颜色或者图片等

**Returns:** `any`

### `getHoverToggleDrawable`

**Signature:** `getHoverToggleDrawable () → { ht.ui.drawable.Drawable }`

获取 hover 状态的展开合并图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getId`

**Signature:** `getId () → {any}`

获取唯一标识，根据标识可快速查找到组件

**Returns:** `any`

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

### `getLeftSplitterHitSize`

**Signature:** `getLeftSplitterHitSize () → {number}`

获取左分隔条交互宽度

**Returns:** `number`

### `getLeftSplitterSize`

**Signature:** `getLeftSplitterSize () → {number}`

获取左分隔条显示宽度

**Returns:** `number`

### `getLeftTogglePosition`

**Signature:** `getLeftTogglePosition () → {number}`

获取左展开合并图标的位置

**Returns:** `number`

### `getLeftToggleSize`

**Signature:** `getLeftToggleSize () → {number}`

获取左展开合并图标的高度

**Returns:** `number`

### `getLeftView`

**Signature:** `getLeftView () → { ht.ui.View }`

获取左侧区域内的子组件

**Returns:** `[ht.ui.View](ht.ui.View.md)`

### `getLeftWidth`

**Signature:** `getLeftWidth () → {number}`

获取左侧区域宽度

**Returns:** `number`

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

### `getResizeHintBackground`

**Signature:** `getResizeHintBackground () → {string}`

获取拖拽分割条时的提示线的颜色

**Returns:** `string`

### `getRightSplitterHitSize`

**Signature:** `getRightSplitterHitSize () → {number}`

获取右分隔条交互宽度

**Returns:** `number`

### `getRightSplitterSize`

**Signature:** `getRightSplitterSize () → {number}`

获取右分隔条显示宽度

**Returns:** `number`

### `getRightTogglePosition`

**Signature:** `getRightTogglePosition () → {number}`

获取右展开合并图标的位置

**Returns:** `number`

### `getRightToggleSize`

**Signature:** `getRightToggleSize () → {number}`

获取右展开合并图标的高度

**Returns:** `number`

### `getRightView`

**Signature:** `getRightView () → { ht.ui.View }`

获取右侧区域内的子组件

**Returns:** `[ht.ui.View](ht.ui.View.md)`

### `getRightWidth`

**Signature:** `getRightWidth () → {number}`

获取右侧区域宽度

**Returns:** `number`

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

### `getSplitter`

**Signature:** `getSplitter () → {any}`

获取分隔条的背景，可以是颜色或者图片等

**Returns:** `any`

### `getSplitterAt`

**Signature:** `getSplitterAt (event) → {string}`

获取事件对象下分隔条所在的区域

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any | 事件对象 |

**Returns:** `string`

### `getSplitterDrawable`

**Signature:** `getSplitterDrawable () → { ht.ui.drawable.Drawable }`

获取分隔条的背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getSplitterHitSize`

**Signature:** `getSplitterHitSize () → {number|Array.<number>}`

获取分隔条的交互尺寸；如果是数组，则表示：[上分隔条的交互高度, 右分隔条的交互宽度, 下分隔条的交互高度, 左分隔条的交互宽度]

如果分隔条显示尺寸很小，可能会很难操作，将此属性调整变大可扩大分隔条的响应区域

**Returns:** `number`

### `getSplitterSize`

**Signature:** `getSplitterSize () → {number|Array.<number>}`

获取分隔条显示尺寸；如果是数组，则表示：[上分隔条的显示高度, 右分隔条的显示宽度, 下分隔条的显示高度, 左分隔条的显示宽度]

**Returns:** `number`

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

### `getToggle`

**Signature:** `getToggle () → {any}`

获取展开合并图标，可以是颜色或者图片等

**Returns:** `any`

### `getToggleAt`

**Signature:** `getToggleAt (event) → {string}`

获取事件对象下展开合并图标所在的区域

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any | 事件对象 |

**Returns:** `string`

### `getToggleDrawable`

**Signature:** `getToggleDrawable () → { ht.ui.drawable.Drawable }`

获取展开合并图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getTogglePosition`

**Signature:** `getTogglePosition () → {number|Array.<number>}`

获取展开合并图标的位置；如果是数组，则表示：[上展开合并图标位置, 右展开合并图标位置, 下展开合并图标位置, 左展开合并图标位置]

**Returns:** `number`

### `getToggleSize`

**Signature:** `getToggleSize () → {number|Array.<number>}`

获取展开合并图标的尺寸；如果是数组，则表示：[上展开合并图标宽度, 右展开合并图标高度, 下展开合并图标宽度, 左展开合并图标高度]

**Returns:** `number`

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

### `getTopHeight`

**Signature:** `getTopHeight () → {number}`

获取顶部区域高度

**Returns:** `number`

### `getTopSplitterHitSize`

**Signature:** `getTopSplitterHitSize () → {number}`

获取上分隔条交互高度

**Returns:** `number`

### `getTopSplitterSize`

**Signature:** `getTopSplitterSize () → {number}`

获取上分隔条显示高度

**Returns:** `number`

### `getTopTogglePosition`

**Signature:** `getTopTogglePosition () → {number}`

获取上展开合并图标的位置

**Returns:** `number`

### `getTopToggleSize`

**Signature:** `getTopToggleSize () → {number}`

获取上展开合并图标的宽度

**Returns:** `number`

### `getTopView`

**Signature:** `getTopView () → { ht.ui.View }`

获取顶部区域内的子组件

**Returns:** `[ht.ui.View](ht.ui.View.md)`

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

### `isBottomExpanded`

**Signature:** `isBottomExpanded () → {boolean}`

判断底部区域是否展开

**Returns:** `boolean`

### `isBottomResizable`

**Signature:** `isBottomResizable () → {boolean}`

判断下分隔条是否可以拖拽调整位置

**Returns:** `boolean`

### `isBottomSplitterVisible`

**Signature:** `isBottomSplitterVisible () → {boolean}`

判断下分隔条是否可见

**Returns:** `boolean`

### `isBottomToggleVisible`

**Signature:** `isBottomToggleVisible () → {boolean}`

判断下展开合并图标是否可见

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

### `isContinuous`

**Signature:** `isContinuous () → {boolean}`

拖拽分割条时是否立即调整子组件尺寸，默认为 false，即松手后调整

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

### `isLeftExpanded`

**Signature:** `isLeftExpanded () → {boolean}`

判断左侧区域是否展开

**Returns:** `boolean`

### `isLeftResizable`

**Signature:** `isLeftResizable () → {boolean}`

判断左分隔条是否可以拖拽调整位置

**Returns:** `boolean`

### `isLeftSplitterVisible`

**Signature:** `isLeftSplitterVisible () → {boolean}`

判断左分隔条是否可见

**Returns:** `boolean`

### `isLeftToggleVisible`

**Signature:** `isLeftToggleVisible () → {boolean}`

判断左展开合并图标是否可见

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

### `isPreferredSizeSet`

**Signature:** `isPreferredSizeSet () → {boolean}`

判断 preferredSize 是否被设置(如果为 true, 组件不再调用 figurePreferredSize 自动计算)

**Returns:** `boolean`

### `isRedrawOnFocus`

**Signature:** `isRedrawOnFocus () → {boolean}`

判断组件获取或失去焦点时，是否重绘自身

**Returns:** `boolean`

### `isResizable`

**Signature:** `isResizable () → {boolean|Array.<boolean>}`

判断分隔条是否可以拖拽调整位置；如果是数组，则表示：[上分隔条是否可拖拽, 右分隔条是否可拖拽, 下分隔条是否可拖拽, 左分隔条是否可拖拽]

**Returns:** `boolean`

### `isRightExpanded`

**Signature:** `isRightExpanded () → {boolean}`

判断右侧区域是否展开

**Returns:** `boolean`

### `isRightResizable`

**Signature:** `isRightResizable () → {boolean}`

判断右分隔条是否可以拖拽调整位置

**Returns:** `boolean`

### `isRightSplitterVisible`

**Signature:** `isRightSplitterVisible () → {boolean}`

判断右分隔条是否可见

**Returns:** `boolean`

### `isRightToggleVisible`

**Signature:** `isRightToggleVisible () → {boolean}`

判断右展开合并图标是否可见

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

### `isSplitterVisible`

**Signature:** `isSplitterVisible () → {boolean|Array.<boolean>}`

判断分隔条是否可见；如果是数组，则表示：[上分隔条是否可见, 右分隔条是否可见, 下分隔条是否可见, 左分隔条是否可见]

**Returns:** `boolean`

### `isStyleProperty`

**Signature:** `isStyleProperty (property) → {boolean}`

判断属性是否是样式属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string | 属性名 |

**Returns:** `boolean`

### `isToggleVisible`

**Signature:** `isToggleVisible () → {boolean|Array.<boolean>}`

判断展开合并图标是否可见；如果是数组，则表示：[上展开合并图标是否可见, 右展开合并图标是否可见, 下展开合并图标是否可见, 左展开合并图标是否可见]

**Returns:** `boolean`

### `isToolTipEnabled`

**Signature:** `isToolTipEnabled () → {boolean}`

是否启用工具提示

**Returns:** `boolean`

### `isTopExpanded`

**Signature:** `isTopExpanded () → {boolean}`

判断顶部区域是否展开

**Returns:** `boolean`

### `isTopResizable`

**Signature:** `isTopResizable () → {boolean}`

判断上分隔条是否可以拖拽调整位置

**Returns:** `boolean`

### `isTopSplitterVisible`

**Signature:** `isTopSplitterVisible () → {boolean}`

判断上分隔条是否可见

**Returns:** `boolean`

### `isTopToggleVisible`

**Signature:** `isTopToggleVisible () → {boolean}`

判断上展开合并图标是否可见

**Returns:** `boolean`

### `isUseSplitterStateForToggle`

**Signature:** `isUseSplitterStateForToggle () → {boolean}`

展开合并图标是否使用分割条的状态(比如鼠标移动到分割条上时展开合并图标也根据状态切换)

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

### `setActiveSplitter`

**Signature:** `setActiveSplitter (splitter) → {void}`

设置 active 状态的分隔条的背景，可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `splitter` | any | 颜色值、图片名、图片路径、矢量对象等 |

**Returns:** `void`

### `setActiveSplitterDrawable`

**Signature:** `setActiveSplitterDrawable (drawable) → {void}`

设置 active 状态的分隔条背景的 Drawable 对象；组件渲染时优先使用此 Drawable 对象，如果为空，再用 splitter 转换

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | Drawable 对象 |

**Returns:** `void`

### `setActiveToggle`

**Signature:** `setActiveToggle (toggle) → {void}`

设置 active 状态的展开合并图标，可以是颜色或者图片等；这个图标按照顶部展开状态设计即可，其它三个方向会自动旋转

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `toggle` | any | 展开合并图标, 可以是颜色值、图片名、图片路径、矢量对象等 |

**Returns:** `void`

### `setActiveToggleDrawable`

**Signature:** `setActiveToggleDrawable (drawable) → {void}`

设置 active 状态的展开合并图标的 Drawable 对象；这个图标按照顶部展开状态设计即可，其它三个方向会自动旋转

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | Drawable 对象 |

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

### `setBottomExpanded`

**Signature:** `setBottomExpanded (expanded) → {void}`

设置底部区域是否展开，默认为 true

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `expanded` | boolean | 是否展开 |

**Returns:** `void`

### `setBottomHeight`

**Signature:** `setBottomHeight (height) → {void}`

设置底部区域高度，如果为空，取底部子组件的首选高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 高度值 |

**Returns:** `void`

### `setBottomView`

**Signature:** `setBottomView (child, layoutParams) → {void}`

设置底部区域内的子组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `child` | [ht.ui.View](ht.ui.View.md) |  |
| `layoutParams` | any | <optional> |

**Returns:** `void`

### `setBoxShadow`

**Signature:** `setBoxShadow (boxShadow) → {void}`

设置 CSS 阴影值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `boxShadow` | string | 阴影值 |

**Returns:** `void`

### `setCenterView`

**Signature:** `setCenterView (child, layoutParams) → {void}`

设置中间区域内的子组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `child` | [ht.ui.View](ht.ui.View.md) |  |
| `layoutParams` | any | <optional> |

**Returns:** `void`

### `setChildren`

**Signature:** `setChildren (children) → {void}`

设置子组件，会覆盖容器原有子组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `children` | Array.<any> | 子组件集合 |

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

### `setContinuous`

**Signature:** `setContinuous (continuous) → {void}`

设置拖拽分割条时是否立即调整子组件尺寸，如果设为 false，则松手后调整

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `continuous` | boolean | 是否立即调整子组件尺寸 |

**Returns:** `void`

### `setCursor`

**Signature:** `setCursor (cursor) → {void}`

设置鼠标样式(CSS 格式)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `cursor` | string | 鼠标样式 |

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

### `setErrorMessage`

**Signature:** `setErrorMessage (message, params) → { ht.ui.Popover }`

设置错误信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `message` | string | 错误信息 |
| `params` | any | ErrorMessagePopover 组件的属性配置，如 { placements: ['top'] } 将错误提示显示在上方 |

**Returns:** `[ht.ui.Popover](ht.ui.Popover.md)`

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

### `setHoverSplitter`

**Signature:** `setHoverSplitter (splitter) → {void}`

设置 hover 状态的分隔条的背景，可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `splitter` | any | 颜色值、图片名、图片路径、矢量对象等 |

**Returns:** `void`

### `setHoverSplitterDrawable`

**Signature:** `setHoverSplitterDrawable (drawable) → {void}`

设置 hover 状态的分隔条背景的 Drawable 对象；组件渲染时优先使用此 Drawable 对象，如果为空，再用 splitter 转换

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | Drawable 对象 |

**Returns:** `void`

### `setHoverToggle`

**Signature:** `setHoverToggle (toggle) → {void}`

设置 hover 状态的展开合并图标，可以是颜色或者图片等；这个图标按照顶部展开状态设计即可，其它三个方向会自动旋转

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `toggle` | any | 展开合并图标, 可以是颜色值、图片名、图片路径、矢量对象等 |

**Returns:** `void`

### `setHoverToggleDrawable`

**Signature:** `setHoverToggleDrawable (drawable) → {void}`

设置 hover 状态的展开合并图标的 Drawable 对象；这个图标按照顶部展开状态设计即可，其它三个方向会自动旋转

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | Drawable 对象 |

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

### `setLeftExpanded`

**Signature:** `setLeftExpanded (expanded) → {void}`

设置左侧区域是否展开，默认为 true

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `expanded` | boolean | 是否展开 |

**Returns:** `void`

### `setLeftView`

**Signature:** `setLeftView (child, layoutParams) → {void}`

设置左侧区域内的子组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `child` | [ht.ui.View](ht.ui.View.md) |  |
| `layoutParams` | any | <optional> |

**Returns:** `void`

### `setLeftWidth`

**Signature:** `setLeftWidth (width) → {void}`

设置左侧区域宽度，如果为空，取左侧子组件的首选宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 宽度值 |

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

### `setResizable`

**Signature:** `setResizable (resizable) → {void}`

设置分隔条是否可以拖拽调整位置，默认为 true

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `resizable` | boolean
\|

Array.<boolean> | 分隔条是否可拖拽；如果是数组，则表示：[上分隔条是否可拖拽, 右分隔条是否可拖拽, 下分隔条是否可拖拽, 左分隔条是否可拖拽] |

**Returns:** `void`

### `setResizeHintBackground`

**Signature:** `setResizeHintBackground (background) → {void}`

设置拖拽分割条时的提示线的颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | string | 颜色值 |

**Returns:** `void`

### `setRightExpanded`

**Signature:** `setRightExpanded (expanded) → {void}`

设置右侧区域是否展开，默认为 true

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `expanded` | boolean | 是否展开 |

**Returns:** `void`

### `setRightView`

**Signature:** `setRightView (child, layoutParams) → {void}`

设置右侧区域内的子组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `child` | [ht.ui.View](ht.ui.View.md) |  |
| `layoutParams` | any | <optional> |

**Returns:** `void`

### `setRightWidth`

**Signature:** `setRightWidth (width) → {void}`

设置右侧区域宽度，如果为空，取右侧子组件的首选宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 宽度值 |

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

### `setSplitter`

**Signature:** `setSplitter (splitter) → {void}`

设置分隔条的背景，可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `splitter` | any | 颜色值、图片名、图片路径、矢量对象等 |

**Returns:** `void`

### `setSplitterDrawable`

**Signature:** `setSplitterDrawable (drawable) → {void}`

设置分隔条背景的 Drawable 对象；组件渲染时优先使用此 Drawable 对象，如果为空，再用 splitter 转换

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | Drawable 对象 |

**Returns:** `void`

### `setSplitterHitSize`

**Signature:** `setSplitterHitSize (size) → {void}`

设置分隔条交互尺寸

如果分隔条显示尺寸很小，可能会很难操作，将此属性调整变大可扩大分隔条的响应区域

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `size` | number
\|

Array.<any> | 分隔条交互尺寸；如果是数组，则表示：[上分隔条的交互高度, 右分隔条的交互宽度, 下分隔条的交互高度, 左分隔条的交互宽度] |

**Returns:** `void`

### `setSplitterSize`

**Signature:** `setSplitterSize (size) → {void}`

设置分隔条显示尺寸，默认为 6

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `size` | number
\|

Array.<number> | 分隔条显示尺寸；如果是数组，则表示：[上分隔条的显示高度, 右分隔条的显示宽度, 下分隔条的显示高度, 左分隔条的显示宽度] |

**Returns:** `void`

### `setSplitterVisible`

**Signature:** `setSplitterVisible (visible) → {void}`

设置分隔条是否可见，默认为 true

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `visible` | boolean
\|

number
\|

Array.<boolean> | 分隔条是否可见；如果是数组，则表示：[上分隔条是否可见, 右分隔条是否可见, 下分隔条是否可见, 左分隔条是否可见] |

**Returns:** `void`

### `setStyle`

**Signature:** `setStyle (styleName) → {void}`

设置组件的样式名；如果有多个样式名，以空格分开，如：'header title'；注意此样式是指 HT 的样式，而非 CSS 样式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `styleName` | string | 样式名 |

**Returns:** `void`

### `setToggle`

**Signature:** `setToggle (toggle) → {void}`

设置展开合并图标，可以是颜色或者图片等；这个图标按照顶部展开状态设计即可，其它三个方向会自动旋转

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `toggle` | any | 展开合并图标, 可以是颜色值、图片名、图片路径、矢量对象等 |

**Returns:** `void`

### `setToggleDrawable`

**Signature:** `setToggleDrawable (drawable) → {void}`

设置展开合并图标的 Drawable 对象；这个图标按照顶部展开状态设计即可，其它三个方向会自动旋转

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | Drawable 对象 |

**Returns:** `void`

### `setTogglePosition`

**Signature:** `setTogglePosition (position) → {void}`

设置展开合并图标的位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `position` | number
\|

Array.<Number> | 展开合并图标的位置；如果是数组，则表示：[上展开合并图标位置, 右展开合并图标位置, 下展开合并图标位置, 左展开合并图标位置]
如果位置值小于 0，则表示右侧或下侧的距离

如果位置值是 0 到 1 之间的小数，则表示百分比

其它值被当作上侧或左侧的距离 |

**Returns:** `void`

### `setToggleSize`

**Signature:** `setToggleSize (size) → {void}`

设置展开合并图标的尺寸，默认为 70

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `size` | number
\|

Array.<number> | 展开合并图标的尺寸；如果是数组，则表示：[上展开合并图标宽度, 右展开合并图标高度, 下展开合并图标宽度, 左展开合并图标高度] |

**Returns:** `void`

### `setToggleVisible`

**Signature:** `setToggleVisible (visible) → {void}`

设置展开合并图标是否可见，默认为 true

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `visible` | boolean
\|

Array.<Boolean> | 展开合并图标是否可见；如果是数组，则表示：[上展开合并图标是否可见, 右展开合并图标是否可见, 下展开合并图标是否可见, 左展开合并图标是否可见] |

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

### `setTopExpanded`

**Signature:** `setTopExpanded (expanded) → {void}`

设置顶部区域是否展开，默认为 true

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `expanded` | boolean | 是否展开 |

**Returns:** `void`

### `setTopHeight`

**Signature:** `setTopHeight (height) → {void}`

设置顶部区域高度，如果为空，取顶部子组件的首选高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 高度值 |

**Returns:** `void`

### `setTopView`

**Signature:** `setTopView (child, layoutParams) → {void}`

设置顶部区域内的子组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `child` | [ht.ui.View](ht.ui.View.md) |  |
| `layoutParams` | any | <optional> |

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

### `setUseSplitterStateForToggle`

**Signature:** `setUseSplitterStateForToggle (useSplitterStateForToggle) → {void}`

设置展开合并图标是否使用分割条的状态(比如鼠标移动到分割条上时展开合并图标也根据状态切换)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `useSplitterStateForToggle` | boolean | 是否使用分割条的状态 |

**Returns:** `void`

### `setVisible`

**Signature:** `setVisible (visible) → {void}`

设置组件是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `visible` | boolean | 组件是否可见 |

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
