# ht.ui.GradientPackPicker(properties)

- URL: https://www.hightopo.com/guide/doc/ht.ui.GradientPackPicker.html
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

### `close`

**Signature:** `close () → {void}`

关闭下拉框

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

### `drawPrefixIcon`

**Signature:** `drawPrefixIcon (drawable, x, y, width, height) → {any}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) |  |
| `x` | number |  |
| `y` | number |  |
| `width` | number |  |
| `height` | number |  |

**Returns:** `any`

### `drawSuffixIcon`

**Signature:** `drawSuffixIcon (drawable, x, y, width, height) → {any}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) |  |
| `x` | number |  |
| `y` | number |  |
| `width` | number |  |
| `height` | number |  |

**Returns:** `any`

### `drawValueIcon`

**Signature:** `drawValueIcon (drawable, x, y, width, height) → {void}`

绘制选中值图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 Drawable 对象 |
| `x` | number | 绘制范围 x 坐标 |
| `y` | number | 绘制范围 y 坐标 |
| `width` | number | 绘制范围的宽度 |
| `height` | number | 绘制范围的高度 |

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

### `getActiveClearIcon`

**Signature:** `getActiveClearIcon () → {any}`

获取 active 状态下清空图标；可以是颜色或者图片等

**Returns:** `any`

### `getActiveClearIconDrawable`

**Signature:** `getActiveClearIconDrawable () → { ht.ui.drawable.Drawable }`

获取 active 状态下清空图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getActiveIcon`

**Signature:** `getActiveIcon () → {any}`

获取 active 状态下的图标；可以是颜色或者图片等

**Returns:** `any`

### `getActiveIconDrawable`

**Signature:** `getActiveIconDrawable () → { ht.ui.drawable.Drawable }`

获取 active 状态下的图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getActivePrefixIcon`

**Signature:** `getActivePrefixIcon () → {any}`

获取 active 状态下的前缀图标；可以是颜色或者图片等

**Returns:** `any`

### `getActivePrefixIconDrawable`

**Signature:** `getActivePrefixIconDrawable () → { ht.ui.drawable.Drawable }`

获取 active 状态下的前缀图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getActiveReadOnlyBackground`

**Signature:** `getActiveReadOnlyBackground () → {any}`

获取 active 和 readOnly 状态下的背景；可以是颜色或者图片等

**Returns:** `any`

### `getActiveReadOnlyBackgroundDrawble`

**Signature:** `getActiveReadOnlyBackgroundDrawble () → { ht.ui.drawable.Drawable }`

获取 active 和 readOnly 状态下背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getActiveSuffixIcon`

**Signature:** `getActiveSuffixIcon () → {any}`

获取 active 状态下的后缀图标；可以是颜色或者图片等

**Returns:** `any`

### `getActiveSuffixIconDrawable`

**Signature:** `getActiveSuffixIconDrawable () → { ht.ui.drawable.Drawable }`

获取 active 状态下的后缀图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getAlign`

**Signature:** `getAlign () → {string}`

获取文字水平方向的对齐方式，默认为 'left'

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

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类名

**Returns:** `string`

### `getClearIcon`

**Signature:** `getClearIcon () → {any}`

获取清空图标；可以是颜色或者图片等

**Returns:** `any`

### `getClearIconDrawable`

**Signature:** `getClearIconDrawable () → { ht.ui.drawable.Drawable }`

获取清空图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getClearIconHeight`

**Signature:** `getClearIconHeight () → {number}`

获取清空图标高度

**Returns:** `number`

### `getClearIconWidth`

**Signature:** `getClearIconWidth () → {number}`

获取清空图标宽度

**Returns:** `number`

### `getColor`

**Signature:** `getColor () → {string}`

获取文字颜色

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

### `getCurrentIconDrawable`

**Signature:** `getCurrentIconDrawable (state) → { ht.ui.drawable.Drawable }`

获取图标的 Drawable 对象；此函数根据当前按钮的状态(normal、hover、active) 返回相应的 Drawable，如：hover 状态下返回 getHoverIconDrawable()

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `state` | string | <optional> |

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getCurrentSuffixIconDrawable`

**Signature:** `getCurrentSuffixIconDrawable () → { ht.ui.drawable.Drawable }`

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getCursor`

**Signature:** `getCursor () → {string}`

获取鼠标样式(CSS 格式)

**Returns:** `string`

### `getDatas`

**Signature:** `getDatas () → {Array.<any>}`

获取下拉数据数组，格式为：[{ id: id1, label: label1, icon: icon1 }, { id: id2, label: label2, icon: icon2 }] 或 [label1, label2, label3]

**Returns:** `Array.<any>`

### `getDisabledBackground`

**Signature:** `getDisabledBackground () → {any}`

组件被禁用时，遮罩的背景；这个值被设置到遮罩 div 的 background 样式上，因此可以使用所有 CSS 支持的 background 类型

**Returns:** `any`

### `getDisplayField`

**Signature:** `getDisplayField () → {string}`

获取数据对象中用于显示的属性，默认为 label

**Returns:** `string`

### `getDisplayFunc`

**Signature:** `getDisplayFunc () → {function}`

获取显示值的格式化函数

**Returns:** `function`

### `getDOMProperties`

**Signature:** `getDOMProperties () → {any}`

获取 DOM 属性映射表，格式为：{'width': true ...}；这些属性发生变化才会更新 DOM 结构，否则只需要绘制内容即可

**Returns:** `any`

### `getDropDownConfig`

**Signature:** `getDropDownConfig () → {any}`

获取下拉模板属性配置表

**Returns:** `any`

### `getDropDownTemplate`

**Signature:** `getDropDownTemplate () → {string|function}`

获取下拉模板类

**Returns:** `string`

### `getDropDownViewRenderer`

**Signature:** `getDropDownViewRenderer () → {string}`

获取下拉组件渲染器

**Returns:** `string`

### `getErrorMessage`

**Signature:** `getErrorMessage () → {string}`

获取错误信息

**Returns:** `string`

### `getFocusBackground`

**Signature:** `getFocusBackground () → {any}`

获取 focus 状态下的背景；可以是颜色或者图片等

**Returns:** `any`

### `getFocusBackgroundDrawable`

**Signature:** `getFocusBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取 focus 状态下背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getFont`

**Signature:** `getFont () → {string}`

获取文字字体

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

### `getHoverClearIcon`

**Signature:** `getHoverClearIcon () → {any}`

获取 hover 状态下清空图标；可以是颜色或者图片等

**Returns:** `any`

### `getHoverClearIconDrawable`

**Signature:** `getHoverClearIconDrawable () → { ht.ui.drawable.Drawable }`

获取 hover 状态下清空图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getHoverIcon`

**Signature:** `getHoverIcon () → {any}`

获取 hover 状态下的图标；可以是颜色或者图片等

**Returns:** `any`

### `getHoverIconDrawable`

**Signature:** `getHoverIconDrawable () → { ht.ui.drawable.Drawable }`

获取 hover 状态下的图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getHoverPrefixIcon`

**Signature:** `getHoverPrefixIcon () → {any}`

获取 hover 状态下的前缀图标；可以是颜色或者图片等

**Returns:** `any`

### `getHoverPrefixIconDrawable`

**Signature:** `getHoverPrefixIconDrawable () → { ht.ui.drawable.Drawable }`

获取 hover 状态下的前缀图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getHoverReadOnlyBackground`

**Signature:** `getHoverReadOnlyBackground () → {any}`

获取 hover 和 readOnly 状态下的背景；可以是颜色或者图片等

**Returns:** `any`

### `getHoverReadOnlyBackgroundDrawble`

**Signature:** `getHoverReadOnlyBackgroundDrawble () → { ht.ui.drawable.Drawable }`

获取 hover 和 readOnly 状态下背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getHoverSuffixIcon`

**Signature:** `getHoverSuffixIcon () → {any}`

获取 hover 状态下的后缀图标；可以是颜色或者图片等

**Returns:** `any`

### `getHoverSuffixIconDrawable`

**Signature:** `getHoverSuffixIconDrawable () → { ht.ui.drawable.Drawable }`

获取 hover 状态下的后缀图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getIcon`

**Signature:** `getIcon () → {any}`

获取正常状态下的图标；可以是颜色或者图片等

**Returns:** `any`

### `getIconDrawable`

**Signature:** `getIconDrawable () → { ht.ui.drawable.Drawable }`

获取正常状态下图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getIconField`

**Signature:** `getIconField () → {string}`

获取数据对象中的图标属性名，默认为 icon

**Returns:** `string`

### `getIconGap`

**Signature:** `getIconGap () → {number}`

获取图标和文字之间的间距

**Returns:** `number`

### `getIconHeight`

**Signature:** `getIconHeight () → {number}`

获取图标高度

**Returns:** `number`

### `getIconPosition`

**Signature:** `getIconPosition () → {string}`

获取图标的位置

**Returns:** `string`

### `getIconState`

**Signature:** `getIconState () → {string}`

获取图标状态

**Returns:** `string`

### `getIconTextGap`

**Signature:** `getIconTextGap () → {number}`

获取图标和文字内容之间的距离

**Returns:** `number`

### `getIconWidth`

**Signature:** `getIconWidth () → {number}`

获取图标宽度

**Returns:** `number`

### `getId`

**Signature:** `getId () → {any}`

获取唯一标识，根据标识可快速查找到组件

**Returns:** `any`

### `getInput`

**Signature:** `getInput () → {HTMLInputElement}`

获取组件内部的 input 框

**Returns:** `HTMLInputElement`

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

### `getMaskRe`

**Signature:** `getMaskRe () → {RegExp}`

获取输入验证正则表达式

**Returns:** `RegExp`

### `getMatchedStyles`

**Signature:** `getMatchedStyles () → {any}`

获取组件匹配到的样式

**Returns:** `any`

### `getMaxLength`

**Signature:** `getMaxLength () → {number}`

获取输入文本的最大长度

**Returns:** `number`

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

### `getModules`

**Signature:** `getModules () → {Array.<string>}`

获取可选择模块

**Returns:** `Array.<string>`

### `getObjectByDisplay`

**Signature:** `getObjectByDisplay (display) → {any}`

根据显示的文本获取对应的数据对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `display` | string
\|

number | 显示的文本 |

**Returns:** `any`

### `getObjectByValue`

**Signature:** `getObjectByValue (value) → {any}`

根据 value 获取对应的数据对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | string
\|

number | value |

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

### `getPlaceholder`

**Signature:** `getPlaceholder () → {string}`

获取输入提示

**Returns:** `string`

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

### `getPrefixIcon`

**Signature:** `getPrefixIcon () → {any}`

获取正常状态下的前缀图标；可以是颜色或者图片等

**Returns:** `any`

### `getPrefixIconDrawable`

**Signature:** `getPrefixIconDrawable () → { ht.ui.drawable.Drawable }`

获取正常状态下前缀图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getPrefixIconHeight`

**Signature:** `getPrefixIconHeight () → {number}`

获取前缀图标高度

**Returns:** `number`

### `getPrefixIconWidth`

**Signature:** `getPrefixIconWidth () → {number}`

获取前缀图标宽度

**Returns:** `number`

### `getPreviewBackground`

**Signature:** `getPreviewBackground () → {any}`

获取预览背景；可以是颜色或者图片等

**Returns:** `any`

### `getPreviewBackgroundDrawable`

**Signature:** `getPreviewBackgroundDrawable () → { ht.ui.drawable.Drawable }`

获取预览背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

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

### `getReadOnlyBackground`

**Signature:** `getReadOnlyBackground () → {any}`

获取 readOnly 状态下的背景；可以是颜色或者图片等

**Returns:** `any`

### `getReadOnlyBackgroundDrawble`

**Signature:** `getReadOnlyBackgroundDrawble () → { ht.ui.drawable.Drawable }`

获取 readOnly 状态下背景的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getReadOnlyIcon`

**Signature:** `getReadOnlyIcon () → {any}`

获取 readOnly 状态下的展开图标；可以是颜色或者图片等

**Returns:** `any`

### `getReadOnlyIconDrawable`

**Signature:** `getReadOnlyIconDrawable () → { ht.ui.drawable.Drawable }`

获取 readOnly 状态下的展开图标的 Drawable 对象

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

### `getSearchIcon`

**Signature:** `getSearchIcon () → {any}`

获取搜索图标；可以是颜色或者图片等

**Returns:** `any`

### `getSearchIconDrawable`

**Signature:** `getSearchIconDrawable () → { ht.ui.drawable.Drawable }`

获取搜索图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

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

### `getSuffixIcon`

**Signature:** `getSuffixIcon () → {any}`

获取正常状态下的后缀图标；可以是颜色或者图片等

**Returns:** `any`

### `getSuffixIconDrawable`

**Signature:** `getSuffixIconDrawable () → { ht.ui.drawable.Drawable }`

获取正常状态下后缀图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `getSuffixIconHeight`

**Signature:** `getSuffixIconHeight () → {number}`

获取后缀图标高度

**Returns:** `number`

### `getSuffixIconWidth`

**Signature:** `getSuffixIconWidth () → {number}`

获取后缀图标宽度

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

### `getType`

**Signature:** `getType () → {string}`

获取文本框类型；注意：这个属性本质是 input 标签的 type 属性的映射，因此某些特殊 type 类型依赖浏览器是否支持

**Returns:** `string`

### `getUITheme`

**Signature:** `getUITheme () → { IndefiniteQuantityConfig }`

获取组件主题配置

**Returns:** `[IndefiniteQuantityConfig](global.md#IndefiniteQuantityConfig)`

### `getValue`

**Signature:** `getValue () → {any}`

获取组合框选中的值，默认情况下这个函数的返回值是一个数据对象(datas 数组中的元素)

如果指定了 valueField，此函数返回值为数据对象中的属性值

**Returns:** `any`

### `getValueField`

**Signature:** `getValueField () → {string}`

获取数据对象中的 id 属性名

**Returns:** `string`

### `getValueIconHeight`

**Signature:** `getValueIconHeight (height) → {void}`

设置选中值的图标的高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 高度值 |

**Returns:** `void`

### `getValueIconTextGap`

**Signature:** `getValueIconTextGap () → {number}`

获取选中值的图标的和文字之间的距离

**Returns:** `number`

### `getValueIconWidth`

**Signature:** `getValueIconWidth () → {number}`

获取选中值的图标的宽度

**Returns:** `number`

### `getValueMode`

**Signature:** `getValueMode () → {string}`

获取颜色值在下拉框中的显示方式

**Returns:** `string`

### `getValueObject`

**Signature:** `getValueObject () → {any}`

获取当前选中的属性对象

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

### `handleClear`

**Signature:** `handleClear () → {void}`

**Returns:** `void`

### `handleErrorValue`

**Signature:** `handleErrorValue (value) → {void}`

处理无效颜色值，可根据需求重写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | string
\|

Array.<any> | 颜色值 |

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

### `iconHitTest`

**Signature:** `iconHitTest (event) → {void}`

判断是否点击中图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any | 事件对象 |

**Returns:** `void`

### `initInput`

**Signature:** `initInput () → {HTMLInputElement}`

创建并初始化 input 框

**Returns:** `HTMLInputElement`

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

### `isAcceptInput`

**Signature:** `isAcceptInput () → {boolean}`

判断是否接受输入值

**Returns:** `boolean`

### `isClearable`

**Signature:** `isClearable () → {boolean}`

判断是否可清空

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

### `isInDOM`

**Signature:** `isInDOM () → {boolean}`

判断组件是否在 DOM 树中

**Returns:** `boolean`

### `isInstant`

**Signature:** `isInstant () → {boolean}`

是否是即时模式；在这种模式下，每输入一个字符 value 属性变化事件就会立即被派发，否则只有失去焦点或敲回车时才被派发

**Returns:** `boolean`

### `isInstantInput`

**Signature:** `isInstantInput () → {boolean}`

判断 input 中输入的值是否是即时模式；instant 属性的细粒度控制，例如 colorPicker 在 instant 模式下，下拉面板可以改变 value，但 input 输入过程中 value 可能不是一个正确颜色值

**Returns:** `boolean`

### `isInstantInput1`

**Signature:** `isInstantInput () → {boolean}`

是否实时响应键盘输入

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

### `isOnlyToggleOnSuffix`

**Signature:** `isOnlyToggleOnSuffix () → {boolean}`

判断是否只允许在点击下拉图标时切换下拉框展开状态

**Returns:** `boolean`

### `isOpened`

**Signature:** `isOpened () → {boolean}`

判断下拉框是否处于打开状态

**Returns:** `boolean`

### `isPreferredSizeSet`

**Signature:** `isPreferredSizeSet () → {boolean}`

判断 preferredSize 是否被设置(如果为 true, 组件不再调用 figurePreferredSize 自动计算)

**Returns:** `boolean`

### `isReadOnly`

**Signature:** `isReadOnly () → {string|boolean}`

是否只读

**Returns:** `string`

### `isRedrawOnFocus`

**Signature:** `isRedrawOnFocus () → {boolean}`

判断组件获取或失去焦点时，是否重绘自身

**Returns:** `boolean`

### `isSearchable`

**Signature:** `isSearchable () → {boolean}`

判断是否可搜索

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

### `isStrict`

**Signature:** `isStrict () → {boolean}`

判断是否处于严格模式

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

### `isWordLimitVisible`

**Signature:** `isWordLimitVisible () → {boolean}`

判断字数限制提示是否可见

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

### `open`

**Signature:** `open () → {void}`

打开下拉框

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

### `selectAt`

**Signature:** `selectAt (index) → {void}`

根据下标选中数据

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `index` | number | 下标 |

**Returns:** `void`

### `set`

**Signature:** `set (properties) → {void}`

批量设置组件属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `properties` | any | 格式示范：{ background: 'red', border: new ht.ui.border.LineBorder(1, 'red'), padding: 20 } |

**Returns:** `void`

### `setAcceptInput`

**Signature:** `setAcceptInput (acceptInput) → {void}`

设置是否接受输入值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `acceptInput` | boolean | 是否接受输入值 |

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

### `setActiveClearIcon`

**Signature:** `setActiveClearIcon (icon) → {void}`

设置 active 状态下清空图标；可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标 |

**Returns:** `void`

### `setActiveClearIconDrawable`

**Signature:** `setActiveClearIconDrawable (drawable) → {void}`

设置 active 状态下清空图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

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

### `setActivePrefixIcon`

**Signature:** `setActivePrefixIcon (icon) → {void}`

设置 active 状态下的前缀图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标；可以是颜色或者图片等 |

**Returns:** `void`

### `setActivePrefixIconDrawable`

**Signature:** `setActivePrefixIconDrawable (drawable) → {void}`

设置 active 状态下的前缀图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setActiveReadOnlyBackground`

**Signature:** `setActiveReadOnlyBackground (background) → {void}`

设置 active 和 readOnly 状态下的背景；可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景 |

**Returns:** `void`

### `setActiveReadOnlyBackgroundDrawble`

**Signature:** `setActiveReadOnlyBackgroundDrawble (drawable) → {void}`

设置 active 和 readOnly 状态下背景的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setActiveSuffixIcon`

**Signature:** `setActiveSuffixIcon (icon) → {void}`

设置 active 状态下的后缀图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标；可以是颜色或者图片等 |

**Returns:** `void`

### `setActiveSuffixIconDrawable`

**Signature:** `setActiveSuffixIconDrawable (drawable) → {void}`

设置 active 状态下的后缀图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setAlign`

**Signature:** `setAlign (align) → {void}`

设置文字水平方向的对齐方式，默认为 'left'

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

### `setClearable`

**Signature:** `setClearable (clearable) → {void}`

设置是否可清空

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `clearable` | boolean | 是否可清空 |

**Returns:** `void`

### `setClearIcon`

**Signature:** `setClearIcon (icon) → {void}`

设置清空图标；可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标 |

**Returns:** `void`

### `setClearIconDrawable`

**Signature:** `setClearIconDrawable (drawable) → {void}`

设置清空图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setClearIconHeight`

**Signature:** `setClearIconHeight (height) → {void}`

设置清空图标高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 高度值 |

**Returns:** `void`

### `setClearIconWidth`

**Signature:** `setClearIconWidth (width) → {void}`

设置清空图标宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 宽度值 |

**Returns:** `void`

### `setColor`

**Signature:** `setColor (color) → {void}`

设置文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 文字颜色 |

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

### `setDatas`

**Signature:** `setDatas (datas) → {void}`

设置下拉数据数组

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `datas` | Array.<any> | 数据数组，格式为：[{ id: id1, label: label1, icon: icon1 }, { id: id2, label: label2, icon: icon2 }] 或 [label1, label2, label3] |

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

### `setDisplayField`

**Signature:** `setDisplayField (displayField) → {void}`

设置数据对象中用于显示的属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `displayField` | string | 属性名，默认为 label |

**Returns:** `void`

### `setDisplayFunc`

**Signature:** `setDisplayFunc (func) → {void}`

设置显示值的格式化函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | Object | 格式化函数，示例：function(value) { return 'Format:' + value }; |

**Returns:** `void`

### `setDropDownConfig`

**Signature:** `setDropDownConfig (config) → {void}`

设置下拉模板属性配置表

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `config` | any | 属性配置表 |

**Returns:** `void`

### `setDropDownTemplate`

**Signature:** `setDropDownTemplate (template) → {void}`

设置下拉模板类；这个模板类必须是 ht.ui.DropDownTemplate 的子类，开发者也可以继承这个类实现自己的下拉组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `template` | string
\|

function | 下拉模板类，如果是字符串，可以使用 $ 加样式名指定外部样式，如：'ht.ui.ListDropDown$myList' |

**Returns:** `void`

### `setDropDownViewRenderer`

**Signature:** `setDropDownViewRenderer (renderer) → {void}`

设置下拉组件渲染器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `renderer` | string | 渲染器 |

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

### `setFocusBackground`

**Signature:** `setFocusBackground (background) → {void}`

设置 focus 状态下的背景

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景；可以是颜色或者图片等 |

**Returns:** `void`

### `setFocusBackgroundDrawable`

**Signature:** `setFocusBackgroundDrawable (drawable) → {void}`

设置 focus 状态下背景的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setFont`

**Signature:** `setFont (font) → {void}`

设置文字字体

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `font` | string | 文字字体 |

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

### `setHoverClearIcon`

**Signature:** `setHoverClearIcon (icon) → {void}`

设置 hover 状态下清空图标；可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标 |

**Returns:** `void`

### `setHoverClearIconDrawable`

**Signature:** `setHoverClearIconDrawable (drawable) → {void}`

设置 hover 状态下清空图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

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

### `setHoverPrefixIcon`

**Signature:** `setHoverPrefixIcon (icon) → {void}`

设置 hover 状态下的前缀图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标；可以是颜色或者图片等 |

**Returns:** `void`

### `setHoverPrefixIconDrawable`

**Signature:** `setHoverPrefixIconDrawable (drawable) → {void}`

设置 hover 状态下的前缀图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setHoverReadOnlyBackground`

**Signature:** `setHoverReadOnlyBackground (background) → {void}`

设置 hover 和 readOnly 状态下的背景；可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景 |

**Returns:** `void`

### `setHoverReadOnlyBackgroundDrawble`

**Signature:** `setHoverReadOnlyBackgroundDrawble (drawable) → {void}`

设置 hover 和 readOnly 状态下背景的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setHoverSuffixIcon`

**Signature:** `setHoverSuffixIcon (icon) → {void}`

设置 hover 状态下的后缀图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标；可以是颜色或者图片等 |

**Returns:** `void`

### `setHoverSuffixIconDrawable`

**Signature:** `setHoverSuffixIconDrawable (drawable) → {void}`

设置 hover 状态下的后缀图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setIcon`

**Signature:** `setIcon (icon) → {void}`

设置正常状态下的图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标；可以是颜色或者图片等 |

**Returns:** `void`

### `setIconDrawable`

**Signature:** `setIconDrawable (drawable) → {void}`

设置正常状态下图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setIconField`

**Signature:** `setIconField (iconField) → {void}`

设置数据对象中的图标属性名

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconField` | string | 属性名，默认为 icon |

**Returns:** `void`

### `setIconGap`

**Signature:** `setIconGap (gap) → {void}`

设置图标和文字之间的间距

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gap` | number | 间距值 |

**Returns:** `void`

### `setIconHeight`

**Signature:** `setIconHeight (height) → {void}`

设置图标高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 高度值 |

**Returns:** `void`

### `setIconPosition`

**Signature:** `setIconPosition (position) → {void}`

设置图标的位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `position` | string | 图标位置，值可能为 'left'\|'right' |

**Returns:** `void`

### `setIconTextGap`

**Signature:** `setIconTextGap (gap) → {void}`

设置图标和文字内容之间的距离

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gap` | number | 距离值 |

**Returns:** `void`

### `setIconWidth`

**Signature:** `setIconWidth (width) → {void}`

设置图标宽度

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

### `setInputValue`

**Signature:** `setInputValue (value) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number |  |

**Returns:** `void`

### `setInstant`

**Signature:** `setInstant (instant) → {void}`

设置即时模式；在这种模式下，每输入一个字符 value 属性变化事件就会立即被派发，否则只有失去焦点或敲回车时才被派发

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `instant` | boolean | 是否是即时模式 |

**Returns:** `void`

### `setInstantInput`

**Signature:** `setInstantInput (instant) → {void}`

设置 input 中输入的值是否是即时模式；instant 属性的细粒度控制，例如 colorPicker 在 instant 模式下，下拉面板可以改变 value，但 input 输入过程中 value 可能不是一个正确颜色值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `instant` | boolean | 是否是即时模式 |

**Returns:** `void`

### `setInstantInput1`

**Signature:** `setInstantInput (instant) → {void}`

细粒度控制是否实时响应键盘输入

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `instant` | boolean |  |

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

### `setMaskRe`

**Signature:** `setMaskRe (maskRe) → {void}`

设置输入验证正则表达式；用户每输入一个字符，都会通过这个正则表达式进行验证，如果验证失败，这个字符会被忽略

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `maskRe` | RegExp | 正则表达式 |

**Returns:** `void`

### `setMaxLength`

**Signature:** `setMaxLength (maxLength) → {void}`

设置输入文本的最大长度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `maxLength` | number | 最大长度 |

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

### `setModules`

**Signature:** `setModules (modules) → {void}`

设置可选择模块，包含：color 颜色，linear 线性渐变色，radial 环形渐变

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `modules` | Array.<string> | 可选择模块 |

**Returns:** `void`

### `setOnlyToggleOnSuffix`

**Signature:** `setOnlyToggleOnSuffix (onlyToggleOnSuffix) → {void}`

设置是否只允许在点击下拉图标时切换下拉框展开状态

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `onlyToggleOnSuffix` | boolean | 是否只允许在点击下拉图标时切换下拉框展开状态 |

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

### `setPlaceholder`

**Signature:** `setPlaceholder (placeholder) → {void}`

设置输入提示

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `placeholder` | string | 输入提示 |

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

### `setPrefixIcon`

**Signature:** `setPrefixIcon (icon) → {void}`

设置正常状态下的前缀图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标；可以是颜色或者图片等 |

**Returns:** `void`

### `setPrefixIconDrawable`

**Signature:** `setPrefixIconDrawable (drawable) → {void}`

设置正常状态下前缀图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setPrefixIconHeight`

**Signature:** `setPrefixIconHeight (width) → {void}`

设置前缀图标高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number |  |

**Returns:** `void`

### `setPrefixIconWidth`

**Signature:** `setPrefixIconWidth (width) → {void}`

设置前缀图标宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 宽度值 |

**Returns:** `void`

### `setPreviewBackground`

**Signature:** `setPreviewBackground (previewbackground) → {void}`

设置预览背景；可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `previewbackground` | any |  |

**Returns:** `void`

### `setPreviewBackgroundDrawable`

**Signature:** `setPreviewBackgroundDrawable (drawable) → {void}`

设置预览背景的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 Drawable |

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

### `setReadOnly`

**Signature:** `setReadOnly (readOnly) → {void}`

设置只读

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `readOnly` | string
\|

boolean | 是否只读，值为：true\|false\|'entire'；当值为 true 时，只有文本框被禁用，右侧图标仍然可以点击；值为 'entire' 时，文本框和右侧图标都不响应交互动作 |

**Returns:** `void`

### `setReadOnlyBackground`

**Signature:** `setReadOnlyBackground (background) → {void}`

设置 readOnly 状态下的背景；可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | any | 背景 |

**Returns:** `void`

### `setReadOnlyBackgroundDrawble`

**Signature:** `setReadOnlyBackgroundDrawble (drawable) → {void}`

设置 readOnly 状态下背景的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 背景 |

**Returns:** `void`

### `setReadOnlyIcon`

**Signature:** `setReadOnlyIcon (icon) → {void}`

设置 readOnly 状态下的展开图标；可以是颜色或者图片等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标 |

**Returns:** `void`

### `setReadOnlyIconDrawable`

**Signature:** `setReadOnlyIconDrawable (drawable) → {void}`

设置 readOnly 状态下的展开图标的 Drawable 对象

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

### `setSearchable`

**Signature:** `setSearchable (searchable) → {void}`

设置是否可搜索

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `searchable` | boolean | 是否可搜索 |

**Returns:** `void`

### `setSearchIcon`

**Signature:** `setSearchIcon () → {any}`

设置搜索图标；可以是颜色或者图片等

**Returns:** `any`

### `setSearchIconDrawable`

**Signature:** `setSearchIconDrawable () → { ht.ui.drawable.Drawable }`

设置搜索图标的 Drawable 对象

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `setStrict`

**Signature:** `setStrict (strict) → {void}`

设置是否开启严格模式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `strict` | boolean | 是否开启严格模式 |

**Returns:** `void`

### `setStyle`

**Signature:** `setStyle (styleName) → {void}`

设置组件的样式名；如果有多个样式名，以空格分开，如：'header title'；注意此样式是指 HT 的样式，而非 CSS 样式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `styleName` | string | 样式名 |

**Returns:** `void`

### `setSuffixIcon`

**Signature:** `setSuffixIcon (icon) → {void}`

设置正常状态下的后缀图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标；可以是颜色或者图片等 |

**Returns:** `void`

### `setSuffixIconDrawable`

**Signature:** `setSuffixIconDrawable (drawable) → {void}`

设置正常状态下后缀图标的 Drawable 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `drawable` | [ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md) | 图标 |

**Returns:** `void`

### `setSuffixIconHeight`

**Signature:** `setSuffixIconHeight (height) → {void}`

设置后缀图标高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 高度值 |

**Returns:** `void`

### `setSuffixIconWidth`

**Signature:** `setSuffixIconWidth (width) → {void}`

设置后缀图标宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 宽度值 |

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

### `setType`

**Signature:** `setType (type) → {void}`

设置文本框类型；注意：这个属性本质是 input 标签的 type 属性的映射，因此某些特殊 type 类型依赖浏览器是否支持

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `type` | string | 文本框类型 |

**Returns:** `void`

### `setUITheme`

**Signature:** `setUITheme (uiTheme) → {void}`

设置组件主题配置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `uiTheme` | [IndefiniteQuantityConfig](global.md#IndefiniteQuantityConfig) | 主题配置 |

**Returns:** `void`

### `setValue`

**Signature:** `setValue (value) → {void}`

设置组合框的值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | any | 组件值 |

**Returns:** `void`

### `setValueField`

**Signature:** `setValueField (valueField) → {void}`

设置数据对象中的 id 属性名；需要注意，默认情况下 comboBox.getValue() 返回的是数据对象，如果指定了此参数，

getValue() 和 setValue() 的返回值和参数都是数据对象中对应的属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `valueField` | string | 属性名 |

**Returns:** `void`

### `setValueIconTextGap`

**Signature:** `setValueIconTextGap (gap) → {void}`

设置选中值的图标的和文字之间的距离

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gap` | number | 间距值 |

**Returns:** `void`

### `setValueIconWidth`

**Signature:** `setValueIconWidth (width) → {void}`

设置选中值的图标的宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 宽度值 |

**Returns:** `void`

### `setValueMode`

**Signature:** `setValueMode (mode) → {void}`

设置颜色值在下拉框中的显示方式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `mode` | string | 颜色值的显示方式 |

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

### `setWordLimitVisible`

**Signature:** `setWordLimitVisible (wordLimitVisible) → {void}`

设置字数限制提示是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `wordLimitVisible` | boolean | 字数限制提示是否可见 |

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

### `suffixIconHitTest`

**Signature:** `suffixIconHitTest (event) → {boolean}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any |  |

**Returns:** `boolean`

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

**Signature:** `toggle () → {void}`

切换下拉框状态(如果处于关闭状态将其打开；如果处于打开状态则将其关闭)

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
