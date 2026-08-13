# ht.Math.Quaternion(x, y, z, w)

- URL: https://www.hightopo.com/guide/doc/ht.Math.Quaternion.html
- Version: v8.1.5
- Kind: api

## Methods

### `angleTo`

**Signature:** `angleTo (Quaternion) → {number}`

当前四元素和所传入四元数旋转角度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Quaternion` | [ht.Math.Quaternion](ht.Math.Quaternion.md) |  |

**Returns:** `number`

### `clone`

**Signature:** `clone () → { ht.Math.Quaternion }`

返回一个与当前四元数有相同 x、y、z 和 w 分量的四元数

**Returns:** `[ht.Math.Quaternion](ht.Math.Quaternion.md)`

### `conjugate`

**Signature:** `conjugate () → { ht.Math.Quaternion }`

返回当前四元数的旋转共轭

**Returns:** `[ht.Math.Quaternion](ht.Math.Quaternion.md)`

### `copy`

**Signature:** `copy (Quaternion) → { ht.Math.Quaternion }`

将传入的四元数的 x、y、z 和 w 分量拷贝到当前四元数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Quaternion` | [ht.Math.Quaternion](ht.Math.Quaternion.md) |  |

**Returns:** `[ht.Math.Quaternion](ht.Math.Quaternion.md)`

### `dot`

**Signature:** `dot (Quaternion) → {number}`

计算四元数 Quaternion 与当前四元数的点积

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Quaternion` | [ht.Math.Quaternion](ht.Math.Quaternion.md) |  |

**Returns:** `number`

### `equals`

**Signature:** `equals (Quaternion) → {boolean}`

当前四元素和所传入 四元素 是否相等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Quaternion` | [ht.Math.Quaternion](ht.Math.Quaternion.md) |  |

**Returns:** `boolean`

### `fromArray`

**Signature:** `fromArray (Array, offset) → { ht.Math.Quaternion }`

根据传入数组设置当前四元数的 x、y、z 和 w 分量

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Array` | Array.<number> |  |
| `offset` | number | <optional> |

**Returns:** `[ht.Math.Quaternion](ht.Math.Quaternion.md)`

### `inverse`

**Signature:** `inverse () → { ht.Math.Quaternion }`

反转当前四元数

**Returns:** `[ht.Math.Quaternion](ht.Math.Quaternion.md)`

### `length`

**Signature:** `length () → {number}`

计算此四元数的直线长度，视为四维向量

**Returns:** `number`

### `lengthSq`

**Signature:** `lengthSq () → {number}`

计算此四元数的直线长度平方，视为四维向量

**Returns:** `number`

### `multiply`

**Signature:** `multiply (Quaternion) → { ht.Math.Quaternion }`

将当前四元数乘以 Quaternion

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Quaternion` | [ht.Math.Quaternion](ht.Math.Quaternion.md) |  |

**Returns:** `[ht.Math.Quaternion](ht.Math.Quaternion.md)`

### `multiplyQuaternions`

**Signature:** `multiplyQuaternions (a, b) → { ht.Math.Quaternion }`

将当前四元数设置为 a 乘以 b

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `a` | [ht.Math.Quaternion](ht.Math.Quaternion.md) |  |
| `b` | [ht.Math.Quaternion](ht.Math.Quaternion.md) |  |

**Returns:** `[ht.Math.Quaternion](ht.Math.Quaternion.md)`

### `normalize`

**Signature:** `normalize () → { ht.Math.Quaternion }`

标准化当前四元数

**Returns:** `[ht.Math.Quaternion](ht.Math.Quaternion.md)`

### `premultiply`

**Signature:** `premultiply (Quaternion) → { ht.Math.Quaternion }`

将 Quaternion 乘以当前四元数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Quaternion` | [ht.Math.Quaternion](ht.Math.Quaternion.md) |  |

**Returns:** `[ht.Math.Quaternion](ht.Math.Quaternion.md)`

### `rotateTowards`

**Signature:** `rotateTowards (Quaternion, angle) → { ht.Math.Quaternion }`

当前四元素向传入四元数进行旋转指定角度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Quaternion` | [ht.Math.Quaternion](ht.Math.Quaternion.md) |  |
| `angle` | number | 角度 |

**Returns:** `[ht.Math.Quaternion](ht.Math.Quaternion.md)`

### `set`

**Signature:** `set (x, y, z, w) → { ht.Math.Quaternion }`

设置当前四元数的 x、y、z 和 w 分量

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number |  |
| `y` | number |  |
| `z` | number |  |
| `w` | number |  |

**Returns:** `[ht.Math.Quaternion](ht.Math.Quaternion.md)`

### `setFromAxisAngle`

**Signature:** `setFromAxisAngle (axis, angle) → { ht.Math.Quaternion }`

根据旋转轴和角度指定的旋转设置当前四元数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `axis` | [ht.Math.Vector3](ht.Math.Vector3.md) | 旋转轴 |
| `angle` | number | 旋转角度(弧度制) |

**Returns:** `[ht.Math.Quaternion](ht.Math.Quaternion.md)`

### `setFromEuler`

**Signature:** `setFromEuler (Euler) → { ht.Math.Quaternion }`

根据欧拉角指定的旋转角度设置当前四元数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Euler` | [ht.Math.Euler](ht.Math.Euler.md) |  |

**Returns:** `[ht.Math.Quaternion](ht.Math.Quaternion.md)`

### `setFromRotationMatrix`

**Signature:** `setFromRotationMatrix (Matrix4) → { ht.Math.Quaternion }`

根据 Matrix4 的旋转分量设置当前四元数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Matrix4` | [ht.Math.Matrix4](ht.Math.Matrix4.md) |  |

**Returns:** `[ht.Math.Quaternion](ht.Math.Quaternion.md)`

### `setFromUnitVectors`

**Signature:** `setFromUnitVectors (vFrom, vTo) → { ht.Math.Quaternion }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `vFrom` | [ht.Math.Vector3](ht.Math.Vector3.md) |  |
| `vTo` | [ht.Math.Vector3](ht.Math.Vector3.md) |  |

**Returns:** `[ht.Math.Quaternion](ht.Math.Quaternion.md)`

### `slerp`

**Signature:** `slerp (Quaternion, t) → { ht.Math.Quaternion }`

处理四元数之间的球形插值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Quaternion` | [ht.Math.Quaternion](ht.Math.Quaternion.md) |  |
| `t` | number | 位于闭区间 [0，1] 中的插值因子 |

**Returns:** `[ht.Math.Quaternion](ht.Math.Quaternion.md)`

### `toArray`

**Signature:** `toArray () → {Array.<number>}`

**Returns:** `Array.<number>`
