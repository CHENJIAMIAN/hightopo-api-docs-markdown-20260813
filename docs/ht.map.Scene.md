# ht.map.Scene()

- URL: https://www.hightopo.com/guide/doc/ht.map.Scene.html
- Version: v8.1.5
- Kind: api

## Methods

### `convertGeoToObj`

**Signature:** `convertGeoToObj (url, origin, min, max, limit) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `url` | string |  |
| `origin` | Array.<number> |  |
| `min` | number | <optional> |
| `max` | number | <optional> |
| `limit` | number | <optional> |

**Returns:** `void`

### `convertShpToObj`

**Signature:** `convertShpToObj (shp, dbf) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `shp` | string |  |
| `dbf` | string | <optional> |

**Returns:** `void`

### `encodeObjFile`

**Signature:** `encodeObjFile (urls, params) → {void}`

压缩编码 obj 文件，获得一个 .htmb 后缀的文件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `urls` | Array.<string> | ['./res/1.obj', './res/2.obj'...] |
| `params` | Object | {uv: true, ns: true...} |

**Returns:** `void`

### `loadGeojsonLine`

**Signature:** `loadGeojsonLine (geojson, callback) → {void}`

加载geojson文件 polyline 线条

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `geojson` | string
\|

object |  |
| `callback` | function | <optional> |

**Returns:** `void`

### `loadGeojsonModel`

**Signature:** `loadGeojsonModel (geojson, callback) → {void}`

加载geojson文件 polygon 模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `geojson` | string
\|

object |  |
| `callback` | function | <optional> |

**Returns:** `void`

### `loadGeojsonPoint`

**Signature:** `loadGeojsonPoint (geojson, callback) → {void}`

加载geojson文件 point 点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `geojson` | string
\|

object |  |
| `callback` | function | <optional> |

**Returns:** `void`

### `loadHtmb`

**Signature:** `loadHtmb (url, onLoad) → {void}`

将得到的文件压缩成 gzip 格式,建议在服务器上进行解压。如果要在客户端解压，需要引入 gunzip.min.js 文件，然后调用如下方法

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `url` | string | 文件地址 |
| `onLoad` | function | 回调函数 |

**Returns:** `void`

### `loadScene`

**Signature:** `loadScene (params) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `params` | MapSceneObj |  |

**Returns:** `void`

### `loadShpLine`

**Signature:** `loadShpLine (shp, dbp, callback) → {void}`

加载shp文件 polyline 线条

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `shp` | string |  |
| `dbp` | string | <optional> |
| `callback` | function | <optional> |

**Returns:** `void`

### `loadShpModel`

**Signature:** `loadShpModel (shp, dbp, callback) → {void}`

加载shp文件 polygon 模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `shp` | string |  |
| `dbp` | string | <optional> |
| `callback` | function | <optional> |

**Returns:** `void`

### `loadShpPoint`

**Signature:** `loadShpPoint (shp, dbp, callback) → {void}`

加载shp文件 point 点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `shp` | string |  |
| `dbp` | string | <optional> |
| `callback` | function | <optional> |

**Returns:** `void`
