# ht.Math.CubicBezier(v1, v2, v3, v4)

- URL: https://www.hightopo.com/guide/doc/ht.Math.CubicBezier.html
- Version: v8.1.5
- Kind: api

## Methods

### `getPointAt`

**Signature:** `getPointAt (alpha) → { ht.Math.Vector3 | ht.Math.Vector2 }`

计算沿着贝塞尔曲线长度的百分比位置坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `alpha` | number | 在闭区间 [0，1] 中 |

**Returns:** `[ht.Math.Vector3](ht.Math.Vector3.md)`

### `toString`

**Signature:** `toString () → {string}`

重写 js 默认的 toString, 返回 ID

**Returns:** `string`
