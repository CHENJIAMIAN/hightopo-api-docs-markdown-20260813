# ht.layout.AutoLayout(gv, options)

- URL: https://www.hightopo.com/guide/doc/ht.layout.AutoLayout.html
- Version: v8.1.5
- Kind: api

## Methods

### `getClass`

**Signature:** `getClass () → {function}`

获取类声明(构造函数)

**Returns:** `function`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类全名

**Returns:** `string`

### `getDuration`

**Signature:** `getDuration () → {number}`

获取动画周期毫秒数

**Returns:** `number`

### `getEasing`

**Signature:** `getEasing () → {function}`

获取动画缓动函数

**Returns:** `function`

### `getFrames`

**Signature:** `getFrames () → {number}`

获取动画帧数

**Returns:** `number`

### `getInterval`

**Signature:** `getInterval () → {number}`

获取帧间隔毫秒数控制 Frame-Based 的动画效果

**Returns:** `number`

### `getLayoutDatas`

**Signature:** `getLayoutDatas () → { ht.List }`

获取做自动布局的节点列表

**Returns:** `[ht.List](ht.List.md)`

### `getLayoutResult`

**Signature:** `getLayoutResult (type) → {Array.<object>}`

根据布局类型获取布局结果

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `type` | string | 布局类型，如 circular、symmetric 等 |

**Returns:** `Array.<object>`

### `getNodeSize`

**Signature:** `getNodeSize (data) → {any}`

获取节点矩形区域

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `any`

### `getOffsetX`

**Signature:** `getOffsetX () → {number}`

获取水平移动值

**Returns:** `number`

### `getOffsetY`

**Signature:** `getOffsetY () → {number}`

获取垂直偏移值

**Returns:** `number`

### `getRepulsion`

**Signature:** `getRepulsion () → {number}`

获取斥力

**Returns:** `number`

### `getSuperClass`

**Signature:** `getSuperClass () → {function}`

获取父类声明(构造函数)

**Returns:** `function`

### `getType`

**Signature:** `getType () → {string}`

获取布局类型

**Returns:** `string`

### `isAnimate`

**Signature:** `isAnimate () → {boolean}`

获取布局过程是否进行动画

**Returns:** `boolean`

### `isLayoutable`

**Signature:** `isLayoutable (data) → {boolean}`

获取图元节点可否布局规则，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 节点 |

**Returns:** `boolean`

### `layout`

**Signature:** `layout (type, callback) → {void}`

设置布局

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `type` | string |  |
| `callback` | function | <optional> |

**Returns:** `void`

### `setAnimate`

**Signature:** `setAnimate (v) → {void}`

设置布局过程是否进行动画

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setDuration`

**Signature:** `setDuration (duration) → {void}`

设置动画周期毫秒数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `duration` | number | 动画周期毫秒数 |

**Returns:** `void`

### `setEasing`

**Signature:** `setEasing (easing) → {void}`

设置动画缓动函数，格式如 function(t) {return t * t}

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `easing` | function | 缓动函数 |

**Returns:** `void`

### `setFrames`

**Signature:** `setFrames (framse) → {void}`

设置动画帧数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `framse` | number | 动画帧数 |

**Returns:** `void`

### `setInterval`

**Signature:** `setInterval (interval) → {void}`

设置帧间隔毫秒数控制Frame-Based的动画效果

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `interval` | number |  |

**Returns:** `void`

### `setOffsetX`

**Signature:** `setOffsetX (offsetX) → {void}`

设置水平移动值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `offsetX` | number | 水平移动值 |

**Returns:** `void`

### `setOffsetY`

**Signature:** `setOffsetY (offsetY) → {void}`

设置水平移动值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `offsetY` | number | 水平移动值 |

**Returns:** `void`

### `setRepulsion`

**Signature:** `setRepulsion (repulsion) → {void}`

设置斥力

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `repulsion` | number | 斥力 |

**Returns:** `void`
