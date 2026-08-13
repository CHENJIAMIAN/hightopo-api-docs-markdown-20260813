# ht.graph3d.Graph3dView(dataModel, attributes)

- URL: https://www.hightopo.com/guide/doc/ht.graph3d.Graph3dView.html
- Version: v8.1.5
- Kind: api

## Members

### `_debugDiv`

**Signature:** `_debugDiv :any`

### `onCesiumLoaded`

**Signature:** `onCesiumLoaded :Object`

### `shadowMap`

**Signature:** `shadowMap :any`

阴影信息

## Methods

### `_setCanvasSafe`

**Signature:** `_setCanvasSafe (gl, canvas, width, height, devicePixelRatio) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gl` | WebGL2RenderingContext |  |
| `canvas` | HTMLCanvasElement |  |
| `width` | number |  |
| `height` | number |  |
| `devicePixelRatio` | number |  |

**Returns:** `void`

### `acquireProgram`

**Signature:** `acquireProgram () → {void}`

**Returns:** `void`

### `addCamera`

**Signature:** `addCamera (camera) → {void}`

添加摄像头

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `camera` | any |  |

**Returns:** `void`

### `addInteractorListener`

**Signature:** `addInteractorListener (listener, scope, ahead) → {void}`

增加交互事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `addPropertyChangeListener`

**Signature:** `addPropertyChangeListener (listener, scope, ahead) → {void}`

增加自身属性变化事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `addToDOM`

**Signature:** `addToDOM (parentNode) → {void}`

将组件加入到指定的 DOM 元素底下，不指定则加入到 document.body 下

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `parentNode` | HTMLDivElement | <optional> |

**Returns:** `void`

### `addViewListener`

**Signature:** `addViewListener (listener, scope, ahead) → {void}`

监听视图事件，如布局、刷新等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `autoAdjustPipeFlowsWidth`

**Signature:** `autoAdjustPipeFlowsWidth (bool) → {void}`

更新飞线宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `bool` | Boolean |  |

**Returns:** `void`

### `bindEnvMap`

**Signature:** `bindEnvMap (gl) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gl` | WebGLRenderingContext |  |

**Returns:** `void`

### `checkDoubleClickOnNote`

**Signature:** `checkDoubleClickOnNote (event, data, part) → {boolean}`

检测事件是否在 note 位置上

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | MouseEvent
\|

TouchEvent | 鼠标事件 |
| `data` | [ht.Data](ht.Data.md) | 节点 |
| `part` | string |  |

**Returns:** `boolean`

### `checkDoubleClickOnRotation`

**Signature:** `checkDoubleClickOnRotation (event, data, part) → {boolean}`

检测事件是否旋转

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | MouseEvent
\|

TouchEvent | 鼠标事件 |
| `data` | [ht.Data](ht.Data.md) | 节点 |
| `part` | string |  |

**Returns:** `boolean`

### `countFrame`

**Signature:** `countFrame () → {number}`

统计帧率

**Returns:** `number`

### `createData3DTexture`

**Signature:** `createData3DTexture (textureInfo, texture) → {WebGLTexture}`

创建纹理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `textureInfo` | [textureInfo](global.md#textureInfo) |  |
| `texture` | WebGLTexture | <optional> |

**Returns:** `WebGLTexture`

### `createTexture`

**Signature:** `createTexture (textureInfo) → {any}`

创建 gl texture

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `textureInfo` | [textureInfo](global.md#textureInfo) |  |

**Returns:** `any`

### `deleteTexture`

**Signature:** `deleteTexture (name) → {void}`

删除指定贴图

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |

**Returns:** `void`

### `deserialize`

**Signature:** `deserialize (url, params) → {void}`

反序列化

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `url` | any |  |
| `params` | [deserializeParams](global.md#deserializeParams)
\|

[deserializeFinishFunc](global.md#deserializeFinishFunc) | <optional> |

**Returns:** `void`

### `disableOIT`

**Signature:** `disableOIT () → {boolean}`

禁用 OIT

**Returns:** `boolean`

### `disableShaderCompileParallel`

**Signature:** `disableShaderCompileParallel () → {void}`

禁止 Shader 并行编译

**Returns:** `void`

### `disableShadow`

**Signature:** `disableShadow () → {void}`

关闭阴影功能

**Returns:** `void`

### `disableToolTip`

**Signature:** `disableToolTip () → {void}`

关闭ToolTip功能

**Returns:** `void`

### `dispose`

**Signature:** `dispose (immediately) → {void}`

销毁场景

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `immediately` | boolean | <optional> |

**Returns:** `void`

### `disposeAllPrograms`

**Signature:** `disposeAllPrograms () → {void}`

销毁所有程序

**Returns:** `void`

### `dm`

**Signature:** `dm () → { ht.DataModel }`

获取getDataModel的缩写

**Returns:** `[ht.DataModel](ht.DataModel.md)`

### `dm1`

**Signature:** `dm (dataModel) → {void}`

设置数据模型 getDataModel的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `dataModel` | [ht.DataModel](ht.DataModel.md) |  |

**Returns:** `void`

### `drawImmediately`

**Signature:** `drawImmediately (glFrame) → {void}`

默认 g3d 捕获到 invalidate 后会统一聚合到下一帧做绘制，特殊情况下应用需要马上绘制则可以使用该方法驱动, glFrame 不传入则使用当前主画布进行绘制。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `glFrame` | any | <optional> |

**Returns:** `void`

### `drawReflectors`

**Signature:** `drawReflectors (gl) → {void}`

绘制反射

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gl` | any | 画笔对象 |

**Returns:** `void`

### `drawSky`

**Signature:** `drawSky (gl, prg, pickColorMap) → {void}`

绘制天空

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gl` | any | 画笔对象 |
| `prg` | any | WebGLProgram |
| `pickColorMap` | any | 选择颜色映射 |

**Returns:** `void`

### `enableOIT`

**Signature:** `enableOIT () → {boolean}`

开启 OIT

**Returns:** `boolean`

### `enablePostProcessing`

**Signature:** `enablePostProcessing (keys, enable) → {void}`

开启或关闭后处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `keys` | string | 关键词 Bloom \| Blur \| Dof \| HueSaturation，多个可以用英文逗号分割 |
| `enable` | boolean | 是否开启 |

**Returns:** `void`

### `enableShaderCompileParallel`

**Signature:** `enableShaderCompileParallel () → {void}`

允许 Shader 并行编译

**Returns:** `void`

### `enableShadow`

**Signature:** `enableShadow (shadow) → {void}`

开启阴影功能，可传入阴影的参数对象，也可以不传

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `shadow` | any | <optional> |

**Returns:** `void`

### `enableToolTip`

**Signature:** `enableToolTip () → {void}`

启用ToolTip

**Returns:** `void`

### `exportScreenshot`

**Signature:** `exportScreenshot (width, height) → {void}`

导出当前屏幕截图到指定分辨率的 PNG 文件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | <optional> |
| `height` | number | <optional> |

**Returns:** `void`

### `fi`

**Signature:** `fi (event) → {void}`

派发交互器事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any |  |

**Returns:** `void`

### `fireInteractorEvent`

**Signature:** `fireInteractorEvent (event) → {void}`

派发交互器事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any |  |

**Returns:** `void`

### `firePropertyChange`

**Signature:** `firePropertyChange (property, oldValue, newValue, equalFunc, params) → {void}`

派发属性变化事件，可使用fp的简写方式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string |  |
| `oldValue` | any |  |
| `newValue` | any |  |
| `equalFunc` | function | <optional> |
| `params` | any | <optional> |

**Returns:** `void`

### `fireViewEvent`

**Signature:** `fireViewEvent (event) → {void}`

派发视图事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any |  |

**Returns:** `void`

### `flyTo`

**Signature:** `flyTo (target, options) → {any}`

相机看向具体的节点或者节点列表

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `target` | [ht.Data](ht.Data.md)
\|

Array.<[ht.Data](ht.Data.md)> | <optional> |
| `options` | [FlyToOption](global.md#FlyToOption) | <optional> |

**Returns:** `any`

### `fp`

**Signature:** `fp (property, oldValue, newValue, equalFunc, params) → {void}`

派发属性变化事件，firePropertyChange 方法的简写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string |  |
| `oldValue` | any |  |
| `newValue` | any |  |
| `equalFunc` | function | <optional> |
| `params` | any | <optional> |

**Returns:** `void`

### `getAspect`

**Signature:** `getAspect () → {number}`

获取截头锥体的宽高比

**Returns:** `number`

### `getAxisXColor`

**Signature:** `getAxisXColor () → {string}`

获取x轴线颜色

**Returns:** `string`

### `getAxisYColor`

**Signature:** `getAxisYColor () → {string}`

获取y轴线颜色

**Returns:** `string`

### `getAxisZColor`

**Signature:** `getAxisZColor () → {string}`

获取z轴线颜色

**Returns:** `string`

### `getBatchInfo`

**Signature:** `getBatchInfo (batchName) → {any}`

根据批量名称获取批量信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `batchName` | string | 批量名称 |

**Returns:** `any`

### `getBatchInfoMap`

**Signature:** `getBatchInfoMap () → {any}`

获取批量信息对象

**Returns:** `any`

### `getBodyColor`

**Signature:** `getBodyColor (data) → {string}`

获得节点染色值，默认返回 style 中的 body.color 属性，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 节点 |

**Returns:** `string`

### `getBoundaries`

**Signature:** `getBoundaries () → {Array.<Array.<number>>}`

获取碰撞边界

**Returns:** `Array.<Array.<number>>`

### `getBoundingBox`

**Signature:** `getBoundingBox (nodeList) → {any}`

获得传入节点的包围盒，若无传入节点则返回当前选中的节点的

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `nodeList` | [ht.Node](ht.Node.md)
\|

Array.<[ht.Node](ht.Node.md)> | <optional> |

**Returns:** `any`

### `getBrightness`

**Signature:** `getBrightness (data) → {number}`

获取图元最终亮度，默认为1,大于1变亮，小于1变暗

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `number`

### `getCamera`

**Signature:** `getCamera (camera) → { ht.Camera }`

获取摄像头

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `camera` | [ht.Camera](ht.Camera.md) | <optional> |

**Returns:** `[ht.Camera](ht.Camera.md)`

### `getCanvas`

**Signature:** `getCanvas () → {HTMLCanvasElement}`

获取渲染的画布

**Returns:** `HTMLCanvasElement`

### `getCenter`

**Signature:** `getCenter () → {Array.<number>}`

获取拓扑中心点

**Returns:** `Array.<number>`

### `getCenterCoord`

**Signature:** `getCenterCoord () → {any}`

获取屏幕中心点经纬度

**Returns:** `any`

### `getCenterInfo`

**Signature:** `getCenterInfo () → {any}`

获取场景中心信息，返回信息如 { length, width, height }

**Returns:** `any`

### `getClass`

**Signature:** `getClass () → {function}`

获取类声明(构造函数)

**Returns:** `function`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类全名，继承Data并希望序列化时应该重写此方法返回子类的类名字符串

**Returns:** `string`

### `getCoreInteractor`

**Signature:** `getCoreInteractor () → {any}`

**Returns:** `any`

### `getCurrentShadowBounding`

**Signature:** `getCurrentShadowBounding () → {Array.<number>}`

获取当前的阴影区域，默认是 [1.4, 0, 0, 443.40500673763256]

**Returns:** `Array.<number>`

### `getCurrentSubGraph`

**Signature:** `getCurrentSubGraph () → { ht.SubGraph }`

获取当前子网

**Returns:** `[ht.SubGraph](ht.SubGraph.md)`

### `getData3dUI`

**Signature:** `getData3dUI (data) → {any}`

获得节点三维绘制信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 节点 |

**Returns:** `any`

### `getDataAt`

**Signature:** `getDataAt (pointOrEvent) → { ht.Data }`

传入逻辑坐标点或者交互event事件参数，返回当前点下的图元

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pointOrEvent` | MouseEvent
\|

TouchEvent
\|

[Point](global.md#Point)
\|

[Point3d](global.md#Point3d) | 逻辑坐标点或交互事件对象(如鼠标事件对象) |

**Returns:** `[ht.Data](ht.Data.md)`

### `getDataHighlightMode`

**Signature:** `getDataHighlightMode (data) → {string|boolean}`

返回节点是否在高亮状态下，四种状态 true(是)、false(否)、selected(选中)、hover(移入)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 节点 |

**Returns:** `string`

### `getDataInfoAt`

**Signature:** `getDataInfoAt (pointOrEvent) → {any}`

传入逻辑坐标点或者交互event事件参数，返回当前点下的图元及part信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pointOrEvent` | MouseEvent
\|

TouchEvent
\|

[Point3d](global.md#Point3d) | 逻辑坐标点或交互事件对象(如鼠标事件对象) |

**Returns:** `any`

### `getDataModel`

**Signature:** `getDataModel () → { ht.DataModel }`

获取绑定的数据模型

**Returns:** `[ht.DataModel](ht.DataModel.md)`

### `getDatasInRect`

**Signature:** `getDatasInRect (rect) → { ht.List }`

获取矩形区域内的图元

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `rect` | [Rect](global.md#Rect) | 逻辑坐标区域 |

**Returns:** `[ht.List](ht.List.md)`

### `getDebugTip`

**Signature:** `getDebugTip () → {string}`

获取调试信息

**Returns:** `string`

### `getDevicePixelRatio`

**Signature:** `getDevicePixelRatio () → {number}`

获取设备像素比

**Returns:** `number`

### `getDisabledDiv`

**Signature:** `getDisabledDiv () → {HTMLElement}`

返回禁用遮罩层 div

**Returns:** `HTMLElement`

### `getEditableFunc`

**Signature:** `getEditableFunc () → {function}`

获取编辑过滤器函数

**Returns:** `function`

### `getEditInteractor`

**Signature:** `getEditInteractor () → { ht.graph3d.EditInteractor }`

获取编辑交互器

**Returns:** `[ht.graph3d.EditInteractor](ht.graph3d.EditInteractor.md)`

### `getEditSizeColor`

**Signature:** `getEditSizeColor () → {string}`

获取大小编辑控制条的颜色

**Returns:** `string`

### `getEnvmap`

**Signature:** `getEnvmap () → {string}`

获取环境光贴图

**Returns:** `string`

### `getEnvmapType`

**Signature:** `getEnvmapType () → {string}`

获取环境光模式。两种模式：new|legacy

**Returns:** `string`

### `getEye`

**Signature:** `getEye () → {Array.<number>}`

获取眼睛（或Camera）所在位置，默认值为[0, 300, 1000]

**Returns:** `Array.<number>`

### `getFaceBlend`

**Signature:** `getFaceBlend (data, face) → {string}`

获取节点指定面的染色值，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `face` | string |  |

**Returns:** `string`

### `getFaceBlendImage`

**Signature:** `getFaceBlendImage (data, face) → {string}`

获取节点指定面的染色图贴，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 节点 |
| `face` | string | 面 |

**Returns:** `string`

### `getFaceColor`

**Signature:** `getFaceColor (data, face) → {string}`

获取节点指定面的颜色，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `face` | string |  |

**Returns:** `string`

### `getFaceDiscardSelectable`

**Signature:** `getFaceDiscardSelectable (data, face) → {boolean}`

获取节点指定面被剔除后是否可选中，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `face` | string |  |

**Returns:** `boolean`

### `getFaceImage`

**Signature:** `getFaceImage (data, face) → {string}`

获取节点指定面贴图，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `face` | string |  |

**Returns:** `string`

### `getFaceLight`

**Signature:** `getFaceLight (data, face) → {boolean}`

获取节点指定面是否受光影响，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `face` | string |  |

**Returns:** `boolean`

### `getFaceOpacity`

**Signature:** `getFaceOpacity (data, face) → {number}`

获取节点指定面透明度，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `face` | string |  |

**Returns:** `number`

### `getFaceReverseColor`

**Signature:** `getFaceReverseColor (data, face) → {string}`

获取节点指定面反面颜色，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `face` | string |  |

**Returns:** `string`

### `getFaceReverseCull`

**Signature:** `getFaceReverseCull (data, face) → {boolean}`

获取节点指定面反面是否可见，即背裁切，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `face` | string |  |

**Returns:** `boolean`

### `getFaceReverseFlip`

**Signature:** `getFaceReverseFlip (data, face) → {boolean}`

获取节点指定面反面是否展示正面内容，即背拷贝，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `face` | string |  |

**Returns:** `boolean`

### `getFaceTransparent`

**Signature:** `getFaceTransparent (data, face) → {boolean}`

获取节点指定面反面是否透明，即背拷贝，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `face` | string |  |

**Returns:** `boolean`

### `getFaceUv`

**Signature:** `getFaceUv (data, face) → {Array.<number>}`

获取节点指定面uv 定义，默认值[0,0, 0,1, 1,1, 1,0]，左旋转90度[1,0, 0,0, 0,1, 1,1]，右旋转90度[0,1, 1,1, 1,0, 0,0]，右旋转180度[1,1, 1,0, 0,0, 0,1]，左旋转180度：[0,1, 0,0, 1,0, 1,1]，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `face` | string |  |

**Returns:** `Array.<number>`

### `getFaceUvOffset`

**Signature:** `getFaceUvOffset (data, face) → {Array.<number>}`

获取节点指定面uv偏移，格式为[0.5,0.5]

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `face` | string |  |

**Returns:** `Array.<number>`

### `getFaceUvScale`

**Signature:** `getFaceUvScale (data, face) → {Array.<number>}`

获取节点指定面uv缩放，格式为[0.5,0.5]

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `face` | string |  |

**Returns:** `Array.<number>`

### `getFaceVisible`

**Signature:** `getFaceVisible (data, face) → {boolean}`

获取节点指定面是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `face` | string |  |

**Returns:** `boolean`

### `getFar`

**Signature:** `getFar () → {number}`

获取远端截面位置，默认值为10000

**Returns:** `number`

### `getFlowBlendMode`

**Signature:** `getFlowBlendMode () → {string}`

获取流光染色模式。模式有：叠加RGB(addRGB)；叠加RGBA(addRGBA)；覆盖A(overrideA)；覆盖RGB(overrideRGB)；覆盖RGBA(overrideRGBA)；相乘RGB(multiplyRGB)；相乘RGBA(multiplyRGBA)

**Returns:** `string`

### `getFogColor`

**Signature:** `getFogColor () → {string}`

获取雾化颜色值, 默认值为：white

**Returns:** `string`

### `getFogDensity`

**Signature:** `getFogDensity () → {number}`

获取雾化强度，默认值为：0.0005

**Returns:** `number`

### `getFogFar`

**Signature:** `getFogFar () → {number}`

获取雾化远端距离

**Returns:** `number`

### `getFogMode`

**Signature:** `getFogMode () → {string}`

获取雾化模式，可设置为线性linear、标准exp2两种模式

**Returns:** `string`

### `getFogNear`

**Signature:** `getFogNear () → {number}`

获取雾化近端距离

**Returns:** `number`

### `getFovy`

**Signature:** `getFovy () → {number}`

获取垂直方向的视觉张角弧度，默认值为Math.PI/4

**Returns:** `number`

### `getFpsLimit`

**Signature:** `getFpsLimit (category) → {number}`

获取限制帧率

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `category` | "render"
\|

"pick"
\|

"shadow" | 类别，主渲染 render / 选择 pick / 阴影 shadow |

**Returns:** `number`

### `getFrustum`

**Signature:** `getFrustum () → {any}`

获取视锥体

**Returns:** `any`

### `getGL`

**Signature:** `getGL () → {any}`

获取当前使用的 GL

**Returns:** `any`

### `getGridColor`

**Signature:** `getGridColor () → {string}`

获取网格线颜色

**Returns:** `string`

### `getGridGap`

**Signature:** `getGridGap () → {number}`

获取网格线间距

**Returns:** `number`

### `getGridSize`

**Signature:** `getGridSize () → {number}`

获取网格行列数，默认为40

**Returns:** `number`

### `getHeadlightAmbientIntensity`

**Signature:** `getHeadlightAmbientIntensity () → {number}`

获取头灯环境光比例，默认为0.7，即无论灯的角度，头灯都会贡献70%的环境光，剩下30%根据灯的角度决定强弱

**Returns:** `number`

### `getHeadlightColor`

**Signature:** `getHeadlightColor () → {string}`

获取头灯的颜色

**Returns:** `string`

### `getHeadlightDirection`

**Signature:** `getHeadlightDirection () → {string|Array.<number>}`

获取头灯方向，跟随相机: camera，跟随阴影方向：shadow，任意方向：某一个点例如[0, -1, 0]。默认跟随相机 camera

**Returns:** `string`

### `getHeadlightGroup`

**Signature:** `getHeadlightGroup () → {string|number}`

获取头灯所在的灯光组, 默认是0

**Returns:** `string`

### `getHeadlightIntensity`

**Signature:** `getHeadlightIntensity () → {number}`

获取头灯强度，默认为1，大于1增强，小于1减弱

**Returns:** `number`

### `getHeadlightRange`

**Signature:** `getHeadlightRange () → {number}`

获取头灯影响范围，默认为0代表可照射到无穷远处，如果设置了值则光照射效果随物体远离光影而衰减

**Returns:** `number`

### `getHeadlightRatioForPhysicalMaterial`

**Signature:** `getHeadlightRatioForPhysicalMaterial () → {number}`

获取头灯材质系数，默认值为 0.5

**Returns:** `number`

### `getHeight`

**Signature:** `getHeight () → {number}`

获取拓扑组件的布局高度

**Returns:** `number`

### `getHighlightColor`

**Signature:** `getHighlightColor () → {string}`

获取当前高亮的颜色，默认为rgba(190, 210, 250, 1)

**Returns:** `string`

### `getHighlightEdgeDetection`

**Signature:** `getHighlightEdgeDetection () → {"sobel"|"roberts"|"laplacian"|"freichen"|"morphological"}`

获取边缘算子

**Returns:** `"sobel"`

### `getHighlightGlow`

**Signature:** `getHighlightGlow () → {string}`

获取当前高亮的边缘模糊，默认为 0.8

**Returns:** `string`

### `getHighlightHelper`

**Signature:** `getHighlightHelper () → {any}`

获取当前高亮辅助类对象

**Returns:** `any`

### `getHighlightMode`

**Signature:** `getHighlightMode () → {string}`

获取当前高亮的模式，默认为style。包括：disabled关闭高亮，selected选中高亮，hover悬浮高亮，style风格设置高亮

**Returns:** `string`

### `getHighlightRatio`

**Signature:** `getHighlightRatio () → {boolean}`

获取高亮采样的时候是否进行超采样

**Returns:** `boolean`

### `getHighlightStrength`

**Signature:** `getHighlightStrength () → {string}`

获取高亮强度，默认是 2

**Returns:** `string`

### `getHighlightType`

**Signature:** `getHighlightType () → {string}`

获取高亮类型

**Returns:** `string`

### `getHighlightWidth`

**Signature:** `getHighlightWidth () → {number}`

获取当前高亮的线宽，默认为0.8

**Returns:** `number`

### `getHitFaceInfo`

**Signature:** `getHitFaceInfo (event) → {any}`

返回交互事件位置的面信息，返回信息，返回格式如 { node, face } ，face 可能是六面信息，也可能是 body note label

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | MouseEvent
\|

TouchEvent
\|

[Point3d](global.md#Point3d) | 鼠标事件 |

**Returns:** `any`

### `getHitPosition`

**Signature:** `getHitPosition (eventOrPoint, ponit, normal) → {Array.<number>}`

计算鼠标射线与三维场景中由 point 和 normal 定义的平面的交点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `eventOrPoint` | any |  |
| `ponit` | Array.<number> | <optional> |
| `normal` | number | <optional> |

**Returns:** `Array.<number>`

### `getHoverDelay`

**Signature:** `getHoverDelay () → {number}`

获取悬停延迟时间，若无设置使用 ht.Default.hoverDelay

**Returns:** `number`

### `getInteractors`

**Signature:** `getInteractors () → { ht.List }`

获取交互器

**Returns:** `[ht.List](ht.List.md)`

### `getIntersectReverseCull`

**Signature:** `getIntersectReverseCull () → {boolean}`

获取是否剔除背面的拾取

**Returns:** `boolean`

### `getLabel`

**Signature:** `getLabel (data) → {string}`

获取图元的label，用于在拓扑上显示文字信息，可重载返回自定义文字

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `string`

### `getLabel2`

**Signature:** `getLabel2 (data) → {string}`

获取图元的第二个label，用于在拓扑上显示文字，可重载返回自定义文字

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `string`

### `getLabel2Background`

**Signature:** `getLabel2Background (data) → {string}`

获取图元的第二个label的背景色，可重载返回自定义颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `string`

### `getLabel2Color`

**Signature:** `getLabel2Color (data) → {string}`

获取图元的第二个label的文字颜色，可重载返回自定义颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `string`

### `getLabelBackground`

**Signature:** `getLabelBackground (data) → {string}`

获取图元label的背景色，可重载返回自定义颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `string`

### `getLabelColor`

**Signature:** `getLabelColor (data) → {string}`

获取图元label的文字颜色，可重载返回自定义颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `string`

### `getLineLength`

**Signature:** `getLineLength (edgeOrPolyline) → {number}`

获得管线长度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `edgeOrPolyline` | [ht.Edge](ht.Edge.md)
\|

[ht.Shape](ht.Shape.md) | 管线节点 |

**Returns:** `number`

### `getLineOffset`

**Signature:** `getLineOffset (edgeOrPolyline, offset, isTangent) → {any}`

获得管线指定偏移值位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `edgeOrPolyline` | [ht.Edge](ht.Edge.md)
\|

[ht.Shape](ht.Shape.md) |  |
| `offset` | number |  |
| `isTangent` | boolean | <optional> |

**Returns:** `any`

### `getLogicalPoint`

**Signature:** `getLogicalPoint (event) → { Point }`

将屏幕坐标转换为视图坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | MouseEvent
\|

TouchEvent
\|

[Point3d](global.md#Point3d) | HTML事件对象 |

**Returns:** `[Point](global.md#Point)`

### `getMat`

**Signature:** `getMat () → {any}`

**Returns:** `any`

### `getModel3dCompMatrix`

**Signature:** `getModel3dCompMatrix (comp, data) → { ht.Math.Matrix4 }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `comp` | any |  |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `[ht.Math.Matrix4](ht.Math.Matrix4.md)`

### `getMovableFunc`

**Signature:** `getMovableFunc () → {function}`

获取移动过滤器函数

**Returns:** `function`

### `getMoveMode`

**Signature:** `getMoveMode (event, data) → {string}`

获取图元在3d的移动范围，可取值xyz|xy|xz|yz|x|y|z

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | MouseEvent
\|

TouchEvent
\|

[Point3d](global.md#Point3d) | 鼠标事件 |
| `data` | [ht.Data](ht.Data.md) | 节点 |

**Returns:** `string`

### `getMoveStep`

**Signature:** `getMoveStep () → {number}`

获取移动漫游步进

**Returns:** `number`

### `getNear`

**Signature:** `getNear () → {number}`

获取近端截面位置，默认值为10

**Returns:** `number`

### `getNote`

**Signature:** `getNote (data) → {string}`

获取图元的note，用于在拓扑上显示标注信息，可重载返回自定义文字

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `string`

### `getNote2`

**Signature:** `getNote2 (data) → {string}`

获取图元的第二个note，用于在拓扑上显示标注信息，可重载返回自定义文字

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `string`

### `getNote2Background`

**Signature:** `getNote2Background (data) → {string}`

获取图元的第二个note的背景色，可重载返回自定义颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `string`

### `getNoteBackground`

**Signature:** `getNoteBackground (data) → {string}`

获取图元note的文字颜色，可重载返回自定义颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `string`

### `getOITPassCount`

**Signature:** `getOITPassCount (count) → {number}`

获取 OIT 的 render pass 数量

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `count` | number |  |

**Returns:** `number`

### `getOrthoWidth`

**Signature:** `getOrthoWidth () → {number}`

获取正交投影宽度，默认为2000

**Returns:** `number`

### `getPickerResolution`

**Signature:** `getPickerResolution () → {number}`

获取当前 Picker 的绘制精度

**Returns:** `number`

### `getPositionInfo`

**Signature:** `getPositionInfo (position) → {any}`

获取位置信息 { height, length, width }

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `position` | any |  |

**Returns:** `any`

### `getPostProcessing`

**Signature:** `getPostProcessing () → {any}`

获取后处理对象

**Returns:** `any`

### `getPostProcessingModule`

**Signature:** `getPostProcessingModule (name) → {any}`

获取后处理模块

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | <optional> |

**Returns:** `any`

### `getPostProcessingValue`

**Signature:** `getPostProcessingValue (module, name) → {any}`

获取后处理具体模块的属性值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `module` | string |  |
| `name` | string |  |

**Returns:** `any`

### `getPVMatrix`

**Signature:** `getPVMatrix () → {any}`

获取 Project View Matrix

**Returns:** `any`

### `getRaycaster`

**Signature:** `getRaycaster () → {any}`

获取当前场景的 Raycaster 射线检测器

**Returns:** `any`

### `getReality`

**Signature:** `getReality (type) → {any}`

获取 XR 实例

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `type` | string | 类型，目前为 AR ｜ VR |

**Returns:** `any`

### `getRectSelectBackground`

**Signature:** `getRectSelectBackground () → {string}`

获取框选选择框的背景色

**Returns:** `string`

### `getRenderInfo`

**Signature:** `getRenderInfo () → {any}`

当前渲染信息，建议通过g3d.showDebugTip 来获取

**Returns:** `any`

### `getRenderLayerInfo`

**Signature:** `getRenderLayerInfo (layerName) → { RenderLayerInfo }`

根据层级名称获取层级信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `layerName` | string | 级名称 |

**Returns:** `[RenderLayerInfo](global.md#RenderLayerInfo)`

### `getRenderLayerInfoMap`

**Signature:** `getRenderLayerInfoMap () → {Object}`

获取层级信息

**Returns:** `Object`

### `getRotateMaxPhi`

**Signature:** `getRotateMaxPhi () → {number}`

获取 g3d 的最大旋转度数

**Returns:** `number`

### `getRotateMinPhi`

**Signature:** `getRotateMinPhi () → {number}`

获取 g3d 的最小旋转度数

**Returns:** `number`

### `getRotateStep`

**Signature:** `getRotateStep () → {number}`

获取旋转步进

**Returns:** `number`

### `getRotationEditableFunc`

**Signature:** `getRotationEditableFunc () → {function}`

获取旋转编辑过滤器函数

**Returns:** `function`

### `getSelectableFunc`

**Signature:** `getSelectableFunc () → {function}`

获取选择过滤器函数

**Returns:** `function`

### `getSelectionModel`

**Signature:** `getSelectionModel () → { ht.SelectionModel }`

获取选中模型

**Returns:** `[ht.SelectionModel](ht.SelectionModel.md)`

### `getShaderErrorLog`

**Signature:** `getShaderErrorLog () → {any}`

获取当前 Shader 报错日志

**Returns:** `any`

### `getShadowBias`

**Signature:** `getShadowBias () → {number}`

获取阴影 bias 偏移，默认是 -0.005

**Returns:** `number`

### `getShadowBounding`

**Signature:** `getShadowBounding () → {Array.<number>}`

获取阴影区域，默认是 [1.4, 0, 0, 443.40500673763256]

**Returns:** `Array.<number>`

### `getShadowCascades`

**Signature:** `getShadowCascades () → {number}`

获取多级阴影 0：关闭，1.2.3.4 对应 1 级、2 级、3 级、4 级

**Returns:** `number`

### `getShadowCascades1`

**Signature:** `getShadowCascades () → {number}`

**Returns:** `number`

### `getShadowColor`

**Signature:** `getShadowColor () → {string}`

**Returns:** `string`

### `getShadowDegreeX`

**Signature:** `getShadowDegreeX () → {number}`

获取阴影 X 轴角度， 默认是 30

**Returns:** `number`

### `getShadowDegreeZ`

**Signature:** `getShadowDegreeZ () → {number}`

获取阴影 Y 轴角度，默认是 -10

**Returns:** `number`

### `getShadowIntensity`

**Signature:** `getShadowIntensity () → {number}`

获取阴影强度， 默认是0.3

**Returns:** `number`

### `getShadowMap`

**Signature:** `getShadowMap () → {any}`

获取阴影信息

**Returns:** `any`

### `getShadowQuality`

**Signature:** `getShadowQuality () → {string}`

获取阴影质量 low：低，medium：中，high：高，ultra：极高，默认是 high

**Returns:** `string`

### `getShadowRadius`

**Signature:** `getShadowRadius () → {number}`

获取阴影柔化半径，默认 0.1

**Returns:** `number`

### `getShadowType`

**Signature:** `getShadowType () → {string}`

获取阴影柔化类型 none：无，hard：硬，软：soft，默认是 hard

**Returns:** `string`

### `getShape3dText`

**Signature:** `getShape3dText (data) → {string}`

返回图元 3D 文字内容， 默认 return data.getStyle('shape3d.text') || this.getLabel(data);

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `string`

### `getSizeEditableFunc`

**Signature:** `getSizeEditableFunc () → {function}`

获取大小编辑过滤器

**Returns:** `function`

### `getSkybox`

**Signature:** `getSkybox () → { ht.Node }`

返回天空球节点

**Returns:** `[ht.Node](ht.Node.md)`

### `getSortFunc`

**Signature:** `getSortFunc () → {function}`

获取透明排序函数

**Returns:** `function`

### `getSuperClass`

**Signature:** `getSuperClass () → {function}`

获取父类声明(构造函数)，继承类时可以用来调用父类构造或函数

**Returns:** `function`

### `getTexture`

**Signature:** `getTexture (name, data, part) → {any}`

获取贴图信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 名称 |
| `data` | [ht.Data](ht.Data.md) | 节点 |
| `part` | string |  |

**Returns:** `any`

### `getTextureMap`

**Signature:** `getTextureMap () → {any}`

获取组件内部的贴图映射表

**Returns:** `any`

### `getToneMapping`

**Signature:** `getToneMapping () → {string}`

获取色调映射，默认为：undefined。有4种类型：线性(linear)，reinhard，cineon，aces

**Returns:** `string`

### `getToneMappingExposure`

**Signature:** `getToneMappingExposure () → {number}`

获取色调映射曝光度

**Returns:** `number`

### `getToolTip`

**Signature:** `getToolTip (e) → {string}`

获取ToolTip文字，可重载返回自定义的toolTip文字

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | 鼠标或Touch事件对象 |

**Returns:** `string`

### `getUp`

**Signature:** `getUp () → {Array.<number>}`

获取摄像头正上方向，该参数一般较少改动，默认值为[0, 1, 0]

**Returns:** `Array.<number>`

### `getUUID`

**Signature:** `getUUID () → {string}`

获取 uuid

**Returns:** `string`

### `getView`

**Signature:** `getView () → {HTMLDivElement}`

获取拓扑组件的根层div

**Returns:** `HTMLDivElement`

### `getViewMatrix`

**Signature:** `getViewMatrix () → {any}`

**Returns:** `any`

### `getViewport`

**Signature:** `getViewport () → {Array.<number>}`

获取视图端口

**Returns:** `Array.<number>`

### `getViewRatio`

**Signature:** `getViewRatio (view) → {number}`

获取视图比率

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `view` | Array.<number> | 区域, 例如：[100，100，100] |

**Returns:** `number`

### `getVisibleFunc`

**Signature:** `getVisibleFunc () → {function}`

获取可见过滤器函数

**Returns:** `function`

### `getWidth`

**Signature:** `getWidth () → {number}`

获取拓扑组件的布局宽度

**Returns:** `number`

### `getWireframe`

**Signature:** `getWireframe (data) → {any}`

定义图元立体线框效果

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `any`

### `getWireframeGeometry`

**Signature:** `getWireframeGeometry (data) → {any}`

返回图元线框信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `any`

### `getZoomToCenter`

**Signature:** `getZoomToCenter () → {boolean}`

当前滚轮缩放是否按照Center来缩放，true为按照Center缩放，false按照鼠标缩放

**Returns:** `boolean`

### `gisAdjustFrustum`

**Signature:** `gisAdjustFrustum () → {void}`

调整视场角避免闪烁

**Returns:** `void`

### `gisCreateMap`

**Signature:** `gisCreateMap (params, callback) → {void}`

添加Cesium GIS到3D场景中

该方法会创建一个 ht.cesium.Map() 示例，并存放于 dataModel.gismap 中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `params` | Object |  |
| `callback` | function | <optional> |

**Returns:** `void`

### `gisDisableCesiumShadow`

**Signature:** `gisDisableCesiumShadow () → {void}`

关闭 Cesium 阴影

**Returns:** `void`

### `gisEnableCesiumShadow`

**Signature:** `gisEnableCesiumShadow () → {void}`

开启 Cesium 阴影

**Returns:** `void`

### `gisFlyToBoundingSphere`

**Signature:** `gisFlyToBoundingSphere (boundingSphere, duration, complete) → {void}`

修改视角到指定的 Cesium BoundingSphere

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `boundingSphere` | any |  |
| `duration` | number | <optional> |
| `complete` | function | <optional> |

**Returns:** `void`

### `gisFlyToInitPosition`

**Signature:** `gisFlyToInitPosition (duration, coord, cb) → {void}`

回到初始视角或指定视角

如果之前保存过 map 视角

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `duration` | number | <optional> |
| `coord` | any | <optional> |
| `cb` | function | <optional> |

**Returns:** `void`

### `gisGetBoundingSphere`

**Signature:** `gisGetBoundingSphere (node, zoom) → {BoundingSphere}`

获取节点在 cesium 上的包围盒

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `node` | [ht.Node](ht.Node.md) |  |
| `zoom` | number | <optional> |

**Returns:** `BoundingSphere`

### `gisGetCoordinates`

**Signature:** `gisGetCoordinates (e) → {Object}`

将屏幕坐标转换为 GIS 场景当前地面的坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | any |  |

**Returns:** `Object`

### `gisGetCoordinates1`

**Signature:** `gisGetCoordinates (event) → {void}`

将屏幕坐标转换为 GIS 场景当前地面的坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | MouseEvent | 原生鼠标事件 |

**Returns:** `void`

### `gisGetMapLevelRange`

**Signature:** `gisGetMapLevelRange () → {Object}`

获取当前场景地图图层级别范围

**Returns:** `Object`

### `gisGetMapMaxLevel`

**Signature:** `gisGetMapMaxLevel () → {number}`

获取当前场景地图图层最大级别

**Returns:** `number`

### `gisGetMapMinLevel`

**Signature:** `gisGetMapMinLevel () → {number}`

获取当前场景地图图层最小级别

**Returns:** `number`

### `gisGetMapType`

**Signature:** `gisGetMapType () → {string}`

获取 MAP 底图类型

**Returns:** `string`

### `gisGetMouseInteractorMode`

**Signature:** `gisGetMouseInteractorMode () → {string}`

获取鼠标默认交互

HT: 左右键旋转，中键平移

GIS: 左键平移，右键旋转

**Returns:** `string`

### `gisIsMapReady`

**Signature:** `gisIsMapReady () → {Boolean}`

Cesium Map 是否已经初始化完成

**Returns:** `Boolean`

### `gisLoadCesiumTerrian`

**Signature:** `gisLoadCesiumTerrian (vector, water) → {void}`

加载 Cesium 官方地形

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `vector` | boolean | <optional> |
| `water` | boolean | <optional> |

**Returns:** `void`

### `gisLoadTerrian`

**Signature:** `gisLoadTerrian (source, vector, water) → {void}`

加载自定义地形

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `source` | string | <optional> |
| `vector` | boolean | <optional> |
| `water` | boolean | <optional> |

**Returns:** `void`

### `gisLockView`

**Signature:** `gisLockView () → {void}`

锁定视角

**Returns:** `void`

### `gisPickCoord`

**Signature:** `gisPickCoord (cb) → {void}`

坐标拾取

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `cb` | function |  |

**Returns:** `void`

### `gisPickCoord1`

**Signature:** `gisPickCoord (callback) → {void}`

坐标拾取功能

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `callback` | function | string lng,lat,altitude |

**Returns:** `void`

### `gisReloadCesiumNodes`

**Signature:** `gisReloadCesiumNodes () → {void}`

根据 dm 中 cesium 节点类型在地图上重新渲染节点

**Returns:** `void`

### `gisRemoveAll`

**Signature:** `gisRemoveAll () → {void}`

清除所有 cesium 元素

**Returns:** `void`

### `gisRemoveTerrian`

**Signature:** `gisRemoveTerrian () → {void}`

移除地形

**Returns:** `void`

### `gisRestoreOrientation`

**Signature:** `gisRestoreOrientation (orientation, duration) → {void}`

恢复通过 g3dPro.gisSaveOrientation() 保存的 map 视角。

如果指定 orientation 参数，则使用 orientation

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `orientation` | any |  |
| `duration` | number | <optional> |

**Returns:** `void`

### `gisSaveOrientation`

**Signature:** `gisSaveOrientation () → {void}`

保存当前 map 视角到 a:gisOrientation，可通过 g3dPro.gisRestoreOrientation() 恢复该视角

**Returns:** `void`

### `gisSaveOrigScene`

**Signature:** `gisSaveOrigScene () → {void}`

保存HT场景。如果当前场景有GIS，则保存GIS相关参数

**Returns:** `void`

### `gisSaveOrigScene1`

**Signature:** `gisSaveOrigScene () → {void}`

保存当前场景的GIS参数，如相机视角 ->a:gisOrientation，视场角->a:gisSceneFovy,版本等

**Returns:** `void`

### `gisSetBackgroundColor`

**Signature:** `gisSetBackgroundColor (color) → {void}`

设置 Cesium 背景色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |

**Returns:** `void`

### `gisSetBackgroundColor1`

**Signature:** `gisSetBackgroundColor (color) → {void}`

设置 Cesium 背景色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |

**Returns:** `void`

### `gisSetBaseMapFilter`

**Signature:** `gisSetBaseMapFilter (color) → {void}`

设置 Cesium 底图滤镜

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |

**Returns:** `void`

### `gisSetBaseMapFilter1`

**Signature:** `gisSetBaseMapFilter (value, reverse) → {void}`

设置 Cesium 底图滤镜

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | string | 'rgb(194,107,107)' or 'rgba(194,107,107,0.3)' or '#434323' |
| `reverse` | boolean | 是否颜色反转 |

**Returns:** `void`

### `gisSetGlobeBaseColor`

**Signature:** `gisSetGlobeBaseColor (color) → {void}`

设置 Cesium 球体颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |

**Returns:** `void`

### `gisSetGlobeBaseColor1`

**Signature:** `gisSetGlobeBaseColor (color) → {void}`

设置 Cesium 球体颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |

**Returns:** `void`

### `gisSetMap`

**Signature:** `gisSetMap (type, key, id) → {void}`

设置 cesium 使用哪种底图

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `type` | string | 地图类型，如：'BImage', 'AMap', 'AImage', 'TdtMap', 'TdtImage', 'MapboxMap', 'ArcGISMap', 'GqMap', 'GqbMap', 'GqgMap', 'GqwMap', 'BDMap' |
| `key` | string | 地图 key |
| `id` | any | 地图 id。MapboxMap 需要 mapId，BDMap 需要 customid |

**Returns:** `void`

### `gisSetMapReady`

**Signature:** `gisSetMapReady (bool) → {void}`

设置是否 Cesium Map 已经初始化完成: 地图已加载，视角已调整到位

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `bool` | Boolean |  |

**Returns:** `void`

### `gisSetMouseInteractorMode`

**Signature:** `gisSetMouseInteractorMode (type) → {void}`

修改鼠标默认交互

HT: 左右键旋转，中键平移

GIS: 左键平移，右键旋转

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `type` | string | <optional> |

**Returns:** `void`

### `gisSetOrtho2d`

**Signature:** `gisSetOrtho2d () → {void}`

切换为 2D 正交视角

**Returns:** `void`

### `gisSetPerspective2d`

**Signature:** `gisSetPerspective2d () → {void}`

切换到2d

**Returns:** `void`

### `gisSetShadowDarkness`

**Signature:** `gisSetShadowDarkness (value) → {void}`

设置 Cesium 阴影颜色深度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number | 0 ~ 1 |

**Returns:** `void`

### `gisSetShadowSize`

**Signature:** `gisSetShadowSize (size) → {void}`

设置 Cesium 阴影贴图的分辨率大小

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `size` | number | 512、1024、2048 |

**Returns:** `void`

### `gisSetShadowSoftEnabled`

**Signature:** `gisSetShadowSoftEnabled (value) → {void}`

启用/关闭 Cesium 软阴影

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | boolean |  |

**Returns:** `void`

### `gisSetUndergroundColor`

**Signature:** `gisSetUndergroundColor (color) → {void}`

设置 Cesium 地下颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |

**Returns:** `void`

### `gisSyncCesium`

**Signature:** `gisSyncCesium (callback) → {void}`

进行Map初始化。包括：重新渲染原先已存在的Cesium节点，同步token, 背景，地图，地形，阴影等

适用于先创建 g3d 再加载 gis 后，同步 cesium 参数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `callback` | function | <optional> |

**Returns:** `void`

### `gisSyncCesiumToken`

**Signature:** `gisSyncCesiumToken () → {void}`

同步 dm.a('gisCesiumToken') 到 Cesium Access Token

**Returns:** `void`

### `gisSyncCustomBaseMaps`

**Signature:** `gisSyncCustomBaseMaps () → {void}`

同步自定义底图

**Returns:** `void`

### `gisSyncMap`

**Signature:** `gisSyncMap () → {void}`

同步 cesium 地图

**Returns:** `void`

### `gisSyncMap1`

**Signature:** `gisSyncMap (callback) → {void}`

同步 gisSetMap 配置的底图

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `callback` | function | <optional> |

**Returns:** `void`

### `gisUnlockView`

**Signature:** `gisUnlockView () → {void}`

解锁视角

**Returns:** `void`

### `gisUpdateCesiumDate`

**Signature:** `gisUpdateCesiumDate (value) → {void}`

修改 Cesium 日期时间

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | string | Date类型，时间戳，或者日期字符串 2023/09/08 12:32:32 |

**Returns:** `void`

### `handleClick`

**Signature:** `handleClick (e, data, part) → {void}`

图元点击回调，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | MouseEvent
\|

TouchEvent |  |
| `data` | [ht.Data](ht.Data.md) |  |
| `part` | string |  |

**Returns:** `void`

### `handleDataModelChange`

**Signature:** `handleDataModelChange (event) → {void}`

处理数据节点变化，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any |  |

**Returns:** `void`

### `handleDataModelPropertyChange`

**Signature:** `handleDataModelPropertyChange (event) → {void}`

处理数据节点属性变化，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any |  |

**Returns:** `void`

### `handleDataPropertyChange`

**Signature:** `handleDataPropertyChange (event) → {void}`

处理数据属性变化，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any |  |

**Returns:** `void`

### `handleDelete`

**Signature:** `handleDelete (event) → {void}`

处理按下 delete 按键的动作，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any |  |

**Returns:** `void`

### `handleDoubleClick`

**Signature:** `handleDoubleClick (e, data, part) → {void}`

图元双击回调，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | PointerEvent
\|

MouseEvent
\|

TouchEvent |  |
| `data` | [ht.Data](ht.Data.md) |  |
| `part` | string |  |

**Returns:** `void`

### `handleHierarchyChange`

**Signature:** `handleHierarchyChange (event) → {void}`

处理层次结构更改，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any |  |

**Returns:** `void`

### `handleKeyDown`

**Signature:** `handleKeyDown (event) → {void}`

案件键盘事件，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | KeyboardEvent |  |

**Returns:** `void`

### `handlePinch`

**Signature:** `handlePinch (event) → {void}`

处理 touch 设备上的双指操作交互，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | TouchEvent |  |

**Returns:** `void`

### `handleScroll`

**Signature:** `handleScroll (event, delta) → {void}`

处理鼠标滚轮操作交互，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | WheelEvent |  |
| `delta` | number | <optional> |

**Returns:** `void`

### `handleSelectionChange`

**Signature:** `handleSelectionChange (event) → {void}`

处理选中变化事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any |  |

**Returns:** `void`

### `handleTick`

**Signature:** `handleTick () → {void}`

处理 wsda 交互

**Returns:** `void`

### `hibernate`

**Signature:** `hibernate () → {void}`

休眠

**Returns:** `void`

### `hideDebugTip`

**Signature:** `hideDebugTip () → {void}`

隐藏调试面板

**Returns:** `void`

### `initSkybox`

**Signature:** `initSkybox () → {void}`

**Returns:** `void`

### `intersectObject`

**Signature:** `intersectObject (event, data) → { IntersectResult }`

计算鼠标射线与节点的交点,

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any | 鼠标事件或屏幕坐标点 |
| `data` | [ht.Data](ht.Data.md) | 被检测的节点 |

**Returns:** `[IntersectResult](global.md#IntersectResult)`

### `intersectObjects`

**Signature:** `intersectObjects (pointOrEventOrRay, nodes, filter) → { IntersectObjectsResult }`

返回 Nodes 中的第一个撞击到的 Node 位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pointOrEventOrRay` | any |  |
| `nodes` | Array.<[ht.Data](ht.Data.md)>
\|

[ht.List](ht.List.md) |  |
| `filter` | function | <optional> |

**Returns:** `[IntersectObjectsResult](global.md#IntersectObjectsResult)`

### `invalidate`

**Signature:** `invalidate (delay) → {void}`

无效拓扑，并调用延时刷新

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `delay` | number | <optional> |

**Returns:** `void`

### `invalidateAll`

**Signature:** `invalidateAll () → {void}`

无效拓扑中的所有图元

**Returns:** `void`

### `invalidateBatch`

**Signature:** `invalidateBatch (name) → {void}`

无效批量

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |

**Returns:** `void`

### `invalidateCachedGeometry`

**Signature:** `invalidateCachedGeometry (data) → {void}`

无效线框

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `void`

### `invalidateCachedTexture`

**Signature:** `invalidateCachedTexture (data, force) → {void}`

无效贴图

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `force` | boolean | <optional> |

**Returns:** `void`

### `invalidateData`

**Signature:** `invalidateData (data) → {void}`

无效拓扑中的图元

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 要无效的图元 |

**Returns:** `void`

### `invalidateEnvmap`

**Signature:** `invalidateEnvmap (probeId) → {void}`

无效环境光

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `probeId` | number |  |

**Returns:** `void`

### `invalidateLight`

**Signature:** `invalidateLight (data) → {void}`

无效灯光

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `void`

### `invalidateMeshAttribute`

**Signature:** `invalidateMeshAttribute (attr) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `attr` | string |  |

**Returns:** `void`

### `invalidateSelection`

**Signature:** `invalidateSelection () → {void}`

无效选中模型中的图元

**Returns:** `void`

### `invalidateShape3dAttribute`

**Signature:** `invalidateShape3dAttribute (data, name) → {void}`

无效 Shape3d 的属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 节点 |
| `name` | string | 属性 |

**Returns:** `void`

### `invalidateShape3dCachedImage`

**Signature:** `invalidateShape3dCachedImage (data) → {void}`

废弃方法，请使用 invalidateCachedTexture

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `void`

### `invalidateTransmissionObjects`

**Signature:** `invalidateTransmissionObjects (data, obj) → {void}`

无效透射材质属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `obj` | any |  |

**Returns:** `void`

### `inViewSpace`

**Signature:** `inViewSpace (p3) → {boolean}`

判断坐标点是否在视线范围内

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `p3` | any |  |

**Returns:** `boolean`

### `is3dTopView`

**Signature:** `is3dTopView () → {number}`

当前是否是 3D 顶视图视角

**Returns:** `number`

### `isAutoMakeVisible`

**Signature:** `isAutoMakeVisible () → {boolean}`

**Returns:** `boolean`

### `isBatchBlendDisabled`

**Signature:** `isBatchBlendDisabled () → {boolean}`

批量染色是否启用

**Returns:** `boolean`

### `isBatchBrightnessDisabled`

**Signature:** `isBatchBrightnessDisabled () → {boolean}`

批量亮度是否启用

**Returns:** `boolean`

### `isBatchColorDisabled`

**Signature:** `isBatchColorDisabled () → {boolean}`

批量颜色是否启用

**Returns:** `boolean`

### `isBatchInstancedDisabled`

**Signature:** `isBatchInstancedDisabled () → {boolean}`

批量同质是否启用

**Returns:** `boolean`

### `isBlockSelectable`

**Signature:** `isBlockSelectable () → {boolean}`

获取 block 可被选中

**Returns:** `boolean`

### `isCenterAxisVisible`

**Signature:** `isCenterAxisVisible () → {boolean}`

是否显示中心点轴线

**Returns:** `boolean`

### `isDashDisabled`

**Signature:** `isDashDisabled () → {boolean}`

虚线是否禁用

**Returns:** `boolean`

### `isDebugTipShowing`

**Signature:** `isDebugTipShowing () → {boolean}`

调试面板是否显示

**Returns:** `boolean`

### `isDisabled`

**Signature:** `isDisabled () → {boolean}`

组件是否处于不可用状态，处于此状态时不能进行任何操作并且会遮挡一层蒙板

**Returns:** `boolean`

### `isEditable`

**Signature:** `isEditable (data) → {boolean}`

判断图元是否可被编辑

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `boolean`

### `isEditHelperDisabled`

**Signature:** `isEditHelperDisabled () → {boolean}`

获取当前 EditHelper 是否关闭

**Returns:** `boolean`

### `isEnvmapUsedByMaterialReady`

**Signature:** `isEnvmapUsedByMaterialReady (envmapDef) → {boolean}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `envmapDef` | any | <optional> |

**Returns:** `boolean`

### `isFirstPersonMode`

**Signature:** `isFirstPersonMode () → {boolean}`

是否是第一人称模式

**Returns:** `boolean`

### `isFogDisabled`

**Signature:** `isFogDisabled () → {boolean}`

雾化功能是否禁用

**Returns:** `boolean`

### `isGridVisible`

**Signature:** `isGridVisible () → {boolean}`

是否显示网格

**Returns:** `boolean`

### `isHeadlightDisabled`

**Signature:** `isHeadlightDisabled () → {boolean}`

头灯是否禁用

**Returns:** `boolean`

### `isHighlightDrawing`

**Signature:** `isHighlightDrawing () → {boolean}`

是否正在绘制高亮中

**Returns:** `boolean`

### `isInteractive`

**Signature:** `isInteractive (data) → {boolean}`

判断节点是否可交互，默认由 style 中的 interactive 决定，可重载自定义，如禁用所有交互 gv.isInteractive = () => false;

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `boolean`

### `isLabelVisible`

**Signature:** `isLabelVisible (data) → {boolean}`

判断图元label是否可见，默认当拓扑缩放值大于0.15时可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `boolean`

### `isMouseRoamable`

**Signature:** `isMouseRoamable () → {boolean}`

是否使用鼠标漫游，默认为true, 如果改为false, 则鼠标左键右键都不支持前进后退的操作功能，

但左键可拖拽编辑图元，右键可改变视角方向，采用这样的方式一般会结合键盘w|s|a|d按键进行漫游操作

**Returns:** `boolean`

### `isMovable`

**Signature:** `isMovable (data) → {boolean}`

判断图元是否可移动

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `boolean`

### `isNoteVisible`

**Signature:** `isNoteVisible (data) → {boolean}`

判断图元note是否可见，默认当拓扑缩放值大于0.15时可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `boolean`

### `isOITEnabled`

**Signature:** `isOITEnabled () → {boolean}`

是否开启 OIT （OIT: 用于正确解决多物体互相遮挡的正确透明绘制问题）

**Returns:** `boolean`

### `isOriginAxisVisible`

**Signature:** `isOriginAxisVisible () → {boolean}`

是否显示坐标原点[0,0,0]轴线

**Returns:** `boolean`

### `isOrtho`

**Signature:** `isOrtho () → {boolean}`

是否使用正交投影

**Returns:** `boolean`

### `isOrtho2d`

**Signature:** `isOrtho2d () → {number}`

当前是否是 2D 正交模式

**Returns:** `number`

### `isPannable`

**Signature:** `isPannable () → {boolean}`

是否允许平移操作

**Returns:** `boolean`

### `isPerspective2d`

**Signature:** `isPerspective2d () → {number}`

当前是否是 2D 透视模式

**Returns:** `number`

### `isPicking`

**Signature:** `isPicking () → {boolean}`

当前是否正在绘制 Pick 场景

**Returns:** `boolean`

### `isPostProcessingRenderTargetEnabled`

**Signature:** `isPostProcessingRenderTargetEnabled () → {boolean}`

获取是否启用离屏 RT 管线

**Returns:** `boolean`

### `isRealityPresenting`

**Signature:** `isRealityPresenting (type) → {boolean}`

获取当前 XR 的状态

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `type` | string |  |

**Returns:** `boolean`

### `isRectOverlapping`

**Signature:** `isRectOverlapping (data) → {boolean}`

是否允许正交重叠

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `boolean`

### `isRectSelectable`

**Signature:** `isRectSelectable () → {boolean}`

是否允许框选操作

**Returns:** `boolean`

### `isRenderSceneForBloom`

**Signature:** `isRenderSceneForBloom () → {boolean}`

是否正在绘制 Bloom 使用的场景

**Returns:** `boolean`

### `isResettable`

**Signature:** `isResettable () → {boolean}`

判断是否允许通过空格将拓扑复位

**Returns:** `boolean`

### `isRoamingWalkable`

**Signature:** `isRoamingWalkable () → {boolean}`

获取在 FirstPersonMode 模式下，roaming 时是否同时 walk

**Returns:** `boolean`

### `isRotatable`

**Signature:** `isRotatable () → {boolean}`

是否可旋转

**Returns:** `boolean`

### `isRotationEditable`

**Signature:** `isRotationEditable (data) → {boolean}`

判断图元是否可编辑旋转

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `boolean`

### `isSelectable`

**Signature:** `isSelectable (data, clickThroughChecking) → {boolean}`

判断图元是否可被选中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `clickThroughChecking` | boolean | <optional> |

**Returns:** `boolean`

### `isSelected`

**Signature:** `isSelected (data) → {boolean}`

判断图元是否被选中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `boolean`

### `isSelectedById`

**Signature:** `isSelectedById (id) → {boolean}`

根据id判断图元是否被选中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string
\|

number | 图元id |

**Returns:** `boolean`

### `isSelectionModelShared`

**Signature:** `isSelectionModelShared () → {boolean}`

当前拓扑是否共享选中模型

**Returns:** `boolean`

### `isShaderCompileParallel`

**Signature:** `isShaderCompileParallel () → {boolean}`

是否允许 Shader 并行编译

**Returns:** `boolean`

### `isSizeEditable`

**Signature:** `isSizeEditable (data) → {boolean}`

图元是否可编辑大小

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `boolean`

### `isSortable`

**Signature:** `isSortable () → {boolean}`

是否开启透明排序

**Returns:** `boolean`

### `isToolTipEnabled`

**Signature:** `isToolTipEnabled () → {boolean}`

返回提示功能是否可用

**Returns:** `boolean`

### `isTransmissionEnabled`

**Signature:** `isTransmissionEnabled () → {boolean}`

是否允许透射材质，默认为true

**Returns:** `boolean`

### `isTransparentMask`

**Signature:** `isTransparentMask (data) → {boolean}`

判断图元是否开启透明遮罩（不可见但依然可交互）

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `boolean`

### `isUvClipEnabled`

**Signature:** `isUvClipEnabled () → {boolean}`

是否开启 UV 裁切使能

**Returns:** `boolean`

### `isVisible`

**Signature:** `isVisible (data) → {boolean}`

判断图元是否可见(

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `boolean`

### `isWalkable`

**Signature:** `isWalkable () → {boolean}`

是否可进退

**Returns:** `boolean`

### `isWebGL2`

**Signature:** `isWebGL2 () → {boolean}`

是否使用 WebGL2

**Returns:** `boolean`

### `isZoomable`

**Signature:** `isZoomable () → {boolean}`

是否可缩放

**Returns:** `boolean`

### `iv`

**Signature:** `iv (delay) → {void}`

无效拓扑，并调用延时刷新，invalidate的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `delay` | number | <optional> |

**Returns:** `void`

### `layout`

**Signature:** `layout (x, y, width, height) → {void}`

执行布局

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number | x轴坐标 |
| `y` | number | y轴坐标 |
| `width` | number | 区域宽度 |
| `height` | number | 区域高度 |

**Returns:** `void`

### `lp`

**Signature:** `lp (pointOrEvent) → { Point3d }`

传入HTML事件对象，将事件坐标转换为拓扑中的逻辑坐标，getLogicalPoint的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pointOrEvent` | MouseEvent
\|

TouchEvent
\|

[Point](global.md#Point) |  |

**Returns:** `[Point3d](global.md#Point3d)`

### `makeVisible`

**Signature:** `makeVisible (data) → {void}`

平移拓扑以确保该图元在可见区域内

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `void`

### `mi`

**Signature:** `mi (listener, scope, ahead) → {void}`

增加交互事件监听器，addInteractorListene的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `moveCamera`

**Signature:** `moveCamera (eye, center, anim) → { AnimInstance }`

移动场景相机中心点位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `eye` | Array.<number> |  |
| `center` | Array.<number> |  |
| `anim` | boolean
\|

[AnimOption](global.md#AnimOption) | <optional> |

**Returns:** `[AnimInstance](global.md#AnimInstance)`

### `moveSelection`

**Signature:** `moveSelection (dx, dy, dz) → {void}`

移动选中模型中图元的位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `dx` | number | x轴方向移动值 |
| `dy` | number | y轴方向移动值 |
| `dz` | number | z轴方向移动值 |

**Returns:** `void`

### `mp`

**Signature:** `mp (listener, scope, ahead) → {void}`

增加自身属性变化事件监听器，addPropertyChangeListener的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `onAutoLayoutEnded`

**Signature:** `onAutoLayoutEnded () → {void}`

自动布局动画结束后时回调，可重载做后续处理

**Returns:** `void`

### `onBackgroundClicked`

**Signature:** `onBackgroundClicked (event) → {void}`

单击拓扑背景时回调，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | MouseEvent
\|

TouchEvent | 事件对象 |

**Returns:** `void`

### `onBackgroundDoubleClicked`

**Signature:** `onBackgroundDoubleClicked (event) → {void}`

双击拓扑背景时回调，默认调用upSubGraph()进入上一层子网，可重载改变默认逻辑或做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | MouseEvent
\|

TouchEvent | 事件对象 |

**Returns:** `void`

### `onCSGBoxDoubleClicked`

**Signature:** `onCSGBoxDoubleClicked (csgBox, event, part) → {void}`

双击 csgBox 模型时回调，可重载改变默认逻辑或做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `csgBox` | [ht.CSGBox](ht.CSGBox.md) |  |
| `event` | MouseEvent
\|

TouchEvent |  |
| `part` | string | <optional> |

**Returns:** `void`

### `onDataClicked`

**Signature:** `onDataClicked (data, e, part) → {void}`

图元被点击时回调，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 被点击的图元 |
| `e` | MouseEvent
\|

TouchEvent | 事件对象 |
| `part` | any | 区域 |

**Returns:** `void`

### `onDataDoubleClicked`

**Signature:** `onDataDoubleClicked (data, e, part) → {void}`

图元被双击时回调，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 双击的图元 |
| `e` | MouseEvent
\|

TouchEvent | 事件对象 |
| `part` | any | 区域 |

**Returns:** `void`

### `onDoorWindowDoubleClicked`

**Signature:** `onDoorWindowDoubleClicked (csgBox, event, part) → {void}`

双击 DoorWindow 模型时回调，可重载改变默认逻辑或做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `csgBox` | [ht.CSGBox](ht.CSGBox.md) |  |
| `event` | MouseEvent
\|

TouchEvent |  |
| `part` | string | <optional> |

**Returns:** `void`

### `onEdgeDoubleClicked`

**Signature:** `onEdgeDoubleClicked (edge, e, part) → {void}`

连线图元被双击时回调，默认调用edge.toggle()，可重载改变默认逻辑或做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `edge` | [ht.Edge](ht.Edge.md) | 连线 |
| `e` | MouseEvent
\|

TouchEvent | 事件对象 |
| `part` | any | 区域 |

**Returns:** `void`

### `onGroupDoubleClicked`

**Signature:** `onGroupDoubleClicked (group, e, part) → {void}`

组类型图元被双击时回调，默认实现调用group.toggle()，可重载改变默认逻辑或做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `group` | [ht.Group](ht.Group.md) | Group对象 |
| `e` | MouseEvent
\|

TouchEvent | 事件对象 |
| `part` | any | 区域 |

**Returns:** `void`

### `onMoveEnded`

**Signature:** `onMoveEnded () → {void}`

移动图元位置结束时回调，可重载做后续处理

**Returns:** `void`

### `onPanEnded`

**Signature:** `onPanEnded () → {void}`

手抓图平移拓扑图结束时回调，可重载做后续处理

**Returns:** `void`

### `onPinchEnded`

**Signature:** `onPinchEnded () → {void}`

触屏进行双指缩放结束时回调，可重载做后续处理

**Returns:** `void`

### `onPostFrame`

**Signature:** `onPostFrame () → {void}`

每帧绘制后调用，可重载

**Returns:** `void`

### `onPostRender`

**Signature:** `onPostRender () → {void}`

场景渲染后调用

**Returns:** `void`

### `onPostRenderData`

**Signature:** `onPostRenderData (data, gl) → {void}`

渲染物体之后调用

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `gl` | any | 画笔对象 |

**Returns:** `void`

### `onPostUpdate`

**Signature:** `onPostUpdate () → {void}`

场景中逻辑更新后调用

**Returns:** `void`

### `onPreFrame`

**Signature:** `onPreFrame () → {void}`

每帧绘制前调用，可重载

**Returns:** `void`

### `onPreRender`

**Signature:** `onPreRender () → {void}`

场景渲染前调用

**Returns:** `void`

### `onPreRenderData`

**Signature:** `onPreRenderData (data, gl) → {void}`

渲染物体之前调用

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `gl` | any | 画笔对象 |

**Returns:** `void`

### `onPreUpdate`

**Signature:** `onPreUpdate () → {void}`

场景中逻辑更新前调用

**Returns:** `void`

### `onPropertyChanged`

**Signature:** `onPropertyChanged (event) → {void}`

属性变化回调函数，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any | 属性变化事件 |

**Returns:** `void`

### `onRectSelectEnded`

**Signature:** `onRectSelectEnded () → {void}`

框选结束时回调，可重载做后续处理

**Returns:** `void`

### `onRotateEnded`

**Signature:** `onRotateEnded () → {void}`

旋转结束时回调，可重载做后续处理

**Returns:** `void`

### `onSelectionChanged`

**Signature:** `onSelectionChanged (event) → {void}`

选中变化时回调，默认实现会使得该选中图元出现在拓扑图上的可见范围

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | Object | 选中变化事件对象 |

**Returns:** `void`

### `onSelectionModelSharedChanged`

**Signature:** `onSelectionModelSharedChanged () → {void}`

选择模型共享变化时回调

**Returns:** `void`

### `onSubGraphDoubleClicked`

**Signature:** `onSubGraphDoubleClicked (subGraph, event, part) → {void}`

子网图元被双击时回调，默认实现进入子网

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `subGraph` | [ht.SubGraph](ht.SubGraph.md) | 子网对象 |
| `event` | MouseEvent
\|

TouchEvent | 事件对象 |
| `part` | any | 区域 |

**Returns:** `void`

### `onWalkEnded`

**Signature:** `onWalkEnded () → {void}`

进退操作结束时回调，可重载做后续处理

**Returns:** `void`

### `onZoomEnded`

**Signature:** `onZoomEnded () → {void}`

缩放动画结束时回调

**Returns:** `void`

### `pan`

**Signature:** `pan (dx, dy, anim, firstPersonMode) → {void}`

上下左右四个方向的平移，本质为eye和center同时做四个方向的相同偏移量，

dx左右偏移参数，dy上下偏移参数，dx和dy一般代表屏幕移动像素，

Graph3dView自动会换算成合理的3D空间逻辑坐标偏移量。

firstPersonMode参数为空时则默认采用Graph3dView#isFirstPersonMode()当前值，

如果为第一人称模式调用pan操作，该函数会考虑Graph3dView#getBoundaries()边界限制。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `dx` | number |  |
| `dy` | number |  |
| `anim` | boolean
\|

[AnimOption](global.md#AnimOption) | <optional> |
| `firstPersonMode` | boolean | <optional> |

**Returns:** `void`

### `preventDefaultWhenInteractive`

**Signature:** `preventDefaultWhenInteractive (data) → {boolean}`

判断节点是否可交互时是否阻止默认场景交互行为

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `boolean`

### `redraw`

**Signature:** `redraw () → {void}`

重绘拓扑

**Returns:** `void`

### `refreshShadow`

**Signature:** `refreshShadow () → {void}`

刷新阴影

**Returns:** `void`

### `regenerateMipmap`

**Signature:** `regenerateMipmap (gl, texture) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gl` | WebGL2RenderingContext |  |
| `texture` | WebGLTexture |  |

**Returns:** `void`

### `removeCesiumAllImageryProviders`

**Signature:** `removeCesiumAllImageryProviders () → {void}`

移除所有底图

**Returns:** `void`

### `removeFromDOM`

**Signature:** `removeFromDOM () → {void}`

将组件从父节点中移除

**Returns:** `void`

### `removeInteractorListener`

**Signature:** `removeInteractorListener (listener, scope) → {void}`

删除交互事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `removePropertyChangeListener`

**Signature:** `removePropertyChangeListener (listener, scope) → {void}`

删除自身属性变化事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `removeSelection`

**Signature:** `removeSelection () → {void}`

删除所有选中的图元

**Returns:** `void`

### `removeViewListener`

**Signature:** `removeViewListener (listener, scope) → {void}`

删除视图事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `renderEnvToCube`

**Signature:** `renderEnvToCube (width, height, side, textureWidth) → {void}`

将 Env 转化为立方体

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number |  |
| `height` | number |  |
| `side` | string |  |
| `textureWidth` | number |  |

**Returns:** `void`

### `reset`

**Signature:** `reset () → {void}`

复位函数，调用该函数将eye、center和up三个变量设置为Default上对应的 graph3dViewCenter、graph3dViewEye和graph3dViewUp初始默认值。

**Returns:** `void`

### `rotate`

**Signature:** `rotate (leftRight, upDown, anim, firstPersonMode) → { AnimInstance }`

上下左右四个方位旋转一定角度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `leftRight` | number |  |
| `upDown` | number |  |
| `anim` | boolean
\|

[AnimOption](global.md#AnimOption) | <optional> |
| `firstPersonMode` | boolean | <optional> |

**Returns:** `[AnimInstance](global.md#AnimInstance)`

### `selectAll`

**Signature:** `selectAll () → {void}`

选中拓扑中所有图元

**Returns:** `void`

### `serialize`

**Signature:** `serialize (space) → {string}`

返回数据模型的序列化内容

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `space` | number | <optional> |

**Returns:** `string`

### `setAspect`

**Signature:** `setAspect (v) → {void}`

设置截头锥体的宽高比，该参数默认自动根据屏幕的宽高比决定，一般不需要设置。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number |  |

**Returns:** `void`

### `setAutoMakeVisible`

**Signature:** `setAutoMakeVisible (v) → {void}`

设置当选中图元时，是否自动平移拓扑以确保该图元出现在可见区域内

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setAxisXColor`

**Signature:** `setAxisXColor (color) → {void}`

设置x轴线颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |

**Returns:** `void`

### `setAxisYColor`

**Signature:** `setAxisYColor (color) → {void}`

设置y轴线颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |

**Returns:** `void`

### `setAxisZColor`

**Signature:** `setAxisZColor (color) → {void}`

设置z轴线颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |

**Returns:** `void`

### `setBatchBlendDisabled`

**Signature:** `setBatchBlendDisabled (disabled) → {void}`

设置批量染色是否禁用

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `disabled` | boolean |  |

**Returns:** `void`

### `setBatchBrightnessDisabled`

**Signature:** `setBatchBrightnessDisabled (disabled) → {void}`

设置批量亮度是否禁用

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `disabled` | boolean |  |

**Returns:** `void`

### `setBatchColorDisabled`

**Signature:** `setBatchColorDisabled (disabled) → {void}`

设置批量颜色是否禁用

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `disabled` | boolean |  |

**Returns:** `void`

### `setBatchInfoMap`

**Signature:** `setBatchInfoMap (name, info) → {void}`

根据批量名称设置批量数据信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 批量名称 |
| `info` | any | 批量信息 |

**Returns:** `void`

### `setBatchInstancedDisabled`

**Signature:** `setBatchInstancedDisabled (disabled) → {void}`

是否禁用批量同质

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `disabled` | boolean |  |

**Returns:** `void`

### `setBlockSelectable`

**Signature:** `setBlockSelectable (disabled) → {void}`

设置 block 是否可选中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `disabled` | boolean |  |

**Returns:** `void`

### `setBoundaries`

**Signature:** `setBoundaries (boundaries) → {void}`

设置碰撞边界

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `boundaries` | Array.<Array.<number>> | 边界数组 |

**Returns:** `void`

### `setBufferGCInterval`

**Signature:** `setBufferGCInterval (interval) → {void}`

设置 3D 中空的 Buffer 垃圾回收释放间隔

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `interval` | number | 间隔时间 |

**Returns:** `void`

### `setCenter`

**Signature:** `setCenter (center) → {void}`

设置中心点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `center` | Array.<number> | 中心点坐标，格式：[x, y, z] |

**Returns:** `void`

### `setCenterAxisVisible`

**Signature:** `setCenterAxisVisible (v) → {void}`

设置是否显示中心点轴线

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setCesiumMouseInteractorMode`

**Signature:** `setCesiumMouseInteractorMode (type) → {void}`

修改鼠标默认交互

HT: 左右键旋转，中键平移

GIS: 左键平移，右键旋转

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `type` | string | <optional> |

**Returns:** `void`

### `setCurrentSubGraph`

**Signature:** `setCurrentSubGraph (subGraph) → {void}`

设置当前子网

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `subGraph` | [ht.SubGraph](ht.SubGraph.md) | 子网对象 |

**Returns:** `void`

### `setCursor`

**Signature:** `setCursor (style) → {void}`

设置鼠标样式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `style` | string | 鼠标样式 |

**Returns:** `void`

### `setCustomShadowProcess`

**Signature:** `setCustomShadowProcess (ShadowProcess) → {void}`

设置用户自定义阴影渲染

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `ShadowProcess` | any |  |

**Returns:** `void`

### `setDashDisabled`

**Signature:** `setDashDisabled (disabled) → {void}`

设置虚线是否禁用

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `disabled` | boolean |  |

**Returns:** `void`

### `setDataModel`

**Signature:** `setDataModel (dataModel) → {void}`

设置绑定的数据模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `dataModel` | [ht.DataModel](ht.DataModel.md) |  |

**Returns:** `void`

### `setDevicePixelRatio`

**Signature:** `setDevicePixelRatio (ratio) → {void}`

设置设备像素比

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `ratio` | number | 像素比 |

**Returns:** `void`

### `setDisabled`

**Signature:** `setDisabled (value, iconUrl) → {void}`

设置组件是否处于不可用状态，处于不可用状态时不能进行任何操作并且会遮挡一层蒙板

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | boolean |  |
| `iconUrl` | string | <optional> |

**Returns:** `void`

### `setEditable`

**Signature:** `setEditable (editable) → {void}`

设置拓扑中的图元是否可编辑

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `editable` | boolean |  |

**Returns:** `void`

### `setEditableFunc`

**Signature:** `setEditableFunc (func) → {void}`

设置编辑过滤器函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | function | 过滤器函数 |

**Returns:** `void`

### `setEditHelperDisabled`

**Signature:** `setEditHelperDisabled (disabled) → {void}`

设置 EditHelper 是否禁用

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `disabled` | boolean |  |

**Returns:** `void`

### `setEditSizeColor`

**Signature:** `setEditSizeColor (color) → {void}`

设置大小编辑控制条的颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |

**Returns:** `void`

### `setEye`

**Signature:** `setEye (eye) → {void}`

设置眼睛（或Camera）所在位置，默认值为[0, 300, 1000]

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `eye` | Array.<number> | 眼睛位置坐标，格式[x, y, z] |

**Returns:** `void`

### `setFar`

**Signature:** `setFar (far) → {void}`

设置远端截面位置，默认值为10000

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `far` | number |  |

**Returns:** `void`

### `setFirstPersonMode`

**Signature:** `setFirstPersonMode (mode) → {void}`

设置第一人称模式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `mode` | boolean |  |

**Returns:** `void`

### `setFlowBlendMode`

**Signature:** `setFlowBlendMode (mode) → {void}`

设置流光染色模式。模式有：叠加RGB(addRGB)；叠加RGBA(addRGBA)；覆盖A(overrideA)；覆盖RGB(overrideRGB)；覆盖RGBA(overrideRGBA)；相乘RGB(multiplyRGB)；相乘RGBA(multiplyRGBA) 。默认为: addRGB

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `mode` | string | 模式 |

**Returns:** `void`

### `setFocus`

**Signature:** `setFocus (event) → {void}`

设置视图聚焦

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | UIEvent | <optional> |

**Returns:** `void`

### `setFogColor`

**Signature:** `setFogColor (color) → {void}`

设置雾化颜色，默认值为：white

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |

**Returns:** `void`

### `setFogDensity`

**Signature:** `setFogDensity (density) → {void}`

设置雾化强度，默认值为：0.0005

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `density` | number | 雾化强度 |

**Returns:** `void`

### `setFogDisabled`

**Signature:** `setFogDisabled (disabled) → {void}`

设置雾化是否禁用

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `disabled` | boolean |  |

**Returns:** `void`

### `setFogFar`

**Signature:** `setFogFar (far) → {void}`

设置雾化远端距离

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `far` | number | 远端距离 |

**Returns:** `void`

### `setFogMode`

**Signature:** `setFogMode (mode) → {void}`

设置雾化模式，可设置为线性linear、标准exp2两种模式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `mode` | "linear"
\|

"exp2" |  |

**Returns:** `void`

### `setFogNear`

**Signature:** `setFogNear (near) → {void}`

设置雾化近端距离

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `near` | number | 近端距离 |

**Returns:** `void`

### `setFovy`

**Signature:** `setFovy (fovy) → {void}`

设置垂直方向的视觉张角弧度，默认值为Math.PI/4

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `fovy` | number |  |

**Returns:** `void`

### `setFpsLimit`

**Signature:** `setFpsLimit (category, fps) → {void}`

设置限制帧率

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `category` | "render"
\|

"pick"
\|

"shadow" | 类别，主渲染 render / 选择 pick / 阴影 shadow |
| `fps` | number | 帧率 |

**Returns:** `void`

### `setGridColor`

**Signature:** `setGridColor (color) → {void}`

设置网格线颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |

**Returns:** `void`

### `setGridGap`

**Signature:** `setGridGap (gap) → {void}`

设置网格线间距

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gap` | number |  |

**Returns:** `void`

### `setGridSize`

**Signature:** `setGridSize (size) → {void}`

设置网格行列数，默认为40

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `size` | number |  |

**Returns:** `void`

### `setGridVisible`

**Signature:** `setGridVisible (v) → {void}`

设置是否显示网格

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setHeadlightAmbientIntensity`

**Signature:** `setHeadlightAmbientIntensity (AmbientIntensity) → {void}`

设置头灯环境光比例，默认为0.7，即无论灯的角度，头灯都会贡献70%的环境光，剩下30%根据灯的角度决定强弱

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `AmbientIntensity` | number | 头灯环境光比例 |

**Returns:** `void`

### `setHeadlightColor`

**Signature:** `setHeadlightColor (color) → {void}`

设置头灯的颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |

**Returns:** `void`

### `setHeadlightDirection`

**Signature:** `setHeadlightDirection (direction) → {void}`

设置头灯方向，跟随相机: camera，跟随阴影方向：shadow，任意方向：某一个点例如[0, -1, 0]。默认跟随相机 camera

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `direction` | string
\|

Array.<number> |  |

**Returns:** `void`

### `setHeadlightDisabled`

**Signature:** `setHeadlightDisabled (disable) → {void}`

设置是否禁用头灯

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `disable` | boolean |  |

**Returns:** `void`

### `setHeadlightGroup`

**Signature:** `setHeadlightGroup (group) → {void}`

将头灯设置到某个灯光组中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `group` | string |  |

**Returns:** `void`

### `setHeadlightIntensity`

**Signature:** `setHeadlightIntensity (intensity) → {void}`

设置头灯强度，默认为1，大于1增强，小于1减弱

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `intensity` | number |  |

**Returns:** `void`

### `setHeadlightRange`

**Signature:** `setHeadlightRange (range) → {void}`

设置头灯影响范围，默认为0代表可照射到无穷远处，如果设置了值则光照射效果随物体远离光影而衰减

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `range` | number |  |

**Returns:** `void`

### `setHeadlightRatioForPhysicalMaterial`

**Signature:** `setHeadlightRatioForPhysicalMaterial (ratio) → {void}`

设置头灯材质系数，默认值为 0.5

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `ratio` | number |  |

**Returns:** `void`

### `setHeight`

**Signature:** `setHeight (height) → {void}`

设置布局高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 高度值 |

**Returns:** `void`

### `setHighlightColor`

**Signature:** `setHighlightColor (color) → {void}`

设置当前高亮的颜色，默认为rgba(190, 210, 250, 1)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |

**Returns:** `void`

### `setHighlightEdgeDetection`

**Signature:** `setHighlightEdgeDetection (edgeDetection) → {void}`

设置边缘算子

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `edgeDetection` | "sobel"
\|

"roberts"
\|

"laplacian"
\|

"freichen"
\|

"morphological" |  |

**Returns:** `void`

### `setHighlightGlow`

**Signature:** `setHighlightGlow (glow) → {void}`

设置高亮边缘模糊，默认为0.8

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `glow` | number |  |

**Returns:** `void`

### `setHighlightMode`

**Signature:** `setHighlightMode (mode) → {void}`

设置当前高亮的模式，默认为style。包括：disabled关闭高亮，selected选中高亮，hover悬浮高亮，style风格设置高亮

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `mode` | string |  |

**Returns:** `void`

### `setHighlightRatio`

**Signature:** `setHighlightRatio (ratio) → {void}`

设置高亮采样的时候进行超采样

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `ratio` | boolean |  |

**Returns:** `void`

### `setHighlightStrength`

**Signature:** `setHighlightStrength (strength) → {void}`

设置高亮强度，默认是 2

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `strength` | number |  |

**Returns:** `void`

### `setHighlightType`

**Signature:** `setHighlightType (type) → {void}`

设置高亮类型 hard: 硬， soft 软

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `type` | "hard"
\|

"soft" |  |

**Returns:** `void`

### `setHighlightWidth`

**Signature:** `setHighlightWidth (width) → {void}`

设置当前高亮的线宽，默认为0.8

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number |  |

**Returns:** `void`

### `setHoverDelay`

**Signature:** `setHoverDelay (delay) → {void}`

设置悬停触发延迟事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `delay` | number |  |

**Returns:** `void`

### `setInteractors`

**Signature:** `setInteractors (interactors) → {void}`

设置交互器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `interactors` | [ht.List](ht.List.md)
\|

Array.<[ht.graph3d.Interactor](ht.graph3d.Interactor.md)> | 交互器对象集合 |

**Returns:** `void`

### `setIntersectReverseCull`

**Signature:** `setIntersectReverseCull (v) → {void}`

设置是否剔除背面的拾取

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setMouseRoamable`

**Signature:** `setMouseRoamable (v) → {void}`

设置是否使用鼠标漫游，默认为true, 如果改为false, 则鼠标左键右键都不支持前进后退的操作功能，

但左键可拖拽编辑图元，右键可改变视角方向，采用这样的方式一般会结合键盘w|s|a|d按键进行漫游操作

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setMovableFunc`

**Signature:** `setMovableFunc (func) → {void}`

设置移动过滤器函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | function | 过滤器函数 |

**Returns:** `void`

### `setMoveStep`

**Signature:** `setMoveStep (v) → {void}`

设置移动漫游步进

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number |  |

**Returns:** `void`

### `setNear`

**Signature:** `setNear (v) → {void}`

设置近端截面位置，默认值为10

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number |  |

**Returns:** `void`

### `setOITPassCount`

**Signature:** `setOITPassCount (count) → {void}`

设置 OIT 的 render pass 数量

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `count` | number |  |

**Returns:** `void`

### `setOpaqueSortable`

**Signature:** `setOpaqueSortable () → {boolean}`

是否开启控制对不透明的物体启用排序功能

**Returns:** `boolean`

### `setOpaqueSortable1`

**Signature:** `setOpaqueSortable (boolValue) → {void}`

用于控制是否对不透明的物体也启用排序

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `boolValue` | boolean |  |

**Returns:** `void`

### `setOriginAxisVisible`

**Signature:** `setOriginAxisVisible (v) → {void}`

设置是否显示坐标原点[0,0,0]轴线

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setOrtho`

**Signature:** `setOrtho (v) → {void}`

设置是否使用正交投影

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setOrthoWidth`

**Signature:** `setOrthoWidth (width) → {void}`

设置正交投影宽度，默认为2000

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number |  |

**Returns:** `void`

### `setOrthoZoom`

**Signature:** `setOrthoZoom (increment, anim) → {void}`

设置正交相机的 Zoom

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `increment` | number |  |
| `anim` | boolean
\|

[AnimOption](global.md#AnimOption) | <optional> |

**Returns:** `void`

### `setPannable`

**Signature:** `setPannable (v) → {void}`

设置是否允许平移操作

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean | 是否可平移 |

**Returns:** `void`

### `setPickAsync`

**Signature:** `setPickAsync (isAsync) → {void}`

设置是否异步选择，异步选择时 CPU 不会因等待 GPU 而进入 pending 状态以换取一定的优势，对应的可能会因为延迟导致选择的可能是上一帧的 buffer

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `isAsync` | boolean | 是否异步 |

**Returns:** `void`

### `setPickerResolution`

**Signature:** `setPickerResolution (pickerResolution) → {void}`

设置 Picker 的精度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pickerResolution` | number |  |

**Returns:** `void`

### `setPostProcessingRenderTargetEnabled`

**Signature:** `setPostProcessingRenderTargetEnabled (v) → {void}`

设置是否启用离屏 RT 管线

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setPostProcessingValue`

**Signature:** `setPostProcessingValue (module, name, value) → {void}`

设置后处理模块的属性值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `module` | string |  |
| `name` | string |  |
| `value` | any |  |

**Returns:** `void`

### `setRectSelectable`

**Signature:** `setRectSelectable (v) → {void}`

设置拓扑上是否允许框选操作

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setRectSelectBackground`

**Signature:** `setRectSelectBackground (color) → {void}`

设置框选选择框的背景色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setRenderLayerInfo`

**Signature:** `setRenderLayerInfo (layerName, info) → {void}`

根据层级名称设置层级信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `layerName` | string | 层级名称 |
| `info` | [RenderLayerInfo](global.md#RenderLayerInfo) | 层级信息 |

**Returns:** `void`

### `setRenderLayerInfoMap`

**Signature:** `setRenderLayerInfoMap (layerInfo) → {void}`

设置层级信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `layerInfo` | Object | 层级信息 |

**Returns:** `void`

### `setResettable`

**Signature:** `setResettable (v) → {void}`

设置是否允许通过空格将拓扑复位

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setRoamingWalkable`

**Signature:** `setRoamingWalkable (able) → {void}`

设置在 FirstPersonMode 模式下，roaming 时是否同时 walk

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `able` | boolean |  |

**Returns:** `void`

### `setRotatable`

**Signature:** `setRotatable (v) → {void}`

设置是否可旋转

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setRotateMaxPhi`

**Signature:** `setRotateMaxPhi (rotate) → {void}`

设置限制交互时的最大仰角

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `rotate` | number | 角度 |

**Returns:** `void`

### `setRotateMinPhi`

**Signature:** `setRotateMinPhi (rotate) → {void}`

设置限制交互时的最小仰角

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `rotate` | number | 角度 |

**Returns:** `void`

### `setRotateStep`

**Signature:** `setRotateStep (v) → {void}`

设置旋转步进

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number |  |

**Returns:** `void`

### `setRotationEditableFunc`

**Signature:** `setRotationEditableFunc (func) → {void}`

设置图元是否可编辑旋转过滤器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | function |  |

**Returns:** `void`

### `setSelectableFunc`

**Signature:** `setSelectableFunc (func) → {void}`

设置选择过滤器函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | function | 过滤器函数 |

**Returns:** `void`

### `setSelectionModelShared`

**Signature:** `setSelectionModelShared (v) → {void}`

设置拓扑是否共享选中模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setShaderGCInterval`

**Signature:** `setShaderGCInterval (frames) → {void}`

一个 Shader 多少帧之后没有被激活会被 GC 垃圾回收掉

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `frames` | number |  |

**Returns:** `void`

### `setShadowBias`

**Signature:** `setShadowBias (bias) → {void}`

设置阴影 bias 偏移

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `bias` | number | bias 偏移 |

**Returns:** `void`

### `setShadowBounding`

**Signature:** `setShadowBounding (bounding) → {void}`

设置阴影区域

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `bounding` | Array.<any> |  |

**Returns:** `void`

### `setShadowCascades`

**Signature:** `setShadowCascades (cascade) → {void}`

设置多级阴影 0：关闭，1.2.3.4 对应 1 级、2 级、3 级、4 级

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `cascade` | number |  |

**Returns:** `void`

### `setShadowCascades1`

**Signature:** `setShadowCascades (cascades) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `cascades` | number |  |

**Returns:** `void`

### `setShadowColor`

**Signature:** `setShadowColor (color) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |

**Returns:** `void`

### `setShadowDegreeX`

**Signature:** `setShadowDegreeX (x) → {void}`

设置阴影 X 轴角度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | any | X 轴角度 |

**Returns:** `void`

### `setShadowDegreeZ`

**Signature:** `setShadowDegreeZ (z) → {void}`

设置阴影 Y 轴角度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `z` | number | Y 轴角度 |

**Returns:** `void`

### `setShadowIntensity`

**Signature:** `setShadowIntensity (intensity) → {void}`

设置阴影强度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `intensity` | any |  |

**Returns:** `void`

### `setShadowQuality`

**Signature:** `setShadowQuality (quality) → {void}`

设置阴影质量 low：低，medium：中，high：高，ultra：极高

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `quality` | any |  |

**Returns:** `void`

### `setShadowRadius`

**Signature:** `setShadowRadius (radius) → {void}`

设置阴影柔化半径

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `radius` | number |  |

**Returns:** `void`

### `setShadowType`

**Signature:** `setShadowType (type) → {void}`

设置阴影柔化类型 none：无，hard：硬，软：soft

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `type` | any |  |

**Returns:** `void`

### `setSizeEditableFunc`

**Signature:** `setSizeEditableFunc (func) → {void}`

设置大小编辑过滤器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | function |  |

**Returns:** `void`

### `setSkybox`

**Signature:** `setSkybox (skybox) → {void}`

设置天空球节点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `skybox` | [ht.Data](ht.Data.md) |  |

**Returns:** `void`

### `setSortable`

**Signature:** `setSortable (isSort) → {void}`

设置是否开启透明排序

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `isSort` | boolean |  |

**Returns:** `void`

### `setSortFunc`

**Signature:** `setSortFunc (func) → {void}`

设置透明排序函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | Object | 排序函数 |

**Returns:** `void`

### `setTexture`

**Signature:** `setTexture (name, data, part) → {any}`

设置贴图信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 名称 |
| `data` | [ht.Data](ht.Data.md) | 节点 |
| `part` | string |  |

**Returns:** `any`

### `setToneMapping`

**Signature:** `setToneMapping (tone) → {void}`

获取色调映射，默认为：undefined。有4种类型：线性(linear)，reinhard，cineon，aces

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `tone` | string | <optional> |

**Returns:** `void`

### `setToneMappingExposure`

**Signature:** `setToneMappingExposure (exposure) → {void}`

设置色调映射曝光度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `exposure` | number | <optional> |

**Returns:** `void`

### `setToolTipEnabled`

**Signature:** `setToolTipEnabled (enable) → {void}`

设置提示是否可用

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `enable` | boolean |  |

**Returns:** `void`

### `setTransmissionEnabled`

**Signature:** `setTransmissionEnabled (enable) → {void}`

设置是否开启透射材质

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `enable` | boolean |  |

**Returns:** `void`

### `setUp`

**Signature:** `setUp (up) → {void}`

设置摄像头正上方向，该参数一般较少改动，默认值为[0, 1, 0]

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `up` | Array.<number> | 格式：[x, y, z] |

**Returns:** `void`

### `setUvClipEnabled`

**Signature:** `setUvClipEnabled (enable) → {void}`

设置是否开启 UV 裁切使能

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `enable` | boolean |  |

**Returns:** `void`

### `setViewport`

**Signature:** `setViewport (gl, x, y, width, height) → {void}`

设置视图端口

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gl` | any | 画笔对象 |
| `x` | number |  |
| `y` | number |  |
| `width` | number |  |
| `height` | number |  |

**Returns:** `void`

### `setVisibleFunc`

**Signature:** `setVisibleFunc (func) → {void}`

设置可见过滤器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | function | 过滤器函数 |

**Returns:** `void`

### `setWalkable`

**Signature:** `setWalkable (walkable) → {void}`

设置是否可进退

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `walkable` | boolean |  |

**Returns:** `void`

### `setWidth`

**Signature:** `setWidth (width) → {void}`

设置布局宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number |  |

**Returns:** `void`

### `setZoom`

**Signature:** `setZoom (increment, anim) → {void}`

缩放操作，默认操作模式意味着eye离center的远近变化，如果在Graph3dView#isOrtho()为true的正交投影情况下，缩放意味着改变Graph3dView#setOrthoWidth(width)的可视宽度范围。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `increment` | number |  |
| `anim` | boolean
\|

[AnimOption](global.md#AnimOption) | <optional> |

**Returns:** `void`

### `setZoomable`

**Signature:** `setZoomable (v) → {void}`

设置是否可缩放

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setZoomToCenter`

**Signature:** `setZoomToCenter (zoomToCenter) → {void}`

设置当前滚轮缩放是否按照Center来缩放，true为按照Center缩放，false按照鼠标缩放

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `zoomToCenter` | boolean |  |

**Returns:** `void`

### `showDebugTip`

**Signature:** `showDebugTip () → {void}`

显示调试面板

**Returns:** `void`

### `sm`

**Signature:** `sm () → { ht.SelectionModel }`

获取选中模型的缩写

**Returns:** `[ht.SelectionModel](ht.SelectionModel.md)`

### `syncCesium`

**Signature:** `syncCesium (callback) → {void}`

同步 g3d 中的数据到 Cesium 中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `callback` | function | <optional> |

**Returns:** `void`

### `syncFromDataModel`

**Signature:** `syncFromDataModel (json) → {void}`

从数据模型同步数据

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `json` | any | 数据 |

**Returns:** `void`

### `textureToCanvas`

**Signature:** `textureToCanvas (textureOrName, isLinearaColorSpace, width, height, flipY) → {HTMLCanvasElement}`

将 texture 输出到一张 canvas 上

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `textureOrName` | string
\|

[textureInfo](global.md#textureInfo) |  |
| `isLinearaColorSpace` | boolean | <optional> |
| `width` | number | <optional> |
| `height` | number | <optional> |
| `flipY` | boolean | <optional> |

**Returns:** `HTMLCanvasElement`

### `toCanvas`

**Signature:** `toCanvas (background, width, height) → {HTMLCanvasElement}`

将拓扑导出为canvas

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | string | <optional> |
| `width` | number | <optional> |
| `height` | number | <optional> |

**Returns:** `HTMLCanvasElement`

### `toDataURL`

**Signature:** `toDataURL (background, type) → {string}`

将拓扑导出为base64格式字符串

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | string | <optional> |
| `type` | string | <optional> |

**Returns:** `string`

### `toJSON`

**Signature:** `toJSON () → {any}`

将序列化数据转化成JSON格式对象

**Returns:** `any`

### `toViewPosition`

**Signature:** `toViewPosition (p3) → { Point }`

传入三维场景中的逻辑坐标，将逻辑坐标转换为屏幕坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `p3` | Array.<number> | 三维坐标数组，格式为[x, y, z] |

**Returns:** `[Point](global.md#Point)`

### `umi`

**Signature:** `umi (listener, scope) → {void}`

删除交互事件监听器，removeInteractorListener的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `ump`

**Signature:** `ump (listener, scope) → {void}`

删除自身属性变化事件监听器，removePropertyChangeListener的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `unproject`

**Signature:** `unproject (pointOrEvent, z) → {any}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pointOrEvent` | MouseEvent
\|

TouchEvent
\|

[Point3d](global.md#Point3d) |  |
| `z` | number | <optional> |

**Returns:** `any`

### `updateDOMAppendMatrix`

**Signature:** `updateDOMAppendMatrix () → {void}`

更新 DOM 追加矩阵，如果是对 gv 所在 div 一路上去的所有路径上的 div 设置过 css transform 需要设置

**Returns:** `void`

### `upSubGraph`

**Signature:** `upSubGraph () → {void}`

退出当前一级 subGraph 到上一级

**Returns:** `void`

### `validate`

**Signature:** `validate () → {void}`

立刻刷新拓扑

**Returns:** `void`

### `wakeup`

**Signature:** `wakeup () → {void}`

唤醒

**Returns:** `void`

### `walk`

**Signature:** `walk (step, anim, firstPersonMode) → {void}`

同时改变eye和center的位置，也就是eye和center在两点建立的矢量方向上同时移动相同的偏移量。

如果为第一人称模式调用walk操作，该函数会考虑Graph3dView#getBoundaries()边界限制

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `step` | number |  |
| `anim` | boolean
\|

[AnimOption](global.md#AnimOption) | <optional> |
| `firstPersonMode` | boolean | <optional> |

**Returns:** `void`

### `zoomIn`

**Signature:** `zoomIn (anim) → {void}`

相当于调用setZoom(1.3, anim)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `anim` | boolean
\|

[AnimOption](global.md#AnimOption) | <optional> |

**Returns:** `void`

### `zoomOut`

**Signature:** `zoomOut (anim) → {void}`

相当于调用setZoom(1/1.3, anim)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `anim` | boolean
\|

[AnimOption](global.md#AnimOption) | <optional> |

**Returns:** `void`
