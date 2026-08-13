# ht.HistoryManager(dm)

- URL: https://www.hightopo.com/guide/doc/ht.HistoryManager.html
- Version: v8.1.5
- Kind: api

## Members

### `ignoreDataModelPropertyMap`

**Signature:** `ignoreDataModelPropertyMap :any`

### `ignoredPropertyMap`

**Signature:** `ignoredPropertyMap :any`

## Methods

### `addHistory`

**Signature:** `addHistory (item) → {void}`

添加历史记录，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `item` | object |  |

**Returns:** `void`

### `addPropertyChangeListener`

**Signature:** `addPropertyChangeListener (listener, scope, ahead) → {void}`

增加自身属性变化事件监听器，[addPropertyChangeListener](ht.HistoryManager.md#addPropertyChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | object | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `afterRedo`

**Signature:** `afterRedo (item) → {void}`

重做之后，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `item` | object |  |

**Returns:** `void`

### `afterUndo`

**Signature:** `afterUndo (item) → {void}`

撤销之后，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `item` | object |  |

**Returns:** `void`

### `beginInteraction`

**Signature:** `beginInteraction () → {void}`

**Returns:** `void`

### `beginTransaction`

**Signature:** `beginTransaction () → {void}`

开启事务

**Returns:** `void`

### `canRedo`

**Signature:** `canRedo () → {boolean}`

可以重做

**Returns:** `boolean`

### `canUndo`

**Signature:** `canUndo () → {boolean}`

可以撤销

**Returns:** `boolean`

### `clear`

**Signature:** `clear () → {void}`

清除掉所有的历史记录

**Returns:** `void`

### `cloneValue`

**Signature:** `cloneValue (obj) → {any}`

复制值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `obj` | any |  |

**Returns:** `any`

### `endInteraction`

**Signature:** `endInteraction () → {void}`

**Returns:** `void`

### `endTransaction`

**Signature:** `endTransaction () → {void}`

结束事务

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

### `fp`

**Signature:** `fp (property, oldValue, newValue, equalFunc, params) → {void}`

派发属性变化事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string |  |
| `oldValue` | any |  |
| `newValue` | any |  |
| `equalFunc` | function | <optional> |
| `params` | any | <optional> |

**Returns:** `void`

### `getClass`

**Signature:** `getClass () → {function}`

获取类声明(构造函数)

**Returns:** `function`

### `getDataModel`

**Signature:** `getDataModel () → { ht.DataModel }`

获取绑定的数据模型

**Returns:** `[ht.DataModel](ht.DataModel.md)`

### `getHistories`

**Signature:** `getHistories () → {Array.<Array.<any>>}`

获得历史记录数组

**Returns:** `Array.<Array.<any>>`

### `getHistoryIndex`

**Signature:** `getHistoryIndex () → {number}`

获取表示当前所处的记录下标

**Returns:** `number`

### `getMaxHistoryCount`

**Signature:** `getMaxHistoryCount () → {number}`

获取最大的历史记录条数

**Returns:** `number`

### `getSuperClass`

**Signature:** `getSuperClass () → {any}`

获取父类声明(构造函数)

**Returns:** `any`

### `handleChange`

**Signature:** `handleChange (prperty, type) → {void}`

属性变化处理，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `prperty` | object | 属性对象 |
| `type` | string | 类型 |

**Returns:** `void`

### `handleDataModelPropertyChange`

**Signature:** `handleDataModelPropertyChange (prperty) → {void}`

数据模型变化处理，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `prperty` | object | 属性对象 |

**Returns:** `void`

### `handleHierarchyChange`

**Signature:** `handleHierarchyChange (prperty) → {void}`

层次结构变化处理，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `prperty` | object | 属性对象 |

**Returns:** `void`

### `isBetweenTransaction`

**Signature:** `isBetweenTransaction () → {boolean}`

是否在事务中

**Returns:** `boolean`

### `isDataModelPropertyUndoable`

**Signature:** `isDataModelPropertyUndoable (property) → {boolean}`

判断数据模型属性是否可撤销

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string | 属性名 |

**Returns:** `boolean`

### `isDisabled`

**Signature:** `isDisabled () → {boolean}`

组件是否处于不可用状态

**Returns:** `boolean`

### `isIndexUndoable`

**Signature:** `isIndexUndoable (property) → {boolean}`

判断数据属性是否可撤销，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | object | 属性对象 |

**Returns:** `boolean`

### `isPropertyUndoable`

**Signature:** `isPropertyUndoable (property, data) → {boolean}`

判断属性是否可撤销

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string | 属性名 |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `boolean`

### `mp`

**Signature:** `mp (listener, scope, ahead) → {void}`

增加自身属性变化事件监听器，addPropertyChangeListener 的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `redo`

**Signature:** `redo () → {void}`

重做操作，historyIndex往后移动一次

**Returns:** `void`

### `removePropertyChangeListener`

**Signature:** `removePropertyChangeListener (listener, scope) → {void}`

删除自身属性变化事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | object | <optional> |

**Returns:** `void`

### `restoreChildren`

**Signature:** `restoreChildren (data) → {void}`

恢复 data 的子节点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 节点 |

**Returns:** `void`

### `rollback`

**Signature:** `rollback () → {void}`

撤销事务

**Returns:** `void`

### `setDataModel`

**Signature:** `setDataModel (dataModel) → {void}`

设置绑定的数据模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `dataModel` | [ht.DataModel](ht.DataModel.md) | 数据模型 |

**Returns:** `void`

### `setDisabled`

**Signature:** `setDisabled (value) → {void}`

设置组件是否处于不可用状态

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | boolean | 是否禁用组件 |

**Returns:** `void`

### `setHistories`

**Signature:** `setHistories (histories) → {void}`

设置历史记录列表

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `histories` | Array.<object> | 历史记录列表 |

**Returns:** `void`

### `setHistoryIndex`

**Signature:** `setHistoryIndex (index) → {void}`

跳到指定的历史记录

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `index` | number | 指定历史记录下标 |

**Returns:** `void`

### `setMaxHistoryCount`

**Signature:** `setMaxHistoryCount (max) → {void}`

设置最大的历史记录条数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `max` | number | 最大的历史记录条数 |

**Returns:** `void`

### `toChildrenInfo`

**Signature:** `toChildrenInfo (data) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `void`

### `ump`

**Signature:** `ump (listener, scope) → {void}`

删除自身属性变化事件监听器，[removePropertyChangeListener](ht.HistoryManager.md#removePropertyChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | object | <optional> |

**Returns:** `void`

### `undo`

**Signature:** `undo () → {void}`

恢复操作，historyIndex往前移动一次

**Returns:** `void`
