# ht.cesium.OverviewMap(map)

- URL: https://www.hightopo.com/guide/doc/ht.cesium.OverviewMap.html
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

### `add`

**Signature:** `add (container) → {void}`

将鹰眼图加载到页面上

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `container` | any | <optional> |

**Returns:** `void`

### `remove`

**Signature:** `remove () → {void}`

移除鹰眼图

**Returns:** `void`

### `setBaseMap`

**Signature:** `setBaseMap (baseMapName, options) → {void}`

设置鹰眼图的地图底图

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `baseMapName` | string |  |
| `options` | any | <optional> |

**Returns:** `void`

### `syncMainMap`

**Signature:** `syncMainMap () → {void}`

同步主地图

**Returns:** `void`

### `syncOverviewMap`

**Signature:** `syncOverviewMap () → {void}`

同步鹰眼图

**Returns:** `void`
