# ht.ui.ToggleButton(properties)

- URL: https://www.hightopo.com/guide/doc/ht.ui.ToggleButton.html
- Version: v8.1.5
- Kind: api

## Members

### `_visibleFunc`

**Signature:** `_visibleFunc :function`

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

**Signature:** `drawIcon (drawable, x, y, width, height) → {void}`

绘制图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 Drawable 对象 |
| `x` | number | 绘制范围 x 坐标 |
| `y` | number | 绘制范围 y 坐标 |
| `width` | number | 绘制范围的宽度 |
| `height` | number | 绘制范围的高度 |

**Returns:** `void`

### `drawText`

**Signature:** `drawText (text, textFont, textColor, x, y, width, height, align, vAlign) → {void}`

绘制文本

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `text` | string
\|

number
\|

[ht.ui.LocaleString](ht.ui.LocaleString.md) | 文本内容 |
| `textFont` | string |  |
| `textColor` | string |  |
| `x` | number | 绘制范围 x 坐标 |
| `y` | number | 绘制范围 y 坐标 |
| `width` | number | 绘制范围的宽度 |
| `height` | number | 绘制范围的高度 |
| `align` | string |  |
| `vAlign` | string |  |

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

### `figureTextSize`

**Signature:** `figureTextSize () → {Object}`

计算文本尺寸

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

### `getActiveBackground`

**Signature:** `getActiveBackground () → {any}`

获取 active 状态下的背景；可以是颜色或者图片等

**Returns:** `any`

### `getActiveBackgroundDrawable`

**Signature:** `getActiveBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取 active 状态下背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getActiveBorder`

**Signature:** `getActiveBorder () → { ht.ui.border.Border }`

获取 active 状态下的边框

**Returns:** `[ht.ui.border.Border](ht.ui.border.Border.md)`

### `getActiveIcon`

**Signature:** `getActiveIcon () → {any}`

获取 active 状态下的图标；可以是颜色或者图片等

**Returns:** `any`

### `getActiveIconDrawable`

**Signature:** `getActiveIconDrawable () → { ht.ui.drawable.Drawable }`

获取 active 状态下的图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getActiveIconTint`

**Signature:** `getActiveIconTint () → {string}`

获取 active 状态图标染色

**Returns:** `string`

### `getActiveTextColor`

**Signature:** `getActiveTextColor () → {string}`

获取 active 状态下文字颜色

**Returns:** `string`

### `getAlign`

**Signature:** `getAlign () → {string}`

获取文字和图标在按钮水平方向的整体对齐方式，默认为 'center'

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

### `getBadge`

**Signature:** `getBadge () → {any}`

获取 badge 信息

**Returns:** `any`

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

### `getCurrentBackgroundDrawable`

**Signature:** `getCurrentBackgroundDrawable (state) → { ht.ui.drawable.Drawable }`

获取背景的 Drawable 对象；此函数根据当前按钮的状态(normal、hover、active、disabled) 返回相应的背景，如：hover 状态下返回 getHoverBackgroundDrawable()

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `state` | string | <optional> |

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getCurrentIconDrawable`

**Signature:** `getCurrentIconDrawable (state) → { ht.ui.drawable.Drawable }`

获取图标的 Drawable 对象；此函数根据当前按钮的状态(normal、hover、active、disabled) 返回相应的 Drawable，如：hover 状态下返回 getHoverIconDrawable()

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `state` | string | <optional> |

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getCurrentTextColor`

**Signature:** `getCurrentTextColor (state) → {string}`

获取文字颜色；此函数根据当前按钮的状态(normal、hover、active、disabled) 返回相应的文本颜色，如：hover 状态下返回 getHoverTextColor()

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `state` | string | <optional> |

**Returns:** `string`

### `getCursor`

**Signature:** `getCursor () → {string}`

获取鼠标样式(CSS 格式)

**Returns:** `string`

### `getDisabledBackground`

**Signature:** `getDisabledBackground () → {any}`

获取 disabled 状态下的背景；可以是颜色或者图片等

**Returns:** `any`

### `getDisabledBackgroundDrawable`

**Signature:** `getDisabledBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取 disabled 状态下背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getDisabledBorder`

**Signature:** `getDisabledBorder () → { ht.ui.border.Border }`

获取 disabled 状态下的边框

**Returns:** `[ht.ui.border.Border](ht.ui.border.Border.md)`

### `getDisabledIcon`

**Signature:** `getDisabledIcon () → {any}`

获取 disabled 状态下的图标；可以是颜色或者图片等

**Returns:** `any`

### `getDisabledIconDrawable`

**Signature:** `getDisabledIconDrawable () → { ht.ui.drawable.Drawable }`

获取 disabled 状态下的图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getDisabledIconTint`

**Signature:** `getDisabledIconTint () → {string}`

获取 disabled 状态图标染色

**Returns:** `string`

### `getDisabledTextColor`

**Signature:** `getDisabledTextColor () → {string}`

获取 disabled 状态下文字颜色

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

### `getHeight`

**Signature:** `getHeight () → {number}`

获取组件的高度

**Returns:** `number`

### `getHoverBackground`

**Signature:** `getHoverBackground () → {any}`

获取 hover 状态下的背景；可以是颜色或者图片等

**Returns:** `any`

### `getHoverBackgroundDrawable`

**Signature:** `getHoverBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取 hover 状态下背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getHoverBorder`

**Signature:** `getHoverBorder () → { ht.ui.border.Border }`

获取 hover 状态下的边框

**Returns:** `[ht.ui.border.Border](ht.ui.border.Border.md)`

### `getHoverIcon`

**Signature:** `getHoverIcon () → {any}`

获取 hover 状态下的图标；可以是颜色或者图片等

**Returns:** `any`

### `getHoverIconDrawable`

**Signature:** `getHoverIconDrawable () → { ht.ui.drawable.Drawable }`

获取 hover 状态下的图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getHoverIconTint`

**Signature:** `getHoverIconTint () → {string}`

获取 hover 状态图标染色

**Returns:** `string`

### `getHoverTextColor`

**Signature:** `getHoverTextColor () → {string}`

获取 hover 状态下文字颜色

**Returns:** `string`

### `getHTextPosition`

**Signature:** `getHTextPosition () → {string}`

获取文字在水平方向相对于图标的位置，默认值为 'right'

**Returns:** `string`

### `getIcon`

**Signature:** `getIcon () → {any}`

获取图标，可以是颜色或者图片等

**Returns:** `any`

### `getIconDrawable`

**Signature:** `getIconDrawable () → { ht.ui.drawable.Drawable }`

获取图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getIconHeight`

**Signature:** `getIconHeight () → {number}`

获取图标的高度

**Returns:** `number`

### `getIconStretch`

**Signature:** `getIconStretch () → {string}`

获取图标拉伸方式

**Returns:** `string`

### `getIconTextGap`

**Signature:** `getIconTextGap () → {number}`

获取图标和文字之间的间距

**Returns:** `number`

### `getIconTint`

**Signature:** `getIconTint () → {string}`

获取图标染色

**Returns:** `string`

### `getIconWidth`

**Signature:** `getIconWidth () → {number}`

获取图标的宽度

**Returns:** `number`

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

### `getMultilineTextAlign`

**Signature:** `getMultilineTextAlign () → {string}`

获取多行文本中每行文字的对齐方式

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

### `getRadios`

**Signature:** `getRadios () → { ht.ui.Radios }`

获取单选控制器

**Returns:** `[ht.ui.Radios](ht.ui.Radios.md)`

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

### `getSelectActiveBackground`

**Signature:** `getSelectActiveBackground () → {any}`

获取 active 选中状态下的背景；可以是颜色或者图片等

**Returns:** `any`

### `getSelectActiveBackgroundDrawable`

**Signature:** `getSelectActiveBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取 active 选中状态下背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getSelectActiveBorder`

**Signature:** `getSelectActiveBorder () → { ht.ui.border.Border }`

获取 active 选中状态下边框

**Returns:** `[ht.ui.border.Border](ht.ui.border.Border.md)`

### `getSelectActiveIcon`

**Signature:** `getSelectActiveIcon () → {any}`

获取 active 选中状态下的图标；可以是颜色或者图片等

**Returns:** `any`

### `getSelectActiveIconDrawable`

**Signature:** `getSelectActiveIconDrawable () → { ht.ui.drawable.Drawable }`

获取 active 选中状态下的图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getSelectActiveIconTint`

**Signature:** `getSelectActiveIconTint () → {string}`

获取 active 状态选中图标染色

**Returns:** `string`

### `getSelectActiveTextColor`

**Signature:** `getSelectActiveTextColor () → {string}`

获取 active 选中状态下文字颜色

**Returns:** `string`

### `getSelectBackground`

**Signature:** `getSelectBackground () → {any}`

获取正常选中状态下的背景；可以是颜色或者图片等

**Returns:** `any`

### `getSelectBackgroundDrawable`

**Signature:** `getSelectBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取正常选中状态下背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getSelectBorder`

**Signature:** `getSelectBorder () → { ht.ui.border.Border }`

获取正常选中状态下边框

**Returns:** `[ht.ui.border.Border](ht.ui.border.Border.md)`

### `getSelectDisabledBackground`

**Signature:** `getSelectDisabledBackground () → {any}`

获取 disabled 选中状态下的背景；可以是颜色或者图片等

**Returns:** `any`

### `getSelectDisabledBackgroundDrawable`

**Signature:** `getSelectDisabledBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取 disabled 选中状态下背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getSelectDisabledBorder`

**Signature:** `getSelectDisabledBorder () → { ht.ui.border.Border }`

获取 active 选中状态下边框

**Returns:** `[ht.ui.border.Border](ht.ui.border.Border.md)`

### `getSelectDisabledIcon`

**Signature:** `getSelectDisabledIcon () → {any}`

获取 disabled 选中状态下的图标；可以是颜色或者图片等

**Returns:** `any`

### `getSelectDisabledIconDrawable`

**Signature:** `getSelectDisabledIconDrawable () → { ht.ui.drawable.Drawable }`

获取 disabled 选中状态下的图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getSelectDisabledIconTint`

**Signature:** `getSelectDisabledIconTint () → {string}`

获取 disabled 状态选中图标染色

**Returns:** `string`

### `getSelectDisabledTextColor`

**Signature:** `getSelectDisabledTextColor () → {string}`

获取 active 选中状态下文字颜色

**Returns:** `string`

### `getSelectHoverBackground`

**Signature:** `getSelectHoverBackground () → {any}`

获取 hover 选中状态下的背景；可以是颜色或者图片等

**Returns:** `any`

### `getSelectHoverBackgroundDrawable`

**Signature:** `getSelectHoverBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取 hover 选中状态下背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getSelectHoverBorder`

**Signature:** `getSelectHoverBorder () → { ht.ui.border.Border }`

获取 hover 选中状态下边框

**Returns:** `[ht.ui.border.Border](ht.ui.border.Border.md)`

### `getSelectHoverIcon`

**Signature:** `getSelectHoverIcon () → {any}`

获取 hover 选中状态下的图标；可以是颜色或者图片等

**Returns:** `any`

### `getSelectHoverIconDrawable`

**Signature:** `getSelectHoverIconDrawable () → { ht.ui.drawable.Drawable }`

获取 hover 选中状态下的图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getSelectHoverIconTint`

**Signature:** `getSelectHoverIconTint () → {string}`

获取 hover 状态选中图标染色

**Returns:** `string`

### `getSelectHoverTextColor`

**Signature:** `getSelectHoverTextColor () → {string}`

获取 hover 选中状态下文字颜色

**Returns:** `string`

### `getSelectIcon`

**Signature:** `getSelectIcon () → {any}`

获取正常选中状态下的图标；可以是颜色或者图片等

**Returns:** `any`

### `getSelectIconDrawable`

**Signature:** `getSelectIconDrawable () → { ht.ui.drawable.Drawable }`

获取正常选中状态下图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getSelectIconTint`

**Signature:** `getSelectIconTint () → {string}`

获取选中图标染色

**Returns:** `string`

### `getSelectTextColor`

**Signature:** `getSelectTextColor () → {string}`

获取正常选中状态下文字颜色

**Returns:** `string`

### `getState`

**Signature:** `getState () → {string}`

获取按钮状态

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

### `getText`

**Signature:** `getText () → {string}`

获取文字内容

**Returns:** `string`

### `getTextColor`

**Signature:** `getTextColor () → {string}`

获取文字颜色

**Returns:** `string`

### `getTextFont`

**Signature:** `getTextFont () → {string}`

获取文字字体

**Returns:** `string`

### `getTextSize`

**Signature:** `getTextSize () → {Object}`

返回计算出来的文本尺寸，可重写返回自定义的尺寸

**Returns:** `Object`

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

### `getVAlign`

**Signature:** `getVAlign () → {string}`

获取文字和图标在按钮垂直方向的整体对齐方式，默认为 'middle'

**Returns:** `string`

### `getValue`

**Signature:** `getValue () → {any}`

获取组件值；此值可以放置业务属性

**Returns:** `any`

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

### `getVTextPosition`

**Signature:** `getVTextPosition () → {string}`

获取文字在垂直方向相对于图标的位置，默认值为 'middle'

**Returns:** `string`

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

### `hitTest`

**Signature:** `hitTest (event) → {void}`

判断是否点击中按钮，可重写此函数实现特殊形状按钮的交互

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any | 事件对象 |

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

### `isDisabledDivVisible`

**Signature:** `isDisabledDivVisible () → {boolean}`

判断 disabledDiv 是否可见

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

### `isPixelPerfect`

**Signature:** `isPixelPerfect () → {boolean}`

点击时是否根据像素点判断

**Returns:** `boolean`

### `isPreferredSizeSet`

**Signature:** `isPreferredSizeSet () → {boolean}`

判断 preferredSize 是否被设置(如果为 true, 组件不再调用 figurePreferredSize 自动计算)

**Returns:** `boolean`

### `isRedrawOnFocus`

**Signature:** `isRedrawOnFocus () → {boolean}`

判断组件获取或失去焦点时，是否重绘自身

**Returns:** `boolean`

### `isSelected`

**Signature:** `isSelected () → {boolean}`

判断组件是否处于选中状态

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

**Signature:** `isVisible () → {boolean}`

判断组件是否可见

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

### `set`

**Signature:** `set (properties) → {void}`

批量设置组件属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `properties` | any | 格式示范：{ background: 'red', border: new ht.ui.border.LineBorder(1, 'red'), padding: 20 } |

**Returns:** `void`

### `setActiveBackground`

**Signature:** `setActiveBackground (background) → {void}`

设置 active 状态下的背景

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景；可以是颜色或者图片等 |

**Returns:** `void`

### `setActiveBackgroundDrawable`

**Signature:** `setActiveBackgroundDrawable (drawable) → {void}`

设置 active 状态下背景的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setActiveBorder`

**Signature:** `setActiveBorder (border) → {void}`

设置 active 状态下的边框

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `border` | [ht.ui.border.Border](ht.ui.border.Border.md) | 组件边框 |

**Returns:** `void`

### `setActiveIcon`

**Signature:** `setActiveIcon (icon) → {void}`

设置 active 状态下的图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标；可以是颜色或者图片等 |

**Returns:** `void`

### `setActiveIconDrawable`

**Signature:** `setActiveIconDrawable (drawable) → {void}`

设置 active 状态下的图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setActiveIconTint`

**Signature:** `setActiveIconTint (iconTint) → {void}`

设置 active 状态图标染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconTint` | string | 图标染色 |

**Returns:** `void`

### `setActiveTextColor`

**Signature:** `setActiveTextColor (color) → {void}`

设置 active 状态下文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 文字颜色 |

**Returns:** `void`

### `setAlign`

**Signature:** `setAlign (align) → {void}`

设置文字和图标在按钮水平方向的整体对齐方式，默认为 'center'

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `align` | string | 对齐方式，可选值为 'left'\|'right'\|'center' |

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

### `setBadge`

**Signature:** `setBadge (badge) → {void}`

设置 badge 信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `badge` | any | badge 信息，值为字符串时被作为 badge 文字；也可以指定一个对象：{ text: '1', css: { borderRadius: '10px' } }，其中 text 属性为 badge 文字提示，css 属性为 CSS 样式(背景、边框、位置等) |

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

设置 disabled 状态下的背景

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景；可以是颜色或者图片等 |

**Returns:** `void`

### `setDisabledBackgroundDrawable`

**Signature:** `setDisabledBackgroundDrawable (drawable) → {void}`

设置 disabled 状态下背景的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setDisabledBorder`

**Signature:** `setDisabledBorder (border) → {void}`

设置 disabled 状态下的边框

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `border` | [ht.ui.border.Border](ht.ui.border.Border.md) | 组件边框 |

**Returns:** `void`

### `setDisabledDivVisible`

**Signature:** `setDisabledDivVisible (visible) → {void}`

设置 disabledDiv 是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `visible` | boolean | 是否可见 |

**Returns:** `void`

### `setDisabledIcon`

**Signature:** `setDisabledIcon (icon) → {void}`

设置 disabled 状态下的图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标；可以是颜色或者图片等 |

**Returns:** `void`

### `setDisabledIconDrawable`

**Signature:** `setDisabledIconDrawable (drawable) → {void}`

设置 disabled 状态下的图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setDisabledIconTint`

**Signature:** `setDisabledIconTint (iconTint) → {void}`

设置 disabled 状态图标染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconTint` | string | 图标染色 |

**Returns:** `void`

### `setDisabledTextColor`

**Signature:** `setDisabledTextColor (color) → {void}`

设置 disabled 状态下文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 文字颜色 |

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

### `setHoverBackground`

**Signature:** `setHoverBackground (background) → {void}`

设置 hover 状态下的背景

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景；可以是颜色或者图片等 |

**Returns:** `void`

### `setHoverBackgroundDrawable`

**Signature:** `setHoverBackgroundDrawable (drawable) → {void}`

设置 hover 状态下背景的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setHoverBorder`

**Signature:** `setHoverBorder (border) → {void}`

设置 hover 状态下的边框

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `border` | [ht.ui.border.Border](ht.ui.border.Border.md) | 组件边框 |

**Returns:** `void`

### `setHoverIcon`

**Signature:** `setHoverIcon (icon) → {void}`

设置 hover 状态下的图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标；可以是颜色或者图片等 |

**Returns:** `void`

### `setHoverIconDrawable`

**Signature:** `setHoverIconDrawable (drawable) → {void}`

设置 hover 状态下的图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setHoverIconTint`

**Signature:** `setHoverIconTint (iconTint) → {void}`

设置 hover 状态图标染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconTint` | string | 图标染色 |

**Returns:** `void`

### `setHoverTextColor`

**Signature:** `setHoverTextColor (color) → {void}`

设置 hover 状态下文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 文字颜色 |

**Returns:** `void`

### `setHTextPosition`

**Signature:** `setHTextPosition (position) → {void}`

设置文字在水平方向相对于图标的位置，默认值为 'right'

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `position` | string | 位置，可选值为 'left'\|'right'\|'center' |

**Returns:** `void`

### `setIcon`

**Signature:** `setIcon (icon) → {void}`

设置图标，可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标，可以是颜色值、图片名、图片路径、矢量对象等 |

**Returns:** `void`

### `setIconDrawable`

**Signature:** `setIconDrawable (drawable) → {void}`

设置图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setIconHeight`

**Signature:** `setIconHeight (height) → {void}`

设置图标的高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 图标高度 |

**Returns:** `void`

### `setIconStretch`

**Signature:** `setIconStretch (stretch) → {void}`

设置图标拉伸方式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `stretch` | string |  |

**Returns:** `void`

### `setIconTextGap`

**Signature:** `setIconTextGap (gap) → {void}`

设置图标和文字之间的间距

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gap` | number | 间距值 |

**Returns:** `void`

### `setIconTint`

**Signature:** `setIconTint (color) → {void}`

设置图标染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 图标染色 |

**Returns:** `void`

### `setIconWidth`

**Signature:** `setIconWidth (width) → {void}`

设置图标的宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 图标宽度 |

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

### `setMultilineTextAlign`

**Signature:** `setMultilineTextAlign (align) → {void}`

设置多行文本中每行文字的对齐方式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `align` | string | 对齐方式，可选值为 'left'\|'right'\|'center' |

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

### `setPixelPerfect`

**Signature:** `setPixelPerfect (pixelPerfect) → {void}`

设置点击时是否根据像素点判断

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pixelPerfect` | boolean | 如果为 true，只有点击的位置有像素点时才被认为点击中 |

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

### `setRadios`

**Signature:** `setRadios (radios) → {void}`

设置单选控制器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `radios` | [ht.ui.Radios](ht.ui.Radios.md) | 单选控制器 |

**Returns:** `void`

### `setRedrawOnFocus`

**Signature:** `setRedrawOnFocus (redrawOnFocus) → {void}`

设置组件获取或失去焦点时，是否重绘自身

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `redrawOnFocus` | boolean | 是否重绘自身 |

**Returns:** `void`

### `setSelectActiveBackground`

**Signature:** `setSelectActiveBackground (background) → {void}`

设置 active 选中状态下的背景

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景；可以是颜色或者图片等 |

**Returns:** `void`

### `setSelectActiveBackgroundDrawable`

**Signature:** `setSelectActiveBackgroundDrawable (drawable) → {void}`

设置 active 选中状态下背景的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setSelectActiveBorder`

**Signature:** `setSelectActiveBorder (border) → {void}`

设置 active 选中状态下边框

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `border` | [ht.ui.border.Border](ht.ui.border.Border.md) |  |

**Returns:** `void`

### `setSelectActiveIcon`

**Signature:** `setSelectActiveIcon (icon) → {void}`

设置 active 选中状态下的图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标；可以是颜色或者图片等 |

**Returns:** `void`

### `setSelectActiveIconDrawable`

**Signature:** `setSelectActiveIconDrawable (drawable) → {void}`

设置 active 选中状态下的图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setSelectActiveIconTint`

**Signature:** `setSelectActiveIconTint (iconTint) → {void}`

设置 active 状态选中图标染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconTint` | string | 图标染色 |

**Returns:** `void`

### `setSelectActiveTextColor`

**Signature:** `setSelectActiveTextColor (color) → {void}`

设置 active 选中状态下文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 文字颜色 |

**Returns:** `void`

### `setSelectBackground`

**Signature:** `setSelectBackground (background) → {void}`

设置正常选中状态下的背景

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景；可以是颜色或者图片等 |

**Returns:** `void`

### `setSelectBackgroundDrawable`

**Signature:** `setSelectBackgroundDrawable (drawable) → {void}`

设置正常选中状态下背景的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setSelectBorder`

**Signature:** `setSelectBorder (border) → {void}`

设置正常选中状态下边框

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `border` | [ht.ui.border.Border](ht.ui.border.Border.md) |  |

**Returns:** `void`

### `setSelectDisabledBackground`

**Signature:** `setSelectDisabledBackground (background) → {void}`

设置 disabled 选中状态下的背景

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景；可以是颜色或者图片等 |

**Returns:** `void`

### `setSelectDisabledBackgroundDrawable`

**Signature:** `setSelectDisabledBackgroundDrawable (drawable) → {void}`

设置 disabled 选中状态下背景的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setSelectDisabledBorder`

**Signature:** `setSelectDisabledBorder (border) → {void}`

设置 disabled 选中状态下边框

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `border` | [ht.ui.border.Border](ht.ui.border.Border.md) |  |

**Returns:** `void`

### `setSelectDisabledIcon`

**Signature:** `setSelectDisabledIcon (icon) → {void}`

设置 disabled 选中状态下的图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标；可以是颜色或者图片等 |

**Returns:** `void`

### `setSelectDisabledIconDrawable`

**Signature:** `setSelectDisabledIconDrawable (drawable) → {void}`

设置 disabled 选中状态下的图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setSelectDisabledIconTint`

**Signature:** `setSelectDisabledIconTint (iconTint) → {void}`

设置 disabled 状态选中图标染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconTint` | string | 图标染色 |

**Returns:** `void`

### `setSelectDisabledTextColor`

**Signature:** `setSelectDisabledTextColor (color) → {void}`

设置 disabled 选中状态下文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 文字颜色 |

**Returns:** `void`

### `setSelected`

**Signature:** `setSelected (selected) → {void}`

设置组件选中状态

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `selected` | boolean | 是否选中 |

**Returns:** `void`

### `setSelectHoverBackground`

**Signature:** `setSelectHoverBackground (background) → {void}`

设置 hover 选中状态下的背景

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景；可以是颜色或者图片等 |

**Returns:** `void`

### `setSelectHoverBackgroundDrawable`

**Signature:** `setSelectHoverBackgroundDrawable (drawable) → {void}`

设置 hover 选中状态下背景的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setSelectHoverBorder`

**Signature:** `setSelectHoverBorder (border) → {void}`

设置 hover 选中状态下边框

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `border` | [ht.ui.border.Border](ht.ui.border.Border.md) |  |

**Returns:** `void`

### `setSelectHoverIcon`

**Signature:** `setSelectHoverIcon (icon) → {void}`

设置 hover 选中状态下的图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标；可以是颜色或者图片等 |

**Returns:** `void`

### `setSelectHoverIconDrawable`

**Signature:** `setSelectHoverIconDrawable (drawable) → {void}`

设置 hover 选中状态下的图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setSelectHoverIconTint`

**Signature:** `setSelectHoverIconTint (iconTint) → {void}`

设置 hover 状态选中图标染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconTint` | string | 图标染色 |

**Returns:** `void`

### `setSelectHoverTextColor`

**Signature:** `setSelectHoverTextColor (color) → {void}`

设置 hover 选中状态下文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 文字颜色 |

**Returns:** `void`

### `setSelectIcon`

**Signature:** `setSelectIcon (icon) → {void}`

设置正常选中状态下的图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标；可以是颜色或者图片等 |

**Returns:** `void`

### `setSelectIconDrawable`

**Signature:** `setSelectIconDrawable (drawable) → {void}`

设置正常选中状态下图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setSelectIconTint`

**Signature:** `setSelectIconTint (iconTint) → {void}`

设置选中图标染色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconTint` | string | 图标染色 |

**Returns:** `void`

### `setSelectTextColor`

**Signature:** `setSelectTextColor (color) → {void}`

设置正常选中状态下文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 文字颜色 |

**Returns:** `void`

### `setState`

**Signature:** `setState (state) → {void}`

设置按钮状态

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `state` | string | 按钮状态，可选值为：'normal'\|'hover'\|'active' |

**Returns:** `void`

### `setStyle`

**Signature:** `setStyle (styleName) → {void}`

设置组件的样式名；如果有多个样式名，以空格分开，如：'header title'；注意此样式是指 HT 的样式，而非 CSS 样式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `styleName` | string | 样式名 |

**Returns:** `void`

### `setText`

**Signature:** `setText (text) → {void}`

设置文字内容

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `text` | string | <optional> |

**Returns:** `void`

### `setTextColor`

**Signature:** `setTextColor (color) → {void}`

设置文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 文字颜色 |

**Returns:** `void`

### `setTextFont`

**Signature:** `setTextFont (font) → {void}`

设置文字字体

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `font` | string | <optional> |

**Returns:** `void`

### `setToolTip`

**Signature:** `setToolTip (toolTip) → {void}`

设置工具提示文本内容

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `toolTip` | string | 工具提示文本内容 |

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

### `setVAlign`

**Signature:** `setVAlign (vAlign) → {void}`

设置文字和图标在按钮垂直方向的整体对齐方式，默认为 'middle'

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `vAlign` | string | 对齐方式，可选值为 'top'\|'bottom'\|'middle' |

**Returns:** `void`

### `setValue`

**Signature:** `setValue (value) → {void}`

设置组件值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | any | 组件值；此值可以放置业务属性 |

**Returns:** `void`

### `setVisible`

**Signature:** `setVisible (visible) → {void}`

设置组件是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `visible` | boolean | 组件是否可见 |

**Returns:** `void`

### `setVTextPosition`

**Signature:** `setVTextPosition (position) → {void}`

设置文字在垂直方向相对于图标的位置，默认值为 'middle'

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `position` | string | 位置，可选值为 'top'\|'bottom'\|'middle' |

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
