# ht.graph.GraphView(dataModel)

- URL: https://www.hightopo.com/guide/doc/ht.graph.GraphView.html
- Version: v8.1.5
- Kind: api

## Members

### `_panning`

**Signature:** `_panning :boolean`

正在平移

## Methods

### `addBottomPainter`

**Signature:** `addBottomPainter (painter) → {void}`

增加底层Painter

拓扑组件上提供Painter接口，开发者可以使用Canvas的画笔对象自由绘制任意形状，底层Painter绘制在拓扑最下面

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `painter` | Object
\|

Object | 可传递绘制函数或者对象。为对象时在 draw 属性上实现绘制函数 |

**Returns:** `void`

### `addFlowLisenter`

**Signature:** `addFlowLisenter (listener, scope, ahead) → {void}`

添加流动相关事件监听

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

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

### `addTopPainter`

**Signature:** `addTopPainter (painter) → {void}`

增加顶层Painter

拓扑组件上提供Painter接口，开发者可以使用Canvas的画笔对象自由绘制任意形状，顶层Painter绘制在拓扑最上面

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `painter` | Object
\|

Object | 可传递绘制函数或者对象。为对象时在 draw 属性上实现绘制函数 |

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

### `adjustIndex`

**Signature:** `adjustIndex (data) → {number}`

判断阶段层级，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 节点 |

**Returns:** `number`

### `adjustTranslateX`

**Signature:** `adjustTranslateX (value) → {number}`

传入即将设置的水平平移值，返回最终设置值，可重载限制水平平移范围

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number | 原始水平平移值 |

**Returns:** `number`

### `adjustTranslateY`

**Signature:** `adjustTranslateY (value) → {number}`

传入即将设置的垂直平移值，返回最终设置值，可重载限制垂直平移范围

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number | 原始垂直平移值 |

**Returns:** `number`

### `adjustZoom`

**Signature:** `adjustZoom (value) → {number}`

传入即将修改的缩放值，返回最终运行设置的缩放值，可重载进行自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number | 原始缩放值 |

**Returns:** `number`

### `appendHTML`

**Signature:** `appendHTML (html, ignoreParentExist) → {boolean}`

追加 dom 元素到视图的根 dom 下，并返回是否追加成功

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `html` | any |  |
| `ignoreParentExist` | boolean | <optional> |

**Returns:** `boolean`

### `autoScroll`

**Signature:** `autoScroll (e, lastClientPoint) → {void}`

自动根据交互事件位置滚动画布

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | WheelEvent |  |
| `lastClientPoint` | [Point](global.md#Point) |  |

**Returns:** `void`

### `calculateAttachPoint`

**Signature:** `calculateAttachPoint (data, point) → {any}`

判断距离节点最近的吸附点信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 节点 |
| `point` | [Point](global.md#Point) | 要判断的坐标点 |

**Returns:** `any`

### `calculateClosestPoint`

**Signature:** `calculateClosestPoint (data, point, transform) → {any}`

获取节点上距离 point 最近的点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `point` | object |  |
| `transform` | boolean | <optional> |

**Returns:** `any`

### `calculateEdgePosition`

**Signature:** `calculateEdgePosition (edge, point, disableSnap) → {any}`

判断所在位置离连线最近的位置，可能是一个拐点，也可能是一个百分比值, 别名: [getNeareastPositionOfPath](ht.graph.GraphView.md#getNeareastPositionOfPath)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `edge` | [ht.Edge](ht.Edge.md) | 连线 |
| `point` | [Point](global.md#Point) | 位置点 |
| `disableSnap` | boolean | true 自由地纯计算最接近的点；false 足够靠近则优先拐点 |

**Returns:** `any`

### `calculateEdgePosition1`

**Signature:** `calculateEdgePosition (edge, point, disableSnap, eventOrPoint) → {any}`

判断所在位置离连线最近的位置，可能是一个拐点，也可能是一个百分比值, 别名: [getNeareastPositionOfPath](ht.graph.GraphView.md#getNeareastPositionOfPath)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `edge` | [ht.Edge](ht.Edge.md) | 连线 |
| `point` | [Point](global.md#Point) | 位置点 |
| `disableSnap` | boolean | true 自由地纯计算最接近的点；false 足够靠近则优先拐点 |
| `eventOrPoint` | any | 鼠标事件或屏幕坐标点 |

**Returns:** `any`

### `calculateLength`

**Signature:** `calculateLength (data, transform) → {number}`

计算节点长度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `transform` | boolean | <optional> |

**Returns:** `number`

### `calculatePointLength`

**Signature:** `calculatePointLength (data, point, tolerance, transform) → {number}`

获取点所在长度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `point` | object |  |
| `tolerance` | number | <optional> |
| `transform` | boolean | <optional> |

**Returns:** `number`

### `checkDoubleClickOnNote`

**Signature:** `checkDoubleClickOnNote (e, data) → {boolean}`

判断交互事件是否在对应节点上双击

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | MouseEvent
\|

TouchEvent |  |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `boolean`

### `countFrame`

**Signature:** `countFrame () → {number}`

计数帧

**Returns:** `number`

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

### `disableDashFlow`

**Signature:** `disableDashFlow () → {void}`

停止虚线流动

**Returns:** `void`

### `disableDirtyRect`

**Signature:** `disableDirtyRect () → {void}`

关闭脏矩形(一旦 disable，可能会有性能问题)

**Returns:** `void`

### `disableFlow`

**Signature:** `disableFlow () → {void}`

停止流动

**Returns:** `void`

### `disableToolTip`

**Signature:** `disableToolTip () → {void}`

关闭ToolTip功能

**Returns:** `void`

### `dispose`

**Signature:** `dispose () → {void}`

销毁场景

**Returns:** `void`

### `dm`

**Signature:** `dm () → { ht.DataModel }`

获取[getDataModel](ht.SelectionModel.md#getDataModel)的缩写

**Returns:** `[ht.DataModel](ht.DataModel.md)`

### `dm1`

**Signature:** `dm (dataModel) → {void}`

设置数据模型 [getDataModel](ht.SelectionModel.md#getDataModel)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `dataModel` | [ht.DataModel](ht.DataModel.md) |  |

**Returns:** `void`

### `drawData`

**Signature:** `drawData (g, data, rect) → {void}`

绘制数据

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D |  |
| `data` | [ht.Data](ht.Data.md) |  |
| `rect` | [Rect](global.md#Rect) |  |

**Returns:** `void`

### `each`

**Signature:** `each (func, scope) → {void}`

提供一个回调函数遍历此拓扑中的图元，与DataModel上的each方法不同，此方法还考虑了拓扑中的Layer，从低Layer向高Layer遍历

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | Object |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `enableDashFlow`

**Signature:** `enableDashFlow (interval) → {void}`

启动虚线流动，默认为 false，interval 表示流动的时间间隔

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `interval` | number | <optional> |

**Returns:** `void`

### `enableDirtyRect`

**Signature:** `enableDirtyRect () → {void}`

启用脏矩形

**Returns:** `void`

### `enableFlow`

**Signature:** `enableFlow (interval) → {void}`

启动流动，默认为 false，interval 表示流动的时间间隔

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `interval` | number | <optional> |

**Returns:** `void`

### `enableToolTip`

**Signature:** `enableToolTip () → {void}`

启用ToolTip

**Returns:** `void`

### `fi`

**Signature:** `fi (event) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any |  |

**Returns:** `void`

### `fireInteractorEvent`

**Signature:** `fireInteractorEvent (event) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any |  |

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

### `fireViewEvent`

**Signature:** `fireViewEvent (event) → {void}`

派发 View 事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any |  |

**Returns:** `void`

### `fitContent`

**Signature:** `fitContent (anim, padding, notZoomIn) → {void}`

缩放平移整个拓扑以展示所有的图元

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `anim` | boolean
\|

[AnimOption](global.md#AnimOption) | <optional> |
| `padding` | number | <optional> |
| `notZoomIn` | boolean | <optional> |

**Returns:** `void`

### `fitData`

**Signature:** `fitData (data, anim, padding, notZoomIn, retry) → {void}`

缩放平移整个拓扑以展示参数Data

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `anim` | boolean
\|

[AnimOption](global.md#AnimOption) | <optional> |
| `padding` | number | <optional> |
| `notZoomIn` | boolean | <optional> |
| `retry` | boolean | <optional> |

**Returns:** `void`

### `fitRect`

**Signature:** `fitRect (rect, anim, notZoomIn) → {void}`

缩放平移整个拓扑以展示矩形范围内的图元

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `rect` | [Rect](global.md#Rect) |  |
| `anim` | boolean
\|

[AnimOption](global.md#AnimOption) | <optional> |
| `notZoomIn` | boolean | <optional> |

**Returns:** `void`

### `fitSelection`

**Signature:** `fitSelection (padding, anim, notZoomIn) → { AnimInstance }`

缩放平移整个拓扑以展示选中的所有图元

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `padding` | number | <optional> |
| `anim` | boolean
\|

[AnimOption](global.md#AnimOption) | <optional> |
| `notZoomIn` | boolean | <optional> |

**Returns:** `[AnimInstance](global.md#AnimInstance)`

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

### `getAnchorEditableFunc`

**Signature:** `getAnchorEditableFunc () → {function}`

获取锚点可编辑过滤器

**Returns:** `function`

### `getAttachPoints`

**Signature:** `getAttachPoints (data) → {any}`

返回节点的吸附点信息，默认优先得到 style 中的 attach.points，若无则返回矢量定义上的 attachPoints 信息，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `any`

### `getAttachStyle`

**Signature:** `getAttachStyle (data) → {string}`

获取目标 data 的吸附方式，可选值：close-足够接近，默认；strict-最

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `string`

### `getAutoScrollZone`

**Signature:** `getAutoScrollZone () → {number}`

获取自动滚动区域，当鼠标距离拓扑边缘小于这个值时，拓扑自动滚动(调整translateX或translateY)

**Returns:** `number`

### `getBodyColor`

**Signature:** `getBodyColor (data) → {string}`

获取图元body的染色，可重载此方法返回自定义的颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 要染色的图元 |

**Returns:** `string`

### `getBorderColor`

**Signature:** `getBorderColor (data) → {string}`

获取图元边框颜色，可重载此方法返回自定义的颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 要染色的图元 |

**Returns:** `string`

### `getBottomPainters`

**Signature:** `getBottomPainters () → { ht.List }`

获取所有底层绘制器

**Returns:** `[ht.List](ht.List.md)`

### `getBoundsForGroup`

**Signature:** `getBoundsForGroup (child) → {any}`

获取Group内child的尺寸范围，这个尺寸参与计算Group的大小

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `child` | [ht.Data](ht.Data.md) | 子节点 |

**Returns:** `any`

### `getCanvas`

**Signature:** `getCanvas () → {HTMLCanvasElement}`

获取拓扑的画布

**Returns:** `HTMLCanvasElement`

### `getClass`

**Signature:** `getClass () → {function}`

获取类声明(构造函数)

**Returns:** `function`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类全名，继承Data并希望序列化时应该重写此方法返回子类的类名字符串

**Returns:** `string`

### `getClipBounds`

**Signature:** `getClipBounds () → {any}`

获取裁切界限

**Returns:** `any`

### `getClipTarget`

**Signature:** `getClipTarget (data) → { ht.Node }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Node](ht.Node.md) |  |

**Returns:** `[ht.Node](ht.Node.md)`

### `getContentRect`

**Signature:** `getContentRect () → { Rect }`

获取拓扑中所有图元占用的矩形区域

**Returns:** `[Rect](global.md#Rect)`

### `getCoreInteractor`

**Signature:** `getCoreInteractor () → {any}`

获取核心交互器

**Returns:** `any`

### `getCurrentConnectActionType`

**Signature:** `getCurrentConnectActionType () → {string}`

获取当前的连接动作类型，配合 Default 上的 getConnectAction 和 setConnectAction 使用

**Returns:** `string`

### `getCurrentSubGraph`

**Signature:** `getCurrentSubGraph () → { ht.SubGraph }`

获取当前子网

**Returns:** `[ht.SubGraph](ht.SubGraph.md)`

### `getDashFlowInterval`

**Signature:** `getDashFlowInterval () → {number}`

获取虚线流动时间间隔

**Returns:** `number`

### `getDataAt`

**Signature:** `getDataAt (pointOrEvent, filter, range) → { ht.Data }`

传入逻辑坐标点或者交互event事件参数，返回当前点下的图元，filter可进行过滤

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pointOrEvent` | MouseEvent
\|

TouchEvent
\|

[Point](global.md#Point) |  |
| `filter` | function | <optional> |
| `range` | number | <optional> |

**Returns:** `[ht.Data](ht.Data.md)`

### `getDataInfoAt`

**Signature:** `getDataInfoAt (pointOrEvent, filter, range) → {any}`

传入逻辑坐标点或者交互event事件参数，返回当前点下的图元及part信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pointOrEvent` | MouseEvent
\|

TouchEvent
\|

[Point](global.md#Point) |  |
| `filter` | function | <optional> |
| `range` | any | <optional> |

**Returns:** `any`

### `getDataModel`

**Signature:** `getDataModel () → { ht.DataModel }`

获取绑定的数据模型

**Returns:** `[ht.DataModel](ht.DataModel.md)`

### `getDatasInRect`

**Signature:** `getDatasInRect (rect, intersects, selectable) → { ht.List }`

获取逻辑坐标区域内的图元

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `rect` | [Rect](global.md#Rect) |  |
| `intersects` | boolean | <optional> |
| `selectable` | boolean | <optional> |

**Returns:** `[ht.List](ht.List.md)`

### `getDataUI`

**Signature:** `getDataUI (data) → {any}`

返回节点绘制信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 节点 |

**Returns:** `any`

### `getDataUI1`

**Signature:** `getDataUI (data) → {any}`

获取图元的UI类

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `any`

### `getDataUIBounds`

**Signature:** `getDataUIBounds (data) → {any}`

获取图元UI的绘制范围

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `any`

### `getDebugTip`

**Signature:** `getDebugTip () → {string}`

获取调试信息

**Returns:** `string`

### `getDisabledDiv`

**Signature:** `getDisabledDiv () → {HTMLElement}`

返回禁用遮罩层 div

**Returns:** `HTMLElement`

### `getEdgeInfo`

**Signature:** `getEdgeInfo (edge) → {any}`

获取连线的绘制信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `edge` | [ht.Edge](ht.Edge.md) |  |

**Returns:** `any`

### `getEdgeSourcePosition`

**Signature:** `getEdgeSourcePosition (edge) → { Point }`

获取连线起始节点连接点位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `edge` | [ht.Edge](ht.Edge.md) | 连线 |

**Returns:** `[Point](global.md#Point)`

### `getEdgeTargetPosition`

**Signature:** `getEdgeTargetPosition (edge) → { Point }`

获取连线结束节点连接点位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `edge` | [ht.Edge](ht.Edge.md) | 连线 |

**Returns:** `[Point](global.md#Point)`

### `getEditableFunc`

**Signature:** `getEditableFunc () → {function}`

获取编辑过滤器函数

**Returns:** `function`

### `getEditInteractor`

**Signature:** `getEditInteractor () → { ht.graph.EditInteractor }`

获取编辑交互器

**Returns:** `[ht.graph.EditInteractor](ht.graph.EditInteractor.md)`

### `getEditPointBackground`

**Signature:** `getEditPointBackground () → {string}`

获取编辑交互器中编辑点的背景色

**Returns:** `string`

### `getEditPointBorderColor`

**Signature:** `getEditPointBorderColor () → {string}`

获取编辑交互器中编辑点的边框颜色

**Returns:** `string`

### `getEditPointSize`

**Signature:** `getEditPointSize () → {number}`

获取编辑交互器中编辑点的尺寸

**Returns:** `number`

### `getEditStyle`

**Signature:** `getEditStyle (name) → {any}`

获取交互样式值，必须 gv.setEditable(true) 时才有效

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |

**Returns:** `any`

### `getFlowableFunc`

**Signature:** `getFlowableFunc () → {Object}`

获取流动的过滤函数

**Returns:** `Object`

### `getFlowInterval`

**Signature:** `getFlowInterval () → {number}`

获取流动的时间间隔

**Returns:** `number`

### `getFpsLimit`

**Signature:** `getFpsLimit () → {number}`

获取限制帧率

**Returns:** `number`

### `getFullscreenDatas`

**Signature:** `getFullscreenDatas () → {Object}`

获取DataModel中设置了全屏(s:fullscreen)的图元

**Returns:** `Object`

### `getHeight`

**Signature:** `getHeight () → {number}`

获取拓扑组件的布局高度

**Returns:** `number`

### `getHoverDelay`

**Signature:** `getHoverDelay () → {number}`

获取悬停延迟时间，若无设置使用 ht.Default.hoverDelay

**Returns:** `number`

### `getHScrollBar`

**Signature:** `getHScrollBar () → {HTMLDivElement}`

获取横向滚动条的 div 对象

**Returns:** `HTMLDivElement`

### `getIconInfoAt`

**Signature:** `getIconInfoAt (pointOrEvent, data) → {any}`

传入逻辑坐标点或者交互event事件参数、图元对象，判断当前点下的icon信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pointOrEvent` | MouseEvent
\|

TouchEvent
\|

[Point](global.md#Point) | 逻辑坐标点或交互事件对象(如鼠标事件对象) |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `any`

### `getImage`

**Signature:** `getImage (data) → {any}`

获取节点图片，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `any`

### `getInteractors`

**Signature:** `getInteractors () → { ht.List }`

获取交互器

**Returns:** `[ht.List](ht.List.md)`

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

### `getLayers`

**Signature:** `getLayers () → {Array.< LayerConfig >}`

获取拓扑中已定义的层

**Returns:** `Array.<[LayerConfig](global.md#LayerConfig)>`

### `getLayersInfo`

**Signature:** `getLayersInfo () → {Record}`

获得所有的层

**Returns:** `Record`

### `getLogicalPoint`

**Signature:** `getLogicalPoint (event) → { Point }`

传入HTML事件对象，将事件坐标转换为拓扑中的逻辑坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | MouseEvent
\|

TouchEvent
\|

[Point](global.md#Point) | 事件对象 |

**Returns:** `[Point](global.md#Point)`

### `getMovableFunc`

**Signature:** `getMovableFunc () → {function}`

获取移动过滤器函数

**Returns:** `function`

### `getMoveMode`

**Signature:** `getMoveMode (e, moveData) → {string}`

获取指定节点的移动模式，值可为：x、y、xy ，表示可横向、纵向、任意方向移动

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | any |  |
| `moveData` | [ht.Data](ht.Data.md) |  |

**Returns:** `string`

### `getNeareastPositionOfPath`

**Signature:** `getNeareastPositionOfPath (edge, point) → {any}`

判断所在位置离连线最近的位置，可能是一个拐点，也可能是一个百分比值, 是 [calculateEdgePosition](ht.graph.GraphView.md#calculateEdgePosition) 的别名

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `edge` | [ht.Edge](ht.Edge.md) | 连线 |
| `point` | [Point](global.md#Point) | 位置点 |

**Returns:** `any`

### `getNeareastPositionOfPath1`

**Signature:** `getNeareastPositionOfPath (edge, point, disableSnap) → {any}`

判断所在位置离连线最近的位置，可能是一个拐点，也可能是一个百分比值, 是 [calculateEdgePosition](ht.graph.GraphView.md#calculateEdgePosition) 的别名

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `edge` | [ht.Edge](ht.Edge.md) | 连线 |
| `point` | [Point](global.md#Point) | 位置点 |
| `disableSnap` | boolean | true 自由地纯计算最接近的点；false 足够靠近则优先拐点 |

**Returns:** `any`

### `getNeareastPositionOfPath2`

**Signature:** `getNeareastPositionOfPath (edge, point, disableSnap, eventOrPoint) → {any}`

判断所在位置离连线最近的位置，可能是一个拐点，也可能是一个百分比值, 是 [calculateEdgePosition](ht.graph.GraphView.md#calculateEdgePosition) 的别名

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `edge` | [ht.Edge](ht.Edge.md) | 连线 |
| `point` | [Point](global.md#Point) | 位置点 |
| `disableSnap` | boolean | true 自由地纯计算最接近的点；false 足够靠近则优先拐点 |
| `eventOrPoint` | any | 鼠标事件或屏幕坐标点 |

**Returns:** `any`

### `getNodeRect`

**Signature:** `getNodeRect (node) → { Rect }`

获得节点举行区域

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `node` | [ht.Node](ht.Node.md) |  |

**Returns:** `[Rect](global.md#Rect)`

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

### `getPercentAngle`

**Signature:** `getPercentAngle (data, percent, transform) → {number}`

获取节点上百分比位置的弧度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `percent` | number |  |
| `transform` | boolean | <optional> |

**Returns:** `number`

### `getPercentPosition`

**Signature:** `getPercentPosition (data, percent, transform) → {any}`

获取节点上百分比位置的点信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `percent` | number |  |
| `transform` | boolean | <optional> |

**Returns:** `any`

### `getPercentPositionOfPath`

**Signature:** `getPercentPositionOfPath (shape, percent, worldCoordinates) → { Point }`

获取路径的百分比位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `shape` | [ht.Data](ht.Data.md) |  |
| `percent` | number |  |
| `worldCoordinates` | boolean | <optional> |

**Returns:** `[Point](global.md#Point)`

### `getPointEditableFunc`

**Signature:** `getPointEditableFunc () → {function}`

获取点编辑(Shape、Edge等)过滤器函数

**Returns:** `function`

### `getPointsOfPath`

**Signature:** `getPointsOfPath (shape) → {any}`

获取不规则图形上的点位置的具体信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `shape` | [ht.Data](ht.Data.md) | 不规则图形 |

**Returns:** `any`

### `getRectEditableFunc`

**Signature:** `getRectEditableFunc () → {function}`

获取大小编辑过滤器函数

**Returns:** `function`

### `getRectSelectBackground`

**Signature:** `getRectSelectBackground () → {string}`

获取框选选择框的背景色

**Returns:** `string`

### `getRectSelectBorderColor`

**Signature:** `getRectSelectBorderColor () → {string}`

获取框选选择框的边框颜色

**Returns:** `string`

### `getRotationEditableFunc`

**Signature:** `getRotationEditableFunc () → {function}`

获取旋转编辑过滤器函数

**Returns:** `function`

### `getRotationPoint`

**Signature:** `getRotationPoint (data) → {any}`

获取图元编辑时的旋转控制点坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `any`

### `getScreenPoint`

**Signature:** `getScreenPoint (point, y) → { Point }`

获取屏幕 dom 坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `point` | number
\|

[Point](global.md#Point) |  |
| `y` | number | <optional> |

**Returns:** `[Point](global.md#Point)`

### `getScrollBarColor`

**Signature:** `getScrollBarColor () → {string}`

获取滚动条颜色

**Returns:** `string`

### `getScrollBarSize`

**Signature:** `getScrollBarSize () → {number}`

获取滚动条宽度

**Returns:** `number`

### `getScrollRect`

**Signature:** `getScrollRect () → {any}`

获取拓扑的滚动区域，即contentRect + viewRect

**Returns:** `any`

### `getSelectableFunc`

**Signature:** `getSelectableFunc () → {function}`

获取选择过滤器函数

**Returns:** `function`

### `getSelectColor`

**Signature:** `getSelectColor (data) → {string}`

获取选中颜色，默认返回 style 中的 select.color 属性，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `string`

### `getSelectedDataAt`

**Signature:** `getSelectedDataAt (pointOrEvent) → { ht.Data }`

传入逻辑坐标点或者交互event事件参数，返回当前点下已选中的图元

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `pointOrEvent` | MouseEvent
\|

TouchEvent
\|

[Point](global.md#Point) | 逻辑坐标点或交互事件对象(如鼠标事件对象) |

**Returns:** `[ht.Data](ht.Data.md)`

### `getSelectionModel`

**Signature:** `getSelectionModel () → { ht.SelectionModel }`

获取选中模型

**Returns:** `[ht.SelectionModel](ht.SelectionModel.md)`

### `getSelectWidth`

**Signature:** `getSelectWidth (data) → {number}`

返回节点选中边框宽度，可重写逻辑

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 节点 |

**Returns:** `number`

### `getSerializableProperties`

**Signature:** `getSerializableProperties () → {any}`

获取哪些属性可以被序列化

**Returns:** `any`

### `getShape`

**Signature:** `getShape (node) → {string}`

获得节点绘制的多边形类型，默认返回 style 中的 shape 属性，重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `node` | [ht.Node](ht.Node.md) |  |

**Returns:** `string`

### `getState`

**Signature:** `getState (node) → {string}`

获得节点状态值，默认返回 style 中的 state 属性，若空返回矢量定义中的 state 属性，详见矢量 state 机制，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `node` | [ht.Node](ht.Node.md) |  |

**Returns:** `string`

### `getSuperClass`

**Signature:** `getSuperClass () → {function}`

获取父类声明(构造函数)，继承类时可以用来调用父类构造或函数

**Returns:** `function`

### `getTextEditInfo`

**Signature:** `getTextEditInfo (data) → {any}`

获得双击文本编辑信息，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `any`

### `getToolTip`

**Signature:** `getToolTip (e) → {string}`

获取ToolTip文字，可重载返回自定义的toolTip文字

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | 鼠标或Touch事件对象 |

**Returns:** `string`

### `getTopPainters`

**Signature:** `getTopPainters () → {Array.<any>}`

获取所有顶层绘制器

**Returns:** `Array.<any>`

### `getTranslateX`

**Signature:** `getTranslateX () → {number}`

获取水平平移值

**Returns:** `number`

### `getTranslateY`

**Signature:** `getTranslateY () → {number}`

获取垂直平移值

**Returns:** `number`

### `getUUID`

**Signature:** `getUUID () → {string}`

获取 uuid

**Returns:** `string`

### `getView`

**Signature:** `getView () → {HTMLDivElement}`

获取拓扑组件的根层div

**Returns:** `HTMLDivElement`

### `getViewRect`

**Signature:** `getViewRect () → { Rect }`

获取拓扑组件中可见区域的逻辑尺寸

**Returns:** `[Rect](global.md#Rect)`

### `getVisibleFunc`

**Signature:** `getVisibleFunc () → {function}`

获取可见过滤器函数

**Returns:** `function`

### `getVScrollBar`

**Signature:** `getVScrollBar () → {HTMLDivElement}`

获取横向滚动条的 div 对象

**Returns:** `HTMLDivElement`

### `getWidth`

**Signature:** `getWidth () → {number}`

获取拓扑组件的布局宽度

**Returns:** `number`

### `getZoom`

**Signature:** `getZoom () → {number}`

获取拓扑整体缩放值

**Returns:** `number`

### `getZoomCacheLatency`

**Signature:** `getZoomCacheLatency () → {number}`

获取 zoom 改变时，更新 imageCache 的延时时间

**Returns:** `number`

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
| `e` | MouseEvent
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

### `hideDebugTip`

**Signature:** `hideDebugTip () → {void}`

隐藏调试面板

**Returns:** `void`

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

### `invalidateData`

**Signature:** `invalidateData (data) → {void}`

无效拓扑中的图元

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 要无效的图元 |

**Returns:** `void`

### `invalidateSelection`

**Signature:** `invalidateSelection () → {void}`

无效选中模型中的图元

**Returns:** `void`

### `isAnchorEditable`

**Signature:** `isAnchorEditable () → {boolean}`

节点锚点是否可编辑，如果要设置节点锚点都不可编辑可重写这个方法

**Returns:** `boolean`

### `isAutoHideScrollBar`

**Signature:** `isAutoHideScrollBar () → {boolean}`

是否自动隐藏滚动条

**Returns:** `boolean`

### `isAutoMakeVisible`

**Signature:** `isAutoMakeVisible () → {boolean}`

选中图元时，是否自动平移拓扑以确保该图元出现在可见区域内

**Returns:** `boolean`

### `isConnectActionVisible`

**Signature:** `isConnectActionVisible (data) → {boolean}`

连接动作按钮是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `boolean`

### `isDebugTipShowing`

**Signature:** `isDebugTipShowing () → {boolean}`

返回调试面板是否可见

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

### `isEditVisible`

**Signature:** `isEditVisible (data) → {boolean}`

图元编辑点是否可见，默认当拓扑缩放值大于0.15时可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `boolean`

### `isImageCachePoolLocked`

**Signature:** `isImageCachePoolLocked () → {boolean}`

获取是否对 imageCache 进行锁定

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

### `isPannable`

**Signature:** `isPannable () → {boolean}`

拓扑是否可以通过鼠标拖拽进行平移操作

**Returns:** `boolean`

### `isPixelPerfect`

**Signature:** `isPixelPerfect (data) → {boolean}`

判断节点是否像素精确，默认由 style 中的 isPixelPerfect 决定，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `boolean`

### `isPointEditable`

**Signature:** `isPointEditable (data) → {boolean}`

判断图元(Shape、Edge等)的点是否可编辑

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `boolean`

### `isRectEditable`

**Signature:** `isRectEditable (data) → {boolean}`

判断图元大小是否可编辑

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `boolean`

### `isRectSelectable`

**Signature:** `isRectSelectable () → {boolean}`

判断拓扑上是否允许框选操作

**Returns:** `boolean`

### `isResettable`

**Signature:** `isResettable () → {boolean}`

判断拓扑上是否允许通过空格将拓扑的缩放和平移值复位

**Returns:** `boolean`

### `isRotationEditable`

**Signature:** `isRotationEditable (data) → {boolean}`

判断图元是否可编辑旋转

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `boolean`

### `isScrollBarVisible`

**Signature:** `isScrollBarVisible () → {boolean}`

判断拓扑滚动条是否可见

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

### `isSelectVisible`

**Signature:** `isSelectVisible (data) → {boolean}`

拓扑中的图元的选中边框是否可见，默认当拓扑缩放值大于0.15时可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `boolean`

### `isSourceTargetEditable`

**Signature:** `isSourceTargetEditable (edge, data, type) → {boolean}`

判断 edge 是否可以连接到 data 上，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `edge` | [ht.Edge](ht.Edge.md) |  |
| `data` | [ht.Node](ht.Node.md)
\|

[ht.Edge](ht.Edge.md) |  |
| `type` | string | <optional> |

**Returns:** `boolean`

### `isToolTipEnabled`

**Signature:** `isToolTipEnabled () → {boolean}`

返回提示功能是否可用

**Returns:** `boolean`

### `isValidGuideLineSource`

**Signature:** `isValidGuideLineSource (node) → {boolean}`

判断一个节点是否可以成为对齐指导线的参考节点，默认都返回 true ，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `node` | [ht.Node](ht.Node.md) |  |

**Returns:** `boolean`

### `isVisible`

**Signature:** `isVisible (data) → {boolean}`

判断图元是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |

**Returns:** `boolean`

### `isZoomable`

**Signature:** `isZoomable () → {boolean}`

判断视图是否可缩放

**Returns:** `boolean`

### `iv`

**Signature:** `iv (delay) → {void}`

无效拓扑，并调用延时刷新，[invalidate](ht.graph.GraphView.md#invalidate)的缩写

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

### `layoutHTML`

**Signature:** `layoutHTML (data, gv, bound) → {any}`

对渲染在节点上的dom|ht.widget组件|ht.ui组件进行布局

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Node](ht.Node.md) | 节点 |
| `gv` | any | dom\|ht.widget组件\|ht.ui组件 |
| `bound` | boolean | 是否不使用使用css transform进行缩放 |

**Returns:** `any`

### `lp`

**Signature:** `lp (event) → { Point }`

传入HTML事件对象，将事件坐标转换为拓扑中的逻辑坐标，[getLogicalPoint](ht.graph.GraphView.md#getLogicalPoint)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | MouseEvent
\|

TouchEvent
\|

[Point](global.md#Point) | 事件对象 |

**Returns:** `[Point](global.md#Point)`

### `makeCenter`

**Signature:** `makeCenter (data, anim, retry) → { AnimInstance }`

平移拓扑以确保该图元在可见区域中心

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `anim` | boolean
\|

[AnimOption](global.md#AnimOption) | <optional> |
| `retry` | boolean | <optional> |

**Returns:** `[AnimInstance](global.md#AnimInstance)`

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

增加交互事件监听器，[addInteractorListener](ht.graph.GraphView.md#addInteractorListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `moveDatas`

**Signature:** `moveDatas (datas, offsetX, offsetY) → {void}`

整体移动所有传入图元位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `datas` | Array.<[ht.Data](ht.Data.md)>
\|

[ht.List](ht.List.md) |  |
| `offsetX` | number |  |
| `offsetY` | number | <optional> |

**Returns:** `void`

### `moveSelection`

**Signature:** `moveSelection (offsetX, offsetY) → {void}`

移动选中模型中图元的位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `offsetX` | number | 水平移动值 |
| `offsetY` | number | 垂直移动值 |

**Returns:** `void`

### `mp`

**Signature:** `mp (listener, scope, ahead) → {void}`

增加自身属性变化事件监听器，[addPropertyChangeListener](ht.graph.GraphView.md#addPropertyChangeListener)的缩写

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

双击 CSGBox 时回调

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `csgBox` | [ht.CSGBox](ht.CSGBox.md) |  |
| `event` | MouseEvent
\|

TouchEvent |  |
| `part` | string | <optional> |

**Returns:** `void`

### `onCurrentSubGraphChanged`

**Signature:** `onCurrentSubGraphChanged (event) → {void}`

当前子网变化时回调，默认实现调用reset()恢复默认缩放和平移值，可重载改变默认逻辑或做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | Object | 事件对象 |

**Returns:** `void`

### `onDataClicked`

**Signature:** `onDataClicked (data, e) → {void}`

图元被点击时回调，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 被点击的图元 |
| `e` | MouseEvent
\|

TouchEvent | 事件对象 |

**Returns:** `void`

### `onDataDoubleClicked`

**Signature:** `onDataDoubleClicked (data, e) → {void}`

图元被双击时回调，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 双击的图元 |
| `e` | MouseEvent
\|

TouchEvent | 事件对象 |

**Returns:** `void`

### `onDoorWindowDoubleClicked`

**Signature:** `onDoorWindowDoubleClicked (csgBox, event, part) → {void}`

双击 DoorWindow 时回调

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

**Signature:** `onEdgeDoubleClicked (edge, e) → {void}`

连线图元被双击时回调，默认调用edge.toggle()，可重载改变默认逻辑或做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `edge` | [ht.Edge](ht.Edge.md) | 连线 |
| `e` | MouseEvent
\|

TouchEvent | 事件对象 |

**Returns:** `void`

### `onGroupDoubleClicked`

**Signature:** `onGroupDoubleClicked (group, e) → {void}`

组类型图元被双击时回调，默认实现调用group.toggle()，可重载改变默认逻辑或做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `group` | [ht.Group](ht.Group.md) | Group对象 |
| `e` | MouseEvent
\|

TouchEvent | 事件对象 |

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

**Signature:** `onSubGraphDoubleClicked (subGraph, event) → {void}`

子网图元被双击时回调，默认实现进入子网

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `subGraph` | [ht.SubGraph](ht.SubGraph.md) | 子网对象 |
| `event` | MouseEvent
\|

TouchEvent | 事件对象 |

**Returns:** `void`

### `onTranslateEnded`

**Signature:** `onTranslateEnded () → {void}`

平移动画结束时回调，可重载做后续处理

**Returns:** `void`

### `onVisibleChanged`

**Signature:** `onVisibleChanged (data, newVisible) → {void}`

图元可见状态发生变化时回调，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |
| `newVisible` | boolean | 新的可见状态 |

**Returns:** `void`

### `onZoomEnded`

**Signature:** `onZoomEnded () → {void}`

缩放动画结束时回调

**Returns:** `void`

### `pinchZoomIn`

**Signature:** `pinchZoomIn (point) → {void}`

放大

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `point` | [Point](global.md#Point) |  |

**Returns:** `void`

### `pinchZoomout`

**Signature:** `pinchZoomout (point) → {void}`

缩小

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `point` | [Point](global.md#Point) |  |

**Returns:** `void`

### `postHandleEvent`

**Signature:** `postHandleEvent (event, data, type) → { ht.Data }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | Event |  |
| `data` | [ht.Data](ht.Data.md) |  |
| `type` | string |  |

**Returns:** `[ht.Data](ht.Data.md)`

### `preHandleEvent`

**Signature:** `preHandleEvent (event, data, type) → { ht.Data }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | Event |  |
| `data` | [ht.Data](ht.Data.md) |  |
| `type` | string |  |

**Returns:** `[ht.Data](ht.Data.md)`

### `preventDefaultWhenInteractive`

**Signature:** `preventDefaultWhenInteractive (data) → {boolean}`

判断节点是否可交互时是否阻止默认图纸交互行为

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `boolean`

### `rectContains`

**Signature:** `rectContains (data, rect) → {boolean}`

判断图元是否在矩形范围内

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |
| `rect` | [Rect](global.md#Rect) | 矩形 |

**Returns:** `boolean`

### `rectIntersects`

**Signature:** `rectIntersects (data, rect) → {boolean}`

判断图元与矩形范围是否相交

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 图元 |
| `rect` | [Rect](global.md#Rect) | 矩形 |

**Returns:** `boolean`

### `redraw`

**Signature:** `redraw (rect) → {void}`

重绘拓扑，rect参数为空时重绘拓扑中的所有图元，否则重绘矩形范围内的图元

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `rect` | [Rect](global.md#Rect) |  |

**Returns:** `void`

### `redraw1`

**Signature:** `redraw () → {void}`

重绘

**Returns:** `void`

### `removeBottomPainter`

**Signature:** `removeBottomPainter (painter) → {void}`

删除底层Painter

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `painter` | function | Painter类 |

**Returns:** `void`

### `removeFlowLisenter`

**Signature:** `removeFlowLisenter (listener, scope) → {void}`

移除流动相关事件监听

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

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

### `removeTopPainter`

**Signature:** `removeTopPainter (painter) → {void}`

删除顶层Painter

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `painter` | function | Painter类 |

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

### `reset`

**Signature:** `reset () → {void}`

重置拓扑状态，将zoom设为1，translate设为0

**Returns:** `void`

### `reverseEach`

**Signature:** `reverseEach (func, scope) → {void}`

提供一个回调函数倒序遍历此拓扑中的图元，与DataModel上的each方法不同，此方法还考虑了拓扑中的Layer，从高Layer向低Layer遍历

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | Object |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `scrollZoomIn`

**Signature:** `scrollZoomIn (point) → {void}`

以传入的参数作为中心点放大

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `point` | [Point](global.md#Point) | 中心点 |

**Returns:** `void`

### `scrollZoomOut`

**Signature:** `scrollZoomOut (point) → {void}`

以传入的参数作为中心点缩小

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `point` | [Point](global.md#Point) | 中心点 |

**Returns:** `void`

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

### `serializeProperty`

**Signature:** `serializeProperty (name, value, serliazer) → {any}`

返回数据模型的序列化属性的内容

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `value` | any |  |
| `serliazer` | [ht.JSONSerializer](ht.JSONSerializer.md) |  |

**Returns:** `any`

### `setAnchorEditableFunc`

**Signature:** `setAnchorEditableFunc (func) → {void}`

设置锚点可编辑过滤器，可重载自定义，如禁用所有锚点编辑 setAnchorEditableFunc(() => false);

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | function |  |

**Returns:** `void`

### `setAutoHideScrollBar`

**Signature:** `setAutoHideScrollBar (v) → {void}`

设置是否自动隐藏滚动条

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setAutoMakeVisible`

**Signature:** `setAutoMakeVisible (v) → {void}`

设置当选中图元时，是否自动平移拓扑以确保该图元出现在可见区域内

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setAutoScrollZone`

**Signature:** `setAutoScrollZone (v) → {void}`

设置自动滚动区域大小，当鼠标距离拓扑边缘小于这个值时，拓扑自动滚动(调整translateX或translateY)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setCurrentConnectActionType`

**Signature:** `setCurrentConnectActionType (actionType) → {void}`

设置当前的连接动作类型，配合 Default 上的 getConnectAction 和 setConnectAction 使用

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `actionType` | string |  |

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

设置 css 的鼠标样式，cursor

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `style` | string |  |

**Returns:** `void`

### `setDashFlowInterval`

**Signature:** `setDashFlowInterval (interval) → {void}`

设置虚线流动时间间隔

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `interval` | number | 时间间隔 |

**Returns:** `void`

### `setDataModel`

**Signature:** `setDataModel (dataModel) → {void}`

设置绑定的数据模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `dataModel` | [ht.DataModel](ht.DataModel.md) |  |

**Returns:** `void`

### `setDefaultCursor`

**Signature:** `setDefaultCursor (style) → {void}`

设置 css 的默认鼠标样式，cursor

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `style` | string |  |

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

### `setEditInteractor`

**Signature:** `setEditInteractor (interactor) → {void}`

设置编辑交互器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `interactor` | any | 交互器 |

**Returns:** `void`

### `setEditPointBackground`

**Signature:** `setEditPointBackground (color) → {void}`

设置编辑交互器中编辑点的背景色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setEditPointBorderColor`

**Signature:** `setEditPointBorderColor (color) → {void}`

设置编辑交互器中编辑点的边框颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setEditPointSize`

**Signature:** `setEditPointSize (size) → {void}`

设置编辑交互器中编辑点的尺寸

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `size` | number | 编辑点尺寸 |

**Returns:** `void`

### `setEditStyle`

**Signature:** `setEditStyle (key, value, base) → {void}`

设置编辑样式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `key` | string |  |
| `value` | any |  |
| `base` | any | <optional> |

**Returns:** `void`

### `setFlowableFunc`

**Signature:** `setFlowableFunc (func) → {void}`

设置流动的过滤函数，参数为节点数据，返回值为 boolean，true 表示该节点参与流动，false 表示不参与流动

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | Object | 过滤函数 |

**Returns:** `void`

### `setFlowBatch`

**Signature:** `setFlowBatch (v) → {void}`

设置批量流动

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setFlowInterval`

**Signature:** `setFlowInterval (interval, transform) → {void}`

设置流动的时间间隔

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `interval` | number |  |
| `transform` | boolean | <optional> |

**Returns:** `void`

### `setFlowPercent`

**Signature:** `setFlowPercent (data, flowPercent) → {void}`

设置流动百分比

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `flowPercent` | number | 0~1 |

**Returns:** `void`

### `setFocus`

**Signature:** `setFocus (event) → {void}`

设置视图聚焦

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | UIEvent | <optional> |

**Returns:** `void`

### `setFpsLimit`

**Signature:** `setFpsLimit (category, fps) → {void}`

设置限制帧率

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `category` | "render" | 类别，主渲染 render |
| `fps` | number | 帧率 |

**Returns:** `void`

### `setHeight`

**Signature:** `setHeight (height) → {void}`

设置布局高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 高度值 |

**Returns:** `void`

### `setHoverDelay`

**Signature:** `setHoverDelay (hoverDelay) → {void}`

设置悬停延迟时间，若无设置使用 ht.Default.hoverDelay

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `hoverDelay` | number |  |

**Returns:** `void`

### `setImageCachePoolLocked`

**Signature:** `setImageCachePoolLocked (locked) → {void}`

设置是否对 imageCache 进行锁定，锁定之后不会因为 zoom 变更而重置缓存池

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `locked` | boolean | 是否锁定 |

**Returns:** `void`

### `setInteractors`

**Signature:** `setInteractors (interactors) → {void}`

设置交互器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `interactors` | [ht.List](ht.List.md)
\|

Array.<[ht.graph.Interactor](ht.graph.Interactor.md)> | 交互器对象集合 |

**Returns:** `void`

### `setLayers`

**Signature:** `setLayers (layers) → {void}`

定义拓扑中的层，参数为数组，数组中每个元素代表一个层，层在数组中的索引越大，在拓扑中就越靠上显示

注意，图元的默认layer是0，因此如果定义的层中不包含0，所有的图元默认将不可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `layers` | Array.<[LayerConfig](global.md#LayerConfig)> | 层数组 |

**Returns:** `void`

### `setMovableFunc`

**Signature:** `setMovableFunc (func) → {void}`

设置移动过滤器函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | function | 过滤器函数 |

**Returns:** `void`

### `setPannable`

**Signature:** `setPannable (v) → {void}`

设置是否可以通过鼠标拖拽进行平移操作

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean | 是否可平移 |

**Returns:** `void`

### `setPointEditableFunc`

**Signature:** `setPointEditableFunc (func) → {void}`

设置点编辑(Shape、Edge等)过滤器函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | function | 过滤器函数 |

**Returns:** `void`

### `setRectEditableFunc`

**Signature:** `setRectEditableFunc (func) → {void}`

设置大小编辑过滤器函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | function | 过滤器函数 |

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

### `setRectSelectBorderColor`

**Signature:** `setRectSelectBorderColor (color) → {void}`

设置框选选择框的边框颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setResettable`

**Signature:** `setResettable (v) → {void}`

设置拓扑上是否允许通过空格将拓扑的缩放和平移值复位

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setRotationEditableFunc`

**Signature:** `setRotationEditableFunc (func) → {void}`

设置旋转编辑过滤器函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | function | 过滤器函数 |

**Returns:** `void`

### `setScrollBarColor`

**Signature:** `setScrollBarColor (color) → {void}`

设置滚动条颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色值 |

**Returns:** `void`

### `setScrollBarSize`

**Signature:** `setScrollBarSize (size) → {void}`

设置滚动条宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `size` | number | 宽度值 |

**Returns:** `void`

### `setScrollBarVisible`

**Signature:** `setScrollBarVisible (visible) → {void}`

设置滚动条是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `visible` | boolean |  |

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

### `setToolTipEnabled`

**Signature:** `setToolTipEnabled (enable) → {void}`

设置提示是否可用

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `enable` | boolean |  |

**Returns:** `void`

### `setTranslate`

**Signature:** `setTranslate (x, y, anim) → {void}`

设置拓扑水平和垂直平移值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number |  |
| `y` | number |  |
| `anim` | boolean
\|

[AnimOption](global.md#AnimOption) | <optional> |

**Returns:** `void`

### `setTranslateX`

**Signature:** `setTranslateX (x) → {void}`

设置拓扑水平平移值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number | 水平平移值 |

**Returns:** `void`

### `setTranslateY`

**Signature:** `setTranslateY (y) → {void}`

设置拓扑垂直平移值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `y` | number | 垂直平移值 |

**Returns:** `void`

### `setVisibleFunc`

**Signature:** `setVisibleFunc (func) → {void}`

设置可见过滤器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | function | 过滤器函数 |

**Returns:** `void`

### `setWidth`

**Signature:** `setWidth (width) → {void}`

设置布局宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 宽度值 |

**Returns:** `void`

### `setZoom`

**Signature:** `setZoom (value, anim, point) → {void}`

设置拓扑缩放值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number |  |
| `anim` | boolean
\|

[AnimOption](global.md#AnimOption) | <optional> |
| `point` | [Point](global.md#Point) | <optional> |

**Returns:** `void`

### `setZoomable`

**Signature:** `setZoomable (zoomable) → {void}`

设置拓扑是否可以通过鼠标滚轮或者两指缩放

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `zoomable` | boolean | 是否可缩放 |

**Returns:** `void`

### `setZoomCacheLatency`

**Signature:** `setZoomCacheLatency (latency) → {void}`

设置 zoom 改变时，更新 imageCache 的延时时间，默认 0 表示不延迟第一时间更新，设置 500 则表示需要 zoom 稳定 500ms 后才会更新缓存

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `latency` | number | 延时时间 |

**Returns:** `void`

### `showDebugTip`

**Signature:** `showDebugTip () → {void}`

开启调试面板

**Returns:** `void`

### `showScrollBar`

**Signature:** `showScrollBar () → {void}`

显示滚动条

**Returns:** `void`

### `sm`

**Signature:** `sm () → { ht.SelectionModel }`

获取选中模型，[getSelectionModel](ht.graph.GraphView.md#getSelectionModel)的缩写

**Returns:** `[ht.SelectionModel](ht.SelectionModel.md)`

### `syncFromDataModel`

**Signature:** `syncFromDataModel (json) → {void}`

从数据模型同步数据

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `json` | any | 数据 |

**Returns:** `void`

### `toCanvas`

**Signature:** `toCanvas (background, zoom, padding) → {HTMLCanvasElement}`

将拓扑导出为canvas

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | string | <optional> |
| `zoom` | number | <optional> |
| `padding` | number | <optional> |

**Returns:** `HTMLCanvasElement`

### `toDataURL`

**Signature:** `toDataURL (background, type, zoom, padding) → {string}`

将拓扑导出为base64格式字符串

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `background` | string | <optional> |
| `type` | string | <optional> |
| `zoom` | number | <optional> |
| `padding` | number | <optional> |

**Returns:** `string`

### `toJSON`

**Signature:** `toJSON () → {any}`

将序列化数据转化成JSON格式对象

**Returns:** `any`

### `translate`

**Signature:** `translate (x, y, anim) → {void}`

在当前值基础上增加水平和垂直平移值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number |  |
| `y` | number |  |
| `anim` | boolean
\|

[AnimOption](global.md#AnimOption) | <optional> |

**Returns:** `void`

### `tx`

**Signature:** `tx (value) → {number}`

获取或设置水平平移值，没有参数时相当于[getTranslateX](ht.graph.GraphView.md#getTranslateX)，有参数时相当于[setTranslateX](ht.graph.GraphView.md#setTranslateX)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number | <optional> |

**Returns:** `number`

### `ty`

**Signature:** `ty (value) → {number}`

获取或设置垂直平移值，没有参数时相当于[getTranslateY](ht.graph.GraphView.md#getTranslateY)，有参数时相当于[setTranslateY](ht.graph.GraphView.md#setTranslateY)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | number | <optional> |

**Returns:** `number`

### `umi`

**Signature:** `umi (listener, scope) → {void}`

删除交互事件监听器，[removeInteractorListener](ht.graph.GraphView.md#removeInteractorListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `ump`

**Signature:** `ump (listener, scope) → {void}`

删除自身属性变化事件监听器，[removePropertyChangeListener](ht.graph.GraphView.md#removePropertyChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `updateBackground`

**Signature:** `updateBackground () → {void}`

更新背景

**Returns:** `void`

### `updateDOMAppendMatrix`

**Signature:** `updateDOMAppendMatrix () → {void}`

更新 DOM 追加矩阵，如果是对 gv 所在 div 一路上去的所有路径上的 div 设置过 css transform 需要设置

**Returns:** `void`

### `updateLayers`

**Signature:** `updateLayers () → {void}`

更新图层

**Returns:** `void`

### `upSubGraph`

**Signature:** `upSubGraph () → {void}`

退出当前一级 subGraph 到上一级

**Returns:** `void`

### `validate`

**Signature:** `validate () → {void}`

立刻刷新拓扑

**Returns:** `void`

### `zoomIn`

**Signature:** `zoomIn (anim, point) → {void}`

放大拓扑

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `anim` | boolean
\|

[AnimOption](global.md#AnimOption) | <optional> |
| `point` | [Point](global.md#Point) | <optional> |

**Returns:** `void`

### `zoomOut`

**Signature:** `zoomOut (anim, point) → {void}`

缩小拓扑

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `anim` | boolean
\|

[AnimOption](global.md#AnimOption) | <optional> |
| `point` | [Point](global.md#Point) | <optional> |

**Returns:** `void`

### `zoomReset`

**Signature:** `zoomReset (anim, point) → {void}`

将拓扑缩放值改为1

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `anim` | boolean
\|

[AnimOption](global.md#AnimOption) | <optional> |
| `point` | [Point](global.md#Point) | <optional> |

**Returns:** `void`
