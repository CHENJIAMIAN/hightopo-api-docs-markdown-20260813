# ht.Math.Euler(x, y, z, order, ReverseOrder)

- URL: https://www.hightopo.com/guide/doc/ht.Math.Euler.html
- Version: v8.1.5
- Kind: api

## Members

### `order`

**Signature:** `order :"XYZ"|"YZX"|"ZXY"|"XZY"|"YXZ"|"ZYX"`

### `x`

**Signature:** `x :number`

### `y`

**Signature:** `y :number`

### `z`

**Signature:** `z :number`

## Methods

### `fromArray`

**Signature:** `fromArray (arr, offset) → { ht.Math.Euler }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `arr` | Array.<number> |  |
| `offset` | number | <optional> |

**Returns:** `[ht.Math.Euler](ht.Math.Euler.md)`

### `ReverseOrder`

**Signature:** `ReverseOrder (order) → {"XYZ"|"YZX"|"ZXY"|"XZY"|"YXZ"|"ZYX"}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `order` | string |  |

**Returns:** `"XYZ"`

### `setFromQuaternion`

**Signature:** `setFromQuaternion (q, order) → { ht.Math.Euler }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `q` | [ht.Math.Quaternion](ht.Math.Quaternion.md) |  |
| `order` | "XYZ"
\|

"YZX"
\|

"ZXY"
\|

"XZY"
\|

"YXZ"
\|

"ZYX" | <optional> |

**Returns:** `[ht.Math.Euler](ht.Math.Euler.md)`

### `setFromRotationMatrix`

**Signature:** `setFromRotationMatrix (m, order, update) → { ht.Math.Euler }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `m` | [ht.Math.Matrix4](ht.Math.Matrix4.md) |  |
| `order` | "XYZ"
\|

"YZX"
\|

"ZXY"
\|

"XZY"
\|

"YXZ"
\|

"ZYX" | <optional> |
| `update` | boolean | <optional> |

**Returns:** `[ht.Math.Euler](ht.Math.Euler.md)`

### `setFromVector3`

**Signature:** `setFromVector3 (v, order) → { ht.Math.Euler }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | [ht.Math.Vector3](ht.Math.Vector3.md) |  |
| `order` | "XYZ"
\|

"YZX"
\|

"ZXY"
\|

"XZY"
\|

"YXZ"
\|

"ZYX" | <optional> |

**Returns:** `[ht.Math.Euler](ht.Math.Euler.md)`

### `toArray`

**Signature:** `toArray (out, offset) → {any}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `out` | Array.<any> | <optional> |
| `offset` | number | <optional> |

**Returns:** `any`
