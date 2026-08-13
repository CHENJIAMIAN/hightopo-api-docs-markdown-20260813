# ht.widget.Palette(dataModel)

- URL: https://www.hightopo.com/guide/doc/ht.widget.Palette.html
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
| `scope` | object | <optional> |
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
| `scope` | object | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `dm`

**Signature:** `dm () → { ht.DataModel }`

获取数据模型，没有参数时相当于 getDataModel 的缩写

**Returns:** `[ht.DataModel](ht.DataModel.md)`

### `findDataByName`

**Signature:** `findDataByName (name) → { ht.Node }`

通过名称查找节点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 节点名称，如有相同名称的节点，返回第一个此名称节点 |

**Returns:** `[ht.Node](ht.Node.md)`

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

### `getBodyColor`

**Signature:** `getBodyColor (node) → {string}`

获取节点染色信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `node` | [ht.Node](ht.Node.md) | 节点 |

**Returns:** `string`

### `getClass`

**Signature:** `getClass () → {function}`

获取类声明(构造函数)

**Returns:** `function`

### `getDataAt`

**Signature:** `getDataAt (pointOrEvent) → { ht.Node }`

传入逻辑坐标点或者交互 event 事件参数，返回当前点下节点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pointOrEvent` | object
\|

Event | pointOrEvent 逻辑坐标点或交互事件对象(如鼠标事件对象) |

**Returns:** `[ht.Node](ht.Node.md)`

### `getDataModel`

**Signature:** `getDataModel () → { ht.DataModel }`

获取绑定的数据模型

**Returns:** `[ht.DataModel](ht.DataModel.md)`

### `getDisabledDiv`

**Signature:** `getDisabledDiv () → {HTMLElement}`

获取被禁用组件的div

**Returns:** `HTMLElement`

### `getHeight`

**Signature:** `getHeight () → {number}`

获取布局高度

**Returns:** `number`

### `getItemImageHeight`

**Signature:** `getItemImageHeight () → {number}`

获取选项图片高度

**Returns:** `number`

### `getItemImagePadding`

**Signature:** `getItemImagePadding () → {number}`

获取选项图片内边距

**Returns:** `number`

### `getItemImageWidth`

**Signature:** `getItemImageWidth () → {number}`

获取选项图片宽度

**Returns:** `number`

### `getItemMargin`

**Signature:** `getItemMargin () → {number}`

获取选项外边距

**Returns:** `number`

### `getLayout`

**Signature:** `getLayout () → {string}`

获取布局方式，默认为 largeicons。

**Returns:** `string`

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

### `getSelectionModel`

**Signature:** `getSelectionModel () → { ht.SelectionModel }`

获取选择模型

**Returns:** `[ht.SelectionModel](ht.SelectionModel.md)`

### `getSuperClass`

**Signature:** `getSuperClass () → {function}`

获取父类声明(构造函数)

**Returns:** `function`

### `getTranslateY`

**Signature:** `getTranslateY () → {number}`

获取垂直平移值

**Returns:** `number`

### `getView`

**Signature:** `getView () → {HTMLDivElement}`

获取组件的根层div

**Returns:** `HTMLDivElement`

### `getViewRect`

**Signature:** `getViewRect () → { Rect }`

获取视图矩形区域

**Returns:** `[Rect](global.md#Rect)`

### `getWidth`

**Signature:** `getWidth () → {number}`

获取布局宽度

**Returns:** `number`

### `handleDragAndDrop`

**Signature:** `handleDragAndDrop (e, state) → {void}`

重写此方法可以禁用HTML5原生的 Drag 和 Drop 事件并启用模拟的拖拽事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | 鼠标事件 |
| `state` | string | 状态 |

**Returns:** `void`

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

### `iv`

**Signature:** `iv (delay) → {void}`

无效组件，并调用延时刷新

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `delay` | number | 延迟刷新的间隔时间(单位:ms) |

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

### `mp`

**Signature:** `mp (listener, scope, ahead) → {void}`

增加自身属性变化事件监听器的缩写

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
| `event` | object | 属性变化事件 |

**Returns:** `void`

### `onSelectionModelSharedChanged`

**Signature:** `onSelectionModelSharedChanged () → {void}`

选择模型共享变化时回调，可重载做后续处理

**Returns:** `void`

### `redraw`

**Signature:** `redraw () → {void}`

重绘

**Returns:** `void`

### `removePropertyChangeListener`

**Signature:** `removePropertyChangeListener (listener, scope) → {void}`

删除自身属性变化事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | object | <optional> |

**Returns:** `void`

### `removeSelection`

**Signature:** `removeSelection () → {void}`

删除所有选中的图元

**Returns:** `void`

### `removeViewListener`

**Signature:** `removeViewListener (listener, scope) → {void}`

删除视图事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | object | <optional> |

**Returns:** `void`

### `selectAll`

**Signature:** `selectAll () → {void}`

选中所有数据元素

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
| `value` | boolean |  |
| `iconUrl` | string | <optional> |

**Returns:** `void`

### `setFocus`

**Signature:** `setFocus (value) → {void}`

根据值给组件设置焦点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | string | <optional> |

**Returns:** `void`

### `setHeight`

**Signature:** `setHeight (height) → {void}`

设置布局高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 高度值 |

**Returns:** `void`

### `setItemImageHeight`

**Signature:** `setItemImageHeight (height) → {void}`

设置选项图标高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 高度值 |

**Returns:** `void`

### `setItemImagePadding`

**Signature:** `setItemImagePadding (padding) → {void}`

设置选项图片内边距

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `padding` | number | 内边距 |

**Returns:** `void`

### `setItemImageWidth`

**Signature:** `setItemImageWidth (width) → {void}`

设置选项图标宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 宽度值 |

**Returns:** `void`

### `setItemMargin`

**Signature:** `setItemMargin (margin) → {void}`

设置选项外边距

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `margin` | number | 外边距 |

**Returns:** `void`

### `setLayout`

**Signature:** `setLayout (layout) → {void}`

设置布局方式，可选配置：largeicons 大图标模式，这是默认值；smallicons 小图标模式；iconsonly 仅图标模式。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `layout` | string | 布局 |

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

### `setSelectionModelShared`

**Signature:** `setSelectionModelShared (v) → {void}`

设置组件是否共享选中模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setTranslateY`

**Signature:** `setTranslateY (y) → {void}`

设置拓扑垂直平移值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `y` | number | 垂直平移值 |

**Returns:** `void`

### `setWidth`

**Signature:** `setWidth (width) → {void}`

设置布局宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 宽度值 |

**Returns:** `void`

### `sm`

**Signature:** `sm () → { ht.SelectionModel }`

获取选中模型

**Returns:** `[ht.SelectionModel](ht.SelectionModel.md)`

### `ty`

**Signature:** `ty (value) → {number}`

获取或设置垂直平移值，没有参数时相当于[getTranslateY](ht.widget.Palette.md#getTranslateY)，有参数时相当于[setTranslateY](ht.widget.Palette.md#setTranslateY)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number | <optional> |

**Returns:** `number`

### `ump`

**Signature:** `ump (listener, scope) → {void}`

删除自身属性变化事件监听器，[removePropertyChangeListener](ht.widget.Palette.md#removePropertyChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | object | <optional> |

**Returns:** `void`

### `validate`

**Signature:** `validate () → {void}`

立刻刷新拓扑

**Returns:** `void`

### `validateImpl`

**Signature:** `validateImpl () → {void}`

刷新

**Returns:** `void`
