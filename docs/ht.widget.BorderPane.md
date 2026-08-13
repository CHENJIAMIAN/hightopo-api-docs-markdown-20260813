# ht.widget.BorderPane()

- URL: https://www.hightopo.com/guide/doc/ht.widget.BorderPane.html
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

### `getBottomHeight`

**Signature:** `getBottomHeight () → {number}`

获取底部组件高度

**Returns:** `number`

### `getBottomView`

**Signature:** `getBottomView () → {any}`

获取底部组件

**Returns:** `any`

### `getCenterView`

**Signature:** `getCenterView () → {any}`

获取中间组件

**Returns:** `any`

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

### `getLeftView`

**Signature:** `getLeftView () → {any}`

获取左侧组件

**Returns:** `any`

### `getLeftWidth`

**Signature:** `getLeftWidth () → {number}`

获取左侧组件宽度

**Returns:** `number`

### `getRightView`

**Signature:** `getRightView () → {any}`

获取右侧组件

**Returns:** `any`

### `getRightWidth`

**Signature:** `getRightWidth () → {number}`

获取右侧组件宽度

**Returns:** `number`

### `getSuperClass`

**Signature:** `getSuperClass () → {function}`

获取父类声明(构造函数)

**Returns:** `function`

### `getTopView`

**Signature:** `getTopView () → {any}`

获取顶部组件

**Returns:** `any`

### `getTopWidth`

**Signature:** `getTopWidth () → {number}`

获取顶部组件宽度

**Returns:** `number`

### `getView`

**Signature:** `getView () → {HTMLElement}`

获取组件的根层div

**Returns:** `HTMLElement`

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
| `delay` | number | 延迟刷新的间隔时间(单位:ms) |

**Returns:** `void`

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
| `delay` | number | 延迟刷新的间隔时间(单位:ms) |

**Returns:** `void`

### `mp`

**Signature:** `mp (listener, scope, ahead) → {void}`

增加自身属性变化事件监听器，[addPropertyChangeListener](ht.widget.BorderPane.md#addPropertyChangeListener)的缩写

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

### `removeFromDOM`

**Signature:** `removeFromDOM () → {void}`

将组件从父节点中移除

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

### `setBottomHeight`

**Signature:** `setBottomHeight (v) → {void}`

设置底部组件高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number | 高度值 |

**Returns:** `void`

### `setBottomView`

**Signature:** `setBottomView (v, bottomHeight) → {void}`

设置底部组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | any |  |
| `bottomHeight` | number | <optional> |

**Returns:** `void`

### `setCenterView`

**Signature:** `setCenterView (v) → {void}`

设置中间组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | any | 中间组件 |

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

**Signature:** `setFocus (titlt) → {void}`

根据标题找到组件设置焦点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `titlt` | string |  |

**Returns:** `void`

### `setHeight`

**Signature:** `setHeight (v) → {void}`

设置布局高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number | 高度值 |

**Returns:** `void`

### `setLeftView`

**Signature:** `setLeftView (view, leftWidth) → {void}`

设置左部组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `view` | any |  |
| `leftWidth` | number | <optional> |

**Returns:** `void`

### `setLeftWidth`

**Signature:** `setLeftWidth (v) → {void}`

设置左部组件宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number | 宽度值 |

**Returns:** `void`

### `setRightView`

**Signature:** `setRightView (v, rightWidth) → {void}`

设置右部组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | any |  |
| `rightWidth` | number | <optional> |

**Returns:** `void`

### `setRightWidth`

**Signature:** `setRightWidth (v) → {void}`

设置右部组件宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number | 宽度值 |

**Returns:** `void`

### `setTopHeight`

**Signature:** `setTopHeight (v) → {void}`

设置顶部组件高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number | 高度值 |

**Returns:** `void`

### `setTopView`

**Signature:** `setTopView (v, topHeight) → {void}`

设置顶部组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | any |  |
| `topHeight` | number | <optional> |

**Returns:** `void`

### `setWidth`

**Signature:** `setWidth (v) → {void}`

设置布局宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number | 宽度 |

**Returns:** `void`

### `ump`

**Signature:** `ump (listener, scope) → {void}`

删除自身属性变化事件监听器，[removePropertyChangeListener](ht.widget.BorderPane.md#removePropertyChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `validate`

**Signature:** `validate () → {void}`

刷新组件

**Returns:** `void`
