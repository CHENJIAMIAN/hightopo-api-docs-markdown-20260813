# ht.Math.Line3(start, end)

- URL: https://www.hightopo.com/guide/doc/ht.Math.Line3.html
- Version: v8.1.5
- Kind: api

## Methods

### `applyMatrix4`

**Signature:** `applyMatrix4 (matrix) → { ht.Math.Line3 }`

对起点和终点应用 4x4 矩阵变换

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `matrix` | any | 4x4 变换矩阵 |

**Returns:** `[ht.Math.Line3](ht.Math.Line3.md)`

### `at`

**Signature:** `at (t) → { ht.Math.Vector3 }`

计算线段上参数为 t 的点（t=0 为起点，t=1 为终点）

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `t` | number | 线段参数 |

**Returns:** `[ht.Math.Vector3](ht.Math.Vector3.md)`

### `at1`

**Signature:** `at (t, target) → { ht.Math.Vector3 }`

计算线段上参数为 t 的点（t=0 为起点，t=1 为终点）

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `t` | number | 线段参数 |
| `target` | [ht.Math.Vector3](ht.Math.Vector3.md) | 存储结果的向量 |

**Returns:** `[ht.Math.Vector3](ht.Math.Vector3.md)`

### `clone`

**Signature:** `clone () → { ht.Math.Line3 }`

创建当前线段的副本

**Returns:** `[ht.Math.Line3](ht.Math.Line3.md)`

### `closestPointToPoint`

**Signature:** `closestPointToPoint (point, clampToLine) → { ht.Math.Vector3 }`

计算给定点到线段的最近点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `point` | [ht.Math.Vector3](ht.Math.Vector3.md) | 目标点 |
| `clampToLine` | boolean | 是否限制最近点在线段上（而非直线上） |

**Returns:** `[ht.Math.Vector3](ht.Math.Vector3.md)`

### `closestPointToPoint1`

**Signature:** `closestPointToPoint (point, clampToLine, target) → { ht.Math.Vector3 }`

计算给定点到线段的最近点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `point` | [ht.Math.Vector3](ht.Math.Vector3.md) | 目标点 |
| `clampToLine` | boolean | 是否限制最近点在线段上（而非直线上） |
| `target` | [ht.Math.Vector3](ht.Math.Vector3.md) | 存储结果的向量 |

**Returns:** `[ht.Math.Vector3](ht.Math.Vector3.md)`

### `closestPointToPointParameter`

**Signature:** `closestPointToPointParameter (point, clampToLine) → {number}`

计算给定点在直线上的最近点对应的参数 t

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `point` | [ht.Math.Vector3](ht.Math.Vector3.md) | 目标点 |
| `clampToLine` | boolean | 是否限制 t 在 [0,1] 内 |

**Returns:** `number`

### `closestPointToPointParameter1`

**Signature:** `closestPointToPointParameter (point, clampToLine) → {number}`

计算给定点在直线上的最近点对应的参数 t

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `point` | [ht.Math.Vector3](ht.Math.Vector3.md) | 目标点 |
| `clampToLine` | boolean | 是否限制 t 在 [0,1] 内 |

**Returns:** `number`

### `copy`

**Signature:** `copy (line) → { ht.Math.Line3 }`

从另一个线段复制起点和终点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `line` | [ht.Math.Line3](ht.Math.Line3.md) | 要复制的线段 |

**Returns:** `[ht.Math.Line3](ht.Math.Line3.md)`

### `delta`

**Signature:** `delta () → { ht.Math.Vector3 }`

计算终点减起点的向量差（线段方向向量）

**Returns:** `[ht.Math.Vector3](ht.Math.Vector3.md)`

### `delta1`

**Signature:** `delta (target) → { ht.Math.Vector3 }`

计算终点减起点的向量差（线段方向向量）

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `target` | [ht.Math.Vector3](ht.Math.Vector3.md) | 存储结果的向量（可选，默认创建新 Vector3） |

**Returns:** `[ht.Math.Vector3](ht.Math.Vector3.md)`

### `distance`

**Signature:** `distance () → {number}`

计算起点到终点的直线距离

**Returns:** `number`

### `distanceSq`

**Signature:** `distanceSq () → {number}`

计算起点到终点的距离平方

**Returns:** `number`

### `equals`

**Signature:** `equals (line) → {boolean}`

判断与另一个线段是否相等（起点和终点均相等）

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `line` | [ht.Math.Line3](ht.Math.Line3.md) | 要比较的线段 |

**Returns:** `boolean`

### `getCenter`

**Signature:** `getCenter () → { ht.Math.Vector3 }`

计算线段中点

**Returns:** `[ht.Math.Vector3](ht.Math.Vector3.md)`

### `getCenter1`

**Signature:** `getCenter (target) → { ht.Math.Vector3 }`

计算线段中点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `target` | [ht.Math.Vector3](ht.Math.Vector3.md) | 存储结果的向量 |

**Returns:** `[ht.Math.Vector3](ht.Math.Vector3.md)`
