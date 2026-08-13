# ht.widget.Toolbar(items)

- URL: https://www.hightopo.com/guide/doc/ht.widget.Toolbar.html
- Version: v8.1.5
- Kind: api

## Methods

### `addItem`

**Signature:** `addItem (item, index) → {void}`

在指定index位置插入新元素，index为空代表插入到最后

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `item` | any |  |
| `index` | number | <optional> |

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

将组件加入到指定的DOM元素底下，不指定则加入到 document.body 下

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
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `disableToolTip`

**Signature:** `disableToolTip () → {void}`

关闭ToolTip功能

**Returns:** `void`

### `drawItem`

**Signature:** `drawItem (g, item, x, height) → {number}`

绘制元素，并返回该元素所占的宽度值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `item` | any | 元素 |
| `x` | number | x坐标 |
| `height` | number | 绘制的高度 |

**Returns:** `number`

### `enableToolTip`

**Signature:** `enableToolTip () → {void}`

启用ToolTip

**Returns:** `void`

### `firePropertyChange`

**Signature:** `firePropertyChange (property, oldValue, newValue) → {void}`

派发改变事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string | 属性 |
| `oldValue` | any | 旧值 |
| `newValue` | any | 新值 |

**Returns:** `void`

### `fireViewEvent`

**Signature:** `fireViewEvent (kind) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `kind` | string |  |

**Returns:** `void`

### `fp`

**Signature:** `fp (property, oldValue, newValue) → {void}`

派发改变事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string | 属性 |
| `oldValue` | any | 旧值 |
| `newValue` | any | 新值 |

**Returns:** `void`

### `getClass`

**Signature:** `getClass () → {function}`

获取类声明(构造函数)

**Returns:** `function`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类全名

**Returns:** `string`

### `getCurrentItem`

**Signature:** `getCurrentItem () → {any}`

获取当前选中toolItem

**Returns:** `any`

### `getDisabledDiv`

**Signature:** `getDisabledDiv () → {HTMLElement}`

获取被禁用组件的div

**Returns:** `HTMLElement`

### `getHeight`

**Signature:** `getHeight () → {number}`

获取布局高度

**Returns:** `number`

### `getItemById`

**Signature:** `getItemById (id) → {any}`

获取指定id对应的元素，id值为item元素上的id属性定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string |  |

**Returns:** `any`

### `getItemGap`

**Signature:** `getItemGap () → {number}`

获取元素之间的间距

**Returns:** `number`

### `getItemInfos`

**Signature:** `getItemInfos () → {Array.<any>}`

获取toolBar的所有item的信息

**Returns:** `Array.<any>`

### `getItems`

**Signature:** `getItems () → {Array.<any>}`

获取工具条元素数组

**Returns:** `Array.<any>`

### `getLabelColor`

**Signature:** `getLabelColor (item) → {string}`

获取文本颜色，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `item` | any |  |

**Returns:** `string`

### `getLabelFont`

**Signature:** `getLabelFont () → {string}`

获取文本字体，可重载自定义

**Returns:** `string`

### `getLabelSelectColor`

**Signature:** `getLabelSelectColor () → {string}`

获取文本选中颜色

**Returns:** `string`

### `getLogicalPoint`

**Signature:** `getLogicalPoint (e) → { Point }`

传入HTML事件对象，将事件坐标转换为组件中的逻辑坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event |  |

**Returns:** `[Point](global.md#Point)`

### `getSelectBackground`

**Signature:** `getSelectBackground () → {string}`

获取选中元素的背景色，可重载自定义

**Returns:** `string`

### `getSeparatorColor`

**Signature:** `getSeparatorColor () → {string}`

获取分割线的颜色

**Returns:** `string`

### `getSumWidth`

**Signature:** `getSumWidth () → {number}`

**Returns:** `number`

### `getSuperClass`

**Signature:** `getSuperClass () → {function}`

获取父类声明(构造函数)

**Returns:** `function`

### `getToolTip`

**Signature:** `getToolTip (e) → {string}`

获取ToolTip文字，可重载返回自定义的toolTip文字

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | 鼠标或Touch事件对象 |

**Returns:** `string`

### `getTranslateX`

**Signature:** `getTranslateX () → {number}`

获取水平平移值

**Returns:** `number`

### `getValue`

**Signature:** `getValue (id) → {string}`

根据id获取对应item元素值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string | id值 |

**Returns:** `string`

### `getView`

**Signature:** `getView () → {HTMLElement}`

获取组件的根层div

**Returns:** `HTMLElement`

### `getWidth`

**Signature:** `getWidth () → {number}`

获取布局宽度

**Returns:** `number`

### `handleClick`

**Signature:** `handleClick (fun) → {void}`

点击事件回调，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `fun` | function | 回调函数，可返回点击选中的item，鼠标事件mouseEvent |

**Returns:** `void`

### `invalidate`

**Signature:** `invalidate (delay) → {void}`

无效组件，并调用延时刷新

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `delay` | number | 延迟刷新的间隔时间(单位:ms) |

**Returns:** `void`

### `isDisabled`

**Signature:** `isDisabled () → {boolean}`

组件是否处于不可用状态，处于此状态时不能进行任何操作并且会遮挡一层蒙板

**Returns:** `boolean`

### `isScrollable`

**Signature:** `isScrollable () → {boolean}`

获取工具条是否可滚动，默认值为fasle

**Returns:** `boolean`

### `isStickToRight`

**Signature:** `isStickToRight () → {boolean}`

获取是否向右对齐排布，默认为false

**Returns:** `boolean`

### `iv`

**Signature:** `iv (delay) → {void}`

无效组件，并调用延时刷新

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `delay` | number | 延迟刷新的间隔时间(单位:ms) |

**Returns:** `void`

### `lp`

**Signature:** `lp (event) → { Point }`

传入HTML事件对象，将事件坐标转换为组件中的逻辑坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any | 数据模型 |

**Returns:** `[Point](global.md#Point)`

### `mp`

**Signature:** `mp (listener, scope, ahead) → {void}`

增加自身属性变化事件监听器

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
| `event` | any | 属性变化事件 |

**Returns:** `void`

### `onSumWidthChanged`

**Signature:** `onSumWidthChanged (oldWidth, newWidth) → {void}`

设置工具条宽度变化事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `oldWidth` | number | 旧宽度 |
| `newWidth` | number | 新宽度 |

**Returns:** `void`

### `redraw`

**Signature:** `redraw () → {void}`

重绘组件

**Returns:** `void`

### `removeFromDOM`

**Signature:** `removeFromDOM () → {void}`

将组件从父节点中移除

**Returns:** `void`

### `removeItem`

**Signature:** `removeItem (item) → {void}`

删除指定元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `item` | any |  |

**Returns:** `void`

### `removeItemById`

**Signature:** `removeItemById (id) → {void}`

根据id删除指定元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string |  |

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

### `removeViewListener`

**Signature:** `removeViewListener (listener, scope) → {void}`

删除视图事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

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

**Signature:** `setHeight (v) → {void}`

设置布局高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number | 高度值 |

**Returns:** `void`

### `setItemGap`

**Signature:** `setItemGap (gap) → {void}`

设置元素之间的间距

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gap` | number |  |

**Returns:** `void`

### `setItems`

**Signature:** `setItems (items) → {void}`

设置工具条元素数组

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `items` | Array.<any> |  |

**Returns:** `void`

### `setLabelColor`

**Signature:** `setLabelColor (Color) → {void}`

设置文本颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Color` | string | 颜色值 |

**Returns:** `void`

### `setLabelFont`

**Signature:** `setLabelFont (font) → {void}`

设置文本字体

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `font` | string | 字体 |

**Returns:** `void`

### `setLabelSelectColor`

**Signature:** `setLabelSelectColor (color) → {void}`

设置文本选中颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 文本选中颜色 |

**Returns:** `void`

### `setSelectBackground`

**Signature:** `setSelectBackground (Color) → {void}`

设置文本选中背景颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Color` | string | 颜色值 |

**Returns:** `void`

### `setSeparatorColor`

**Signature:** `setSeparatorColor (Color) → {void}`

设置分割线颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Color` | string | 颜色值 |

**Returns:** `void`

### `setStickToRight`

**Signature:** `setStickToRight (v) → {void}`

设置是否向右对齐排布，默认为false

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setToolTipEnabled`

**Signature:** `setToolTipEnabled (value) → {void}`

设置是否启用工具提示

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | boolean | 是否启用工具提示 |

**Returns:** `void`

### `setTranslateX`

**Signature:** `setTranslateX (x) → {void}`

设置拓扑水平平移(滚动)值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number | 水平平移(滚动)值 |

**Returns:** `void`

### `setValue`

**Signature:** `setValue (id, value) → {void}`

根据id设置对应item元素值，比如input的值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string | 元素id |
| `value` | any | 值 |

**Returns:** `void`

### `setWidth`

**Signature:** `setWidth (width) → {void}`

设置布局宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 宽度 |

**Returns:** `void`

### `tx`

**Signature:** `tx (value) → {void}`

获取或设置水平平移(滚动)值，没有参数时相当于[getTranslateX](ht.widget.Toolbar.md#getTranslateX)，有参数时相当于[setTranslateX](ht.widget.Toolbar.md#setTranslateX)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number | 平移(滚动)值 |

**Returns:** `void`

### `ump`

**Signature:** `ump (listener, scope) → {void}`

删除自身属性变化事件监听器，[removePropertyChangeListener](ht.widget.Toolbar.md#removePropertyChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `v`

**Signature:** `v (id, value) → {any}`

根据id获取或设置对应item元素值，比如input的值；一个参数时相当于[getValue](ht.widget.Toolbar.md#getValue)，有参数时相当于[setValue](ht.widget.Toolbar.md#setValue)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | any | <optional> |
| `value` | any | <optional> |

**Returns:** `any`

### `validate`

**Signature:** `validate () → {void}`

立刻刷新组件

**Returns:** `void`
