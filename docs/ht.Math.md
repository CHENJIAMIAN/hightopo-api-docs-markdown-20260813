# ht.Math

- URL: https://www.hightopo.com/guide/doc/ht.Math.html
- Version: v8.1.5
- Kind: api

## Overview

数学库

## Members

### `Box3`

**Signature:** `Box3 ht.Math.Box3`

### `CubicBezier`

**Signature:** `CubicBezier ht.Math.CubicBezier`

### `Euler`

**Signature:** `Euler ht.Math.Euler`

### `Frustum`

**Signature:** `Frustum ht.Math.Frustum`

### `Line3`

**Signature:** `Line3 ht.Math.Line3`

### `Matrix2d`

**Signature:** `Matrix2d ht.Math.Matrix2d`

### `Matrix3`

**Signature:** `Matrix3 ht.Math.Matrix3`

### `Matrix4`

**Signature:** `Matrix4 ht.Math.Matrix4`

### `Plane`

**Signature:** `Plane ht.Math.Plane`

### `Quaternion`

**Signature:** `Quaternion ht.Math.Quaternion`

### `Ray`

**Signature:** `Ray ht.Math.Ray`

### `Sphere`

**Signature:** `Sphere ht.Math.Sphere`

### `Triangle`

**Signature:** `Triangle ht.Math.Triangle`

### `Vector2`

**Signature:** `Vector2 ht.Math.Vector2`

### `Vector3`

**Signature:** `Vector3 ht.Math.Vector3`

### `Vector4`

**Signature:** `Vector4 ht.Math.Vector4`

## Methods

### `.clamp`

**Signature:** `static clamp (number, lower, upper) → {number}`

返回限制在 lower 和 upper 之间的值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `number` | number | 被限制的值 |
| `lower` | number | 下限 |
| `upper` | number | 上限 |

**Returns:** `number`

### `.fequal`

**Signature:** `static fequal (value, other, precision) → {boolean}`

比较两个浮点数值，来确定它们是否相等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number |  |
| `other` | number |  |
| `precision` | number | <optional> |

**Returns:** `boolean`

### `.generateIncreasingID`

**Signature:** `static generateIncreasingID () → {number}`

生成一个自增长 id

**Returns:** `number`

### `.generateUUID`

**Signature:** `static generateUUID () → {string}`

生成一个 uuid

**Returns:** `string`

### `.isPOT`

**Signature:** `static isPOT (number) → {boolean}`

判断一个数是否为 2 的 n 次方

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `number` | number | 正整数 |

**Returns:** `boolean`

### `.modToPositive`

**Signature:** `static modToPositive (n, m) → {number}`

计算 n mod m 的正数结果

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `n` | number | 被除数 |
| `m` | number | 除数 |

**Returns:** `number`

### `.nearestPOT`

**Signature:** `static nearestPOT (number) → {number}`

传入一个数值，返回该数值最接近的 2 的 n 次方的数值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `number` | number | 数值 |

**Returns:** `number`

### `.randomArray`

**Signature:** `static randomArray (arr, len) → {Array.<any>}`

把传入的数组内容进行随机排序，并返回同一数组

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `arr` | Array.<any> |  |
| `len` | number | <optional> |

**Returns:** `Array.<any>`

### `.randomFloat`

**Signature:** `static randomFloat (min, max) → {number}`

生成一个随机浮点数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `min` | number |  |
| `max` | number | <optional> |

**Returns:** `number`

### `.randomInt`

**Signature:** `static randomInt (min, max) → {number}`

生成一个随机整数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `min` | number |  |
| `max` | number | <optional> |

**Returns:** `number`
