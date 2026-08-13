# ht.widget.SplitView(leftView, rightView, orientation, position)

- URL: https://www.hightopo.com/guide/doc/ht.widget.SplitView.html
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
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `addToDOM`

**Signature:** `addToDOM (parentNode) → {void}`

将视图插入到 dom 中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `parentNode` | HTMLDivElement | <optional> |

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

### `getDividerBackground`

**Signature:** `getDividerBackground () → {string}`

获取分割条背景色

**Returns:** `string`

### `getDividerDiv`

**Signature:** `getDividerDiv () → {HTMLDivElement}`

获取分割条DIV

**Returns:** `HTMLDivElement`

### `getDividerSize`

**Signature:** `getDividerSize () → {number}`

获取分割条宽度

**Returns:** `number`

### `getDragOpacity`

**Signature:** `getDragOpacity () → {number}`

获取分割条拖拽时的透明度，默认为0.5

**Returns:** `number`

### `getHeight`

**Signature:** `getHeight () → {number}`

获取布局高度

**Returns:** `number`

### `getLeftView`

**Signature:** `getLeftView () → {any}`

获取左侧组件

**Returns:** `any`

### `getOrientation`

**Signature:** `getOrientation () → {string}`

获取布局方式，v上下布局，h左右布局

**Returns:** `string`

### `getPosition`

**Signature:** `getPosition () → {number}`

获取分割条位置，0-1之间表示百分比，大于1表示绝对尺寸，正数指定左侧或顶部组件的尺寸，负数指定右侧或底部组件的尺寸

**Returns:** `number`

### `getRightView`

**Signature:** `getRightView () → {any}`

获取右侧组件

**Returns:** `any`

### `getStatus`

**Signature:** `getStatus () → {string}`

获取toggle状态

- normal代表中间分割状态

- cl代表collapse left关闭左侧或顶部组件

- cr代表collapse right关闭右侧或底部组件

**Returns:** `string`

### `getToggleIcon`

**Signature:** `getToggleIcon () → {string}`

获取分割条上的toggle图标

**Returns:** `string`

### `getView`

**Signature:** `getView () → {HTMLDivElement}`

获取组件的根层div

**Returns:** `HTMLDivElement`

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

### `isDisabled`

**Signature:** `isDisabled () → {boolean}`

组件是否处于不可用状态，处于此状态时不能进行任何操作并且会遮挡一层蒙板

**Returns:** `boolean`

### `isDraggable`

**Signature:** `isDraggable () → {boolean}`

获取是否允许拖拽分割条，默认为true

**Returns:** `boolean`

### `isTogglable`

**Signature:** `isTogglable () → {boolean}`

获取分割点是否可通过点击直接展开和关闭，默认为true

**Returns:** `boolean`

### `iv`

**Signature:** `iv (delay) → {void}`

无效组件，并调用延时刷新，[invalidate](ht.widget.SplitView.md#invalidate)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `delay` | number | <optional> |

**Returns:** `void`

### `mp`

**Signature:** `mp (listener, scope, ahead) → {void}`

增加自身属性变化事件监听器，[addPropertyChangeListener](ht.widget.SplitView.md#addPropertyChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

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

### `setDividerBackground`

**Signature:** `setDividerBackground (background) → {void}`

设置分割条背景色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | string |  |

**Returns:** `void`

### `setDividerSize`

**Signature:** `setDividerSize (size) → {void}`

设置分割条宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `size` | number |  |

**Returns:** `void`

### `setDraggable`

**Signature:** `setDraggable (draggable) → {void}`

设置是否允许拖拽分割条，默认为true

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `draggable` | boolean |  |

**Returns:** `void`

### `setDragOpacity`

**Signature:** `setDragOpacity (opacity) → {void}`

设置分割条拖拽时的透明度，默认为0.5

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `opacity` | number |  |

**Returns:** `void`

### `setHeight`

**Signature:** `setHeight (height) → {void}`

设置布局高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number |  |

**Returns:** `void`

### `setLeftView`

**Signature:** `setLeftView (left) → {void}`

设置左侧组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `left` | any |  |

**Returns:** `void`

### `setOrientation`

**Signature:** `setOrientation (orientation) → {void}`

设置布局方式，v上下布局，h左右布局

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `orientation` | string |  |

**Returns:** `void`

### `setPosition`

**Signature:** `setPosition (position) → {void}`

设置分割条位置，0-1之间表示百分比，大于1表示绝对尺寸，正数指定左侧或顶部组件的尺寸，负数指定右侧或底部组件的尺寸

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `position` | number |  |

**Returns:** `void`

### `setRightView`

**Signature:** `setRightView (right) → {void}`

设置右侧组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `right` | any |  |

**Returns:** `void`

### `setStatus`

**Signature:** `setStatus (status) → {void}`

设置toggle状态

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `status` | string | normal代表中间分割状态
cl代表collapse left关闭左侧或顶部组件
cr代表collapse right关闭右侧或底部组件 |

**Returns:** `void`

### `setTogglable`

**Signature:** `setTogglable (togglable) → {void}`

设置分割点是否可通过点击直接展开和关闭，默认为true

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `togglable` | boolean |  |

**Returns:** `void`

### `setToggleIcon`

**Signature:** `setToggleIcon (icon) → {void}`

设置分割条上的toggle图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | string |  |

**Returns:** `void`

### `setWidth`

**Signature:** `setWidth (width) → {void}`

设置布局宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number |  |

**Returns:** `void`

### `ump`

**Signature:** `ump (listener, scope) → {void}`

删除自身属性变化事件监听器，[removePropertyChangeListener](ht.widget.SplitView.md#removePropertyChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `validate`

**Signature:** `validate () → {void}`

立刻刷新组件

**Returns:** `void`
