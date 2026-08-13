# ht.widget.FormPane(json)

- URL: https://www.hightopo.com/guide/doc/ht.widget.FormPane.html
- Version: v8.1.5
- Kind: api

## Methods

### `addPropertyChangeListener`

**Signature:** `addPropertyChangeListener (listener, scope, ahead) → {void}`

增加自身属性变化事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | Object | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `addRow`

**Signature:** `addRow (items, widths, height, params) → {void}`

添加一行组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `items` | any |  |
| `widths` | Array.<any>
\|

Array.<number> |  |
| `height` | string
\|

number | <optional> |
| `params` | Object | <optional> |

**Returns:** `void`

### `addToDOM`

**Signature:** `addToDOM (parentNode) → {void}`

将组件加入到指定的 DOM 元素底下，不指定则加入到 document.body 下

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
| `scope` | Object | <optional> |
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

### `clear`

**Signature:** `clear () → {void}`

清除所有组件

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

派发属性变化事件，firePropertyChange 方法的简写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string |  |
| `oldValue` | any |  |
| `newValue` | any |  |
| `equalFunc` | function | <optional> |
| `params` | any | <optional> |

**Returns:** `void`

### `getClass`

**Signature:** `getClass () → {function}`

获取类声明(构造函数)

**Returns:** `function`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类全名

**Returns:** `string`

### `getDisabledDiv`

**Signature:** `getDisabledDiv () → {HTMLElement}`

获取被禁用组件的div

**Returns:** `HTMLElement`

### `getHeight`

**Signature:** `getHeight () → {number}`

获取布局高度

**Returns:** `number`

### `getHGap`

**Signature:** `getHGap () → {number}`

获取表单的行垂直间距，默认值为6

**Returns:** `number`

### `getHPadding`

**Signature:** `getHPadding () → {number}`

获取表单左边和右边与组件内容的间距，默认值为 8

**Returns:** `number`

### `getItemBackground`

**Signature:** `getItemBackground (item) → {string}`

获取 item 背景颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `item` | Object |  |

**Returns:** `string`

### `getItemBorderColor`

**Signature:** `getItemBorderColor (item) → {string}`

获取 item 边框颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `item` | Object |  |

**Returns:** `string`

### `getItemById`

**Signature:** `getItemById (id) → {any}`

根据id值找到对应的item元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string | id值 |

**Returns:** `any`

### `getItemView`

**Signature:** `getItemView (item) → {HTMLElement}`

获取指定表单项 DOM 节点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `item` | Object | 表单项 |

**Returns:** `HTMLElement`

### `getLabelAlign`

**Signature:** `getLabelAlign (item) → {string}`

获取指定表单项文本对齐方式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `item` | Object | 表单项 |

**Returns:** `string`

### `getLabelColor`

**Signature:** `getLabelColor (item) → {string}`

获取指定表单项文本颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `item` | Object | 表单项 |

**Returns:** `string`

### `getLabelFont`

**Signature:** `getLabelFont () → {string}`

获取文本字体

**Returns:** `string`

### `getLabelHPadding`

**Signature:** `getLabelHPadding () → {number}`

获取文本水平内间距

**Returns:** `number`

### `getLabelVAlign`

**Signature:** `getLabelVAlign () → {string}`

获取文字垂直对齐方式

**Returns:** `string`

### `getLabelVPadding`

**Signature:** `getLabelVPadding () → {number}`

获取文本垂直内间距

**Returns:** `number`

### `getLogicalPoint`

**Signature:** `getLogicalPoint (event) → {any}`

传入HTML事件对象，将事件坐标转换为组件中的逻辑坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | Event | 事件对象 |

**Returns:** `any`

### `getRowAt`

**Signature:** `getRowAt (event) → { ht.Data }`

传入HTML事件对象，将事件坐标转换为组件中的逻辑坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | Event | 事件对象 |

**Returns:** `[ht.Data](ht.Data.md)`

### `getRowBackground`

**Signature:** `getRowBackground (item) → {string}`

获取指定表单项背景颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `item` | Object | 表单项 |

**Returns:** `string`

### `getRowBorderColor`

**Signature:** `getRowBorderColor (item) → {string}`

获取指定表单项边框颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `item` | Object | 表单项 |

**Returns:** `string`

### `getRowHeight`

**Signature:** `getRowHeight () → {number}`

获取行高

**Returns:** `number`

### `getRows`

**Signature:** `getRows () → {Array.<any>}`

获取表单所有行

**Returns:** `Array.<any>`

### `getScrollBarColor`

**Signature:** `getScrollBarColor () → {string}`

获取滚动条颜色

**Returns:** `string`

### `getScrollBarSize`

**Signature:** `getScrollBarSize () → {number}`

获取滚动条宽度

**Returns:** `number`

### `getScrollHeight`

**Signature:** `getScrollHeight () → {number}`

获取表单可滚动高度

**Returns:** `number`

### `getScrollWidth`

**Signature:** `getScrollWidth () → {number}`

获取表单可滚动宽度

**Returns:** `number`

### `getSuperClass`

**Signature:** `getSuperClass () → {function}`

获取父类声明(构造函数)

**Returns:** `function`

### `getTranslateX`

**Signature:** `getTranslateX () → {number}`

获取水平平移值

**Returns:** `number`

### `getTranslateY`

**Signature:** `getTranslateY () → {number}`

获取垂直平移值

**Returns:** `number`

### `getValue`

**Signature:** `getValue (id) → {any}`

根据 id 获取对应 item 元素值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string |  |

**Returns:** `any`

### `getVGap`

**Signature:** `getVGap () → {number}`

获取表单组件垂直间距，默认值为6

**Returns:** `number`

### `getView`

**Signature:** `getView () → {HTMLDivElement}`

获取组件的根层div

**Returns:** `HTMLDivElement`

### `getViewById`

**Signature:** `getViewById (id) → {any}`

根据 id 获取对应 item

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string |  |

**Returns:** `any`

### `getVPadding`

**Signature:** `getVPadding () → {number}`

获取表单顶部和顶部与组件内容的间距，默认值为8

**Returns:** `number`

### `getWidth`

**Signature:** `getWidth () → {number}`

获取布局宽度

**Returns:** `number`

### `invalidate`

**Signature:** `invalidate (delay) → {void}`

无效组件，并调用延时刷新

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `delay` | number | <optional> |

**Returns:** `void`

### `isAutoHideScrollBar`

**Signature:** `isAutoHideScrollBar () → {boolean}`

是否自动隐藏滚动条

**Returns:** `boolean`

### `isDisabled`

**Signature:** `isDisabled () → {boolean}`

组件是否处于不可用状态，处于此状态时不能进行任何操作并且会遮挡一层蒙板

**Returns:** `boolean`

### `iv`

**Signature:** `iv (delay) → {void}`

无效组件，并调用延时刷新

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `delay` | number | <optional> |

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

**Signature:** `lp (event) → {any}`

传入HTML事件对象，将事件坐标转换为组件中的逻辑坐标，getLogicalPoint的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | Event | 事件对象 |

**Returns:** `any`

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

### `onPropertyChanged`

**Signature:** `onPropertyChanged (event) → {void}`

属性变化回调函数，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | Object | 属性变化事件 |

**Returns:** `void`

### `onTranslateEnded`

**Signature:** `onTranslateEnded () → {void}`

平移动画结束时回调，可重载做后续处理

**Returns:** `void`

### `removePropertyChangeListener`

**Signature:** `removePropertyChangeListener (listener, scope) → {void}`

删除自身属性变化事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | Object | <optional> |

**Returns:** `void`

### `removeRow`

**Signature:** `removeRow (index) → {void}`

删除指定行

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `index` | number | 行号 |

**Returns:** `void`

### `removeRows`

**Signature:** `removeRows (items) → {void}`

批量删除行

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `items` | Array.<any> | 行号 |

**Returns:** `void`

### `removeViewListener`

**Signature:** `removeViewListener (listener, scope) → {void}`

删除视图事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | Object | <optional> |

**Returns:** `void`

### `setAutoHideScrollBar`

**Signature:** `setAutoHideScrollBar (v) → {void}`

设置是否自动隐藏滚动条，默认为true

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean | 是否自动隐藏滚动条 |

**Returns:** `void`

### `setCursor`

**Signature:** `setCursor (style) → {void}`

设置 css 的鼠标样式，cursor

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `style` | string | css 的鼠标样式 |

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

### `setHeight`

**Signature:** `setHeight (height) → {void}`

设置布局高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 高度值 |

**Returns:** `void`

### `setHGap`

**Signature:** `setHGap (hGap) → {void}`

设置表单的行水平间距，默认值为 6

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `hGap` | number | 行水平间距 |

**Returns:** `void`

### `setHPadding`

**Signature:** `setHPadding (hPadding) → {void}`

设置表单左边和右边与组件内容的间距，默认值为 8

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `hPadding` | number | 间距 |

**Returns:** `void`

### `setLabelAlign`

**Signature:** `setLabelAlign (align) → {void}`

设置表单文本对齐方式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `align` | string | 对齐方式 |

**Returns:** `void`

### `setLabelColor`

**Signature:** `setLabelColor (color) → {void}`

设置表单文本颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色 |

**Returns:** `void`

### `setLabelFont`

**Signature:** `setLabelFont (font) → {void}`

设置表单文本字体

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `font` | string | 字体 |

**Returns:** `void`

### `setLabelHPadding`

**Signature:** `setLabelHPadding (hPadding) → {void}`

设置表单文本左边和右边与组件内容的间距，默认值为 8

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `hPadding` | number | 间距 |

**Returns:** `void`

### `setLabelVAlign`

**Signature:** `setLabelVAlign (align) → {void}`

设置表单文本垂直对齐方式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `align` | string | 垂直对齐方式 |

**Returns:** `void`

### `setLabelVPadding`

**Signature:** `setLabelVPadding (vPadding) → {void}`

设置文字顶部和顶部的间距，默认值为 0

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `vPadding` | number | 间距 |

**Returns:** `void`

### `setPadding`

**Signature:** `setPadding (padding) → {void}`

- 设置内边距

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `padding` | number | 间距 |

**Returns:** `void`

### `setRowHeight`

**Signature:** `setRowHeight (height) → {void}`

设置默认行高

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 行高 |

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

Object | <optional> |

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

**Signature:** `setValue (id, value) → {void}`

根据 id 设置对应 item 元素值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string | 需修改 item 的 id |
| `value` | any | 值 |

**Returns:** `void`

### `setVGap`

**Signature:** `setVGap (vGap) → {void}`

设置表单组件垂直间距，默认值为 6

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `vGap` | number | 行垂直间距 |

**Returns:** `void`

### `setVPadding`

**Signature:** `setVPadding (vPadding) → {void}`

设置表单顶部和顶部与组件内容的间距，默认值为 8

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `vPadding` | number | 垂直内间距 |

**Returns:** `void`

### `setWidth`

**Signature:** `setWidth (width) → {void}`

设置布局宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 宽度值 |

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

Object | <optional> |

**Returns:** `void`

### `tx`

**Signature:** `tx (value) → {number}`

获取或设置水平平移值，没有参数时相当于[getTranslateX](ht.widget.FormPane.md#getTranslateX)，有参数时相当于[setTranslateX](ht.widget.FormPane.md#setTranslateX)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number | <optional> |

**Returns:** `number`

### `ty`

**Signature:** `ty (value) → {number}`

获取或设置垂直平移值，没有参数时相当于[getTranslateY](ht.widget.FormPane.md#getTranslateY)，有参数时相当于[setTranslateY](ht.widget.FormPane.md#setTranslateY)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number | <optional> |

**Returns:** `number`

### `ump`

**Signature:** `ump (listener, scope) → {void}`

删除自身属性变化事件监听器，[removePropertyChangeListener](ht.widget.FormPane.md#removePropertyChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | Object | <optional> |

**Returns:** `void`

### `updateItemElement`

**Signature:** `updateItemElement (id, dom) → {void}`

根据 id 更新 dom 节点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string |  |
| `dom` | HTMLDivElement | 更新 dom 节点 |

**Returns:** `void`

### `v`

**Signature:** `v (id, value) → {string}`

根据id获取或设置对应item元素值

1、一个参数：

当参数为 string 时相当于 [getValue](ht.widget.FormPane.md#getValue)；

当参数为 Object 时，则会遍历该 Object 中的属性，逐个调用 [setValue](ht.widget.FormPane.md#setValue) 设置item元素值；

2、两个参数：

相当于 [setValue](ht.widget.FormPane.md#setValue)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string
\|

Object |  |
| `value` | any | <optional> |

**Returns:** `string`

### `validate`

**Signature:** `validate () → {void}`

立刻刷新拓扑

**Returns:** `void`

### `validateImpl`

**Signature:** `validateImpl () → {void}`

刷新

**Returns:** `void`
