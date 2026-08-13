# ht.widget.PropertyPane(dm)

- URL: https://www.hightopo.com/guide/doc/ht.widget.PropertyPane.html
- Version: v8.1.5
- Kind: api

## Methods

### `addProperties`

**Signature:** `addProperties (attributes) → {void}`

批量增加属性信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `attributes` | Array.<object> | 批量增加的属性 |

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
| `scope` | object | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `drawHeaderLabel`

**Signature:** `drawHeaderLabel (g, label, x, y, width, height) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `label` | string | 标题文本 |
| `x` | number | 绘制范围左上角x坐标 |
| `y` | number | 绘制范围左上角y坐标 |
| `width` | number | 绘制范围宽度 |
| `height` | number | 绘制范围高度 |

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

派发属性变化事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string |  |
| `oldValue` | any |  |
| `newValue` | any |  |
| `equalFunc` | function | <optional> |
| `params` | any | <optional> |

**Returns:** `void`

### `getCategoryIcon`

**Signature:** `getCategoryIcon () → {any}`

获取列表图标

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

### `getHeaderHeight`

**Signature:** `getHeaderHeight () → {number}`

获取表头高度

**Returns:** `number`

### `getHeaderLabelAlign`

**Signature:** `getHeaderLabelAlign () → {string}`

获取表头文本对齐方式

**Returns:** `string`

### `getHeaderLabelColor`

**Signature:** `getHeaderLabelColor () → {string}`

获取表头文本颜色

**Returns:** `string`

### `getHeaderLabelFont`

**Signature:** `getHeaderLabelFont () → {string}`

获取表头文本字体

**Returns:** `string`

### `getHeaderLabels`

**Signature:** `getHeaderLabels () → {Array.<string>}`

获取所有表头文本

**Returns:** `Array.<string>`

### `getHeight`

**Signature:** `getHeight () → {number}`

获取布局高度

**Returns:** `number`

### `getIndent`

**Signature:** `getIndent () → {number}`

获取组件缩进

**Returns:** `number`

### `getPropertyView`

**Signature:** `getPropertyView () → { ht.widget.PropertyView }`

获取属性视图

**Returns:** `[ht.widget.PropertyView](ht.widget.PropertyView.md)`

### `getSelectBackground`

**Signature:** `getSelectBackground () → {string}`

获取选中元素的背景色，可重载自定义

**Returns:** `string`

### `getSortFunc`

**Signature:** `getSortFunc () → {function}`

获取排序函数

**Returns:** `function`

### `getSortIcon`

**Signature:** `getSortIcon () → {any}`

获取排序图标

**Returns:** `any`

### `getSuperClass`

**Signature:** `getSuperClass () → {function}`

获取父类声明(构造函数)

**Returns:** `function`

### `getToolbarHeight`

**Signature:** `getToolbarHeight () → {number}`

获取工具栏高度

**Returns:** `number`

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

### `isCaseSensitive`

**Signature:** `isCaseSensitive () → {boolean}`

获取过滤是否考虑大小写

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

**Signature:** `onPropertyChanged () → {void}`

属性变化回调函数，可重载做后续处理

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

### `removeViewListener`

**Signature:** `removeViewListener (listener, scope) → {void}`

删除视图事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | object | <optional> |

**Returns:** `void`

### `setCaseSensitive`

**Signature:** `setCaseSensitive (saseSensitive) → {void}`

过滤是否考虑大小写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `saseSensitive` | boolean | 过滤是否考虑大小写 |

**Returns:** `void`

### `setCategoryIcon`

**Signature:** `setCategoryIcon (image) → {void}`

设置列表图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `image` | any | 图标 |

**Returns:** `void`

### `setCursor`

**Signature:** `setCursor (style) → {void}`

设置 css 的鼠标样式，cursor

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `style` | string |  |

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

**Signature:** `setFocus () → {void}`

设置视图聚焦

**Returns:** `void`

### `setHeaderHeight`

**Signature:** `setHeaderHeight (height) → {void}`

设置表头高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 表头高度 |

**Returns:** `void`

### `setHeaderLabelAlign`

**Signature:** `setHeaderLabelAlign (align) → {void}`

设置表头对齐方式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `align` | string | 表头对齐方式 |

**Returns:** `void`

### `setHeaderLabelColor`

**Signature:** `setHeaderLabelColor (color) → {void}`

设置表头文本颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 表头文本颜色 |

**Returns:** `void`

### `setHeaderLabelFont`

**Signature:** `setHeaderLabelFont (font) → {void}`

设置表头文本字体

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `font` | string | 表头文本字体 |

**Returns:** `void`

### `setHeaderLabels`

**Signature:** `setHeaderLabels (labels) → {void}`

设置表头文本

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `labels` | Array.<string> | 表头文本 |

**Returns:** `void`

### `setHeight`

**Signature:** `setHeight (height) → {void}`

设置布局高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 高度值 |

**Returns:** `void`

### `setIndent`

**Signature:** `setIndent (indent) → {void}`

设置组件缩进

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `indent` | number | 组件缩进 |

**Returns:** `void`

### `setSelectBackground`

**Signature:** `setSelectBackground (color) → {void}`

设置选中元素的背景色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 选中元素的背景色 |

**Returns:** `void`

### `setSortFunc`

**Signature:** `setSortFunc (func) → {void}`

设置排序函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | function | 排序函数 |

**Returns:** `void`

### `setSortIcon`

**Signature:** `setSortIcon (image) → {void}`

设置排序图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `image` | any | 排序图标 |

**Returns:** `void`

### `setToolbarHeight`

**Signature:** `setToolbarHeight (height) → {void}`

设置工具栏高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 工具栏高度 |

**Returns:** `void`

### `setWidth`

**Signature:** `setWidth (v) → {void}`

设置布局宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number | 宽度值 |

**Returns:** `void`

### `ump`

**Signature:** `ump (listener, scope) → {void}`

删除自身属性变化事件监听器的缩写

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
