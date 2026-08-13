# ht.graph.EditInteractor(graphView)

- URL: https://www.hightopo.com/guide/doc/ht.graph.EditInteractor.html
- Version: v8.1.5
- Kind: api

## Members

### `_graphView`

**Signature:** `_graphView : ht.graph.GraphView`

拓扑组件

### `gv`

**Signature:** `gv : ht.graph.GraphView`

拓扑组件

## Methods

### `addListeners`

**Signature:** `addListeners () → {void}`

添加事件监听

交互器遍历自身的 handle_xxx 函数，如果发现 xxx 匹配某种事件类型，会增加相应的事件监听

例如：

handle_keydown keydown 事件处理函数

**Returns:** `void`

### `autoScroll`

**Signature:** `autoScroll (event) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | MouseEvent
\|

TouchEvent | <optional> |

**Returns:** `void`

### `clear`

**Signature:** `clear () → {void}`

默认为空函数，在 tearDown 中执行

**Returns:** `void`

### `clearDragging`

**Signature:** `clearDragging () → {void}`

清除拖拽

**Returns:** `void`

### `fi`

**Signature:** `fi (event) → {void}`

派发交互器事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any |  |

**Returns:** `void`

### `getClass`

**Signature:** `getClass () → {function}`

获取类声明(构造函数)

**Returns:** `function`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类全名

**Returns:** `string`

### `getSuperClass`

**Signature:** `getSuperClass () → {function}`

获取父类声明(构造函数)，继承类时可以用来调用父类构造或函数

**Returns:** `function`

### `getView`

**Signature:** `getView () → {HTMLDivElement}`

获取拓扑组件的根层div

**Returns:** `HTMLDivElement`

### `handle_mousedown`

**Signature:** `handle_mousedown (e) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | MouseEvent |  |

**Returns:** `void`

### `handleWindowMouseMove`

**Signature:** `handleWindowMouseMove (e) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | MouseEvent |  |

**Returns:** `void`

### `handleWindowMouseUp`

**Signature:** `handleWindowMouseUp (e) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | MouseEvent |  |

**Returns:** `void`

### `initSubModule`

**Signature:** `initSubModule () → {void}`

**Returns:** `void`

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

### `redraw`

**Signature:** `redraw () → {void}`

**Returns:** `void`

### `removeListeners`

**Signature:** `removeListeners () → {void}`

移除事件监听

**Returns:** `void`

### `setCursor`

**Signature:** `setCursor (cursor) → {void}`

设置鼠标样式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `cursor` | string |  |

**Returns:** `void`

### `setStyle`

**Signature:** `setStyle (name, value) → {void}`

设置样式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 样式名 |
| `value` | any | 样式值 |

**Returns:** `void`

### `setUp`

**Signature:** `setUp () → {void}`

安装函数

**Returns:** `void`

### `startDragging`

**Signature:** `startDragging (event) → {void}`

启动拖拽

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | Event |  |

**Returns:** `void`

### `tearDown`

**Signature:** `tearDown () → {void}`

卸载函数

**Returns:** `void`

### `ump`

**Signature:** `ump (listener, scope) → {void}`

删除自身属性变化事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`
