# ht.cesium.Roam(map)

- URL: https://www.hightopo.com/guide/doc/ht.cesium.Roam.html
- Version: v8.1.5
- Kind: api

## Members

### `map`

**Signature:** `map : ht.cesium.Map`

获取地图实例对象

### `uuid`

**Signature:** `uuid :string`

获取唯一标识

## Methods

### `changeCameraHeading`

**Signature:** `changeCameraHeading (turnTime) → {void}`

改变相机朝向变化时间

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `turnTime` | number | 相机转向时间 |

**Returns:** `void`

### `pause`

**Signature:** `pause () → {void}`

暂停

**Returns:** `void`

### `play`

**Signature:** `play () → {void}`

播放

**Returns:** `void`

### `resume`

**Signature:** `resume () → {void}`

恢复

**Returns:** `void`

### `roam`

**Signature:** `roam (points, startIndex, option) → {void}`

漫游

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `points` | Array.<any> |  |
| `startIndex` | number |  |
| `option` | any | <optional> |

**Returns:** `void`

### `stop`

**Signature:** `stop () → {void}`

停止

**Returns:** `void`
