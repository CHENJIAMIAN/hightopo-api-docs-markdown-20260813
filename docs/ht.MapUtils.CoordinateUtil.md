# ht.MapUtils.CoordinateUtil()

- URL: https://www.hightopo.com/guide/doc/ht.MapUtils.CoordinateUtil.html
- Version: v8.1.5
- Kind: api

## Methods

### `calCoordinateDirection`

**Signature:** `calCoordinateDirection (data) → {boolean}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | Array.<Array.<number>> |  |

**Returns:** `boolean`

### `calHeading`

**Signature:** `calHeading (pointA, pointB) → {number}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pointA` | any |  |
| `pointB` | any |  |

**Returns:** `number`

### `calModelMatrix`

**Signature:** `calModelMatrix (pointA, pointB, isA) → {any}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pointA` | any |  |
| `pointB` | any |  |
| `isA` | boolean | <optional> |

**Returns:** `any`

### `calPitch`

**Signature:** `calPitch (pointA, pointB) → {number}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pointA` | any |  |
| `pointB` | any |  |

**Returns:** `number`

### `getAlpha`

**Signature:** `getAlpha () → {number}`

**Returns:** `number`

### `getEA`

**Signature:** `getEA () → {number}`

**Returns:** `number`

### `getEB`

**Signature:** `getEB () → {number}`

**Returns:** `number`

### `getEquatorialRadius`

**Signature:** `getEquatorialRadius () → {number}`

**Returns:** `number`

### `getPolarRadius`

**Signature:** `getPolarRadius () → {number}`

**Returns:** `number`

### `getWebMercatorMaxLatitude`

**Signature:** `getWebMercatorMaxLatitude () → {number}`

**Returns:** `number`

### `getWebMercatorSize`

**Signature:** `getWebMercatorSize () → {number}`

**Returns:** `number`

### `transBDToGCJ`

**Signature:** `transBDToGCJ (lon, lat) → {Array.<number>}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `lon` | number |  |
| `lat` | number |  |

**Returns:** `Array.<number>`

### `transformCoordinate2World`

**Signature:** `transformCoordinate2World (longitude, latitude, height, ellipsoid) → {any}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `longitude` | number |  |
| `latitude` | number |  |
| `height` | number | <optional> |
| `ellipsoid` | any | <optional> |

**Returns:** `any`

### `transformWorld2Coordinate`

**Signature:** `transformWorld2Coordinate (x, y, z, ellipsoid) → { ht.MapUtils.WorldCoordinate }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number | <optional> |
| `y` | number | <optional> |
| `z` | number | <optional> |
| `ellipsoid` | any | <optional> |

**Returns:** `[ht.MapUtils.WorldCoordinate](ht.MapUtils.md#.WorldCoordinate)`

### `transGCJToBD`

**Signature:** `transGCJToBD (lng, lat) → {Array.<number>}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `lng` | number |  |
| `lat` | number |  |

**Returns:** `Array.<number>`

### `transGCJToWGS`

**Signature:** `transGCJToWGS (lng, lat) → {Array.<number>}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `lng` | number |  |
| `lat` | number |  |

**Returns:** `Array.<number>`

### `transPercentWebMercatorToWGS`

**Signature:** `transPercentWebMercatorToWGS (x, y) → {Array.<number>}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number |  |
| `y` | number |  |

**Returns:** `Array.<number>`

### `transSphereToWGS`

**Signature:** `transSphereToWGS (x, y, z) → {Array.<number>}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number |  |
| `y` | number |  |
| `z` | number |  |

**Returns:** `Array.<number>`

### `transWebMercatorToWGS`

**Signature:** `transWebMercatorToWGS (x, y) → {Array.<number>}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number |  |
| `y` | number |  |

**Returns:** `Array.<number>`

### `transWGSToGCJ`

**Signature:** `transWGSToGCJ (lng, lat) → {Array.<number>}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `lng` | number |  |
| `lat` | number |  |

**Returns:** `Array.<number>`

### `transWGSToPercentWebMercator`

**Signature:** `transWGSToPercentWebMercator (lng, lat) → {Array.<number>}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `lng` | number |  |
| `lat` | number |  |

**Returns:** `Array.<number>`

### `transWGSToSphere`

**Signature:** `transWGSToSphere (lng, lat, radius) → {Array.<number>}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `lng` | number |  |
| `lat` | number |  |
| `radius` | number | <optional> |

**Returns:** `Array.<number>`

### `transWGSToWebMercator`

**Signature:** `transWGSToWebMercator (lng, lat) → {Array.<number>}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `lng` | number |  |
| `lat` | number |  |

**Returns:** `Array.<number>`
