# ht.Animation

- URL: https://www.hightopo.com/guide/doc/ht.Animation.html
- Version: v8.1.5
- Kind: api

## Members

### `Clip`

**Signature:** `Clip ht.Animation.Clip`

### `TargetedAnimation`

**Signature:** `TargetedAnimation ht.Animation.TargetedAnimation`

### `Timeline`

**Signature:** `Timeline ht.Animation.Timeline`

### `Timer`

**Signature:** `Timer ht.Animation.Timer`

### `Track`

**Signature:** `Track ht.Animation.Track`

### `Runtime`

**Signature:** `Runtime ht.Animation.Runtime`

### `.LoopMode`

**Signature:** `static LoopMode :Object`

## Methods

### `.makeClip`

**Signature:** `static makeClip (track) → { ht.Animation.Clip }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `track` | [ht.Animation.Track](ht.Animation.Track.md) |  |

**Returns:** `[ht.Animation.Clip](ht.Animation.Clip.md)`

### `.makeClip1`

**Signature:** `static makeClip (track) → { ht.Animation.Clip }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `track` | Array.<[ht.Animation.Track](ht.Animation.Track.md)> |  |

**Returns:** `[ht.Animation.Clip](ht.Animation.Clip.md)`

### `.makeClip2`

**Signature:** `static makeClip (property, times, values, params) → { ht.Animation.Clip }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string |  |
| `times` | Array.<number> |  |
| `values` | Array.<any> |  |
| `params` | any |  |

**Returns:** `[ht.Animation.Clip](ht.Animation.Clip.md)`

### `.makeTrack`

**Signature:** `static makeTrack (property, times, values, params) → { ht.Animation.Track }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string
\|

function |  |
| `times` | Array.<number> |  |
| `values` | Array.<any> |  |
| `params` | any | <optional> |

**Returns:** `[ht.Animation.Track](ht.Animation.Track.md)`
