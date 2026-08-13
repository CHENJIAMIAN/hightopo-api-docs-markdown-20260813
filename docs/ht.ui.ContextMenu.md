# ht.ui.ContextMenu(properties)

- URL: https://www.hightopo.com/guide/doc/ht.ui.ContextMenu.html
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

### `checkPreferredSize`

**Signature:** `checkPreferredSize (property) → {void}`

检查首选尺寸，在某个属性变化后，是否需要更新

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string | 属性名 |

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

### `dispose`

**Signature:** `dispose () → {void}`

彻底销毁菜单，包括删除 DOM 对象、注销全局键盘事件监听、全局鼠标事件监听等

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

### `drawIcon`

**Signature:** `drawIcon (drawable, x, y, width, height, item, canvas) → {void}`

绘制菜单项的图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 绘制对象 |
| `x` | number | 绘制范围 x 坐标 |
| `y` | number | 绘制范围 y 坐标 |
| `width` | number | 绘制范围的宽度 |
| `height` | number | 绘制范围的高度 |
| `item` | any | 菜单项 |
| `canvas` | HTMLCanvasElement | 画布 |

**Returns:** `void`

### `drawIndicatorIcon`

**Signature:** `drawIndicatorIcon (drawable, x, y, width, height, item, canvas) → {void}`

绘制子菜单指示符图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 绘制对象 |
| `x` | number | 绘制范围 x 坐标 |
| `y` | number | 绘制范围 y 坐标 |
| `width` | number | 绘制范围的宽度 |
| `height` | number | 绘制范围的高度 |
| `item` | any | 菜单项 |
| `canvas` | HTMLCanvasElement | 画布 |

**Returns:** `void`

### `drawLabel`

**Signature:** `drawLabel (g, label, font, color, x, y, width, height, align, vAlign, item) → {void}`

绘制菜单项的文本

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `label` | string | 文本 |
| `font` | string | 字体 |
| `color` | string | 颜色 |
| `x` | number | 绘制范围 x 坐标 |
| `y` | number | 绘制范围 y 坐标 |
| `width` | number | 绘制范围的宽度 |
| `height` | number | 绘制范围的高度 |
| `align` | string | 文本的水平对齐方式 |
| `vAlign` | string | 文本的垂直对齐方式 |
| `item` | any | 菜单项 |

**Returns:** `void`

### `drawPrefix`

**Signature:** `drawPrefix (drawable, x, y, width, height, item, canvas) → {void}`

绘制菜单项的前缀

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 绘制对象 |
| `x` | number | 绘制范围 x 坐标 |
| `y` | number | 绘制范围 y 坐标 |
| `width` | number | 绘制范围的宽度 |
| `height` | number | 绘制范围的高度 |
| `item` | any | 菜单项 |
| `canvas` | HTMLCanvasElement | 画布 |

**Returns:** `void`

### `drawRowBackground`

**Signature:** `drawRowBackground (drawable, x, y, width, height, item, canvas) → {void}`

绘制菜单项的背景

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 绘制对象 |
| `x` | number | 绘制范围 x 坐标 |
| `y` | number | 绘制范围 y 坐标 |
| `width` | number | 绘制范围的宽度 |
| `height` | number | 绘制范围的高度 |
| `item` | any | 菜单项 |
| `canvas` | HTMLCanvasElement | 画布 |

**Returns:** `void`

### `drawSeparator`

**Signature:** `drawSeparator (g, color, x, y, width, height, item) → {void}`

绘制分隔条

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `color` | string | 颜色值 |
| `x` | number | 绘制范围 x 坐标 |
| `y` | number | 绘制范围 y 坐标 |
| `width` | number | 绘制范围的宽度 |
| `height` | number | 绘制范围的高度 |
| `item` | any | 菜单项 |

**Returns:** `void`

### `drawSuffix`

**Signature:** `drawSuffix (g, text, font, color, x, y, width, height, align, vAlign, item) → {void}`

绘制菜单项的后缀文字

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `text` | string | 后缀文本 |
| `font` | string | 字体 |
| `color` | string | 颜色 |
| `x` | number | 绘制范围 x 坐标 |
| `y` | number | 绘制范围 y 坐标 |
| `width` | number | 绘制范围的宽度 |
| `height` | number | 绘制范围的高度 |
| `align` | string | 文本的水平对齐方式 |
| `vAlign` | string | 文本的垂直对齐方式 |
| `item` | any | 菜单项 |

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

### `findItemByLabel`

**Signature:** `findItemByLabel (label) → {any}`

根据文本内容查找菜单项

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `label` | string | 文本内容 |

**Returns:** `any`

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

### `getBottomMargin`

**Signature:** `getBottomMargin () → {number}`

获取菜单底部到页面底部的最小距离

**Returns:** `number`

### `getBoxShadow`

**Signature:** `getBoxShadow () → {string}`

获取 CSS 阴影值

**Returns:** `string`

### `getCheckIcon`

**Signature:** `getCheckIcon () → {any}`

获取选中状态的多选图标，可以是颜色或者图片等

**Returns:** `any`

### `getCheckIconDrawable`

**Signature:** `getCheckIconDrawable () → { ht.ui.drawable.Drawable }`

获取选中状态的多选图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getChildrenOffsetX`

**Signature:** `getChildrenOffsetX () → {number}`

获取子菜单 x 方向位置偏移

**Returns:** `number`

### `getChildrenOffsetY`

**Signature:** `getChildrenOffsetY () → {number}`

获取子菜单 y 方向位置偏移

**Returns:** `number`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类名

**Returns:** `string`

### `getColorMode`

**Signature:** `getColorMode () → {string}`

获取组件颜色模式

**Returns:** `string`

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

### `getDisabledColor`

**Signature:** `getDisabledColor () → {string}`

获取被禁用菜单项的文字颜色

**Returns:** `string`

### `getDisabledIconTint`

**Signature:** `getDisabledIconTint () → {string}`

获取 disabled 状态图标染色

**Returns:** `string`

### `getDisabledScrollDownIndicator`

**Signature:** `getDisabledScrollDownIndicator () → {any}`

获取不可用状态的向下滚动指示图标

**Returns:** `any`

### `getDisabledScrollDownIndicatorDrawable`

**Signature:** `getDisabledScrollDownIndicatorDrawable () → { ht.ui.drawable.Drawable }`

获取不可用状态的向下滚动指示图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getDisabledScrollUpIndicator`

**Signature:** `getDisabledScrollUpIndicator () → {any}`

获取不可用状态的向上滚动指示图标

**Returns:** `any`

### `getDisabledScrollUpIndicatorDrawable`

**Signature:** `getDisabledScrollUpIndicatorDrawable () → { ht.ui.drawable.Drawable }`

获取不可用状态的向上滚动指示图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getDisabledShortcutColor`

**Signature:** `getDisabledShortcutColor () → {string}`

获取被禁用菜单项的快捷键文字颜色

**Returns:** `string`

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

### `getGapLeft`

**Signature:** `getGapLeft () → {number}`

获取菜单内容到左侧边缘的间距；注意与 padding 的区别：padding 会影响 hover 背景宽度，而 gapLeft 不会

**Returns:** `number`

### `getGapRight`

**Signature:** `getGapRight () → {number}`

获取菜单内容到右侧边缘的间距；注意与 padding 的区别：padding 会影响 hover 背景宽度，而 gapRight 不会

**Returns:** `number`

### `getHeight`

**Signature:** `getHeight () → {number}`

获取组件的高度

**Returns:** `number`

### `getHoverIconTint`

**Signature:** `getHoverIconTint () → {string}`

获取 hover 状态图标染色

**Returns:** `string`

### `getHoverIndicatorColor`

**Signature:** `getHoverIndicatorColor () → {string}`

获取 hover 状态下子菜单指示符图标的颜色

**Returns:** `string`

### `getHoverLabelColor`

**Signature:** `getHoverLabelColor () → {string}`

获取 hover 状态菜单项的文字颜色

**Returns:** `string`

### `getHoverMenuItem`

**Signature:** `getHoverMenuItem () → {any}`

获取处于 hover 状态的菜单项

**Returns:** `any`

### `getHoverRowBackground`

**Signature:** `getHoverRowBackground () → {any}`

获取 hover 状态下的菜单项背景；可以是颜色或者图片等

**Returns:** `any`

### `getHoverRowBackgroundDrawable`

**Signature:** `getHoverRowBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取 hover 状态下的菜单项背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getHoverShortcutColor`

**Signature:** `getHoverShortcutColor () → {string}`

获取 hover 状态菜单项的快捷键文字颜色

**Returns:** `string`

### `getIconGapRight`

**Signature:** `getIconGapRight () → {number}`

获取菜单项中图标右侧的预留空白区域的宽度

**Returns:** `number`

### `getIconTint`

**Signature:** `getIconTint () → {string}`

获取图标染色

**Returns:** `string`

### `getIconWidth`

**Signature:** `getIconWidth () → {number}`

获取菜单项中图标的宽度

**Returns:** `number`

### `getId`

**Signature:** `getId () → {any}`

获取唯一标识，根据标识可快速查找到组件

**Returns:** `any`

### `getIndicatorColor`

**Signature:** `getIndicatorColor () → {string}`

获取子菜单指示符图标的颜色

**Returns:** `string`

### `getIndicatorIcon`

**Signature:** `getIndicatorIcon () → {any}`

获取子菜单指示符图标，可以是颜色或者图片等

**Returns:** `any`

### `getIndicatorIconDrawable`

**Signature:** `getIndicatorIconDrawable () → { ht.ui.drawable.Drawable }`

获取子菜单指示符图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getIndicatorWidth`

**Signature:** `getIndicatorWidth () → {number}`

获取子菜单指示符图标的宽度

**Returns:** `number`

### `getInteractorClasses`

**Signature:** `getInteractorClasses () → {Array.<string>}`

获取交互器类名数组

**Returns:** `Array.<string>`

### `getInvoker`

**Signature:** `getInvoker () → {HTMLElement| ht.ui.View }`

获取菜单调用者

**Returns:** `HTMLElement`

### `getItems`

**Signature:** `getItems () → {Array.<any>}`

获取菜单配置 json

**Returns:** `Array.<any>`

### `getLabelColor`

**Signature:** `getLabelColor () → {string}`

获取菜单项中文字颜色

**Returns:** `string`

### `getLabelFont`

**Signature:** `getLabelFont () → {string}`

获取菜单项中文字字体

**Returns:** `string`

### `getLabelGapRight`

**Signature:** `getLabelGapRight () → {number}`

获取菜单项中文字右侧的预留空白区域的宽度

**Returns:** `number`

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

### `getOffset`

**Signature:** `getOffset () → {Array.<number>}`

获取菜单 x、y 两个方向位置偏移

**Returns:** `Array.<number>`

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

### `getPrefixGapRight`

**Signature:** `getPrefixGapRight () → {number}`

获取菜单项前缀右侧的预留空白区域宽度

**Returns:** `number`

### `getPrefixWidth`

**Signature:** `getPrefixWidth () → {number}`

获取菜单项前缀的宽度；前缀用来显示复选框、单选框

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

### `getRowHeight`

**Signature:** `getRowHeight (item) → {number}`

获取菜单项行高

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `item` | any | 菜单项 |

**Returns:** `number`

### `getScrollDownIndicator`

**Signature:** `getScrollDownIndicator () → {any}`

获取向下滚动指示图标

**Returns:** `any`

### `getScrollDownIndicatorDrawable`

**Signature:** `getScrollDownIndicatorDrawable () → { ht.ui.drawable.Drawable }`

获取向下滚动指示图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getScrollIndicatorHeight`

**Signature:** `getScrollIndicatorHeight () → {number}`

获取滚动指示条的高度

**Returns:** `number`

### `getScrollUpIndicator`

**Signature:** `getScrollUpIndicator () → {any}`

获取向上滚动指示图标

**Returns:** `any`

### `getScrollUpIndicatorDrawable`

**Signature:** `getScrollUpIndicatorDrawable () → { ht.ui.drawable.Drawable }`

获取向上滚动指示图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getSeparatorColor`

**Signature:** `getSeparatorColor () → {string}`

获取分割线颜色

**Returns:** `string`

### `getSeparatorSize`

**Signature:** `getSeparatorSize () → {number}`

获取分割线高度

**Returns:** `number`

### `getShortcutColor`

**Signature:** `getShortcutColor () → {string}`

获取菜单项中快捷键文字颜色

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

### `getSuffixGapRight`

**Signature:** `getSuffixGapRight () → {number}`

获取菜单项后缀右侧预留空白区域的宽度；后缀用来在 Label 右侧显示一段文字，如快捷键提示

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

### `getTranslateX`

**Signature:** `getTranslateX () → {number}`

获取组件横向滚动值

**Returns:** `number`

### `getTranslateY`

**Signature:** `getTranslateY () → {number}`

获取组件纵向滚动值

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

### `getVisibleFunc`

**Signature:** `getVisibleFunc () → {Object}`

获取可见过滤器函数；此函数用于过滤菜单项是否可见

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

### `hide`

**Signature:** `hide () → {void}`

隐藏菜单

**Returns:** `void`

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

### `isInDOM`

**Signature:** `isInDOM () → {boolean}`

判断组件是否在 DOM 树中

**Returns:** `boolean`

### `isLabelLeftAligned`

**Signature:** `isLabelLeftAligned () → {boolean}`

菜单项中文字是否左侧对齐；如果为 true，即使菜单项没有图标，文字也会跳过图标区域，与其它菜单项的文字左对齐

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

### `isSelfViewEvent`

**Signature:** `isSelfViewEvent (event) → {boolean}`

判断鼠标事件是否发生在组件自身上，例如容器的 div 上监听到一个原生的鼠标点击事件，此事件可能来自容器，也可能来自子组件的冒泡传播；

如果自定义组件，并且改变了组件的 DOM 结构，需要重写此函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any | 事件对象 |

**Returns:** `boolean`

### `isShortcutEnabled`

**Signature:** `isShortcutEnabled () → {boolean}`

判断是否启用快捷键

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

**Signature:** `isVisible () → {boolean}`

判断菜单是否可见

**Returns:** `boolean`

### `iv`

**Signature:** `iv (forceLayoutChildren) → {void}`

使组件无效化

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `forceLayoutChildren` | boolean | <optional> |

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

### `selectItem`

**Signature:** `selectItem (item) → {void}`

选中一个菜单项(针对单选或多选菜单项)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `item` | any | 菜单项 |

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

### `setBottomMargin`

**Signature:** `setBottomMargin (margin) → {void}`

设置菜单底部到页面底部的最小距离

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `margin` | number | 距离值 |

**Returns:** `void`

### `setBoxShadow`

**Signature:** `setBoxShadow (boxShadow) → {void}`

设置 CSS 阴影值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `boxShadow` | string | 阴影值 |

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

### `setChildrenOffsetX`

**Signature:** `setChildrenOffsetX (offset) → {void}`

设置子菜单 x 方向位置偏移

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `offset` | number | 偏移值 |

**Returns:** `void`

### `setChildrenOffsetY`

**Signature:** `setChildrenOffsetY (offset) → {void}`

设置子菜单 y 方向位置偏移

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `offset` | number | 偏移值 |

**Returns:** `void`

### `setColorMode`

**Signature:** `setColorMode (mode) → {void}`

设置组件颜色模式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `mode` | string | 颜色模式 |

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

### `setDisabledColor`

**Signature:** `setDisabledColor (color) → {void}`

设置被禁用菜单项的文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色 |

**Returns:** `void`

### `setDisabledIconTint`

**Signature:** `setDisabledIconTint (iconTint) → {void}`

设置 disabled 状态图标染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconTint` | string | 图标染色 |

**Returns:** `void`

### `setDisabledScrollDownIndicator`

**Signature:** `setDisabledScrollDownIndicator (icon) → {void}`

设置不可用状态的向下滚动指示图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标 |

**Returns:** `void`

### `setDisabledScrollDownIndicatorDrawable`

**Signature:** `setDisabledScrollDownIndicatorDrawable (drawable) → {void}`

设置不可用状态的向下滚动指示图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setDisabledScrollUpIndicator`

**Signature:** `setDisabledScrollUpIndicator (icon) → {void}`

设置不可用状态的向上滚动指示图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标 |

**Returns:** `void`

### `setDisabledScrollUpIndicatorDrawable`

**Signature:** `setDisabledScrollUpIndicatorDrawable (drawable) → {void}`

设置不可用状态的向上滚动指示图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setDisabledShortcutColor`

**Signature:** `setDisabledShortcutColor (color) → {void}`

设置被禁用菜单项的快捷键文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色 |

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

### `setGapLeft`

**Signature:** `setGapLeft (gap) → {void}`

设置菜单内容到左侧边缘的间距；注意与 padding 的区别：padding 会影响 hover 背景宽度，而 gapLeft 不会

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gap` | number | 间距值 |

**Returns:** `void`

### `setGapRight`

**Signature:** `setGapRight (gap) → {void}`

设置菜单内容到右侧边缘的间距；注意与 padding 的区别：padding 会影响 hover 背景宽度，而 gapRight 不会

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gap` | number | 间距值 |

**Returns:** `void`

### `setHeight`

**Signature:** `setHeight (height) → {void}`

设置组件的高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 组件高度 |

**Returns:** `void`

### `setHoverIconTint`

**Signature:** `setHoverIconTint (iconTint) → {void}`

设置 hover 状态图标染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconTint` | string | 图标染色 |

**Returns:** `void`

### `setHoverIndicatorColor`

**Signature:** `setHoverIndicatorColor (color) → {void}`

设置 hover 状态下子菜单指示符图标的颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setHoverLabelColor`

**Signature:** `setHoverLabelColor (color) → {void}`

设置 hover 状态菜单项的文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色 |

**Returns:** `void`

### `setHoverRowBackground`

**Signature:** `setHoverRowBackground (background) → {void}`

设置 hover 状态下的菜单项背景；可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景 |

**Returns:** `void`

### `setHoverRowBackgroundDrawable`

**Signature:** `setHoverRowBackgroundDrawable (drawable) → {void}`

设置 hover 状态下的菜单项背景的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setHoverShortcutColor`

**Signature:** `setHoverShortcutColor (color) → {void}`

设置 hover 状态菜单项的快捷键文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色 |

**Returns:** `void`

### `setIconGapRight`

**Signature:** `setIconGapRight (gap) → {void}`

设置菜单项中图标右侧的预留空白区域的宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gap` | number | 宽度值 |

**Returns:** `void`

### `setIconTint`

**Signature:** `setIconTint (iconTint) → {void}`

设置图标染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconTint` | string | 图标染色 |

**Returns:** `void`

### `setIconWidth`

**Signature:** `setIconWidth (width) → {void}`

设置菜单项中图标的宽度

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

### `setIndicatorColor`

**Signature:** `setIndicatorColor (color) → {void}`

设置子菜单指示符图标的颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setIndicatorIcon`

**Signature:** `setIndicatorIcon (icon) → {void}`

设置子菜单指示符图标，可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标 |

**Returns:** `void`

### `setIndicatorIconDrawable`

**Signature:** `setIndicatorIconDrawable (drawable) → {void}`

设置子菜单指示符图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setIndicatorWidth`

**Signature:** `setIndicatorWidth (width) → {void}`

设置子菜单指示符图标的宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 宽度值 |

**Returns:** `void`

### `setItems`

**Signature:** `setItems (items) → {void}`

设置菜单配置 json

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `items` | Array.<any> | 配置json |

**Returns:** `void`

### `setLabelColor`

**Signature:** `setLabelColor (color) → {void}`

设置菜单项中文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色 |

**Returns:** `void`

### `setLabelFont`

**Signature:** `setLabelFont (font) → {void}`

设置菜单项中文字字体

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `font` | string | 字体 |

**Returns:** `void`

### `setLabelGapRight`

**Signature:** `setLabelGapRight (gap) → {void}`

设置菜单项中文字右侧的预留空白区域的宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gap` | number | 宽度值 |

**Returns:** `void`

### `setLabelLeftAligned`

**Signature:** `setLabelLeftAligned (leftAligned) → {void}`

设置菜单项中文字是否左侧对齐；如果为 true，即使菜单项没有图标，文字也会跳过图标区域，与其它菜单项的文字左对齐

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `leftAligned` | boolean | 文字左侧是否对齐 |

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

### `setOffset`

**Signature:** `setOffset (offset) → {void}`

设置菜单 x、y 两个方向位置偏移，例：[10, 10]

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `offset` | Array.<number> | 偏移值 |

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

### `setPrefixGapRight`

**Signature:** `setPrefixGapRight (gap) → {void}`

设置菜单项前缀右侧的预留空白区域宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gap` | number | 宽度值 |

**Returns:** `void`

### `setPrefixWidth`

**Signature:** `setPrefixWidth (width) → {void}`

设置菜单项前缀的宽度；前缀用来显示复选框、单选框

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 宽度值 |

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

### `setRowHeight`

**Signature:** `setRowHeight (height) → {void}`

设置菜单项行高

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 行高 |

**Returns:** `void`

### `setScrollDownIndicator`

**Signature:** `setScrollDownIndicator (icon) → {void}`

设置向下滚动指示图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标 |

**Returns:** `void`

### `setScrollDownIndicatorDrawable`

**Signature:** `setScrollDownIndicatorDrawable (drawable) → {void}`

设置向下滚动指示图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setScrollIndicatorHeight`

**Signature:** `setScrollIndicatorHeight (height) → {void}`

设置滚动指示条的高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 高度值 |

**Returns:** `void`

### `setScrollUpIndicator`

**Signature:** `setScrollUpIndicator (icon) → {void}`

设置向上滚动指示图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标 |

**Returns:** `void`

### `setScrollUpIndicatorDrawable`

**Signature:** `setScrollUpIndicatorDrawable (drawable) → {void}`

设置向上滚动指示图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setSeparatorColor`

**Signature:** `setSeparatorColor (color) → {void}`

设置分割线颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setSeparatorSize`

**Signature:** `setSeparatorSize (size) → {void}`

设置分割线高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `size` | number | 高度值 |

**Returns:** `void`

### `setShortcutColor`

**Signature:** `setShortcutColor (color) → {void}`

设置菜单项中快捷键文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色 |

**Returns:** `void`

### `setShortcutEnabled`

**Signature:** `setShortcutEnabled (enabled) → {void}`

设置是否启用快捷键

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `enabled` | boolean | 是否启用快捷键 |

**Returns:** `void`

### `setStyle`

**Signature:** `setStyle (styleName) → {void}`

设置组件的样式名；如果有多个样式名，以空格分开，如：'header title'；注意此样式是指 HT 的样式，而非 CSS 样式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `styleName` | string | 样式名 |

**Returns:** `void`

### `setSuffixGapRight`

**Signature:** `setSuffixGapRight (gap) → {void}`

设置菜单项后缀右侧预留空白区域的宽度；后缀用来在 Label 右侧显示一段文字，如快捷键提示

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gap` | number | 宽度值 |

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

### `setTranslateX`

**Signature:** `setTranslateX (translateX) → {void}`

设置组件横向滚动值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `translateX` | number | 横向滚动值 |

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

设置组件纵向滚动值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `translateY` | number | 纵向滚动值 |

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

**Signature:** `setVisibleFunc (visibleFunc) → {void}`

设置可见过滤器函数；此函数用于过滤菜单项是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `visibleFunc` | Object | 过滤器函数 |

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

### `show`

**Signature:** `show (x, y) → {void}`

显示菜单

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number | 菜单 x 坐标 |
| `y` | number | 菜单 y 坐标 |

**Returns:** `void`

### `show1`

**Signature:** `show (x, y, avoidView) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number |  |
| `y` | number |  |
| `avoidView` | any | <optional> |

**Returns:** `void`

### `showPopover`

**Signature:** `showPopover () → {void}`

显示弹框组件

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
