# ht.DataModel()

- URL: https://www.hightopo.com/guide/doc/ht.DataModel.html
- Version: v8.1.5
- Kind: api

## Members

### `_gisLat`

**Signature:** `_gisLat :string|number`

### `_gisLng`

**Signature:** `_gisLng :string|number`

### `gismap`

**Signature:** `gismap : ht.cesium.Map | ht.map.Map`

### `gismap2d`

**Signature:** `gismap2d :any`

### `inSpaceMode`

**Signature:** `inSpaceMode :string`

交互模式 Flag。

## Methods

### `a`

**Signature:** `a (name, value) → {void}`

设置attr属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 属性名 |
| `value` | any | 属性值 |

**Returns:** `void`

### `a1`

**Signature:** `a (name) → {any}`

获取attr属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 属性名 |

**Returns:** `any`

### `a2`

**Signature:** `a (obj) → {void}`

设置属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `obj` | any |  |

**Returns:** `void`

### `add`

**Signature:** `add (data, rootsIndex, datasIndex) → {void}`

增加数据元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `rootsIndex` | number | <optional> |
| `datasIndex` | number | <optional> |

**Returns:** `void`

### `addDataModelChangeListener`

**Signature:** `addDataModelChangeListener (listener, scope, ahead) → {void}`

增加数据模型增删变化事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `addDataPropertyChangeListener`

**Signature:** `addDataPropertyChangeListener (listener, scope, ahead) → {void}`

增加模型中Data元素属性变化事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `addHierarchyChangeListener`

**Signature:** `addHierarchyChangeListener (listener, scope, ahead) → {void}`

增加监听器，监听Data在DataModel中的层次(用于TreeView、TreeTableView等)变化事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `addHistory`

**Signature:** `addHistory (action) → {void}`

增加一条记录

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `action` | any |  |

**Returns:** `void`

### `addIndexChangeListener`

**Signature:** `addIndexChangeListener (listener, scope, ahead) → {void}`

增加监听器，监听Data在DataModel中的索引(用于拓扑组件)变化事件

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

### `addScheduleTask`

**Signature:** `addScheduleTask (task) → {void}`

添加调度任务

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `task` | [ScheduleTask](global.md#ScheduleTask) | 调度任务对象 |

**Returns:** `void`

### `addSerializeListener`

**Signature:** `addSerializeListener (listener, scope, ahead) → {void}`

增加序列化监听

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `beginTransaction`

**Signature:** `beginTransaction () → {void}`

类似数据库里开启事务，从beginTransaction()到endTransaction()之间所有的修改可被一次性撤销或重做

**Returns:** `void`

### `bringForward`

**Signature:** `bringForward (data) → {void}`

将节点往前一级，即数组下标往后一级

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 对应节点 |

**Returns:** `void`

### `bringSelectionForward`

**Signature:** `bringSelectionForward (sm) → {void}`

将选中的节点往前移动一级，即数组下标往后一级

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `sm` | [ht.SelectionModel](ht.SelectionModel.md) | <optional> |

**Returns:** `void`

### `bringSelectionToFront`

**Signature:** `bringSelectionToFront (sm) → {void}`

将选中节点页面中置顶，即数组下标移至最后

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `sm` | [ht.SelectionModel](ht.SelectionModel.md) | <optional> |

**Returns:** `void`

### `bringToFront`

**Signature:** `bringToFront (data) → {void}`

将节点置顶，即数组下标移至最后

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `void`

### `clear`

**Signature:** `clear () → {void}`

删除容器中所有Data对象，该操作一次性清空，没有逐个remove的过程，不会影响Data父子关系

**Returns:** `void`

### `clearHistoryManager`

**Signature:** `clearHistoryManager () → {void}`

清空所有历史记录

**Returns:** `void`

### `contains`

**Signature:** `contains (data) → {boolean}`

判断容器是否包含该data对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 要判断的数据元素 |

**Returns:** `boolean`

### `deserialize`

**Signature:** `deserialize (json, rootParent, setId) → { ht.List }`

反序列化数据到数据模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `json` | any |  |
| `rootParent` | [ht.Data](ht.Data.md) | <optional> |
| `setId` | boolean | <optional> |

**Returns:** `[ht.List](ht.List.md)`

### `deserialize1`

**Signature:** `deserialize (json, rootParent, callback) → { ht.List }`

反序列化数据到数据模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `json` | any |  |
| `rootParent` | [ht.Data](ht.Data.md) | <optional> |
| `callback` | Object | <optional> |

**Returns:** `[ht.List](ht.List.md)`

### `deserialize2`

**Signature:** `deserialize (json, rootParent, option) → { ht.List }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `json` | any |  |
| `rootParent` | [ht.Data](ht.Data.md) | <optional> |
| `option` | Object | <optional> |

**Returns:** `[ht.List](ht.List.md)`

### `disableAnimation`

**Signature:** `disableAnimation () → {void}`

停止全局动画定时器，如果不需要动画请关闭定时器，不然会造成性能浪费

**Returns:** `void`

### `disableHistoryManager`

**Signature:** `disableHistoryManager () → {void}`

禁用撤销重做功能

**Returns:** `void`

### `each`

**Signature:** `each (func, scope) → {void}`

提供一个回调函数遍历此容器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | Object |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `eachByBreadthFirst`

**Signature:** `eachByBreadthFirst (func, data, scope) → {void}`

以data为起始广度优先遍历Data对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | Object |  |
| `data` | [ht.Data](ht.Data.md) | <optional> |
| `scope` | any | <optional> |

**Returns:** `void`

### `eachByDepthFirst`

**Signature:** `eachByDepthFirst (func, data, scope) → {void}`

以data为起始深度优先遍历Data对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | Object |  |
| `data` | [ht.Data](ht.Data.md) | <optional> |
| `scope` | any | <optional> |

**Returns:** `void`

### `eachByHierarchical`

**Signature:** `eachByHierarchical (func, data, scope) → {void}`

以树结构顺序遍历Data对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | Object |  |
| `data` | [ht.Data](ht.Data.md) | <optional> |
| `scope` | any | <optional> |

**Returns:** `void`

### `enableAnimation`

**Signature:** `enableAnimation (interval) → {void}`

启动全局动画定时器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `interval` | number | <optional> |

**Returns:** `void`

### `enableHistoryManager`

**Signature:** `enableHistoryManager () → {void}`

启用撤销重做功能

**Returns:** `void`

### `endTransaction`

**Signature:** `endTransaction () → {void}`

类似数据库里开启事务，从beginTransaction()到endTransaction()之间所有的修改可被一次性撤销或重做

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

### `fireSerializeEvent`

**Signature:** `fireSerializeEvent (event) → {void}`

主动派发序列化事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any |  |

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

### `getAnimationInterval`

**Signature:** `getAnimationInterval () → {string|number}`

获取动画间隔

**Returns:** `string`

### `getAttr`

**Signature:** `getAttr (name) → {any}`

获取attr属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 属性名 |

**Returns:** `any`

### `getAttrObject`

**Signature:** `getAttrObject () → {Object}`

获取attr属性对象，该属性默认为空，用于存储用户业务信息

**Returns:** `Object`

### `getBackground`

**Signature:** `getBackground () → {string}`

获取背景颜色，这一属性在部分视图组件中生效

**Returns:** `string`

### `getClass`

**Signature:** `getClass () → {function}`

获取类声明(构造函数)

**Returns:** `function`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类全名

**Returns:** `string`

### `getDataAnimation`

**Signature:** `getDataAnimation (data) → {any}`

获取节点上的动画对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 节点 |

**Returns:** `any`

### `getDataById`

**Signature:** `getDataById (id) → { ht.Data }`

根据id快速查找Data对象，模型内部维护着一个id->data的映射表，因此查找速度比遍历方式快

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string
\|

number | 要查找的id |

**Returns:** `[ht.Data](ht.Data.md)`

### `getDataByTag`

**Signature:** `getDataByTag (tag) → { ht.Data }`

根据tag快速查找，模型内部维护着一个tag->data的映射表，因此查找速度比遍历方式快

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `tag` | string
\|

number | 要查找的tag |

**Returns:** `[ht.Data](ht.Data.md)`

### `getDatas`

**Signature:** `getDatas () → { ht.List }`

获取所有添加到容器的Data数据集合

**Returns:** `[ht.List](ht.List.md)`

### `getEnvmap`

**Signature:** `getEnvmap () → {any}`

获取环境光贴图

**Returns:** `any`

### `getEnvmapType`

**Signature:** `getEnvmapType () → {"new"|"legacy"}`

获取环境光模式

**Returns:** `"new"`

### `getFullscreenDatas`

**Signature:** `getFullscreenDatas () → {Object}`

获取DataModel中设置了全屏(s:fullscreen)的图元

**Returns:** `Object`

### `getHistoryManager`

**Signature:** `getHistoryManager () → { ht.HistoryManager }`

获取历史管理器

**Returns:** `[ht.HistoryManager](ht.HistoryManager.md)`

### `getLayers`

**Signature:** `getLayers () → {Array.<any>}`

获取拓扑中已定义的层

**Returns:** `Array.<any>`

### `getName`

**Signature:** `getName () → {string}`

获取名字

**Returns:** `string`

### `getPostProcessingData`

**Signature:** `getPostProcessingData () → {any}`

获取后处理相关数据，后处理是 Bloom / Dof / 色彩饱和度

**Returns:** `any`

### `getReflectors`

**Signature:** `getReflectors () → {any}`

获取镜反射对象

**Returns:** `any`

### `getRoots`

**Signature:** `getRoots () → { ht.List }`

获取所有parent为空的Data对象

**Returns:** `[ht.List](ht.List.md)`

### `getSelectionModel`

**Signature:** `getSelectionModel () → { ht.SelectionModel }`

获取该容器的选择模型

**Returns:** `[ht.SelectionModel](ht.SelectionModel.md)`

### `getSerializableAttrs`

**Signature:** `getSerializableAttrs () → {any}`

此函数返回一个map，决定序列化时哪些attr属性可被序列化，默认所有attr对象里的属性都会被序列化

**Returns:** `any`

### `getSiblings`

**Signature:** `getSiblings (data) → { ht.List }`

获取和data同父子层次的兄弟数组，如果data父亲为空，则返回dataModel.getRoots()

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 目标data |

**Returns:** `[ht.List](ht.List.md)`

### `getSuperClass`

**Signature:** `getSuperClass () → {function}`

获取父类声明(构造函数)，继承类时可以用来调用父类构造或函数

**Returns:** `function`

### `getTagMap`

**Signature:** `getTagMap () → {any}`

获取当前数据的 tag map 对象

**Returns:** `any`

### `handleDataPropertyChange`

**Signature:** `handleDataPropertyChange (event) → {void}`

默认的数据属性变更处理函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any |  |

**Returns:** `void`

### `isAutoAdjustIndex`

**Signature:** `isAutoAdjustIndex () → {boolean}`

是否自动调整data在容器中索引顺序

**Returns:** `boolean`

### `isDeserializing`

**Signature:** `isDeserializing () → {boolean}`

是否正在反序列化中

**Returns:** `boolean`

### `isEmpty`

**Signature:** `isEmpty () → {boolean}`

判断容器是否为空

**Returns:** `boolean`

### `isHierarchicalRendering`

**Signature:** `isHierarchicalRendering () → {boolean}`

获取是否树层次结构渲染

**Returns:** `boolean`

### `md`

**Signature:** `md (listener, scope, ahead) → {void}`

增加模型中Data元素属性变化事件监听器，[addDataPropertyChangeListener](ht.DataModel.md#addDataPropertyChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `mh`

**Signature:** `mh (listener, scope, ahead) → {void}`

增加监听器，监听Data在DataModel中的层次(用于TreeView、TreeTableView等)变化事件，[addHierarchyChangeListener](ht.DataModel.md#addHierarchyChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `mm`

**Signature:** `mm (listener, scope, ahead) → {void}`

增加数据模型增删变化事件监听器，[addDataModelChangeListener](ht.DataModel.md#addDataModelChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `moveDown`

**Signature:** `moveDown (data) → {void}`

移动data到同层兄弟数组中的下一个位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 要移动的数据元素 |

**Returns:** `void`

### `moveSelectionDown`

**Signature:** `moveSelectionDown (sm) → {void}`

移动当前选中的数据元素到同层兄弟数组中的下一个位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `sm` | [ht.SelectionModel](ht.SelectionModel.md) | <optional> |

**Returns:** `void`

### `moveSelectionToBottom`

**Signature:** `moveSelectionToBottom (sm) → {void}`

移动当前选中的数据元素到同层兄弟数组的底部

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `sm` | [ht.SelectionModel](ht.SelectionModel.md) | <optional> |

**Returns:** `void`

### `moveSelectionToTop`

**Signature:** `moveSelectionToTop (sm) → {void}`

移动当前选中的数据元素到同层兄弟数组的顶部

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `sm` | [ht.SelectionModel](ht.SelectionModel.md) | <optional> |

**Returns:** `void`

### `moveSelectionUp`

**Signature:** `moveSelectionUp (sm) → {void}`

移动当前选中的数据元素到同层兄弟数组中的上一个位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `sm` | [ht.SelectionModel](ht.SelectionModel.md) | <optional> |

**Returns:** `void`

### `moveTo`

**Signature:** `moveTo (data, newIndex) → {void}`

移动数据元素到同层兄弟数组中的指定索引

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 要移动的数据元素 |
| `newIndex` | number | 目标索引 |

**Returns:** `void`

### `moveToBottom`

**Signature:** `moveToBottom (data) → {void}`

移动数据元素到同层兄弟数组的底部

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 要移动的数据元素 |

**Returns:** `void`

### `moveToIndex`

**Signature:** `moveToIndex (data, newIndex, oldIndex) → {void}`

将指定节点移动至新下标位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `newIndex` | number |  |
| `oldIndex` | number | <optional> |

**Returns:** `void`

### `moveToTop`

**Signature:** `moveToTop (data) → {void}`

移动数据元素到同层兄弟数组的顶部

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 要移动的数据元素 |

**Returns:** `void`

### `moveUp`

**Signature:** `moveUp (data) → {void}`

移动数据元素到同层兄弟数组中的上一个位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 要移动的数据元素 |

**Returns:** `void`

### `mp`

**Signature:** `mp (listener, scope, ahead) → {void}`

增加自身属性变化事件监听器，[addPropertyChangeListener](ht.DataModel.md#addPropertyChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `onAdded`

**Signature:** `onAdded (data) → {void}`

数据元素添加的回调函数，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 新添加的数据元素 |

**Returns:** `void`

### `onDataPropertyChanged`

**Signature:** `onDataPropertyChanged (data, e) → {void}`

数据元素属性变化回调函数，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 发生变化的数据元素 |
| `e` | Object | 事件信息 |

**Returns:** `void`

### `onHistoryManagerChanged`

**Signature:** `onHistoryManagerChanged () → {void}`

历史记录发生变化时的回调，可以重载做额外处理

**Returns:** `void`

### `onRemoved`

**Signature:** `onRemoved (data) → {void}`

数据元素删除时回调函数，可重载做后续处理

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 被删除的数据元素 |

**Returns:** `void`

### `redo`

**Signature:** `redo () → {void}`

重做操作，必须设置 historyManager 才会生效

**Returns:** `void`

### `remove`

**Signature:** `remove (data, option) → {void}`

删除数据元素，该操作有以下副作用：

- 其子孙被递归从DataModel中删除

- 被断开父子关系data.setParent(null)

- Edge类型通过edge.setSource(null)和data.setTarget(null)断开节点关系

- Node类型会将其关联的连线从DataModel中删除

- Node类型通过data.setHost(null)断开与宿主吸附节点关系

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `option` | Object | <optional> |

**Returns:** `void`

### `removeDataById`

**Signature:** `removeDataById (id) → {void}`

通过id删除数据元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string
\|

number | 要删除的数据元素id |

**Returns:** `void`

### `removeDataByTag`

**Signature:** `removeDataByTag (tag) → {void}`

通过tag删除数据元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `tag` | string | 要删除的数据元素tag |

**Returns:** `void`

### `removeDataModelChangeListener`

**Signature:** `removeDataModelChangeListener (listener, scope) → {void}`

删除数据模型增删变化事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `removeDataPropertyChangeListener`

**Signature:** `removeDataPropertyChangeListener (listener, scope) → {void}`

删除模型中Data元素属性变化事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `removeHierarchyChangeListener`

**Signature:** `removeHierarchyChangeListener (listener, scope) → {void}`

删除监听Data在DataModel中的层次(用于TreeView、TreeTableView等)变化事件的监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `removeIndexChangeListener`

**Signature:** `removeIndexChangeListener (listener, scope) → {void}`

删除监听Data在DataModel中的索引(用于拓扑组件)变化事件的监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `removePropertyChangeListener`

**Signature:** `removePropertyChangeListener (listener, scope) → {void}`

移除自身属性变化事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `removeScheduleTask`

**Signature:** `removeScheduleTask (task) → {void}`

删除调度任务

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `task` | [ScheduleTask](global.md#ScheduleTask) | 调度任务对象，注意必须是 add 时的同一引用对象 |

**Returns:** `void`

### `removeSerializeListener`

**Signature:** `removeSerializeListener (listener, scope) → {void}`

移除序列化监听

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `reverseEachByHierarchical`

**Signature:** `reverseEachByHierarchical (func, data, scope) → {void}`

以树结构反向顺序遍历Data对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | Object |  |
| `data` | [ht.Data](ht.Data.md) |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `sendBackward`

**Signature:** `sendBackward (data) → {void}`

将节点往后一级，即数组下标往前一级

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 对应节点 |

**Returns:** `void`

### `sendSelectionBackward`

**Signature:** `sendSelectionBackward (sm) → {void}`

将选中的节点往后移动一级，即数组下标往前一级

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `sm` | [ht.SelectionModel](ht.SelectionModel.md) | <optional> |

**Returns:** `void`

### `sendSelectionToBack`

**Signature:** `sendSelectionToBack (sm) → {void}`

将选中节点页面中置底，即数组下标移至开头

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `sm` | [ht.SelectionModel](ht.SelectionModel.md) | <optional> |

**Returns:** `void`

### `sendToBack`

**Signature:** `sendToBack (data) → {void}`

将节点置底，即数组下标移至开头

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `void`

### `sendToBottom`

**Signature:** `sendToBottom (data) → {void}`

将data在拓扑上置底

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 要置底的数据元素 |

**Returns:** `void`

### `sendToTop`

**Signature:** `sendToTop (data) → {void}`

将data在拓扑上置顶

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 要置顶的数据元素 |

**Returns:** `void`

### `serialize`

**Signature:** `serialize (space) → {string}`

将数据模型序列化成JSON格式字符串

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `space` | number | <optional> |

**Returns:** `string`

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

### `setAutoAdjustIndex`

**Signature:** `setAutoAdjustIndex (autoAdjustIndex) → {void}`

设置是否自动调整data在容器中索引顺序

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `autoAdjustIndex` | boolean | 是否自动调整data在容器中索引顺序 |

**Returns:** `void`

### `setBackground`

**Signature:** `setBackground (color) → {void}`

设置背景颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色 |

**Returns:** `void`

### `setDeserializing`

**Signature:** `setDeserializing (deserializeing) → {void}`

设置是否正在反序列化过程中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `deserializeing` | boolean |  |

**Returns:** `void`

### `setEnvmap`

**Signature:** `setEnvmap (evnmap) → {void}`

设置环境逛贴图

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `evnmap` | string
\|

Array.<any> | 贴图位置 |

**Returns:** `void`

### `setEnvmapType`

**Signature:** `setEnvmapType (type) → {void}`

设置环境光模式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `type` | "new"
\|

"legacy" | new / legacy 两种模式 |

**Returns:** `void`

### `setHierarchicalRendering`

**Signature:** `setHierarchicalRendering (enable) → {void}`

设置是否树层次结构渲染

GraphView 绘制层次逻辑是这样子的，HT 默认的 GraphView 是根据 DataModel.getDatas() 的顺序绘制图元，而 getDatas() 的图元索引顺序会一直自动调节变化，例如 Node 一般要呈现在其关联的 Edge 之上，孩子一般呈现在 Parent 之上，节点呈现在 Host 的吸附对象之上，包括 Group 的展开合并也会影响关联的 Edge 的显示顺序，所以对于网络拓扑图的应用一般由 HT 自行调节图元层次关系，不需要人工设置干预，操作点击时自定会有 sendToTop 的层次变化效果。

但对于绘制工控 HMI 之类的界面图形，往往和传统的绘图软件类似，先绘制的图元呈现在下面，后绘制的在上面，可通过右键菜单之类的调节上移或下移图元，所以 HT 增加了关闭自动 sendToTop 的开关，dataModel.setHierarchicalRendering(true)，这个参数默认为 false，设置为 true 时 GraphView 就会根据 dataModel.getRoots() 以及所有 Data.getChildren() 的父子关系来绘制

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `enable` | boolean |  |

**Returns:** `void`

### `setLayers`

**Signature:** `setLayers (layers) → {void}`

定义拓扑中的层，参数为数组，数组中每个元素代表一个层，层在数组中的索引越大，在拓扑中就越靠上显示

注意，图元的默认layer是0，因此如果定义的层中不包含0，所有的图元默认将不可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `layers` | string
\|

Array.<[LayerConfig](global.md#LayerConfig)> | 层数组 |

**Returns:** `void`

### `setName`

**Signature:** `setName (name) → {void}`

设置名称

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 名称 |

**Returns:** `void`

### `setPostProcessingData`

**Signature:** `setPostProcessingData (processingData) → {void}`

设置后处理相关数据，后处理是 Bloom / Dof / 色彩饱和度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `processingData` | any |  |

**Returns:** `void`

### `size`

**Signature:** `size () → {number}`

返回当前容器中Data对象的总数

**Returns:** `number`

### `sm`

**Signature:** `sm () → { ht.SelectionModel }`

获取该容器的选择模型

**Returns:** `[ht.SelectionModel](ht.SelectionModel.md)`

### `sm1`

**Signature:** `sm (sm) → {void}`

设置该容器的选择模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `sm` | [ht.SelectionModel](ht.SelectionModel.md) |  |

**Returns:** `void`

### `toDatas`

**Signature:** `toDatas (matchFunc, scope) → { ht.List }`

以matchFunc为过滤函数构建新的元素集合并返回

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `matchFunc` | function | <optional> |
| `scope` | any | <optional> |

**Returns:** `[ht.List](ht.List.md)`

### `toJSON`

**Signature:** `toJSON () → {any}`

将数据模型序列化成JSON格式对象

**Returns:** `any`

### `umd`

**Signature:** `umd (listener, scope) → {void}`

删除模型中Data元素属性变化事件监听器，[removeDataPropertyChangeListener](ht.DataModel.md#removeDataPropertyChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `umh`

**Signature:** `umh (listener, scope) → {void}`

删除监听Data在DataModel中的层次(用于TreeView、TreeTableView等)变化事件的监听器，[removeHierarchyChangeListener](ht.DataModel.md#removeHierarchyChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `umm`

**Signature:** `umm (listener, scope) → {void}`

删除数据模型增删变化事件监听器，[removeDataModelChangeListener](ht.DataModel.md#removeDataModelChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `ump`

**Signature:** `ump (listener, scope) → {void}`

移除自身属性变化事件监听器，[removePropertyChangeListener](ht.DataModel.md#addPropertyChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `undo`

**Signature:** `undo () → {void}`

恢复操作，必须设置 historyManager 才会生效

**Returns:** `void`
