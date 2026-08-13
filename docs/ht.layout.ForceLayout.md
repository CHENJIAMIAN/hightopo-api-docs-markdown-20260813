# ht.layout.ForceLayout(gv)

- URL: https://www.hightopo.com/guide/doc/ht.layout.ForceLayout.html
- Version: v8.1.5
- Kind: api

## Methods

### `addEdge`

**Signature:** `addEdge (edge) → {void}`

添加连线

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `edge` | [ht.Edge](ht.Edge.md) |  |

**Returns:** `void`

### `addNode`

**Signature:** `addNode (data) → {void}`

添加数据元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `void`

### `adjust`

**Signature:** `adjust (v1, v2) → {void}`

调整

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v1` | number |  |
| `v2` | number |  |

**Returns:** `void`

### `damp`

**Signature:** `damp () → {void}`

**Returns:** `void`

### `getClass`

**Signature:** `getClass () → {function}`

获取类声明(构造函数)

**Returns:** `function`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类全名

**Returns:** `string`

### `getEdgeRepulsion`

**Signature:** `getEdgeRepulsion () → {number}`

获取节点间斥力

**Returns:** `number`

### `getInterval`

**Signature:** `getInterval () → {number}`

获取间隔时间

**Returns:** `number`

### `getLimitBounds`

**Signature:** `getLimitBounds () → {any}`

获取边界结构对象

**Returns:** `any`

### `getNodeRepulsion`

**Signature:** `getNodeRepulsion () → {number}`

获取节点间斥力

**Returns:** `number`

### `getNodeSize`

**Signature:** `getNodeSize (data) → {any}`

获取节点矩形区域

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `any`

### `getStepCount`

**Signature:** `getStepCount () → {number}`

获取步数

**Returns:** `number`

### `getSuperClass`

**Signature:** `getSuperClass () → {function}`

获取父类声明(构造函数)

**Returns:** `function`

### `handleDataModelChange`

**Signature:** `handleDataModelChange (event) → {void}`

处理数据模型变化，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | object |  |

**Returns:** `void`

### `handleDataPropertyChange`

**Signature:** `handleDataPropertyChange (event) → {void}`

默认的数据属性变更处理函数，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | object |  |

**Returns:** `void`

### `handleGV`

**Signature:** `handleGV (event) → {void}`

处理视图属性编辑变化，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | object |  |

**Returns:** `void`

### `init`

**Signature:** `init (gv) → {void}`

初始化

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gv` | [ht.graph.GraphView](ht.graph.GraphView.md) | 视图 |

**Returns:** `void`

### `isLayoutable`

**Signature:** `isLayoutable (data) → {boolean}`

获取节点是否参加布局

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 节点 |

**Returns:** `boolean`

### `isRunning`

**Signature:** `isRunning () → {boolean}`

获取是否在运行

**Returns:** `boolean`

### `isVisible`

**Signature:** `isVisible (data) → {boolean}`

获取节点是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 节点 |

**Returns:** `boolean`

### `moveNode`

**Signature:** `moveNode () → {void}`

节点移动处理

**Returns:** `void`

### `onRelaxed`

**Signature:** `onRelaxed () → {void}`

**Returns:** `void`

### `relax`

**Signature:** `relax () → {void}`

**Returns:** `void`

### `relaxEdge`

**Signature:** `relaxEdge () → {void}`

**Returns:** `void`

### `relaxNode`

**Signature:** `relaxNode () → {void}`

**Returns:** `void`

### `setEdgeRepulsion`

**Signature:** `setEdgeRepulsion (v) → {void}`

设置节点间斥力，值越大连线节点间斥力越大，连线节点布局越分散。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number | 节点间斥力，取值 0~1 |

**Returns:** `void`

### `setInterval`

**Signature:** `setInterval (interval) → {void}`

设置间隔时间

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `interval` | number |  |

**Returns:** `void`

### `setLimitBounds`

**Signature:** `setLimitBounds (rect) → {void}`

布局限制在指定矩形范围内

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `rect` | object |  |

**Returns:** `void`

### `setNodeRepulsion`

**Signature:** `setNodeRepulsion (v) → {void}`

设置节点间斥力，值越大节点间斥力越大，节点布局越分散。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number | 节点间斥力，取值 0~1 |

**Returns:** `void`

### `setStepCount`

**Signature:** `setStepCount (stepCount) → {void}`

设置步数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `stepCount` | number |  |

**Returns:** `void`

### `start`

**Signature:** `start () → {void}`

启动弹力布局

**Returns:** `void`

### `stop`

**Signature:** `stop () → {void}`

停止弹力布局

**Returns:** `void`
