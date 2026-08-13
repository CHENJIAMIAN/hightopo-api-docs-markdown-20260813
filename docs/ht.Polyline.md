# ht.Polyline()

- URL: https://www.hightopo.com/guide/doc/ht.Polyline.html
- Version: v8.1.5
- Kind: api

## Methods

### `a`

**Signature:** `a (name, value) → { ht.Data }`

设置attr属性, 有两个参数时相当于[setAttr](ht.Data.md#setAttr)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 属性名 |
| `value` | any | 属性值 |

**Returns:** `[ht.Data](ht.Data.md)`

### `a1`

**Signature:** `a (name) → {T}`

获取attr属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | any | 属性名 |

**Returns:** `T`

### `a2`

**Signature:** `a (attrObj) → { ht.Data }`

设置属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `attrObj` | any |  |

**Returns:** `[ht.Data](ht.Data.md)`

### `addChild`

**Signature:** `addChild (child, index) → {void}`

添加孩子节点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `child` | [ht.Data](ht.Data.md) |  |
| `index` | number | <optional> |

**Returns:** `void`

### `addPoint`

**Signature:** `addPoint (point, index) → {void}`

增加点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `point` | [Point](global.md#Point) |  |
| `index` | number | <optional> |

**Returns:** `void`

### `addStyleIcon`

**Signature:** `addStyleIcon (name, icon) → {void}`

增加 style 中 icons 属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 名称 |
| `icon` | any | icon 定义 |

**Returns:** `void`

### `appendAnchorMatrix3d`

**Signature:** `appendAnchorMatrix3d (matrix) → {void}`

追加锚点矩阵

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `matrix` | Array.<number> |  |

**Returns:** `void`

### `backwardAnimation`

**Signature:** `backwardAnimation (shiftTime) → {boolean}`

设置动画向后偏移一段时间

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `shiftTime` | number | 单位秒 |

**Returns:** `boolean`

### `beginTransaction`

**Signature:** `beginTransaction () → {void}`

开启所在数据模型事务

**Returns:** `void`

### `ca`

**Signature:** `ca (name) → {any}`

自动附加当前前缀，获得对应属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |

**Returns:** `any`

### `ca1`

**Signature:** `ca (name, value) → {any}`

自动附加当前前缀，设置对应属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `value` | any |  |

**Returns:** `any`

### `changeCurrentAnimationSpeed`

**Signature:** `changeCurrentAnimationSpeed (newSpeed) → {boolean}`

重置当前播放的动画的速度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `newSpeed` | number | 浮点类型，播放动画的速度，可以是0，表示静止的动画,也可以可以是负数，表示反向播放 |

**Returns:** `boolean`

### `clearChildren`

**Signature:** `clearChildren () → {void}`

删除所有孩子节点，

**Returns:** `void`

### `clearChildrenFromDataModel`

**Signature:** `clearChildrenFromDataModel () → {void}`

删除所有孩子节点，并从数据模型移出

**Returns:** `void`

### `dm`

**Signature:** `dm () → { ht.DataModel }`

获取当前节点所在数据模型

**Returns:** `[ht.DataModel](ht.DataModel.md)`

### `dm1`

**Signature:** `dm (dataModel) → {void}`

设置节点数据模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `dataModel` | [ht.DataModel](ht.DataModel.md) | 数据模型 |

**Returns:** `void`

### `eachChild`

**Signature:** `eachChild (func, scope) → {void}`

遍历所有子节点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | Object |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `endTransaction`

**Signature:** `endTransaction () → {void}`

结束所在数据模型事务

**Returns:** `void`

### `firePropertyChange`

**Signature:** `firePropertyChange (property, oldValue, newValue) → {void}`

派发属性变化事件，可使用fp的简写方式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string | 属性 |
| `oldValue` | any | 旧值 |
| `newValue` | any | 新值 |

**Returns:** `void`

### `fireShapeChange`

**Signature:** `fireShapeChange () → {void}`

更新多边形，如当 points 数组属性变化时，可以通过此方法显示更新，可用简写 fs

**Returns:** `void`

### `forwardAnimation`

**Signature:** `forwardAnimation (shiftTime) → {boolean}`

设置动画向前偏移一段时间

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `shiftTime` | number | 单位秒 |

**Returns:** `boolean`

### `fp`

**Signature:** `fp (property, oldValue, newValue) → {void}`

派发属性变化事件，firePropertyChange 方法的简写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string | 属性 |
| `oldValue` | any | 旧值 |
| `newValue` | any | 新值 |

**Returns:** `void`

### `fs`

**Signature:** `fs () → {void}`

更新多边形，如当 points 数组属性变化时，可以通过此方法显示更新，fireShapeChange 的简写

**Returns:** `void`

### `get3dUIClass`

**Signature:** `get3dUIClass () → {function}`

获取组件上的UI类

**Returns:** `function`

### `getAgentEdges`

**Signature:** `getAgentEdges () → { ht.List }`

获取当前图元代理的连线集合

**Returns:** `[ht.List](ht.List.md)`

### `getAnchor`

**Signature:** `getAnchor () → { Point }`

获取节点锚点属性

**Returns:** `[Point](global.md#Point)`

### `getAnchor3d`

**Signature:** `getAnchor3d () → {Object}`

获取节点3d锚点属性

**Returns:** `Object`

### `getAnchorElevation`

**Signature:** `getAnchorElevation () → {number}`

获取三维中高度锚点

**Returns:** `number`

### `getAnchorRect`

**Signature:** `getAnchorRect () → { Rect }`

以图元左上角为原点，获取图元的矩形区域(不包括旋转)

**Returns:** `[Rect](global.md#Rect)`

### `getAnchorX`

**Signature:** `getAnchorX () → {number}`

获取横向锚点

**Returns:** `number`

### `getAnchorY`

**Signature:** `getAnchorY () → {number}`

获取纵向锚点

**Returns:** `number`

### `getAnimation`

**Signature:** `getAnimation (animationName) → { modelAnimations }`

获取动画配置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `animationName` | string | <optional> |

**Returns:** `[modelAnimations](global.md#modelAnimations)`

### `getAnimationNames`

**Signature:** `getAnimationNames () → {Array.<string>}`

获取这个节点有效的动画名列表

**Returns:** `Array.<string>`

### `getAnimations`

**Signature:** `getAnimations () → {Array.< modelAnimations >}`

获取所有的动画的详细信息

**Returns:** `Array.<[modelAnimations](global.md#modelAnimations)>`

### `getAttaches`

**Signature:** `getAttaches () → { ht.List }`

获取吸附到自身的所有图元

**Returns:** `[ht.List](ht.List.md)`

### `getAttachPosition`

**Signature:** `getAttachPosition (anchorX, anchorY, offsetX, offsetY) → { Point }`

获取吸附点位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `anchorX` | number |  |
| `anchorY` | number |  |
| `offsetX` | number |  |
| `offsetY` | number |  |

**Returns:** `[Point](global.md#Point)`

### `getAttr`

**Signature:** `getAttr (name) → {any}`

获取attr属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 属性名 |

**Returns:** `any`

### `getAttrObject`

**Signature:** `getAttrObject () → {any}`

返回所有属性集合对象，当没设置过任何属性可能会返回 undefined

**Returns:** `any`

### `getChildAt`

**Signature:** `getChildAt (index) → { ht.Data }`

返回指定索引位置的孩子

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `index` | number | 索引 |

**Returns:** `[ht.Data](ht.Data.md)`

### `getChildren`

**Signature:** `getChildren () → { ht.List }`

获取所有孩子节点

**Returns:** `[ht.List](ht.List.md)`

### `getClass`

**Signature:** `getClass () → {any}`

获取类声明(构造函数)

**Returns:** `any`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类全名，继承Data并希望序列化时应该重写此方法返回子类的类名字符串

**Returns:** `string`

### `getCorners`

**Signature:** `getCorners (xPadding, yPadding) → {Array.< Point >}`

获取图元四个角的实时坐标(包括旋转后的坐标)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `xPadding` | number | 水平方向padding |
| `yPadding` | number | 垂直方向padding |

**Returns:** `Array.<[Point](global.md#Point)>`

### `getCurrentAnimationState`

**Signature:** `getCurrentAnimationState (key) → {any}`

获取当前正在播放的动画的播放数据

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `key` | string | <optional> |

**Returns:** `any`

### `getCurrentPrefix`

**Signature:** `getCurrentPrefix () → {string}`

返回当前运行态前缀内容

**Returns:** `string`

### `getDataBindings`

**Signature:** `getDataBindings () → {any}`

获取数据绑定对象

**Returns:** `any`

### `getDataModel`

**Signature:** `getDataModel () → { ht.DataModel }`

获取所属的DataModel

**Returns:** `[ht.DataModel](ht.DataModel.md)`

### `getDefaultAnimationName`

**Signature:** `getDefaultAnimationName () → {string}`

获取默认动画名字

**Returns:** `string`

### `getDisplayName`

**Signature:** `getDisplayName () → {string}`

获取显示名称，常作为Column和Property的列头和属性名称显示

**Returns:** `string`

### `getEdges`

**Signature:** `getEdges () → { ht.List }`

获取所有跟图元关联的连线(不包括代理的连线)

**Returns:** `[ht.List](ht.List.md)`

### `getElevation`

**Signature:** `getElevation () → {number}`

获取图元中心在3D坐标系中的y坐标

**Returns:** `number`

### `getEuler`

**Signature:** `getEuler () → { ht.Math.Euler }`

获取欧拉旋转角

**Returns:** `[ht.Math.Euler](ht.Math.Euler.md)`

### `getFinalRotation3d`

**Signature:** `getFinalRotation3d () → {Array.<number>}`

获取包括动态旋转（billboard 的 autorotate 属性作用下）在内的最终旋转

**Returns:** `Array.<number>`

### `getFinalScale3d`

**Signature:** `getFinalScale3d () → {Array.<number>}`

获取包括动态缩放（billboard 的 fixSizeOnScreen 作用下）、scale、size在内的最终缩放

**Returns:** `Array.<number>`

### `getHeight`

**Signature:** `getHeight () → {number}`

获取图元在2D拓扑中的高度，或3D拓扑中的z轴长度

**Returns:** `number`

### `getHost`

**Signature:** `getHost () → { ht.Data }`

获取宿主图元，当图元吸附上宿主图元时，宿主移动或旋转时会带动所有吸附者

**Returns:** `[ht.Data](ht.Data.md)`

### `getIcon`

**Signature:** `getIcon () → {any}`

获取小图标名称，常作为TreeView和ListView等组件上的节点小图标

**Returns:** `any`

### `getId`

**Signature:** `getId () → {string|number}`

获取唯一编号

**Returns:** `string`

### `getImage`

**Signature:** `getImage () → {string}`

**Returns:** `string`

### `getImage1`

**Signature:** `getImage () → { ht.Data }`

获取拓扑上展现的图片信息，在GraphView拓扑图中图片一般以position为中心绘制

**Returns:** `[ht.Data](ht.Data.md)`

### `getLayer`

**Signature:** `getLayer () → {string|number}`

获取数据元素在GraphView组件中的图层位置

**Returns:** `string`

### `getLength`

**Signature:** `getLength (resolution) → {number}`

计算Shape的长度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `resolution` | number | <optional> |

**Returns:** `number`

### `getLocalEuler`

**Signature:** `getLocalEuler (k) → { ht.Math.Euler }`

获取节点的局部旋转

参数为空会创建一个新的欧拉角并返回；若传入一个欧拉角，会把结果输出到这个对象并返回

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `k` | [ht.Math.Euler](ht.Math.Euler.md) | <optional> |

**Returns:** `[ht.Math.Euler](ht.Math.Euler.md)`

### `getLocalQuaternion`

**Signature:** `getLocalQuaternion (quaternion) → { ht.Math.Quaternion }`

获取全局坐标的四元素数据

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `quaternion` | [ht.Math.Quaternion](ht.Math.Quaternion.md) |  |

**Returns:** `[ht.Math.Quaternion](ht.Math.Quaternion.md)`

### `getLoopedEdges`

**Signature:** `getLoopedEdges () → { ht.List }`

获取所有跟节点关联的自环连线

**Returns:** `[ht.List](ht.List.md)`

### `getMaterial`

**Signature:** `getMaterial (name) → {void}`

获取材质，请参考材质手册

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 材质名 |

**Returns:** `void`

### `getMatrix`

**Signature:** `getMatrix () → { ht.Math.Matrix2d }`

获取节点转换矩阵

**Returns:** `[ht.Math.Matrix2d](ht.Math.Matrix2d.md)`

### `getMatrix4`

**Signature:** `getMatrix4 (mat4) → { ht.Math.Matrix4 }`

获取节点转换四乘四的单位矩阵

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `mat4` | [ht.Math.Matrix4](ht.Math.Matrix4.md) | <optional> |

**Returns:** `[ht.Math.Matrix4](ht.Math.Matrix4.md)`

### `getName`

**Signature:** `getName () → {string}`

获取数据元素名

**Returns:** `string`

### `getOwnStyle`

**Signature:** `getOwnStyle (name) → {any}`

获取节点的样式属性值。当前节点上没有这个属性值是会返回 undefined, 而 getStyle 方法会返回默认值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 样式 |

**Returns:** `any`

### `getParent`

**Signature:** `getParent () → { ht.Data }`

获取父元素

**Returns:** `[ht.Data](ht.Data.md)`

### `getPoints`

**Signature:** `getPoints () → { ht.List }`

获取点集合

**Returns:** `[ht.List](ht.List.md)`

### `getPointsMatrix2d`

**Signature:** `getPointsMatrix2d () → { ht.Math.Matrix2d }`

2D 点集合转换矩阵

**Returns:** `[ht.Math.Matrix2d](ht.Math.Matrix2d.md)`

### `getPointsMatrix3d`

**Signature:** `getPointsMatrix3d () → { ht.Math.Matrix4 }`

3D 点集合转换矩阵

**Returns:** `[ht.Math.Matrix4](ht.Math.Matrix4.md)`

### `getPosition`

**Signature:** `getPosition () → { Point }`

获取图元中心点坐标

**Returns:** `[Point](global.md#Point)`

### `getPosition3d`

**Signature:** `getPosition3d () → {Array.<number>}`

获取图元中心点在3D拓扑中的三维坐标

**Returns:** `Array.<number>`

### `getQuaternion`

**Signature:** `getQuaternion () → { ht.Math.Quaternion }`

获取四元素

**Returns:** `[ht.Math.Quaternion](ht.Math.Quaternion.md)`

### `getRect`

**Signature:** `getRect () → { Rect }`

获取图元的矩形区域(包括旋转)

**Returns:** `[Rect](global.md#Rect)`

### `getRenderLayer`

**Signature:** `getRenderLayer () → {string|number}`

获取三维渲染层级, 配合 ht.Default 中的 getRenderLayerInfo 和 setRenderLayerInfo 使用

**Returns:** `string`

### `getRenderLayerMask`

**Signature:** `getRenderLayerMask () → {string|number}`

获取三维渲染层级掩码

**Returns:** `string`

### `getRotation`

**Signature:** `getRotation () → {number}`

获取图元的旋转角度，围绕中心点顺时针旋转

**Returns:** `number`

### `getRotation3d`

**Signature:** `getRotation3d () → {Array.<number>}`

获取图元在3D拓扑中的三维旋转角度

**Returns:** `Array.<number>`

### `getRotationMode`

**Signature:** `getRotationMode () → {string}`

返回三维旋转模式

图元在3D拓扑中旋转时，先沿x轴旋转，再沿y轴旋转和先沿y轴旋转，再沿x轴旋转最后的结果是不一样的

**Returns:** `string`

### `getRotationX`

**Signature:** `getRotationX () → {number}`

获取图元在3d拓扑中沿x轴的旋转角度(弧度制)

**Returns:** `number`

### `getRotationY`

**Signature:** `getRotationY () → {number}`

获取图元在3d拓扑中沿y轴的旋转角度(弧度制)

**Returns:** `number`

### `getRotationZ`

**Signature:** `getRotationZ () → {number}`

获取图元在3d拓扑中沿z轴的旋转角度(弧度制)

**Returns:** `number`

### `getScale`

**Signature:** `getScale () → { Point }`

获取节点缩放属性

**Returns:** `[Point](global.md#Point)`

### `getScale3d`

**Signature:** `getScale3d () → {Array.<number>}`

获取节点3d缩放属性

**Returns:** `Array.<number>`

### `getScaledSize`

**Signature:** `getScaledSize () → {any}`

获取缩放后的大小，格式如 { width, height }

**Returns:** `any`

### `getScaleTall`

**Signature:** `getScaleTall () → {number}`

获取三维中高度缩放

**Returns:** `number`

### `getScaleX`

**Signature:** `getScaleX () → {number}`

获取横向缩放

**Returns:** `number`

### `getScaleY`

**Signature:** `getScaleY () → {number}`

获取纵向缩放

**Returns:** `number`

### `getSegments`

**Signature:** `getSegments () → { ht.List }`

获取线段类型集合

**Returns:** `[ht.List](ht.List.md)`

### `getSerializableAttrs`

**Signature:** `getSerializableAttrs () → {any}`

此函数返回一个map，决定序列化时哪些attr属性可被序列化，默认所有attr对象里的属性都会被序列化

**Returns:** `any`

### `getSerializableProperties`

**Signature:** `getSerializableProperties () → {any}`

此函数返回一个map，决定序列化时哪些属性可被序列化，如果有自定义的get/set属性并且需要序列化，应该重写此方法

**Returns:** `any`

### `getSerializableStyles`

**Signature:** `getSerializableStyles () → {any}`

此函数返回一个map，决定序列化时哪些样式可被序列化，默认所有样式都会被序列化

**Returns:** `any`

### `getShapeElevation`

**Signature:** `getShapeElevation () → {number}`

获取 shape 在三维中的 y 坐标

**Returns:** `number`

### `getSize`

**Signature:** `getSize () → { Size2d }`

获取图元在2D拓扑中的尺寸(宽高)

**Returns:** `[Size2d](global.md#Size2d)`

### `getSize3d`

**Signature:** `getSize3d () → {Array.<number>}`

获取图元在3D拓扑中的尺寸(长宽高)

**Returns:** `Array.<number>`

### `getSourceAgentEdges`

**Signature:** `getSourceAgentEdges () → { ht.List }`

获取代理的起始于该图元的连线

**Returns:** `[ht.List](ht.List.md)`

### `getSourceEdges`

**Signature:** `getSourceEdges () → { ht.List }`

获取跟图元关联的并起始于该图元的连线(不包括代理的连线)

**Returns:** `[ht.List](ht.List.md)`

### `getStyle`

**Signature:** `getStyle (name) → {any}`

获取样式属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 样式名 |

**Returns:** `any`

### `getStyleMap`

**Signature:** `getStyleMap () → {any}`

获取图元内部样式映射信息

**Returns:** `any`

### `getSuperClass`

**Signature:** `getSuperClass () → {function}`

获取父类声明(构造函数)，继承类时可以用来调用父类构造或函数

**Returns:** `function`

### `getTag`

**Signature:** `getTag () → {string}`

获取标示号，可通过[getDataByTag](ht.DataModel.md#getDataByTag)快速查找

**Returns:** `string`

### `getTall`

**Signature:** `getTall () → {number}`

获取图元在3D拓扑中的y轴长度

**Returns:** `number`

### `getTargetAgentEdges`

**Signature:** `getTargetAgentEdges () → { ht.List }`

获取图元代理的结束于该图元的连线

**Returns:** `[ht.List](ht.List.md)`

### `getTargetEdges`

**Signature:** `getTargetEdges () → { ht.List }`

获取跟图元关联的并结束于该图元的连线(不包括代理的连线)

**Returns:** `[ht.List](ht.List.md)`

### `getThickness`

**Signature:** `getThickness () → {number}`

获取3D拓扑中的线段厚度，小于0时可实现类似地板的填充效果

**Returns:** `number`

### `getToolTip`

**Signature:** `getToolTip () → {string}`

获取文字提示信息

**Returns:** `string`

### `getUIClass`

**Signature:** `getUIClass () → {function}`

获取拓扑组件上的UI类

**Returns:** `function`

### `getWidth`

**Signature:** `getWidth () → {number}`

获取图元在2D拓扑中的宽度，或在3D拓扑中x轴的长度

**Returns:** `number`

### `getX`

**Signature:** `getX () → {number}`

获取节点 x 坐标

**Returns:** `number`

### `getY`

**Signature:** `getY () → {number}`

获取节点 y 坐标

**Returns:** `number`

### `handleHostPropertyChange`

**Signature:** `handleHostPropertyChange (event) → {void}`

当吸附宿主对象属性发生变化时回调该函数，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any | 事件对象 |

**Returns:** `void`

### `hasAgentEdges`

**Signature:** `hasAgentEdges () → {boolean}`

判断当前图元上是否有代理连线

**Returns:** `boolean`

### `hasChildren`

**Signature:** `hasChildren () → {boolean}`

判断是否有孩子

**Returns:** `boolean`

### `hasInheritedSize`

**Signature:** `hasInheritedSize () → {boolean}`

判断当前图元上是否有继承大小

**Returns:** `boolean`

### `invalidate`

**Signature:** `invalidate () → {void}`

强制触发属性变化事件通知界面更新

**Returns:** `void`

### `invalidateView`

**Signature:** `invalidateView () → {void}`

无效视图

**Returns:** `void`

### `isAdjustChildrenToTop`

**Signature:** `isAdjustChildrenToTop () → {boolean}`

GraphView点击图元会自动sendToTop，该属性决定是否对子图元也进行sendToTop操作

**Returns:** `boolean`

### `isAnimationPaused`

**Signature:** `isAnimationPaused () → {boolean}`

是否动画正在被暂停播放中

**Returns:** `boolean`

### `isAnimationPlaying`

**Signature:** `isAnimationPlaying () → {boolean}`

是否动画正在播放中

**Returns:** `boolean`

### `isClosePath`

**Signature:** `isClosePath () → {boolean}`

是否闭合Shape

**Returns:** `boolean`

### `isDescendantOf`

**Signature:** `isDescendantOf (data) → {boolean}`

判断自身是否为指定data的子孙

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 要对比的数据元素 |

**Returns:** `boolean`

### `isEmpty`

**Signature:** `isEmpty () → {boolean}`

判断是否有孩子，同[hasChildren](ht.Data.md#hasChildren)

**Returns:** `boolean`

### `isHostOn`

**Signature:** `isHostOn (node) → {boolean}`

判断当前图元是否吸附到指定图元对象上

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `node` | [ht.Node](ht.Node.md) | 指定的图元 |

**Returns:** `boolean`

### `isInRect`

**Signature:** `isInRect (rect) → {boolean}`

判断节点是否在矩形区域内

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `rect` | [Rect](global.md#Rect) | 矩形区域 |

**Returns:** `boolean`

### `isLoopedHostOn`

**Signature:** `isLoopedHostOn (node) → {boolean}`

判断当前节点是否与传入节点互相吸附

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `node` | [ht.Node](ht.Node.md) |  |

**Returns:** `boolean`

### `isParentOf`

**Signature:** `isParentOf (data) → {boolean}`

判断自身是否为指定data的父亲

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 要对比的数据元素 |

**Returns:** `boolean`

### `isRelatedTo`

**Signature:** `isRelatedTo (data) → {boolean}`

判断自身与指定data是否有父子或子孙关系

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 要对比的数据元素 |

**Returns:** `boolean`

### `iv`

**Signature:** `iv () → {void}`

强制触发属性变化事件通知界面更新，[invalidate](ht.Data.md#invalidate)的缩写

**Returns:** `void`

### `layout`

**Signature:** `layout (host) → {void}`

执行布局

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `host` | [ht.Node](ht.Node.md) |  |

**Returns:** `void`

### `lookAt`

**Signature:** `lookAt (target, face) → {void}`

三维中，将节点指定面朝向目标位置旋转，可理解为节点本身看向这个位置，可以选择是哪个面看向目标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `target` | Array.<number> |  |
| `face` | string | <optional> |

**Returns:** `void`

### `lookAtDirection`

**Signature:** `lookAtDirection (vec, face) → {void}`

三维中，指定面节点看向某个方向

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `vec` | Array.<number> |  |
| `face` | string | <optional> |

**Returns:** `void`

### `lookAtX`

**Signature:** `lookAtX (target, face) → {void}`

三维中，绕着原朝向 a 跟目标朝向 b 的法线旋转 ab 夹角

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `target` | Array.<number> |  |
| `face` | string | <optional> |

**Returns:** `void`

### `onChildAdded`

**Signature:** `onChildAdded (child, index) → {void}`

添加孩子时的回调函数，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `child` | [ht.Data](ht.Data.md) | 新增加的孩子元素 |
| `index` | number | 索引 |

**Returns:** `void`

### `onChildRemoved`

**Signature:** `onChildRemoved (child, index) → {void}`

删除孩子时的回调函数，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `child` | [ht.Data](ht.Data.md) | 被删除的孩子元素 |
| `index` | number | 索引 |

**Returns:** `void`

### `onHostChanged`

**Signature:** `onHostChanged (oldHost, newHost) → {void}`

当吸附的宿主对象发生变化时回调该函数，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `oldHost` | [ht.Node](ht.Node.md) | 旧的宿主 |
| `newHost` | [ht.Node](ht.Node.md) | 新的宿主 |

**Returns:** `void`

### `onParentChanged`

**Signature:** `onParentChanged (oldParent, parent) → {void}`

改变父亲元素时的回调函数，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `oldParent` | [ht.Data](ht.Data.md) | 旧的父元素 |
| `parent` | [ht.Data](ht.Data.md) | 新的父元素 |

**Returns:** `void`

### `onPropertyChanged`

**Signature:** `onPropertyChanged (event) → {void}`

属性变化回调函数，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any | 属性变化事件 |

**Returns:** `void`

### `onStyleChanged`

**Signature:** `onStyleChanged (name, oldValue, newValue) → {void}`

样式属性变化时会回调该函数，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 样式名 |
| `oldValue` | any | 旧的样式值 |
| `newValue` | any | 新的样式值 |

**Returns:** `void`

### `p`

**Signature:** `p (x, y) → {any}`

获取或设置图元锚点位置所在坐标，有两个参数时相当于[setPosition](ht.Node.md#setPosition)，没有参数时相当于[getPosition](ht.Node.md#getPosition)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number
\|

[Point](global.md#Point) |  |
| `y` | number | <optional> |

**Returns:** `any`

### `p1`

**Signature:** `p () → { Point }`

相当于[getPosition](ht.Node.md#getPosition)

**Returns:** `[Point](global.md#Point)`

### `p3`

**Signature:** `p3 (x, y, z) → {void}`

获取或设置图元锚点位置在3D拓扑中的三维坐标，相当于[setPosition3d](ht.Node.md#setPosition3d)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number
\|

Array.<number> |  |
| `y` | number | <optional> |
| `z` | number | <optional> |

**Returns:** `void`

### `p31`

**Signature:** `p3 () → {Array.<number>}`

返回图元的三维坐标, 相当于[getPosition3d](ht.Node.md#getPosition3d)

**Returns:** `Array.<number>`

### `pauseAnimation`

**Signature:** `pauseAnimation () → {void}`

暂停当前正在播放的动画

**Returns:** `void`

### `playAnimation`

**Signature:** `playAnimation (animationName, speed, start, loop) → {boolean}`

播放一个动画

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `animationName` | string | 动画名称 |
| `speed` | number | 浮点类型，播放动画的速度，可以是0，表示静止的动画,也可以可以是负数，表示反向播放 |
| `start` | number | 浮点类型，默认 0，动画的起始位置，可以是从中间开始播放动画 |
| `loop` | string | 循环模式，可以是 once / repeat / pingpong，默认 repeat |

**Returns:** `boolean`

### `r3`

**Signature:** `r3 (rotationX, rotationY, rotationZ) → {void}`

获取或设置图元在3D拓扑中的三维旋转角度，相当于[setRotation3d](ht.Node.md#setRotation3d)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `rotationX` | number
\|

Array.<number> |  |
| `rotationY` | number | <optional> |
| `rotationZ` | number | <optional> |

**Returns:** `void`

### `r31`

**Signature:** `r3 () → {Array.<number>}`

获取图元在3D拓扑中的三维旋转角度，相当于[getRotation3d](ht.Node.md#getRotation3d)

**Returns:** `Array.<number>`

### `removeChild`

**Signature:** `removeChild (child) → {void}`

删除指定孩子元素，内部会自动调用孩子元素的setParent

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `child` | [ht.Data](ht.Data.md) | 要删除的孩子元素 |

**Returns:** `void`

### `removeFromDataModel`

**Signature:** `removeFromDataModel () → {void}`

从数据模型中移出

**Returns:** `void`

### `removePointAt`

**Signature:** `removePointAt (index) → {void}`

根据索引删除点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `index` | number | 索引 |

**Returns:** `void`

### `removeStyleIcon`

**Signature:** `removeStyleIcon (name) → {void}`

删除icon

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 要删除的icon名 |

**Returns:** `void`

### `resumeAnimation`

**Signature:** `resumeAnimation () → {void}`

继续播放被暂停的动画

**Returns:** `void`

### `rotateAroundAxis`

**Signature:** `rotateAroundAxis (axis, radian) → {void}`

相对 node 自身的坐标轴,以一个归一化的向量为轴，进行旋转

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `axis` | [ht.Math.Vector3](ht.Math.Vector3.md) | 旋转轴 |
| `radian` | number | 旋转弧度 |

**Returns:** `void`

### `rotateAroundWorldAxis`

**Signature:** `rotateAroundWorldAxis (axis, radian) → {void}`

相对世界的坐标轴,以一个归一化的向量为轴，进行旋转

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `axis` | [ht.Math.Vector3](ht.Math.Vector3.md) | 旋转轴 |
| `radian` | number | 旋转弧度 |

**Returns:** `void`

### `rotateAt`

**Signature:** `rotateAt (x, y, angle) → {void}`

以指定的坐标为中心旋转图元

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number | 指定x坐标 |
| `y` | number | 指定y坐标 |
| `angle` | number | 旋转角度(弧度制) |

**Returns:** `void`

### `s`

**Signature:** `s (name, value) → { ht.Data }`

获取或设置样式，仅有一个参数时相当于[getStyle](ht.Data.md#getStyle)，有两个参数时相当于[setStyle](ht.Data.md#setStyle)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 样式名 |
| `value` | any | 样式值 |

**Returns:** `[ht.Data](ht.Data.md)`

### `s1`

**Signature:** `s (name) → {T}`

获取style属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | any | 样式名 |

**Returns:** `T`

### `s2`

**Signature:** `s (styleObj) → { ht.Data }`

设置样式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `styleObj` | any |  |

**Returns:** `[ht.Data](ht.Data.md)`

### `s3`

**Signature:** `s3 (width, tall, height) → {void}`

获取或设置图元在3D拓扑中的尺寸，相当于[setSize3d](ht.Node.md#setSize3d)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number
\|

Array.<number> |  |
| `tall` | number | <optional> |
| `height` | number | <optional> |

**Returns:** `void`

### `s31`

**Signature:** `s3 () → {Array.<number>}`

获取或设置图元在3D拓扑中的尺寸，相当于[getSize3d](ht.Node.md#getSize3d)

**Returns:** `Array.<number>`

### `setAdjustChildrenToTop`

**Signature:** `setAdjustChildrenToTop (adjustToTop) → {void}`

GraphView点击图元会自动sendToTop，该属性决定是否对子图元也进行sendToTop操作

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `adjustToTop` | boolean | 是否将children自动sendToTop |

**Returns:** `void`

### `setAnchor`

**Signature:** `setAnchor (x, y, rectStable) → {void}`

设置节点锚点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number
\|

Array.<number>
\|

[Point](global.md#Point) |  |
| `y` | number
\|

boolean | <optional> |
| `rectStable` | boolean | <optional> |

**Returns:** `void`

### `setAnchor3d`

**Signature:** `setAnchor3d (x, y, z, rectStable) → {boolean}`

设置节点3d锚点属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number |  |
| `y` | number |  |
| `z` | number |  |
| `rectStable` | boolean | <optional> |

**Returns:** `boolean`

### `setAnchor3d1`

**Signature:** `setAnchor3d (p3, rectStable) → {boolean}`

设置节点3d锚点属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `p3` | Array.<number> |  |
| `rectStable` | boolean | <optional> |

**Returns:** `boolean`

### `setAnchor3d2`

**Signature:** `setAnchor3d (p3, rectStable) → {boolean}`

设置节点3d锚点属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `p3` | Object |  |
| `rectStable` | boolean | <optional> |

**Returns:** `boolean`

### `setAnchor3d3`

**Signature:** `setAnchor3d (x, y, z, rectStable) → {boolean}`

设置节点3d锚点属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number |  |
| `y` | number |  |
| `z` | number |  |
| `rectStable` | boolean | <optional> |

**Returns:** `boolean`

### `setAnchorElevation`

**Signature:** `setAnchorElevation (anchorElevation) → {void}`

设置三维中高度锚点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `anchorElevation` | number |  |

**Returns:** `void`

### `setAnchorX`

**Signature:** `setAnchorX (anchorX) → {void}`

设置横向锚点a

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `anchorX` | number |  |

**Returns:** `void`

### `setAnchorY`

**Signature:** `setAnchorY (anchorY) → {void}`

设置纵向锚点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `anchorY` | number |  |

**Returns:** `void`

### `setAnimation`

**Signature:** `setAnimation (config) → {void}`

设置节点动画属性，当属性为 null 时为清除动画

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `config` | object | 动画配置 |

**Returns:** `void`

### `setAttr`

**Signature:** `setAttr (name, value) → {void}`

设置attr属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 属性名 |
| `value` | any | 属性值 |

**Returns:** `void`

### `setAttrObject`

**Signature:** `setAttrObject (attrObject) → {void}`

设置attr属性对象，该属性默认为空，用于存储用户业务信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `attrObject` | any | attr属性对象 |

**Returns:** `void`

### `setClosePath`

**Signature:** `setClosePath (v) → {void}`

设置是否闭合Shape

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setDataBindings`

**Signature:** `setDataBindings (dataBindings) → {void}`

设置数据绑定

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `dataBindings` | any | 数据绑定对象 |

**Returns:** `void`

### `setDisplayName`

**Signature:** `setDisplayName (displayName) → {void}`

设置显示名称，常作为Column和Property的列头和属性名称显示

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `displayName` | string | 显示名称 |

**Returns:** `void`

### `setElevation`

**Signature:** `setElevation (elevation) → {void}`

设置图元中心在3D坐标系中的y坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `elevation` | number | y轴方向的坐标值 |

**Returns:** `void`

### `setEuler`

**Signature:** `setEuler (euler) → {void}`

设置欧拉旋转角

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `euler` | [ht.Math.Euler](ht.Math.Euler.md) |  |

**Returns:** `void`

### `setHeight`

**Signature:** `setHeight (height) → {void}`

设置图元在2D拓扑中的高度，或3D拓扑中的z轴长度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 2D拓扑中的高度，或3D拓扑中的z轴长度 |

**Returns:** `void`

### `setHeightForce`

**Signature:** `setHeightForce (height) → {void}`

设置图元在2D拓扑中的高度，或3D拓扑中的z轴长度, 当值小于 0.00001 时用到

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number |  |

**Returns:** `void`

### `setHost`

**Signature:** `setHost (data) → {void}`

设置宿主图元，当图元吸附上宿主图元时，宿主移动或旋转时会带动所有吸附者

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 宿主图元 |

**Returns:** `void`

### `setIcon`

**Signature:** `setIcon (icon) → {void}`

设置小图标名称，常作为TreeView和ListView等组件上的节点小图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标名或矢量 |

**Returns:** `void`

### `setId`

**Signature:** `setId (id) → {void}`

设置唯一编号，如果手工设置，一定要确保在data加入到DataModel之前设置并且唯一不重复

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string
\|

number | 唯一编号 |

**Returns:** `void`

### `setImage`

**Signature:** `setImage (image) → {void}`

设置拓扑上展现的图片信息，在GraphView拓扑图中图片一般以position为中心绘制

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `image` | any | 注册的图片名或url或矢量对象 |

**Returns:** `void`

### `setLayer`

**Signature:** `setLayer (layer) → {void}`

设置数据元素在GraphView组件中的图层位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `layer` | string
\|

number | <optional> |

**Returns:** `void`

### `setLocalEuler`

**Signature:** `setLocalEuler (k) → {void}`

设置节点的局部旋转

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `k` | [ht.Math.Euler](ht.Math.Euler.md) | 欧拉角 |

**Returns:** `void`

### `setLocalQuaternion`

**Signature:** `setLocalQuaternion (quaternion) → {void}`

设置全局坐标的四元素数据

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `quaternion` | [ht.Math.Quaternion](ht.Math.Quaternion.md) |  |

**Returns:** `void`

### `setMaterial`

**Signature:** `setMaterial (name, material) → {void}`

注册材质，请参考材质手册

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 材质名 |
| `material` | any |  |

**Returns:** `void`

### `setName`

**Signature:** `setName (name) → {void}`

设置数据元素名称

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 数据元素名称 |

**Returns:** `void`

### `setParent`

**Signature:** `setParent (parent) → {void}`

设置父元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `parent` | [ht.Data](ht.Data.md) | 父元素 |

**Returns:** `void`

### `setPoint`

**Signature:** `setPoint (index, point) → {void}`

修改索引指向的点坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `index` | number | 索引 |
| `point` | [Point](global.md#Point) | 新坐标点 |

**Returns:** `void`

### `setPoints`

**Signature:** `setPoints (points) → {void}`

设置Shape的点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `points` | Array.<[Point](global.md#Point)>
\|

[ht.List](ht.List.md) |  |

**Returns:** `void`

### `setPoints3d`

**Signature:** `setPoints3d (points) → {void}`

3D 上设置Shape的点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `points` | Array.<any>
\|

[ht.List](ht.List.md) |  |

**Returns:** `void`

### `setPosition`

**Signature:** `setPosition (x, y) → {void}`

设置图元锚点位置所在坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number
\|

[Point](global.md#Point) | <optional> |
| `y` | number | <optional> |

**Returns:** `void`

### `setPosition3d`

**Signature:** `setPosition3d (x, y, z) → {void}`

设置图元锚点位置在3D拓扑中的三维坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number | x坐标 |
| `y` | number | y坐标 |
| `z` | number | z坐标 |

**Returns:** `void`

### `setQuaternion`

**Signature:** `setQuaternion (quaternion) → { ht.Node }`

设置四元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `quaternion` | [ht.Math.Quaternion](ht.Math.Quaternion.md) |  |

**Returns:** `[ht.Node](ht.Node.md)`

### `setRect`

**Signature:** `setRect (x, y, width, height) → {void}`

设置图元矩形区域

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number
\|

[Rect](global.md#Rect) |  |
| `y` | number | <optional> |
| `width` | number | <optional> |
| `height` | number | <optional> |

**Returns:** `void`

### `setRenderLayer`

**Signature:** `setRenderLayer (layerName) → {void}`

设置节点的三维渲染层级，配合 ht.Default 中的 getRenderLayerInfo 和 setRenderLayerInfo 使用

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `layerName` | string
\|

number |  |

**Returns:** `void`

### `setRotation`

**Signature:** `setRotation (rotation) → {void}`

设置图元的旋转角度，围绕中心点顺时针旋转

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `rotation` | number | 旋转角度(弧度制) |

**Returns:** `void`

### `setRotation3d`

**Signature:** `setRotation3d (rotationX, rotationY, rotationZ) → {void}`

设置图元在3D拓扑中的三维旋转角度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `rotationX` | number
\|

Array.<number> |  |
| `rotationY` | number | <optional> |
| `rotationZ` | number | <optional> |

**Returns:** `void`

### `setRotationMode`

**Signature:** `setRotationMode (rotationMode) → {void}`

设置三维旋转模式

图元在3D拓扑中旋转时，先沿x轴旋转，再沿y轴旋转和先沿y轴旋转，再沿x轴旋转最后的结果是不一样的

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `rotationMode` | string | 旋转模式，可选值如下：

xyz:先进行x轴旋转，再进行y轴旋转，最后进行z轴旋转
xzy:先进行x轴旋转，再进行z轴旋转，最后进行y轴旋转
yxz:先进行y轴旋转，再进行x轴旋转，最后进行z轴旋转
yzx:先进行y轴旋转，再进行z轴旋转，最后进行x轴旋转
zxy:先进行z轴旋转，再进行x轴旋转，最后进行y轴旋转
zyx:先进行z轴旋转，再进行y轴旋转，最后进行x轴旋转 |

**Returns:** `void`

### `setRotationX`

**Signature:** `setRotationX (rotationX) → {void}`

设置图元在3D拓扑中沿x轴的旋转角度(弧度制)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `rotationX` | number | 旋转角度(弧度制) |

**Returns:** `void`

### `setRotationY`

**Signature:** `setRotationY (rotationY) → {void}`

设置图元在3D拓扑中沿y轴的旋转角度(弧度制)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `rotationY` | number | 旋转角度(弧度制) |

**Returns:** `void`

### `setRotationZ`

**Signature:** `setRotationZ (rotationZ) → {void}`

设置图元在3D拓扑中沿z轴的旋转角度(弧度制)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `rotationZ` | number | 旋转角度(弧度制) |

**Returns:** `void`

### `setScale`

**Signature:** `setScale (x, y) → {void}`

设置节点缩放属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number
\|

[Point](global.md#Point) |  |
| `y` | number | <optional> |

**Returns:** `void`

### `setScale3d`

**Signature:** `setScale3d (x, y, z) → {void}`

设置节点3d缩放属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number
\|

Array.<number> |  |
| `y` | number | <optional> |
| `z` | number | <optional> |

**Returns:** `void`

### `setScaleTall`

**Signature:** `setScaleTall (scaleTall) → {void}`

设置三维中高度缩放

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `scaleTall` | number |  |

**Returns:** `void`

### `setScaleX`

**Signature:** `setScaleX (scaleX) → {void}`

设置横向缩放

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `scaleX` | number |  |

**Returns:** `void`

### `setScaleY`

**Signature:** `setScaleY (scaleY) → {void}`

设置纵向缩放

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `scaleY` | number | 纵向缩放值 |

**Returns:** `void`

### `setSegments`

**Signature:** `setSegments (segments) → {void}`

设置Shape的线段类型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `segments` | Array.<number>
\|

[ht.List](ht.List.md) |  |

**Returns:** `void`

### `setSize`

**Signature:** `setSize (width, height) → {void}`

设置图元在2D拓扑中的尺寸(宽高)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number
\|

[Size2d](global.md#Size2d) |  |
| `height` | number | <optional> |

**Returns:** `void`

### `setSize3d`

**Signature:** `setSize3d (width, tall, height) → {void}`

设置图元在3D拓扑中的尺寸

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | x轴方向的长度 |
| `tall` | number | y轴方向的长度 |
| `height` | number | z轴方向的长度 |

**Returns:** `void`

### `setStyle`

**Signature:** `setStyle (name, value) → {void}`

设置样式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 样式名 |
| `value` | any | 样式值 |

**Returns:** `void`

### `setStyleMap`

**Signature:** `setStyleMap (styleMap) → {void}`

设置节点样式对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `styleMap` | any |  |

**Returns:** `void`

### `setTag`

**Signature:** `setTag (tag) → {void}`

设置标示号，可通过[getDataByTag](ht.DataModel.md#getDataByTag)快速查找

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `tag` | string | 标示号 |

**Returns:** `void`

### `setTall`

**Signature:** `setTall (tall) → {void}`

设置图元在3D拓扑中的y轴方向的长度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `tall` | number | y轴方向的长度 |

**Returns:** `void`

### `setThickness`

**Signature:** `setThickness (thickness) → {void}`

设置3D拓扑中的线段厚度，小于0时可实现类似地板的填充效果

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `thickness` | number |  |

**Returns:** `void`

### `setToolTip`

**Signature:** `setToolTip (toolTip) → {void}`

设置文字提示信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `toolTip` | string | 文字提示 |

**Returns:** `void`

### `setWidth`

**Signature:** `setWidth (width) → {void}`

设置图元在3D拓扑中的x轴方向的长度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | x轴方向的长度 |

**Returns:** `void`

### `setWidthForce`

**Signature:** `setWidthForce (width) → {void}`

设置图元2D拓扑中的宽度，或3D拓扑中的z轴长度, 当值小于 0.00001 时用到

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number |  |

**Returns:** `void`

### `setX`

**Signature:** `setX (x) → {void}`

设置节点 x 坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number | 节点的 x 坐标 |

**Returns:** `void`

### `setY`

**Signature:** `setY (y) → {void}`

设置节点 y 坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `y` | number | 节点的 y 坐标 |

**Returns:** `void`

### `shiftPoints`

**Signature:** `shiftPoints (x, y, e) → {void}`

偏移所有点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number | <optional> |
| `y` | number | <optional> |
| `e` | number | <optional> |

**Returns:** `void`

### `shiftPointsElevation`

**Signature:** `shiftPointsElevation (e) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | number | 高度，三维中对应 y 轴 |

**Returns:** `void`

### `size`

**Signature:** `size () → {number}`

获取孩子元素总数

**Returns:** `number`

### `stopAnimation`

**Signature:** `stopAnimation () → {void}`

停止当前正在播放的动画

**Returns:** `void`

### `t3`

**Signature:** `t3 (tx, ty, tz) → {void}`

在当前坐标的基础上增加x、y、z三个方向的平移值，[translate3d](ht.Node.md#translate3d)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `tx` | number | x轴方向的平移值 |
| `ty` | number | y轴方向的平移值 |
| `tz` | number | z轴方向的平移值 |

**Returns:** `void`

### `testRenderLayer`

**Signature:** `testRenderLayer (layerName) → {boolean}`

测试对应的渲染层级名是否被注册

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `layerName` | string | 渲染层级 |

**Returns:** `boolean`

### `toChildren`

**Signature:** `toChildren (matchFunc, scope) → { ht.List }`

以matchFunc为过滤函数构建新的孩子元素集合

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `matchFunc` | function | <optional> |
| `scope` | any | <optional> |

**Returns:** `[ht.List](ht.List.md)`

### `toGlobal`

**Signature:** `toGlobal (point) → { Point }`

将矢量本地坐标转换为图纸全局坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `point` | [Point](global.md#Point) |  |

**Returns:** `[Point](global.md#Point)`

### `toLabel`

**Signature:** `toLabel () → {string}`

返回值作为TreeView和GraphView等组件上的图元文字标签，默认返回displayName||name信息

**Returns:** `string`

### `toLocal`

**Signature:** `toLocal (point) → { Point }`

将全局坐标转换为本地矢量坐标，得到结果需再加上 anchor * size

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `point` | [Point](global.md#Point) |  |

**Returns:** `[Point](global.md#Point)`

### `toPoints`

**Signature:** `toPoints () → { ht.List }`

构建一个新的Shape点集合并返回

**Returns:** `[ht.List](ht.List.md)`

### `toSegments`

**Signature:** `toSegments () → { ht.List }`

构建一个新的线段类型集合并返回

**Returns:** `[ht.List](ht.List.md)`

### `toString`

**Signature:** `toString () → {string}`

重写 js 默认的 toString, 优先返回 displayName|name，再者是 tag，如果displayName|name|tag都没有值，则返回 ID

**Returns:** `string`

### `translate`

**Signature:** `translate (tx, ty) → {void}`

在当前坐标的基础上增加x、y两个方向的平移值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `tx` | number | x轴方向的平移值 |
| `ty` | number | y轴方向的平移值 |

**Returns:** `void`

### `translate3d`

**Signature:** `translate3d (tx, ty, tz) → {void}`

在当前坐标的基础上增加x、y、z三个方向的平移值，[t3](ht.Node.md#t3)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `tx` | number | x轴方向的平移值 |
| `ty` | number | y轴方向的平移值 |
| `tz` | number | z轴方向的平移值 |

**Returns:** `void`

### `translate3dBy`

**Signature:** `translate3dBy (direction, distance) → {void}`

相对 node 自身的坐标轴，以一个归一化的向量为方向，进行平移

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `direction` | Array.<number> | 方向向量 |
| `distance` | number | 平移距离 |

**Returns:** `void`

### `translateBack`

**Signature:** `translateBack (distance) → {void}`

沿向量[0, 0, -1]平移

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `distance` | number | 平移距离 |

**Returns:** `void`

### `translateBottom`

**Signature:** `translateBottom (distance) → {void}`

沿向量[0, -1, 0]平移

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `distance` | number | 平移距离 |

**Returns:** `void`

### `translateFront`

**Signature:** `translateFront (distance) → {void}`

沿向量[0, 0, 1]平移

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `distance` | number | 平移距离 |

**Returns:** `void`

### `translateLeft`

**Signature:** `translateLeft (distance) → {void}`

沿向量[-1, 0, 0]平移

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `distance` | number | 平移距离 |

**Returns:** `void`

### `translateRight`

**Signature:** `translateRight (distance) → {void}`

沿向量[1, 0, 0]平移

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `distance` | number | 平移距离 |

**Returns:** `void`

### `translateTop`

**Signature:** `translateTop (distance) → {void}`

沿向量[0, 1, 0]平移

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `distance` | number | 平移距离 |

**Returns:** `void`

### `updateAttach`

**Signature:** `updateAttach () → {void}`

更新吸附于此节点的节点

**Returns:** `void`

### `updateLayoutParameters`

**Signature:** `updateLayoutParameters (host, params) → {void}`

更新布局参数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `host` | [ht.Node](ht.Node.md) | 宿主图元 |
| `params` | any |  |

**Returns:** `void`
