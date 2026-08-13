# ht.Column()

- URL: https://www.hightopo.com/guide/doc/ht.Column.html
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

**Signature:** `formatValue (value) → {any}`

将要显示的值传入此方法格式化处理并返回，一般用于将数字转换更易读的文本格式，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | any | 格式化之前值 |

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

**Signature:** `getAccessType () → {"style"|"attr"|"field"}`

获取列的属性类型，值列表如下：

- null: 默认类型，如name为age，采用getAge()和setAge(98)的get/set或is/set方式存取

- style: 如name为age，采用getStyle('age')和setStyle('age', 98)的方式存取

- field：如name为age，采用data.age和data.age = 98的方式存取

- attr：如name为age，采用getAttr('age')和setAttr('age', 98)的方式存取

**Returns:** `"style"`

### `getAlign`

**Signature:** `getAlign () → {string}`

获取文字的水平对齐方式，可用值有left|right|center，默认为left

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

### `getColor`

**Signature:** `getColor () → {string}`

获取表头文字的颜色

**Returns:** `string`

### `getColorPicker`

**Signature:** `getColorPicker () → {any}`

获取颜色选择器配置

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

### `getDisplayName`

**Signature:** `getDisplayName () → {string}`

获取显示名称，常作为Column和Property的列头和属性名称显示

**Returns:** `string`

### `getEnumIcons`

**Signature:** `getEnumIcons () → {Array.<string>}`

当此列使用下拉列表作为编辑器时，此方法返回下拉列表的所有枚举icon数组

**Returns:** `Array.<string>`

### `getEnumLabels`

**Signature:** `getEnumLabels () → {Array.<string>}`

当此列使用下拉列表作为编辑器时，此方法返回下拉列表的所有枚举文字数组

**Returns:** `Array.<string>`

### `getEnumMaxHeight`

**Signature:** `getEnumMaxHeight () → {number}`

当此列使用下拉列表作为编辑器时，此方法返回下拉列表的最大高度(超出使用滚动条)

**Returns:** `number`

### `getEnumValues`

**Signature:** `getEnumValues () → {Array.<any>}`

当此列使用下拉列表作为编辑器时，此方法返回下拉列表的值数组

**Returns:** `Array.<any>`

### `getIcon`

**Signature:** `getIcon () → {any}`

获取小图标名称，常作为TreeView和ListView等组件上的节点小图标

**Returns:** `any`

### `getId`

**Signature:** `getId () → {string|number}`

获取唯一编号

**Returns:** `string`

### `getItemEditor`

**Signature:** `getItemEditor () → {function}`

获取自定义的单元格编辑器

**Returns:** `function`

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

### `getParent`

**Signature:** `getParent () → { ht.Data }`

获取父元素

**Returns:** `[ht.Data](ht.Data.md)`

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

### `getSlider`

**Signature:** `getSlider () → {any}`

获取拉条配置

**Returns:** `any`

### `getSortFunc`

**Signature:** `getSortFunc () → {function}`

获取排序函数

**Returns:** `function`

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

### `getValueType`

**Signature:** `getValueType () → {string}`

获取值类型，值类型用于提示组件提供合适的renderer渲染，合适的编辑控件，及改变值时必要的类型转换

- null：默认类型，显示为文本方式

- string：字符串类型，显示为文本方式

- boolean：布尔类型，显示为勾选框

- color：颜色类型，以填充背景色的方式显示

- int：整型类型，文本编辑器改变值时自动通过parseInt进行转换

- number：浮点数类型，文本编辑器改变值时自动通过parseFloat转换

**Returns:** `string`

### `getWidth`

**Signature:** `getWidth () → {number}`

获取列宽度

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

判断该列是否允许多选时批量编辑，默认为true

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

**Signature:** `isEditable () → {boolean}`

判断此列是否可编辑

**Returns:** `boolean`

### `isEmptiable`

**Signature:** `isEmptiable () → {boolean}`

判断属性是否可为空字符串，可避免输入空字符串，空字符串转换成undefined。默认为false

**Returns:** `boolean`

### `isEmpty`

**Signature:** `isEmpty () → {boolean}`

判断是否有孩子，同[hasChildren](ht.Data.md#hasChildren)

**Returns:** `boolean`

### `isEnumEditable`

**Signature:** `isEnumEditable () → {boolean}`

枚举下拉编辑器是否允许可输入，默认为false

**Returns:** `boolean`

### `isEnumStrict`

**Signature:** `isEnumStrict () → {boolean}`

判断值匹配时是否采用严格的===进行比较，默认为true，若为false则采用==进行比较

**Returns:** `boolean`

### `isNullable`

**Signature:** `isNullable () → {boolean}`

判断属性是否可为空，默认为true，设置为false可避免输入null或undefined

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

- null: 默认类型，如name为age，采用getAge()和setAge(98)的get/set或is/set方式存取

- style: 如name为age，采用getStyle('age')和setStyle('age', 98)的方式存取

- field：如name为age，采用data.age和data.age = 98的方式存取

- attr：如name为age，采用getAttr('age')和setAttr('age', 98)的方式存取

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `accessType` | "style"
\|

"attr"
\|

"field" |  |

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

设置文字的水平对齐方式，可用值有left|right|center，默认为left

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

**Signature:** `setBatchEditable (v) → {void}`

设置该列是否允许多选时批量编辑，默认为true

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setColor`

**Signature:** `setColor (color) → {void}`

设置表头文字的颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |

**Returns:** `void`

### `setColorPicker`

**Signature:** `setColorPicker (v) → {void}`

设置颜色选择器配置，需要引入form插件，设置此属性后，此列将使用颜色选择器作为单元格编辑器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | function | 颜色选择器配置，如{background: 'red'}可以指定颜色选择器背景为红色，如果要使用默认配置，使用空对象{}即可 |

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

### `setEditable`

**Signature:** `setEditable (editable) → {void}`

设置此列是否可编辑

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `editable` | boolean |  |

**Returns:** `void`

### `setEmptiable`

**Signature:** `setEmptiable (emptiable) → {void}`

设置属性是否可为空字符串，可避免输入空字符串，空字符串转换成undefined。默认为false

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `emptiable` | boolean |  |

**Returns:** `void`

### `setEnum`

**Signature:** `setEnum (v) → {void}`

设置枚举列表，此列自动采用下拉列表作为单元格编辑器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | any |  |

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

### `setItemEditor`

**Signature:** `setItemEditor (editor) → {void}`

设置自定义的单元格编辑器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `editor` | function |  |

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

### `setNullable`

**Signature:** `setNullable (nullable) → {void}`

设置属性是否可为空，默认为true，设置为false可避免输入null或undefined

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `nullable` | boolean |  |

**Returns:** `void`

### `setParent`

**Signature:** `setParent (parent) → {void}`

设置父元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `parent` | [ht.Data](ht.Data.md) | 父元素 |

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

### `setSlider`

**Signature:** `setSlider (v) → {void}`

设置拉条配置，需要引入form插件，设置此属性后，此列将使用拉条作为单元格编辑器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | any | 拉条配置，如{background: 'red'}可以指定拉条背景为红色，如果要使用默认配置，使用空对象{}即可 |

**Returns:** `void`

### `setSortable`

**Signature:** `setSortable (nullable) → {void}`

设置当前列是否可排序

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `nullable` | boolean |  |

**Returns:** `void`

### `setSortFunc`

**Signature:** `setSortFunc (func) → {void}`

设置排序函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | function |  |

**Returns:** `void`

### `setSortOrder`

**Signature:** `setSortOrder (sortOrder) → {void}`

设置排序状态

- asc: 升序

- desc: 降序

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

### `setValueType`

**Signature:** `setValueType (type) → {void}`

设置值类型，值类型用于提示组件提供合适的renderer渲染，合适的编辑控件，及改变值时必要的类型转换

- null：默认类型，显示为文本方式

- string：字符串类型，显示为文本方式

- boolean：布尔类型，显示为勾选框

- color：颜色类型，以填充背景色的方式显示

- int：整型类型，文本编辑器改变值时自动通过parseInt进行转换

- number：浮点数类型，文本编辑器改变值时自动通过parseFloat转换

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `type` | string |  |

**Returns:** `void`

### `setVisible`

**Signature:** `setVisible (v) → {void}`

设置当前列是否是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | boolean |  |

**Returns:** `void`

### `setWidth`

**Signature:** `setWidth (v) → {void}`

设置列宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number |  |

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

### `toEnumIcon`

**Signature:** `toEnumIcon (value, data) → {any}`

根据value查找对应的枚举icon

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | string | 枚举值 |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `any`

### `toEnumLabel`

**Signature:** `toEnumLabel (value, data) → {string}`

根据value查找对应的枚举label文字

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | string | 枚举值 |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `string`

### `toLabel`

**Signature:** `toLabel () → {string}`

返回值作为TreeView和GraphView等组件上的图元文字标签，默认返回displayName||name信息

**Returns:** `string`

### `toString`

**Signature:** `toString () → {string}`

重写 js 默认的 toString, 优先返回 displayName|name，再者是 tag，如果displayName|name|tag都没有值，则返回 ID

**Returns:** `string`
