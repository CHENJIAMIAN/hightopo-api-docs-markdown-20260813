# ht.cesium.Node(options)

- URL: https://www.hightopo.com/guide/doc/ht.cesium.Node.html
- Version: v8.1.5
- Kind: api

## Members

### `map`

**Signature:** `map : ht.cesium.Map`

获取地图实例对象

### `property`

**Signature:** `property :HTBaseOptions4Type`

获取数据属性

### `uuid`

**Signature:** `uuid :string`

获取唯一标识

## Methods

### `a`

**Signature:** `a (name, value) → {any}`

getAttr 和 setAttr 的简写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | any | <optional> |
| `value` | any | <optional> |

**Returns:** `any`

### `addToMap`

**Signature:** `addToMap (map, callback) → {void}`

将数据叠加到地图上

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `map` | [ht.cesium.Map](ht.cesium.Map.md) |  |
| `callback` | function | <optional> |

**Returns:** `void`

### `getAnchor3d`

**Signature:** `getAnchor3d () → {Array.<number>}`

获取节点的锚点

**Returns:** `Array.<number>`

### `getAttr`

**Signature:** `getAttr (name) → {any}`

根据属性名获取节点属性值（获取用户存储自定义属性值）

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 属性名 |

**Returns:** `any`

### `getAttrObject`

**Signature:** `getAttrObject () → {any}`

获取所有自定义属性名及属性值

**Returns:** `any`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类名

**Returns:** `string`

### `getCoordinate`

**Signature:** `getCoordinate () → {Array.<number>}`

获取节点的经纬度和高度信息

**Returns:** `Array.<number>`

### `getElevation`

**Signature:** `getElevation () → {number}`

获取节点的海拔高度

**Returns:** `number`

### `getEuler`

**Signature:** `getEuler () → { ht.Math.Euler }`

获取节点的欧拉角

**Returns:** `[ht.Math.Euler](ht.Math.Euler.md)`

### `getHeading`

**Signature:** `getHeading () → {number}`

获取节点的 heading 朝向值

**Returns:** `number`

### `getLocalRotation3d`

**Signature:** `getLocalRotation3d () → {void}`

获取节点局部的旋转角度值

**Returns:** `void`

### `getLocalRotationX`

**Signature:** `getLocalRotationX () → {void}`

获取节点局部的 X 轴旋转角度值

**Returns:** `void`

### `getLocalRotationY`

**Signature:** `getLocalRotationY () → {void}`

获取节点局部的 Y 轴旋转角度值

**Returns:** `void`

### `getLocalRotationZ`

**Signature:** `getLocalRotationZ () → {void}`

获取节点局部的 Z 轴旋转角度值

**Returns:** `void`

### `getOrient`

**Signature:** `getOrient () → {Array.<number>}`

获取节点的方位角度

**Returns:** `Array.<number>`

### `getPosition3d`

**Signature:** `getPosition3d () → {Array.<number>}`

获取节点的世界位置

**Returns:** `Array.<number>`

### `getQuaternion`

**Signature:** `getQuaternion () → { ht.Math.Quaternion }`

获取节点的四元数矩阵

**Returns:** `[ht.Math.Quaternion](ht.Math.Quaternion.md)`

### `getRotation3d`

**Signature:** `getRotation3d () → {Array.<number>}`

获取三轴旋转角度

**Returns:** `Array.<number>`

### `getRotationX`

**Signature:** `getRotationX () → {number}`

获取节点 X 轴的旋转角度

**Returns:** `number`

### `getRotationY`

**Signature:** `getRotationY () → {number}`

获取节点 Y 轴的旋转角度

**Returns:** `number`

### `getRotationZ`

**Signature:** `getRotationZ () → {number}`

获取节点 Z 轴的旋转角度

**Returns:** `number`

### `getScale3d`

**Signature:** `getScale3d () → {Array.<number>}`

获取节点的比例

**Returns:** `Array.<number>`

### `getSize3d`

**Signature:** `getSize3d () → {Array.<number>}`

获取节点的尺寸大小

**Returns:** `Array.<number>`

### `getStyle`

**Signature:** `getStyle (name) → {any}`

根据样式属性名获取样式属性值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 样式名 |

**Returns:** `any`

### `getStyleMap`

**Signature:** `getStyleMap () → {any}`

获取节点的样式

**Returns:** `any`

### `getTag`

**Signature:** `getTag () → {string}`

获取节点的标签值

**Returns:** `string`

### `getTall`

**Signature:** `getTall () → {number}`

获取节点的高度

**Returns:** `number`

### `invalidate`

**Signature:** `invalidate () → {void}`

强制触发属性变化事件通知界面更新

**Returns:** `void`

### `iv`

**Signature:** `iv () → {void}`

invalidate 的简写

**Returns:** `void`

### `lookAt`

**Signature:** `lookAt (position, face) → {void}`

节点某个面看向某个位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `position` | Array.<number> |  |
| `face` | string | <optional> |

**Returns:** `void`

### `lookAtByPosition`

**Signature:** `lookAtByPosition (source, target, face, isCoordinate) → {void}`

节点某个面看向原点到目标点的方向

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `source` | Array.<number> |  |
| `target` | Array.<number> |  |
| `face` | string | <optional> |
| `isCoordinate` | boolean | <optional> |

**Returns:** `void`

### `p3`

**Signature:** `p3 (x, y, z) → {Array.<number>}`

获取或者设置节点的世界位置，getPosition3d/setPosition3d 的合并简写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number
\|

Array.<number> | <optional> |
| `y` | number | <optional> |
| `z` | number | <optional> |

**Returns:** `Array.<number>`

### `r3`

**Signature:** `r3 (radiansX, radiansY, radiansZ) → {void}`

getRotation3d 和 setRotation3d 的简写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `radiansX` | number
\|

Array.<number> | <optional> |
| `radiansY` | number | <optional> |
| `radiansZ` | number | <optional> |

**Returns:** `void`

### `remove`

**Signature:** `remove () → {void}`

移除数据

**Returns:** `void`

### `rotateAroundAxis`

**Signature:** `rotateAroundAxis (axis, radians) → {void}`

绕着指定轴旋转

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `axis` | any | 旋转轴 |
| `radians` | number | 旋转角度 |

**Returns:** `void`

### `s`

**Signature:** `s (name, value) → {any}`

getStyle 和 setStyle 的简写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | any | <optional> |
| `value` | any | <optional> |

**Returns:** `any`

### `s3`

**Signature:** `s3 (sizeX, sizeY, sizeZ) → {void}`

getSize3d 和 setSize3d 的简写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `sizeX` | number
\|

Array.<number> | <optional> |
| `sizeY` | number | <optional> |
| `sizeZ` | number | <optional> |

**Returns:** `void`

### `setAnchor3d`

**Signature:** `setAnchor3d (anchorX, anchorY, anchorZ) → {void}`

设置节点的锚点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `anchorX` | number
\|

Array.<number> |  |
| `anchorY` | number | <optional> |
| `anchorZ` | number | <optional> |

**Returns:** `void`

### `setAttr`

**Signature:** `setAttr (name, value) → {void}`

根据属性名设置节点属性值（用户存储自定义属性值）

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 属性名 |
| `value` | any | 属性值 |

**Returns:** `void`

### `setAttrObject`

**Signature:** `setAttrObject (obj) → {any}`

设置自定属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `obj` | any |  |

**Returns:** `any`

### `setCoordinate`

**Signature:** `setCoordinate (lng, lat, alt) → {void}`

根据经纬度和高度设置节点的位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `lng` | number
\|

Array.<number> |  |
| `lat` | number | <optional> |
| `alt` | number | <optional> |

**Returns:** `void`

### `setElevation`

**Signature:** `setElevation (altitude) → {void}`

设置节点的海拔高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `altitude` | number | 海拔高度 |

**Returns:** `void`

### `setEuler`

**Signature:** `setEuler (euler) → {void}`

设置节点欧拉角

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `euler` | [ht.Math.Euler](ht.Math.Euler.md) | 欧拉角 |

**Returns:** `void`

### `setHeading`

**Signature:** `setHeading (heading) → {void}`

设置节点的 heading 朝向

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `heading` | number | 朝向角 |

**Returns:** `void`

### `setLocalRotation3d`

**Signature:** `setLocalRotation3d (xLRValue, yLRValue, zLRValue) → {void}`

设置节点局部的旋转角度值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `xLRValue` | number | X 轴的旋转角度值 |
| `yLRValue` | number | Y 轴的旋转角度值 |
| `zLRValue` | number | Z 轴的旋转角度值 |

**Returns:** `void`

### `setLocalRotationX`

**Signature:** `setLocalRotationX (xLRValue) → {void}`

设置节点局部的 X 轴旋转角度值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `xLRValue` | number | 旋转角度值 |

**Returns:** `void`

### `setLocalRotationY`

**Signature:** `setLocalRotationY (yLRValue) → {void}`

设置节点局部的 Y 轴旋转角度值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `yLRValue` | number | 旋转角度值 |

**Returns:** `void`

### `setLocalRotationZ`

**Signature:** `setLocalRotationZ (zLRValue) → {void}`

设置节点局部的 Z 轴旋转角度值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `zLRValue` | number | 旋转角度值 |

**Returns:** `void`

### `setOffset`

**Signature:** `setOffset (offset) → {void}`

设置节点的偏移

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `offset` | Array.<number> | 偏移值数组[rightValue, topValue, frontValue] |

**Returns:** `void`

### `setOrient`

**Signature:** `setOrient (orient) → {void}`

设置节点的方位角度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `orient` | Array.<number> | 方位 [heading, roll, pitch] |

**Returns:** `void`

### `setPosition3d`

**Signature:** `setPosition3d (x, y, z) → {void}`

设置节点的世界位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number
\|

Array.<number> |  |
| `y` | number | <optional> |
| `z` | number | <optional> |

**Returns:** `void`

### `setQuaternion`

**Signature:** `setQuaternion (quaternion) → {void}`

设置节点的四元数矩阵

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `quaternion` | [ht.Math.Quaternion](ht.Math.Quaternion.md) | 四元素矩阵 |

**Returns:** `void`

### `setRotation3d`

**Signature:** `setRotation3d (radiansX, radiansY, radiansZ) → {void}`

设置三轴旋转角度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `radiansX` | number
\|

Array.<number> |  |
| `radiansY` | number | <optional> |
| `radiansZ` | number | <optional> |

**Returns:** `void`

### `setRotationX`

**Signature:** `setRotationX (radians) → {void}`

设置节点 X 轴的旋转角度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `radians` | number |  |

**Returns:** `void`

### `setRotationY`

**Signature:** `setRotationY (radians) → {void}`

设置节点 Y 轴的旋转角度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `radians` | number |  |

**Returns:** `void`

### `setRotationZ`

**Signature:** `setRotationZ (radians) → {void}`

设置节点 Z 轴的旋转角度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `radians` | number |  |

**Returns:** `void`

### `setScale3d`

**Signature:** `setScale3d (scaleX, scaleY, scaleZ) → {void}`

设置节点的比例

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `scaleX` | number
\|

Array.<number> |  |
| `scaleY` | number | <optional> |
| `scaleZ` | number | <optional> |

**Returns:** `void`

### `setSize3d`

**Signature:** `setSize3d (sizeX, sizeY, sizeZ) → {void}`

设置节点的尺寸大小

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `sizeX` | number
\|

Array.<number> |  |
| `sizeY` | number | <optional> |
| `sizeZ` | number | <optional> |

**Returns:** `void`

### `setStyle`

**Signature:** `setStyle (name, value) → {void}`

根据样式属性名设置节点样式属性值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 样式名 |
| `value` | any | 样式值 |

**Returns:** `void`

### `setStyleMap`

**Signature:** `setStyleMap (style) → {void}`

设置节点的样式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `style` | any | 样式表 |

**Returns:** `void`

### `setTag`

**Signature:** `setTag (tag) → {void}`

设置节点的标签值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `tag` | string
\|

number | 标签名称 |

**Returns:** `void`

### `setTall`

**Signature:** `setTall (tall) → {void}`

设置节点的高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `tall` | number |  |

**Returns:** `void`

### `setVisibleAnimByElevation`

**Signature:** `setVisibleAnimByElevation (options, callback) → {void}`

根据 Elevation 进行建筑增长动画

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `options` | any | 配置 |
| `callback` | function | 回调函数 |

**Returns:** `void`

### `setVisibleAnimByTall`

**Signature:** `setVisibleAnimByTall (options, callback) → {void}`

根据 Tall 进行建筑增长动画

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `options` | any | 配置 |
| `callback` | function | 回调函数 |

**Returns:** `void`
