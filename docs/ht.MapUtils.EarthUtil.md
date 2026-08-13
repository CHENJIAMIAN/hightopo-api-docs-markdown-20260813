# ht.MapUtils.EarthUtil()

- URL: https://www.hightopo.com/guide/doc/ht.MapUtils.EarthUtil.html
- Version: v8.1.5
- Kind: api

## Methods

### `calDirection`

**Signature:** `calDirection (data) → {boolean}`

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

### `calHeight`

**Signature:** `calHeight (startPosition, endPosition) → {string|number}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `startPosition` | any |  |
| `endPosition` | any |  |

**Returns:** `string`

### `calHorizontalLine`

**Signature:** `calHorizontalLine (positions) → {any}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `positions` | Array.<any> |  |

**Returns:** `any`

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

### `calPositionDistance`

**Signature:** `calPositionDistance (positions) → {number}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `positions` | Array.<any> |  |

**Returns:** `number`

### `calPositionsArea`

**Signature:** `calPositionsArea (positions) → {string|number}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `positions` | Array.<any> |  |

**Returns:** `string`

### `createParabolaEquation`

**Signature:** `createParabolaEquation (options) → {Array.<Array.<number>>}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `options` | [ht.MapUtils.ParabolaOptions](ht.MapUtils.md#.ParabolaOptions) | <optional> |

**Returns:** `Array.<Array.<number>>`

### `getBezierPoints`

**Signature:** `getBezierPoints (pointA, pointB, heightR, num) → {Array.<any>}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pointA` | Array.<number> |  |
| `pointB` | Array.<number> |  |
| `heightR` | number |  |
| `num` | number |  |

**Returns:** `Array.<any>`

### `getMaxCircleDistance`

**Signature:** `getMaxCircleDistance (pointA, pointB) → {number}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pointA` | Array.<number> |  |
| `pointB` | Array.<number> |  |

**Returns:** `number`

### `getPlaneNormalAxis`

**Signature:** `getPlaneNormalAxis (longitude, latitude, alt) → {any}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `longitude` | number |  |
| `latitude` | number |  |
| `alt` | number | <optional> |

**Returns:** `any`

### `getPlaneQuaternion`

**Signature:** `getPlaneQuaternion (longitude, latitude, alt) → {any}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `longitude` | number |  |
| `latitude` | number |  |
| `alt` | number | <optional> |

**Returns:** `any`
