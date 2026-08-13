# ht.Math.Sphere(normal, constant)

- URL: https://www.hightopo.com/guide/doc/ht.Math.Sphere.html
- Version: v8.1.5
- Kind: api

## Members

### `center`

**Signature:** `center : ht.Math.Vector3`

球心的位置

### `radius`

**Signature:** `radius :Array.<number>`

球的半径

## Methods

### `applyMatrix4`

**Signature:** `applyMatrix4 (Matrix4) → { ht.Math.Sphere }`

使用所传入的矩阵 Matrix4 来对球进行变换

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Matrix4` | [ht.Math.Matrix4](ht.Math.Matrix4.md) |  |

**Returns:** `[ht.Math.Sphere](ht.Math.Sphere.md)`

### `clampPoint`

**Signature:** `clampPoint (point, target) → { ht.Math.Vector3 }`

若 point 在球外，则获取该点与球边缘最近的点，若 point 位于球中则获取 point

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `point` | [ht.Math.Vector3](ht.Math.Vector3.md) |  |
| `target` | [ht.Math.Vector3](ht.Math.Vector3.md) | <optional> |

**Returns:** `[ht.Math.Vector3](ht.Math.Vector3.md)`

### `clone`

**Signature:** `clone () → { ht.Math.Sphere }`

返回一个与当前球具有相同的 center 和 radius 的球

**Returns:** `[ht.Math.Sphere](ht.Math.Sphere.md)`

### `containsPoint`

**Signature:** `containsPoint (point) → {boolean}`

判断球体中是否包含 point，包括球的表面

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `point` | [ht.Math.Vector3](ht.Math.Vector3.md) | 要检测的点 |

**Returns:** `boolean`

### `copy`

**Signature:** `copy (Sphere) → { ht.Math.Sphere }`

将传入的球中的 center 和 radius 拷贝到当前球

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Sphere` | [ht.Math.Sphere](ht.Math.Sphere.md) |  |

**Returns:** `[ht.Math.Sphere](ht.Math.Sphere.md)`

### `distanceToPoint`

**Signature:** `distanceToPoint (point) → {number}`

返回球的边界到所传入的 point 的最近距离，若这个点在球内，则距离将为负值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `point` | [ht.Math.Vector3](ht.Math.Vector3.md) |  |

**Returns:** `number`

### `empty`

**Signature:** `empty () → {boolean}`

判断球是否为空

**Returns:** `boolean`

### `equals`

**Signature:** `equals (Sphere) → {boolean}`

判断两个球是否相等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Sphere` | [ht.Math.Sphere](ht.Math.Sphere.md) |  |

**Returns:** `boolean`

### `getBoundingBox`

**Signature:** `getBoundingBox (Box3) → { ht.Math.Box3 }`

获取这个球的最小包围盒

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Box3` | [ht.Math.Box3](ht.Math.Box3.md) | 结果将复制到这个 Box3 中 |

**Returns:** `[ht.Math.Box3](ht.Math.Box3.md)`

### `intersectsBox`

**Signature:** `intersectsBox (Box3) → {boolean}`

判断当前球与所传入的 Box3 是否有交集

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Box3` | [ht.Math.Box3](ht.Math.Box3.md) |  |

**Returns:** `boolean`

### `intersectsPlane`

**Signature:** `intersectsPlane (Plane) → {boolean}`

判断当前球与所传入的 Plane 是否有交集

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Plane` | [ht.Math.Plane](ht.Math.Plane.md) |  |

**Returns:** `boolean`

### `intersectsSphere`

**Signature:** `intersectsSphere (Sphere) → {boolean}`

判断当前球与所传入的 Sphere 是否有交集

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `Sphere` | [ht.Math.Sphere](ht.Math.Sphere.md) |  |

**Returns:** `boolean`

### `set`

**Signature:** `set (center, radius) → { ht.Math.Sphere }`

设置当前球的 center 和 radius 属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `center` | [ht.Math.Vector3](ht.Math.Vector3.md) |  |
| `radius` | [ht.Math.Vector3](ht.Math.Vector3.md) |  |

**Returns:** `[ht.Math.Sphere](ht.Math.Sphere.md)`

### `setFromPoints`

**Signature:** `setFromPoints (points, center) → { ht.Math.Sphere }`

计算一个 points 数组中的点的最小边界球。如果给定了 center，则 center 将被用作该球的球心

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `points` | Array.<any> |  |
| `center` | [ht.Math.Vector3](ht.Math.Vector3.md) | <optional> |

**Returns:** `[ht.Math.Sphere](ht.Math.Sphere.md)`

### `translate`

**Signature:** `translate (offset) → { ht.Math.Sphere }`

使用传入的 offset 平移球心

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `offset` | [ht.Math.Vector3](ht.Math.Vector3.md) |  |

**Returns:** `[ht.Math.Sphere](ht.Math.Sphere.md)`
