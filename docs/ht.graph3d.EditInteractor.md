# ht.graph3d.EditInteractor(graphView)

- URL: https://www.hightopo.com/guide/doc/ht.graph3d.EditInteractor.html
- Version: v8.1.5
- Kind: api

## Members

### `editMode`

**Signature:** `editMode :number`

### `g3d`

**Signature:** `g3d : ht.graph3d.Graph3dView`

### `gv`

**Signature:** `gv : ht.graph3d.Graph3dView`

### `Mode`

**Signature:** `Mode :Object`

### `Space`

**Signature:** `Space :Object`

## Methods

### `addListeners`

**Signature:** `addListeners () → {void}`

添加事件监听

交互器遍历自身的 handle_xxx 函数，如果发现 xxx 匹配某种事件类型，会增加相应的事件监听

例如：

handle_keydown keydown 事件处理函数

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

### `removeListeners`

**Signature:** `removeListeners () → {void}`

移除事件监听

**Returns:** `void`

### `setUp`

**Signature:** `setUp () → {void}`

安装函数

**Returns:** `void`

### `startDragging`

**Signature:** `startDragging (event) → {void}`

开始拖拽

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | Event |  |

**Returns:** `void`

### `tearDown`

**Signature:** `tearDown () → {void}`

卸载函数

**Returns:** `void`
