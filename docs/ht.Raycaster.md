# ht.Raycaster(g3d)

- URL: https://www.hightopo.com/guide/doc/ht.Raycaster.html
- Version: v8.1.5
- Kind: api

## Methods

### `getBackfaceCulling`

**Signature:** `getBackfaceCulling () → {boolean}`

当前 raycaster 判定碰撞时是否背面裁切

**Returns:** `boolean`

### `getTriangleTestEpsilon`

**Signature:** `getTriangleTestEpsilon () → {number}`

三角检测计算时的浮点精度误差，默认 1e-9

**Returns:** `number`

### `setBackfaceCulling`

**Signature:** `setBackfaceCulling (v) → {void}`

设置当前 raycaster 是否背面裁切

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setTriangleTestEpsilon`

**Signature:** `setTriangleTestEpsilon (newEpsilon) → {void}`

设置三角检测的精度误差

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `newEpsilon` | number |  |

**Returns:** `void`
