# ht.cesium.FlattenCollection(model, map, config)

- URL: https://www.hightopo.com/guide/doc/ht.cesium.FlattenCollection.html
- Version: v8.1.5
- Kind: api

## Methods

### `addFlattenRegion`

**Signature:** `addFlattenRegion (id, positions, height) → {void}`

新增一个多边形压平区域。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string
\|

number |  |
| `positions` | undefined |  |
| `height` | number | <optional> |

**Returns:** `void`

### `clear`

**Signature:** `clear () → {void}`

删除全部压平区域，并移除模型上的压平着色器。

**Returns:** `void`

### `destroy`

**Signature:** `destroy () → {void}`

销毁实例及其创建的 WebGL/Cesium 资源。

**Returns:** `void`

### `isDestroyed`

**Signature:** `isDestroyed () → {boolean}`

当前实例是否已经销毁。

**Returns:** `boolean`

### `removeFlattenRegion`

**Signature:** `removeFlattenRegion (id) → {void}`

根据区域标识删除压平区域。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string
\|

number |  |

**Returns:** `void`

### `update`

**Signature:** `update () → {void}`

在 Cesium postRender 阶段调用，用于处理待更新的压平数据。

**Returns:** `void`

### `updateFlattenRegionHeight`

**Signature:** `updateFlattenRegionHeight (id, height) → {void}`

更新指定压平区域的目标高度，单位为米。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string
\|

number |  |
| `height` | number |  |

**Returns:** `void`
