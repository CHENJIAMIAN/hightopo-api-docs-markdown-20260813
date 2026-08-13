# ht.widget.ContextMenu(json)

- URL: https://www.hightopo.com/guide/doc/ht.widget.ContextMenu.html
- Version: v8.1.5
- Kind: api

## Methods

### `addTo`

**Signature:** `addTo (container) → {void}`

指定右击菜单相应的 DOM 节点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `container` | HTMLElement | <optional> |

**Returns:** `void`

### `addToDOM`

**Signature:** `addToDOM (parentNode) → {void}`

将视图插入到 DOM 中，不指定 dom 节点默认添加到 body 下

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

### `afterHide`

**Signature:** `afterHide () → {void}`

菜单隐藏之后被调用

**Returns:** `void`

### `afterShow`

**Signature:** `afterShow (event) → {void}`

菜单显示之后被调用

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | Event |  |

**Returns:** `void`

### `beforeShow`

**Signature:** `beforeShow (event) → {void}`

菜单显示之前被调用，可以重写此方法实现动态菜单功能

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | Event |  |

**Returns:** `void`

### `disableGlobalKey`

**Signature:** `disableGlobalKey () → {void}`

禁用全局快捷键

**Returns:** `void`

### `dispose`

**Signature:** `dispose () → {void}`

销毁此组件

**Returns:** `void`

### `enableGlobalKey`

**Signature:** `enableGlobalKey () → {void}`

启用全局快捷键，一旦启用此选项，菜单不再使用时需要显式调用 contextmenu#dispose dispose 销毁菜单

**Returns:** `void`

### `fireViewEvent`

**Signature:** `fireViewEvent (kind) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `kind` | string |  |

**Returns:** `void`

### `getClass`

**Signature:** `getClass () → {function}`

获取类声明(构造函数)

**Returns:** `function`

### `getDisabledDiv`

**Signature:** `getDisabledDiv () → {HTMLElement}`

获取被禁用组件的 div

**Returns:** `HTMLElement`

### `getHeight`

**Signature:** `getHeight () → {number}`

获取布局高度

**Returns:** `number`

### `getItemById`

**Signature:** `getItemById (id) → {any}`

根据id值找到对应的 item 元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string | id 值 |

**Returns:** `any`

### `getItemByProperty`

**Signature:** `getItemByProperty (property, value) → {any}`

查找属性名为 property，值为 value 的菜单项，只返回第一个查找结果

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string | 属性名 |
| `value` | any | 值 |

**Returns:** `any`

### `getItems`

**Signature:** `getItems () → {string|Array.<object>}`

获取所有菜单项

**Returns:** `string`

### `getRelatedView`

**Signature:** `getRelatedView () → {HTMLDivElement}`

获取右击菜单组件响应的 DOM

**Returns:** `HTMLDivElement`

### `getRowHeight`

**Signature:** `getRowHeight () → {number}`

获取默认行高

**Returns:** `number`

### `getSuperClass`

**Signature:** `getSuperClass () → {function}`

获取父类声明(构造函数)

**Returns:** `function`

### `getView`

**Signature:** `getView () → {HTMLDivElement}`

获取组件的根层 div

**Returns:** `HTMLDivElement`

### `getVisibleFunc`

**Signature:** `getVisibleFunc () → {function}`

获取可见过滤器函数

**Returns:** `function`

### `getWidth`

**Signature:** `getWidth () → {number}`

获取布局宽度

**Returns:** `number`

### `hide`

**Signature:** `hide () → {void}`

隐藏菜单

**Returns:** `void`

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

### `isShowing`

**Signature:** `isShowing () → {boolean}`

组件是否处于可见状态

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

### `removeViewListener`

**Signature:** `removeViewListener (listener, scope) → {void}`

删除视图事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | object | <optional> |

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

### `setItems`

**Signature:** `setItems (items) → {void}`

设置菜单项，参数为 JSON 对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `items` | string
\|

Array.<object> | 菜单项配置数组 |

**Returns:** `void`

### `setItemVisible`

**Signature:** `setItemVisible (id, visible) → {void}`

设置指定 id 的菜单项是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string | 菜单项 id |
| `visible` | boolean | 是否可见 |

**Returns:** `void`

### `setLabelMaxWidth`

**Signature:** `setLabelMaxWidth (maxWidth) → {void}`

设置菜单中 label 的最大宽度，如果 label 过长会出现跑马灯效果

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `maxWidth` | number | 最大宽度 |

**Returns:** `void`

### `setVisibleFunc`

**Signature:** `setVisibleFunc (func) → {void}`

设置可见过滤器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | function | 过滤器函数 |

**Returns:** `void`

### `setWidth`

**Signature:** `setWidth (width) → {void}`

设置布局宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | Number | 过滤器函数 |

**Returns:** `void`

### `show`

**Signature:** `show (x, y, mouseOffset) → {void}`

显示菜单, x、y 为菜单显示页面在中的坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number
\|

Event |  |
| `y` | number | <optional> |
| `mouseOffset` | boolean | <optional> |

**Returns:** `void`

### `showOnView`

**Signature:** `showOnView (view, x, y) → {void}`

在对应组件上显示菜单

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `view` | any |  |
| `x` | number
\|

Event |  |
| `y` | number | <optional> |

**Returns:** `void`

### `validate`

**Signature:** `validate () → {void}`

立刻刷新拓扑

**Returns:** `void`

### `validateImpl`

**Signature:** `validateImpl () → {void}`

刷新

**Returns:** `void`
