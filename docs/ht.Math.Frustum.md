# ht.Math.Frustum(p0, p1, p2, p3, p4, p5)

- URL: https://www.hightopo.com/guide/doc/ht.Math.Frustum.html
- Version: v8.1.5
- Kind: api

## Members

### `Array`

**Signature:** `Array :Array.<number>`

包含六个平面 planes 的数组

## Methods

### `clone`

**Signature:** `clone () → { ht.Math.Frustum }`

返回一个与当前视锥体有相同参数的视锥体

**Returns:** `[ht.Math.Frustum](ht.Math.Frustum.md)`

### `containsPoint`

**Signature:** `containsPoint (point) → {boolean}`

判断 point 是否在视锥体内

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `point` | [ht.Math.Vector3](ht.Math.Vector3.md) |  |

**Returns:** `boolean`

### `copy`

**Signature:** `copy (Frustum) → { ht.Math.Frustum }`

将传入 Frustum 的属性拷贝到当前视锥体

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Frustum` | [ht.Math.Frustum](ht.Math.Frustum.md) |  |

**Returns:** `[ht.Math.Frustum](ht.Math.Frustum.md)`

### `intersectsBox`

**Signature:** `intersectsBox (Box3) → {boolean}`

判断 Box3 是否与视锥体相交

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Box3` | [ht.Math.Box3](ht.Math.Box3.md) |  |

**Returns:** `boolean`

### `intersectsObject`

**Signature:** `intersectsObject (Object) → {boolean}`

判断 Object 的包围球是否与视锥体相交

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Object` | any |  |

**Returns:** `boolean`

### `intersectsSphere`

**Signature:** `intersectsSphere (Sphere) → {boolean}`

判断 Sphere 是否与视锥体相交

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Sphere` | [ht.Math.Sphere](ht.Math.Sphere.md) |  |

**Returns:** `boolean`

### `set`

**Signature:** `set (p0, p1, p2, p3, p4, p5) → { ht.Math.Frustum }`

使用传入的平面设置当前视锥体

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `p0` | [ht.Math.Plane](ht.Math.Plane.md) |  |
| `p1` | [ht.Math.Plane](ht.Math.Plane.md) |  |
| `p2` | [ht.Math.Plane](ht.Math.Plane.md) |  |
| `p3` | [ht.Math.Plane](ht.Math.Plane.md) |  |
| `p4` | [ht.Math.Plane](ht.Math.Plane.md) |  |
| `p5` | [ht.Math.Plane](ht.Math.Plane.md) |  |

**Returns:** `[ht.Math.Frustum](ht.Math.Frustum.md)`

### `setFromMatrix`

**Signature:** `setFromMatrix (Matrix4) → { ht.Math.Frustum }`

Matrix4 用于设置 planes

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Matrix4` | [ht.Math.Matrix4](ht.Math.Matrix4.md) |  |

**Returns:** `[ht.Math.Frustum](ht.Math.Frustum.md)`
