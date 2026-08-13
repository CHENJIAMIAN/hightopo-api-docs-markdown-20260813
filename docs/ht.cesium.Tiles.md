# ht.cesium.Tiles(options)

- URL: https://www.hightopo.com/guide/doc/ht.cesium.Tiles.html
- Version: v8.1.5
- Kind: api

## Members

### `cesiumLayer`

**Signature:** `cesiumLayer :any`

获取 cesium 图层

### `map`

**Signature:** `map : ht.cesium.Map`

获取地图实例对象

### `property`

**Signature:** `property :TilesOptions4Type`

获取数据属性

### `uuid`

**Signature:** `uuid :string`

获取唯一标识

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

### `addStyleIcon`

**Signature:** `addStyleIcon (name, icon) → {void}`

增加 style 中 icons 属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 名称 |
| `icon` | any | icon 定义 |

**Returns:** `void`

### `addToMap`

**Signature:** `addToMap (map, callback) → {void}`

将数据叠加到地图上

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `map` | [ht.cesium.Map](ht.cesium.Map.md) |  |
| `callback` | function | <optional> |

**Returns:** `void`

### `appendAnchorMatrix3d`

**Signature:** `appendAnchorMatrix3d (matrix) → {void}`

追加锚点矩阵

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `matrix` | Array.<number> |  |

**Returns:** `void`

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

### `flyToLayer`

**Signature:** `flyToLayer (options) → {void}`

定位场景

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `options` | any | <optional> |

**Returns:** `void`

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

### `get3dUIClass`

**Signature:** `get3dUIClass () → {function}`

获取3D组件上的UI类

**Returns:** `function`

### `getAnimation`

**Signature:** `getAnimation () → {any}`

获取动画配置

**Returns:** `any`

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

### `getCoordinate`

**Signature:** `getCoordinate () → {Array.<number>}`

获取模型的中心经纬度位置

**Returns:** `Array.<number>`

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

### `getDisplayName`

**Signature:** `getDisplayName () → {string}`

获取显示名称，常作为Column和Property的列头和属性名称显示

**Returns:** `string`

### `getElevation`

**Signature:** `getElevation () → {number}`

获取模型的海拔高度

**Returns:** `number`

### `getIcon`

**Signature:** `getIcon () → {any}`

获取小图标名称，常作为TreeView和ListView等组件上的节点小图标

**Returns:** `any`

### `getId`

**Signature:** `getId () → {string|number}`

获取唯一编号

**Returns:** `string`

### `getLayer`

**Signature:** `getLayer () → {string|number}`

获取数据元素在GraphView组件中的图层位置

**Returns:** `string`

### `getLayerLevel`

**Signature:** `getLayerLevel () → {number}`

获取图层层级

**Returns:** `number`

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

### `getPosition3d`

**Signature:** `getPosition3d () → {Array.<number>}`

获取模型的中心世界位置

**Returns:** `Array.<number>`

### `getRenderLayer`

**Signature:** `getRenderLayer () → {string|number}`

获取三维渲染层级, 配合 ht.Default 中的 getRenderLayerInfo 和 setRenderLayerInfo 使用

**Returns:** `string`

### `getRenderLayerMask`

**Signature:** `getRenderLayerMask () → {string|number}`

获取三维渲染层级掩码

**Returns:** `string`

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

### `getToolTip`

**Signature:** `getToolTip () → {string}`

获取文字提示信息

**Returns:** `string`

### `getUIClass`

**Signature:** `getUIClass () → {function}`

获取拓扑组件上的UI类

**Returns:** `function`

### `hasChildren`

**Signature:** `hasChildren () → {boolean}`

判断是否有孩子

**Returns:** `boolean`

### `hide`

**Signature:** `hide () → {void}`

隐藏数据

**Returns:** `void`

### `invalidate`

**Signature:** `invalidate () → {void}`

强制触发属性变化事件通知界面更新

**Returns:** `void`

### `isAdjustChildrenToTop`

**Signature:** `isAdjustChildrenToTop () → {boolean}`

GraphView点击图元会自动sendToTop，该属性决定是否对子图元也进行sendToTop操作

**Returns:** `boolean`

### `isAnimationPlaying`

**Signature:** `isAnimationPlaying () → {boolean}`

动画是否正在播放中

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

### `pauseAnimation`

**Signature:** `pauseAnimation () → {void}`

暂停动画

**Returns:** `void`

### `remove`

**Signature:** `remove () → {void}`

移除数据

**Returns:** `void`

### `removeCesiumLayer`

**Signature:** `removeCesiumLayer () → {void}`

移除 cesium 图层

**Returns:** `void`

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

继续播放动画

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

### `sendToBottom`

**Signature:** `sendToBottom () → {void}`

图层置底

**Returns:** `void`

### `sendToDown`

**Signature:** `sendToDown () → {void}`

图层下移

**Returns:** `void`

### `sendToDown1`

**Signature:** `sendToDown () → {void}`

图层下移

**Returns:** `void`

### `sendToTop`

**Signature:** `sendToTop () → {void}`

图层置顶

**Returns:** `void`

### `sendToUp`

**Signature:** `sendToUp () → {void}`

图层上移

**Returns:** `void`

### `setAdjustChildrenToTop`

**Signature:** `setAdjustChildrenToTop (adjustToTop) → {void}`

GraphView点击图元会自动sendToTop，该属性决定是否对子图元也进行sendToTop操作

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `adjustToTop` | boolean | 是否将children自动sendToTop |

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

### `setCesiumStyle`

**Signature:** `setCesiumStyle (options) → {void}`

设置 Cesium 的样式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `options` | any |  |

**Returns:** `void`

### `setCoordinate`

**Signature:** `setCoordinate (lng, lay) → {void}`

设置模型中心经纬度位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `lng` | number
\|

Array.<number> |  |
| `lay` | number | <optional> |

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

设置模型的海拔高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `elevation` | number |  |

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

### `setName`

**Signature:** `setName (name) → {void}`

设置数据元素名称

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 数据元素名称 |

**Returns:** `void`

### `setOpacity`

**Signature:** `setOpacity (opacity) → {void}`

设置图层的透明度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `opacity` | number |  |

**Returns:** `void`

### `setParent`

**Signature:** `setParent (parent) → {void}`

设置父元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `parent` | [ht.Data](ht.Data.md) | 父元素 |

**Returns:** `void`

### `setPosition3d`

**Signature:** `setPosition3d (position3dX, position3dY, position3dZ) → {void}`

设置模型中心世界位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `position3dX` | number
\|

Array.<number> |  |
| `position3dY` | number | <optional> |
| `position3dZ` | number | <optional> |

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

### `setToolTip`

**Signature:** `setToolTip (toolTip) → {void}`

设置文字提示信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `toolTip` | string | 文字提示 |

**Returns:** `void`

### `show`

**Signature:** `show () → {void}`

显示数据

**Returns:** `void`

### `size`

**Signature:** `size () → {number}`

获取孩子元素总数

**Returns:** `number`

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

### `toLabel`

**Signature:** `toLabel () → {string}`

返回值作为TreeView和GraphView等组件上的图元文字标签，默认返回displayName||name信息

**Returns:** `string`

### `toString`

**Signature:** `toString () → {string}`

重写 js 默认的 toString, 优先返回 displayName|name，再者是 tag，如果displayName|name|tag都没有值，则返回 ID

**Returns:** `string`
