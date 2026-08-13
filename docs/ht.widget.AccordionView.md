# ht.widget.AccordionView()

- URL: https://www.hightopo.com/guide/doc/ht.widget.AccordionView.html
- Version: v8.1.5
- Kind: api

## Methods

### `add`

**Signature:** `add (title, content, expand, icon) → {void}`

添加组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `title` | string |  |
| `content` | any |  |
| `expand` | boolean | <optional> |
| `icon` | string | <optional> |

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

### `clear`

**Signature:** `clear () → {void}`

清除所有组件

**Returns:** `void`

### `collapse`

**Signature:** `collapse () → {void}`

合并当前展开的组件

**Returns:** `void`

### `drawTitle`

**Signature:** `drawTitle () → {void}`

**Returns:** `void`

### `expand`

**Signature:** `expand (title) → {void}`

根据标题找到组件并展开

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `title` | string | 标题文字 |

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

**Signature:** `getClass () → {any}`

获取类声明(构造函数)

**Returns:** `any`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类全名

**Returns:** `string`

### `getCollapseIcon`

**Signature:** `getCollapseIcon () → {string}`

获取合并图标

**Returns:** `string`

### `getCurrentTitle`

**Signature:** `getCurrentTitle () → {string}`

获取当前展开组件的标题

**Returns:** `string`

### `getDisabledDiv`

**Signature:** `getDisabledDiv () → {HTMLElement}`

获取被禁用组件的div

**Returns:** `HTMLElement`

### `getExpandIcon`

**Signature:** `getExpandIcon () → {string}`

获取展开图标

**Returns:** `string`

### `getHeight`

**Signature:** `getHeight () → {number}`

获取布局高度

**Returns:** `number`

### `getLabelColor`

**Signature:** `getLabelColor () → {string}`

获取标题文字颜色

**Returns:** `string`

### `getLabelFont`

**Signature:** `getLabelFont (title) → {string}`

获取标题文字字体

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `title` | string |  |

**Returns:** `string`

### `getOrientation`

**Signature:** `getOrientation () → {string}`

获取布局方式，默认为vertical或v，可设置为horizontal或h

**Returns:** `string`

### `getSelectBackground`

**Signature:** `getSelectBackground () → {string}`

获取标题选中背景色

**Returns:** `string`

### `getSelectWidth`

**Signature:** `getSelectWidth () → {number}`

获取标题选中边框宽度

**Returns:** `number`

### `getSeparatorColor`

**Signature:** `getSeparatorColor () → {string}`

获取分割线的颜色

**Returns:** `string`

### `getSuperClass`

**Signature:** `getSuperClass () → {function}`

获取父类声明(构造函数)

**Returns:** `function`

### `getTitleBackground`

**Signature:** `getTitleBackground () → {string}`

获取标题背景色

**Returns:** `string`

### `getTitleHeight`

**Signature:** `getTitleHeight () → {number}`

获取标题高度

**Returns:** `number`

### `getTitles`

**Signature:** `getTitles () → {Array.<string>}`

获取所有标题

**Returns:** `Array.<string>`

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

### `isExpanded`

**Signature:** `isExpanded (title) → {boolean}`

无效组件，并调用延时刷新

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `title` | string |  |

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

增加自身属性变化事件监听器，[addPropertyChangeListener](ht.widget.AccordionView.md#addPropertyChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `onCollapsed`

**Signature:** `onCollapsed (title) → {void}`

合并标题时调用，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `title` | string | 标题 |

**Returns:** `void`

### `onExpanded`

**Signature:** `onExpanded (title) → {void}`

展开标题时调用，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `title` | string | 标题 |

**Returns:** `void`

### `onPropertyChanged`

**Signature:** `onPropertyChanged (event) → {void}`

属性变化回调函数，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any | 属性变化事件 |

**Returns:** `void`

### `remove`

**Signature:** `remove (title) → {void}`

根据标题找到组件并删除

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `title` | string | 标题 |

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

### `setCollapseIcon`

**Signature:** `setCollapseIcon (icon) → {void}`

设置合并图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标 |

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

### `setExpandIcon`

**Signature:** `setExpandIcon (icon) → {void}`

设置展开图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标 |

**Returns:** `void`

### `setFocus`

**Signature:** `setFocus (titlt) → {void}`

根据标题找到组件设置焦点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `titlt` | any |  |

**Returns:** `void`

### `setHeight`

**Signature:** `setHeight (v) → {void}`

设置布局高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number | 高度值 |

**Returns:** `void`

### `setLabelColor`

**Signature:** `setLabelColor (Color) → {void}`

设置标题文字颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Color` | string | 颜色值 |

**Returns:** `void`

### `setLabelFont`

**Signature:** `setLabelFont (font) → {void}`

设置标题文字字体

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `font` | string | 字体 |

**Returns:** `void`

### `setOrientation`

**Signature:** `setOrientation (v) → {void}`

设置布局方式，默认为vertical或v，可设置为horizontal或h

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | string | 布局方式 |

**Returns:** `void`

### `setSelectBackground`

**Signature:** `setSelectBackground (Color) → {void}`

设置行选中背景颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Color` | string | 颜色值 |

**Returns:** `void`

### `setSelectWidth`

**Signature:** `setSelectWidth (v) → {void}`

设置标题选中边框宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number | 宽度 |

**Returns:** `void`

### `setSeparatorColor`

**Signature:** `setSeparatorColor (Color) → {void}`

设置分割线颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Color` | string | 颜色值 |

**Returns:** `void`

### `setTitleBackground`

**Signature:** `setTitleBackground (Color) → {void}`

设置标题背景色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Color` | string | 颜色值 |

**Returns:** `void`

### `setTitleHeight`

**Signature:** `setTitleHeight (v) → {void}`

设置标题高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number | 高度 |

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

删除自身属性变化事件监听器，[removePropertyChangeListener](ht.widget.AccordionView.md#removePropertyChangeListener)的缩写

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
