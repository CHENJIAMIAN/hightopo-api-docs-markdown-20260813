# ht.Animation.Timeline(defaults)

- URL: https://www.hightopo.com/guide/doc/ht.Animation.Timeline.html
- Version: v8.1.5
- Kind: api

## Members

### `delay`

**Signature:** `delay :number`

### `disableCalls`

**Signature:** `disableCalls :boolean`

### `duration`

**Signature:** `duration :number`

### `easing`

**Signature:** `easing :string`

### `loop`

**Signature:** `loop :string`

### `loopDelay`

**Signature:** `loopDelay :number`

### `loopMax`

**Signature:** `loopMax :number`

### `progress`

**Signature:** `progress :number`

### `stopWhenFinished`

**Signature:** `stopWhenFinished :boolean`

### `time`

**Signature:** `time :number`

## Methods

### `add`

**Signature:** `add (child) → { ht.Animation.Timeline }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `child` | [ht.Animation.Timer](ht.Animation.Timer.md) |  |

**Returns:** `[ht.Animation.Timeline](ht.Animation.Timeline.md)`

### `add1`

**Signature:** `add (child, timelinePosition) → { ht.Animation.Timeline }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `child` | [ht.Animation.Timer](ht.Animation.Timer.md) |  |
| `timelinePosition` | number |  |

**Returns:** `[ht.Animation.Timeline](ht.Animation.Timeline.md)`

### `add2`

**Signature:** `add (child, timelinePosition, timelineDuration) → { ht.Animation.Timeline }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `child` | [ht.Animation.Timer](ht.Animation.Timer.md) |  |
| `timelinePosition` | number |  |
| `timelineDuration` | number |  |

**Returns:** `[ht.Animation.Timeline](ht.Animation.Timeline.md)`

### `add3`

**Signature:** `add (child, childStart, childDuration, timelinePosition, timelineDuration) → { ht.Animation.Timeline }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `child` | [ht.Animation.Timer](ht.Animation.Timer.md) |  |
| `childStart` | number |  |
| `childDuration` | number |  |
| `timelinePosition` | number |  |
| `timelineDuration` | number |  |

**Returns:** `[ht.Animation.Timeline](ht.Animation.Timeline.md)`

### `callAt`

**Signature:** `callAt (time, callback, once) → { ht.Animation.Timeline }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `time` | number |  |
| `callback` | Object |  |
| `once` | boolean |  |

**Returns:** `[ht.Animation.Timeline](ht.Animation.Timeline.md)`

### `clear`

**Signature:** `clear () → { ht.Animation.Timeline }`

**Returns:** `[ht.Animation.Timeline](ht.Animation.Timeline.md)`

### `clearEvents`

**Signature:** `clearEvents () → { ht.Animation.TargetedAnimation }`

**Returns:** `[ht.Animation.TargetedAnimation](ht.Animation.TargetedAnimation.md)`

### `deepDive`

**Signature:** `deepDive (cbAll, cbTimeline, cbTargetedAnimation) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `cbAll` | function | <optional> |
| `cbTimeline` | function | <optional> |
| `cbTargetedAnimation` | function | <optional> |

**Returns:** `void`

### `fireEvent`

**Signature:** `fireEvent (key) → { ht.Animation.TargetedAnimation }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `key` | string |  |

**Returns:** `[ht.Animation.TargetedAnimation](ht.Animation.TargetedAnimation.md)`

### `getChildren`

**Signature:** `getChildren () → {Array.<any>}`

**Returns:** `Array.<any>`

### `getSpeed`

**Signature:** `getSpeed () → {number}`

**Returns:** `number`

### `isPaused`

**Signature:** `isPaused () → {boolean}`

**Returns:** `boolean`

### `isRunning`

**Signature:** `isRunning () → {boolean}`

**Returns:** `boolean`

### `off`

**Signature:** `off (key, action) → { ht.Animation.TargetedAnimation }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `key` | string |  |
| `action` | function |  |

**Returns:** `[ht.Animation.TargetedAnimation](ht.Animation.TargetedAnimation.md)`

### `on`

**Signature:** `on (key, action) → { ht.Animation.TargetedAnimation }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `key` | string |  |
| `action` | function |  |

**Returns:** `[ht.Animation.TargetedAnimation](ht.Animation.TargetedAnimation.md)`

### `once`

**Signature:** `once (key, action) → { ht.Animation.TargetedAnimation }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `key` | string |  |
| `action` | function |  |

**Returns:** `[ht.Animation.TargetedAnimation](ht.Animation.TargetedAnimation.md)`

### `pause`

**Signature:** `pause () → { ht.Animation.TargetedAnimation }`

**Returns:** `[ht.Animation.TargetedAnimation](ht.Animation.TargetedAnimation.md)`

### `play`

**Signature:** `play (speed, start, loop) → { ht.Animation.TargetedAnimation }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `speed` | number |  |
| `start` | number |  |
| `loop` | string | <optional> |

**Returns:** `[ht.Animation.TargetedAnimation](ht.Animation.TargetedAnimation.md)`

### `remove`

**Signature:** `remove (child) → { ht.Animation.Timeline }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `child` | [ht.Animation.Timer](ht.Animation.Timer.md) |  |

**Returns:** `[ht.Animation.Timeline](ht.Animation.Timeline.md)`

### `resume`

**Signature:** `resume () → { ht.Animation.TargetedAnimation }`

**Returns:** `[ht.Animation.TargetedAnimation](ht.Animation.TargetedAnimation.md)`

### `scale`

**Signature:** `scale (scale) → { ht.Animation.Timer }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `scale` | number |  |

**Returns:** `[ht.Animation.Timer](ht.Animation.Timer.md)`

### `scaleTo`

**Signature:** `scaleTo (duration) → { ht.Animation.Timer }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `duration` | number |  |

**Returns:** `[ht.Animation.Timer](ht.Animation.Timer.md)`

### `scrub`

**Signature:** `scrub (startTime, endTime) → { ht.Animation.Timeline }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `startTime` | number |  |
| `endTime` | number |  |

**Returns:** `[ht.Animation.Timeline](ht.Animation.Timeline.md)`

### `setSpeed`

**Signature:** `setSpeed (speed) → { ht.Animation.Timer }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `speed` | number |  |

**Returns:** `[ht.Animation.Timer](ht.Animation.Timer.md)`

### `shift`

**Signature:** `shift (time) → { ht.Animation.Timer }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `time` | number |  |

**Returns:** `[ht.Animation.Timer](ht.Animation.Timer.md)`

### `stop`

**Signature:** `stop () → { ht.Animation.TargetedAnimation }`

**Returns:** `[ht.Animation.TargetedAnimation](ht.Animation.TargetedAnimation.md)`
