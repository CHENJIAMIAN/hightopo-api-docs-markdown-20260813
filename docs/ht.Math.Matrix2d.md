# ht.Math.Matrix2d(r, tx, ty, sx, sy)

- URL: https://www.hightopo.com/guide/doc/ht.Math.Matrix2d.html
- Version: v8.1.5
- Kind: api

## Members

### `a`

**Signature:** `a :number`

### `b`

**Signature:** `b :number`

### `c`

**Signature:** `c :number`

### `d`

**Signature:** `d :number`

### `tx`

**Signature:** `tx :number`

### `ty`

**Signature:** `ty :number`

## Methods

### `append`

**Signature:** `append (mat) → { ht.Math.Matrix2d }`

this = this. * mat;

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `mat` | [ht.Math.Matrix2d](ht.Math.Matrix2d.md) |  |

**Returns:** `[ht.Math.Matrix2d](ht.Math.Matrix2d.md)`

### `appendRotate`

**Signature:** `appendRotate (angle) → { ht.Math.Matrix2d }`

| a c tx | | cos -sin 0 |

| b d ty | | sin cos 0 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `angle` | number |  |

**Returns:** `[ht.Math.Matrix2d](ht.Math.Matrix2d.md)`

### `appendScale`

**Signature:** `appendScale (x, y) → { ht.Math.Matrix2d }`

| a c tx | | x 0 0 |

| b d ty | | 0 y 0 |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number |  |
| `y` | number |  |

**Returns:** `[ht.Math.Matrix2d](ht.Math.Matrix2d.md)`

### `appendTranslate`

**Signature:** `appendTranslate (x, y) → { ht.Math.Matrix2d }`

| a c tx | | 1 0 x |

| b d ty | | 0 1 y |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number |  |
| `y` | number |  |

**Returns:** `[ht.Math.Matrix2d](ht.Math.Matrix2d.md)`

### `apply`

**Signature:** `apply (point, newPoint) → { Point }`

矩阵应用到 point 上

| a c tx | | x |

| b d ty | | y |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `point` | [Point](global.md#Point)
\|

[ht.Math.Vector2](ht.Math.Vector2.md) |  |
| `newPoint` | [Point](global.md#Point)
\|

[ht.Math.Vector2](ht.Math.Vector2.md) | <optional> |

**Returns:** `[Point](global.md#Point)`

### `applyInverse`

**Signature:** `applyInverse (point, newPoint) → { Point }`

逆矩阵应用到 point 上

| a c tx |-1 | x |

| b d ty | | y |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `point` | [Point](global.md#Point) |  |
| `newPoint` | [Point](global.md#Point) | <optional> |

**Returns:** `[Point](global.md#Point)`

### `clone`

**Signature:** `clone () → { ht.Math.Matrix2d }`

创建一个相同的矩阵

**Returns:** `[ht.Math.Matrix2d](ht.Math.Matrix2d.md)`

### `copy`

**Signature:** `copy (Matrix2d) → { ht.Math.Matrix2d }`

将矩阵 Matrix2d 的元素复制到当前矩阵中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Matrix2d` | [ht.Math.Matrix2d](ht.Math.Matrix2d.md) |  |

**Returns:** `[ht.Math.Matrix2d](ht.Math.Matrix2d.md)`

### `decompose`

**Signature:** `decompose () → {any}`

将矩阵解析成 translate、rotation、scale 数据

**Returns:** `any`

### `fromArray`

**Signature:** `fromArray (Array) → { ht.Math.Matrix2d }`

使用列优先数组来设置当前矩阵

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Array` | Array.<number> | 矩阵列优先数组 |

**Returns:** `[ht.Math.Matrix2d](ht.Math.Matrix2d.md)`

### `identity`

**Signature:** `identity () → { ht.Math.Matrix2d }`

将当前矩阵重置为单位矩阵

**Returns:** `[ht.Math.Matrix2d](ht.Math.Matrix2d.md)`

### `invert`

**Signature:** `invert () → { ht.Math.Matrix2d }`

矩阵翻转

**Returns:** `[ht.Math.Matrix2d](ht.Math.Matrix2d.md)`

### `prepend`

**Signature:** `prepend (mat) → { ht.Math.Matrix2d }`

this = mat * this;

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `mat` | [ht.Math.Matrix2d](ht.Math.Matrix2d.md) |  |

**Returns:** `[ht.Math.Matrix2d](ht.Math.Matrix2d.md)`

### `rotate`

**Signature:** `rotate (r) → {any}`

在当前值基础上设置旋转值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `r` | number |  |

**Returns:** `any`

### `scale`

**Signature:** `scale (x, y) → { ht.Math.Matrix2d }`

在当前值基础上增加缩放值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number |  |
| `y` | number |  |

**Returns:** `[ht.Math.Matrix2d](ht.Math.Matrix2d.md)`

### `set`

**Signature:** `set (a, b, c, d, tx, ty) → { ht.Math.Matrix2d }`

设置矩阵信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `a` | number |  |
| `b` | number |  |
| `c` | number |  |
| `d` | number |  |
| `tx` | number |  |
| `ty` | number |  |

**Returns:** `[ht.Math.Matrix2d](ht.Math.Matrix2d.md)`

### `setFromTransform`

**Signature:** `setFromTransform (angle, cx, cy, sx, sy) → { ht.Math.Matrix2d }`

将变换数据转换成矩阵数据

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `angle` | number |  |
| `cx` | number |  |
| `cy` | number |  |
| `sx` | number |  |
| `sy` | number |  |

**Returns:** `[ht.Math.Matrix2d](ht.Math.Matrix2d.md)`

### `tf`

**Signature:** `tf (x, y) → { Point }`

| a c tx | | x |

| b d ty | | y |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number
\|

[Point](global.md#Point) |  |
| `y` | number | <optional> |

**Returns:** `[Point](global.md#Point)`

### `tfi`

**Signature:** `tfi (x, y) → { Point }`

| a c tx |-1 | x |

| b d ty | | y |

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number
\|

[Point](global.md#Point) |  |
| `y` | number | <optional> |

**Returns:** `[Point](global.md#Point)`

### `toArray`

**Signature:** `toArray () → {Array.<number>}`

使用列优先格式将此矩阵的元素写入数组中

**Returns:** `Array.<number>`

### `toArray9`

**Signature:** `toArray9 () → {Array.<number>}`

将矩阵转换成 3 * 3，并使用列优先格式将此矩阵的元素写入数组中

**Returns:** `Array.<number>`

### `transform`

**Signature:** `transform (mat) → { ht.Math.Matrix2d }`

this = mat * this;

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `mat` | [ht.Math.Matrix2d](ht.Math.Matrix2d.md) |  |

**Returns:** `[ht.Math.Matrix2d](ht.Math.Matrix2d.md)`

### `translate`

**Signature:** `translate (x, y) → { ht.Math.Matrix2d }`

在当前值基础上增加水平和垂直平移值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number |  |
| `y` | number |  |

**Returns:** `[ht.Math.Matrix2d](ht.Math.Matrix2d.md)`
