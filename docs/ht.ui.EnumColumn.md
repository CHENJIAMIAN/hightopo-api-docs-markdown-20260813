# ht.ui.EnumColumn()

- URL: https://www.hightopo.com/guide/doc/ht.ui.EnumColumn.html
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

### `formatValue`

**Signature:** `formatValue (value, data) → {any}`

将要显示的值传入此方法格式化处理并返回，一般用于将数字转换更易读的文本格式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | any |  |
| `data` | [ht.Data](ht.Data.md) | <optional> |

**Returns:** `any`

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

### `getAccessType`

**Signature:** `getAccessType () → {string}`

获取列的属性类型，值列表如下：

null: 默认类型，如 name 为 age，采用g etAge() 和 setAge(98) 的 get/set 或 is/set 方式存取

style: 如 name 为 age，采用 getStyle('age') 和 setStyle('age', 98) 的方式存取

field：如 name 为age，采用 data.age 和 data.age = 98 的方式存取

attr：如 name 为 age，采用 getAttr('age') 和 setAttr('age', 98) 的方式存取

**Returns:** `string`

### `getAlign`

**Signature:** `getAlign () → {string}`

获取文字(表头和内容)的水平对齐方式，可用值有 left|right|center，默认为 left

**Returns:** `string`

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

### `getDatas`

**Signature:** `getDatas () → {Array.<any>}`

获取枚举数组

**Returns:** `Array.<any>`

### `getDisplayField`

**Signature:** `getDisplayField () → {string}`

获取数据对象中用于显示的属性，默认为 label

**Returns:** `string`

### `getDisplayName`

**Signature:** `getDisplayName () → {string}`

获取显示名称，常作为Column和Property的列头和属性名称显示

**Returns:** `string`

### `getDropDownConfig`

**Signature:** `getDropDownConfig () → {any}`

获取下拉模板属性配置表

**Returns:** `any`

### `getEditorClass`

**Signature:** `getEditorClass () → {string|function}`

获取列的编辑类, 如 'ht.editor.StringEditor'

**Returns:** `string`

### `getEditorView`

**Signature:** `getEditorView () → { ht.ui.View }`

获取编辑器组件模板

**Returns:** `[ht.ui.View](ht.ui.View.md)`

### `getFilterDropDownConfig`

**Signature:** `getFilterDropDownConfig () → { IndefiniteQuantityConfig }`

获取过滤下拉面板配置

**Returns:** `[IndefiniteQuantityConfig](global.md#IndefiniteQuantityConfig)`

### `getFilterDropDownTemplate`

**Signature:** `getFilterDropDownTemplate () → {string| ht.ui.DropDownTemplate }`

获取过滤下拉模板类

**Returns:** `string`

### `getFilterDropDownViewRenderer`

**Signature:** `getFilterDropDownViewRenderer () → {string}`

获取过滤下拉渲染器

**Returns:** `string`

### `getFilterFunc`

**Signature:** `getFilterFunc () → {function}`

获取过滤函数

**Returns:** `function`

### `getFilters`

**Signature:** `getFilters () → {Array.<any>}`

获取可过滤数据项

**Returns:** `Array.<any>`

### `getFilterValues`

**Signature:** `getFilterValues () → {string|Array.<any>}`

获取过滤值

**Returns:** `string`

### `getFixed`

**Signature:** `getFixed () → {string}`

获取锁定方式

**Returns:** `string`

### `getIcon`

**Signature:** `getIcon () → {any}`

获取小图标名称，常作为TreeView和ListView等组件上的节点小图标

**Returns:** `any`

### `getIconField`

**Signature:** `getIconField () → {string}`

获取数据对象中的图标属性名，默认为 icon

**Returns:** `string`

### `getId`

**Signature:** `getId () → {string|number}`

获取唯一编号

**Returns:** `string`

### `getLabelOverflow`

**Signature:** `getLabelOverflow () → {string}`

获取文本内容省略配置

**Returns:** `string`

### `getLayer`

**Signature:** `getLayer () → {string|number}`

获取数据元素在GraphView组件中的图层位置

**Returns:** `string`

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

### `getPaddingLeft`

**Signature:** `getPaddingLeft () → {number}`

获取列左侧内边距

**Returns:** `number`

### `getPaddingRight`

**Signature:** `getPaddingRight () → {number}`

获取列右侧内边距

**Returns:** `number`

### `getParent`

**Signature:** `getParent () → { ht.Data }`

获取父元素

**Returns:** `[ht.Data](ht.Data.md)`

### `getRenderer`

**Signature:** `getRenderer () → {string}`

获取渲染器

**Returns:** `string`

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

### `getSortFunc`

**Signature:** `getSortFunc () → {Object}`

获取排序函数

**Returns:** `Object`

### `getSortOrder`

**Signature:** `getSortOrder () → {string}`

获取排序状态

- asc: 升序

- desc: 降序

**Returns:** `string`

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

### `getSummary`

**Signature:** `getSummary () → {string}`

获取统计方式

**Returns:** `string`

### `getSuperClass`

**Signature:** `getSuperClass () → {function}`

获取父类声明(构造函数)，继承类时可以用来调用父类构造或函数

**Returns:** `function`

### `getTag`

**Signature:** `getTag () → {string}`

获取标示号，可通过[getDataByTag](ht.DataModel.md#getDataByTag)快速查找

**Returns:** `string`

### `getToolTip`

**Signature:** `getToolTip (data, tableView) → {string}`

获取提示文字

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | <optional> |
| `tableView` | [ht.ui.TableView](ht.ui.TableView.md) | <optional> |

**Returns:** `string`

### `getUIClass`

**Signature:** `getUIClass () → {function}`

获取拓扑组件上的UI类

**Returns:** `function`

### `getValue`

**Signature:** `getValue (data, column, view) → {any}`

自定义要显示的单元格内容

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |
| `column` | [ht.ui.Column](ht.ui.Column.md) | 列 |
| `view` | [ht.ui.View](ht.ui.View.md) | 视图组件 |

**Returns:** `any`

### `getValueField`

**Signature:** `getValueField () → {string}`

获取数据对象中的 id 属性名

**Returns:** `string`

### `getValueType`

**Signature:** `getValueType () → {string}`

获取值类型，值类型用于提示组件提供合适的 renderer 渲染

null：默认类型，显示为文本方式

string：字符串类型，显示为文本方式

boolean：布尔类型，显示为勾选框

color：颜色类型，以填充背景色的方式显示

int：整型类型，文本编辑器改变值时自动通过 parseInt 进行转换

number：浮点数类型，文本编辑器改变值时自动通过 parseFloat 转换

**Returns:** `string`

### `getWidth`

**Signature:** `getWidth () → {number}`

获取列宽度, 默认为 80

**Returns:** `number`

### `hasChildren`

**Signature:** `hasChildren () → {boolean}`

判断是否有孩子

**Returns:** `boolean`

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

### `isBatchEditable`

**Signature:** `isBatchEditable () → {boolean}`

判断该列是否允许多选时批量编辑

**Returns:** `boolean`

### `isDescendantOf`

**Signature:** `isDescendantOf (data) → {boolean}`

判断自身是否为指定data的子孙

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 要对比的数据元素 |

**Returns:** `boolean`

### `isEditable`

**Signature:** `isEditable (data) → {boolean}`

判断此列是否可编辑

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 数据元素 |

**Returns:** `boolean`

### `isEmpty`

**Signature:** `isEmpty () → {boolean}`

判断是否有孩子，同[hasChildren](ht.Data.md#hasChildren)

**Returns:** `boolean`

### `isManagerEnabled`

**Signature:** `isManagerEnabled () → {boolean}`

判断是否启用管理器

**Returns:** `boolean`

### `isParentOf`

**Signature:** `isParentOf (data) → {boolean}`

判断自身是否为指定data的父亲

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 要对比的数据元素 |

**Returns:** `boolean`

### `isReadOnly`

**Signature:** `isReadOnly () → {boolean}`

获取编辑时的下拉框是否是只读的

**Returns:** `boolean`

### `isRelatedTo`

**Signature:** `isRelatedTo (data) → {boolean}`

判断自身与指定data是否有父子或子孙关系

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 要对比的数据元素 |

**Returns:** `boolean`

### `isSortable`

**Signature:** `isSortable () → {boolean}`

判断当前列是否可排序

**Returns:** `boolean`

### `isVisible`

**Signature:** `isVisible () → {boolean}`

判断当前列是否是否可见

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

### `setAccessType`

**Signature:** `setAccessType (accessType) → {void}`

设置列的属性类型，可选值如下：

null: 默认类型，如 name 为 age，采用 getAge() 和 setAge(98) 的 get/set 或 is/set 方式存取

style: 如 name 为 age，采用 getStyle('age') 和 setStyle('age', 98) 的方式存取

field：如 name 为 age，采用 data.age 和 data.age = 98 的方式存取

attr：如 name 为 age，采用 getAttr('age') 和 setAttr('age', 98) 的方式存取

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `accessType` | string |  |

**Returns:** `void`

### `setAdjustChildrenToTop`

**Signature:** `setAdjustChildrenToTop (adjustToTop) → {void}`

GraphView点击图元会自动sendToTop，该属性决定是否对子图元也进行sendToTop操作

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `adjustToTop` | boolean | 是否将children自动sendToTop |

**Returns:** `void`

### `setAlign`

**Signature:** `setAlign (align) → {void}`

设置文字的水平对齐方式，可用值有 left|right|center，默认为 left

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `align` | string | 对齐方式 |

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

### `setBatchEditable`

**Signature:** `setBatchEditable (batchEditable) → {void}`

设置列是否允许多选时批量编辑

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `batchEditable` | boolean | 是否可批量编辑 |

**Returns:** `void`

### `setDataBindings`

**Signature:** `setDataBindings (dataBindings) → {void}`

设置数据绑定

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `dataBindings` | any | 数据绑定对象 |

**Returns:** `void`

### `setDatas`

**Signature:** `setDatas (datas) → {void}`

设置枚举数据

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `datas` | Array.<any> | 枚举数组 |

**Returns:** `void`

### `setDisplayField`

**Signature:** `setDisplayField (displayField) → {void}`

设置数据对象中用于显示的属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `displayField` | string | 属性名，默认为 label |

**Returns:** `void`

### `setDisplayName`

**Signature:** `setDisplayName (displayName) → {void}`

设置显示名称，常作为Column和Property的列头和属性名称显示

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `displayName` | string | 显示名称 |

**Returns:** `void`

### `setDropDownConfig`

**Signature:** `setDropDownConfig (config) → {void}`

设置下拉模板属性配置表

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `config` | any | 属性配置表 |

**Returns:** `void`

### `setEditable`

**Signature:** `setEditable (editable) → {void}`

设置此列是否可编辑

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `editable` | boolean | 是否可编辑 |

**Returns:** `void`

### `setEditorClass`

**Signature:** `setEditorClass (editorClass) → {void}`

设置列的编辑类, 如 'ht.editor.StringEditor'

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `editorClass` | string
\|

function | 编辑器类或类名 |

**Returns:** `void`

### `setEditorView`

**Signature:** `setEditorView (editorView) → {void}`

设置编辑器组件模板

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `editorView` | [ht.ui.View](ht.ui.View.md) | 编辑器组件模板 |

**Returns:** `void`

### `setFilterDropDownConfig`

**Signature:** `setFilterDropDownConfig (config) → {any}`

设置过滤下拉面板配置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `config` | [IndefiniteQuantityConfig](global.md#IndefiniteQuantityConfig) | 过滤下拉面板配置 |

**Returns:** `any`

### `setFilterDropDownTemplate`

**Signature:** `setFilterDropDownTemplate (template) → {void}`

设置过滤下拉模板类

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `template` | string
\|

[ht.ui.DropDownTemplate](ht.ui.DropDownTemplate.md) | 过滤下拉模板类 |

**Returns:** `void`

### `setFilterDropDownViewRenderer`

**Signature:** `setFilterDropDownViewRenderer (renderer) → {void}`

设置过滤下拉渲染器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `renderer` | string | 过滤下拉渲染器 |

**Returns:** `void`

### `setFilterFunc`

**Signature:** `setFilterFunc (func) → {void}`

设置过滤函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | function | 过滤函数 |

**Returns:** `void`

### `setFilters`

**Signature:** `setFilters (filters) → {void}`

设置可过滤数据项

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `filters` | Array.<any> | 可过滤数据项 |

**Returns:** `void`

### `setFilterValues`

**Signature:** `setFilterValues (values) → {void}`

设置过滤值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `values` | string
\|

Array.<any> | 过滤值 |

**Returns:** `void`

### `setFixed`

**Signature:** `setFixed (fixed) → {void}`

设置锁定方式；锁定列固定显示在表格左侧或右侧，不会跟随横向滚动条滚动

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `fixed` | string | 'left' 或者 'right' |

**Returns:** `void`

### `setIcon`

**Signature:** `setIcon (icon) → {void}`

设置小图标名称，常作为TreeView和ListView等组件上的节点小图标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `icon` | any | 图标名或矢量 |

**Returns:** `void`

### `setIconField`

**Signature:** `setIconField (iconField) → {void}`

设置数据对象中的图标属性名

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `iconField` | string | 属性名，默认为 icon |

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

### `setLabelOverflow`

**Signature:** `setLabelOverflow (labelOverflow) → {void}`

设置文本内容省略配置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `labelOverflow` | string | 文本内容省略配置 |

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

### `setManagerEnabled`

**Signature:** `setManagerEnabled (managerEnabled) → {void}`

设置是否启用管理器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `managerEnabled` | boolean | 是否启用管理器 |

**Returns:** `void`

### `setName`

**Signature:** `setName (name) → {void}`

设置数据元素名称

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 数据元素名称 |

**Returns:** `void`

### `setPaddingLeft`

**Signature:** `setPaddingLeft (paddingLeft) → {void}`

设置列左侧内边距

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `paddingLeft` | number | 左侧内边距 |

**Returns:** `void`

### `setPaddingRight`

**Signature:** `setPaddingRight (paddingRight) → {void}`

获取列右侧内边距

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `paddingRight` | number | 右侧内边距 |

**Returns:** `void`

### `setParent`

**Signature:** `setParent (parent) → {void}`

设置父元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `parent` | [ht.Data](ht.Data.md) | 父元素 |

**Returns:** `void`

### `setReadOnly`

**Signature:** `setReadOnly (readOnly) → {void}`

设置编辑时的下拉框是否是只读的

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `readOnly` | boolean | 只读 |

**Returns:** `void`

### `setRenderer`

**Signature:** `setRenderer (renderer) → {void}`

设置渲染器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `renderer` | string | 渲染器，支持：图标 json、ui 组件序列化后的 json |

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

### `setSortable`

**Signature:** `setSortable (sortable) → {void}`

设置列是否可排序

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `sortable` | boolean | 是否允许排序 |

**Returns:** `void`

### `setSortFunc`

**Signature:** `setSortFunc (func) → {void}`

设置排序函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | Object | 排序函数 |

**Returns:** `void`

### `setSortOrder`

**Signature:** `setSortOrder (sortOrder) → {void}`

设置排序状态

asc: 升序

desc: 降序

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `sortOrder` | string |  |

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

### `setSummary`

**Signature:** `setSummary (summary) → {void}`

设置统计方式；统计数据显示在 TableFooter 组件中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `summary` | string | 统计方式，支持：sum\|min\|max\|average\|first |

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

### `setValueField`

**Signature:** `setValueField (valueField) → {void}`

设置数据对象中的 id 属性名

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `valueField` | string | 属性名 |

**Returns:** `void`

### `setValueType`

**Signature:** `setValueType (type) → {void}`

设置值类型，值类型用于提示组件提供合适的 renderer 渲染

- null：默认类型，显示为文本方式

- string：字符串类型，显示为文本方式

- boolean：布尔类型，显示为勾选框

- color：颜色类型，以填充背景色的方式显示

- int：整型类型，文本编辑器改变值时自动通过 parseInt 进行转换

- number：浮点数类型，文本编辑器改变值时自动通过 parseFloat 转换

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `type` | string | 值类型 |

**Returns:** `void`

### `setVisible`

**Signature:** `setVisible (visible) → {void}`

设置列是否是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `visible` | boolean | 是否可见 |

**Returns:** `void`

### `setWidth`

**Signature:** `setWidth (width) → {void}`

设置列宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `width` | number | 宽度值，如果值为负数表示占据表格剩余空间的百分比，如 -0.1，表示当前列的宽度为表格剩余宽度的百分之十 |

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
