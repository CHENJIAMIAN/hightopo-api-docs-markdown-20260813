# ht.SelectionModel(dm)

- URL: https://www.hightopo.com/guide/doc/ht.SelectionModel.html
- Version: v8.1.5
- Kind: api

## Methods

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

### `addSelectionChangeListener`

**Signature:** `addSelectionChangeListener (listener, scope, ahead) → {void}`

增加监听器，监听选中变化事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `appendSelection`

**Signature:** `appendSelection (datas) → {void}`

追加选中一个或多个数据元素，参数可为单个数据元素，也可为List或Array数组

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `datas` | [ht.Data](ht.Data.md)
\|

Array.<[ht.Data](ht.Data.md)>
\|

[ht.List](ht.List.md) | 数据元素 |

**Returns:** `void`

### `as`

**Signature:** `as (datas) → {void}`

追加选中一个或多个数据元素，参数可为单个数据元素，也可为List或Array数组，[appendSelection](ht.SelectionModel.md#appendSelection)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `datas` | [ht.Data](ht.Data.md)
\|

Array.<[ht.Data](ht.Data.md)>
\|

[ht.List](ht.List.md) | 数据元素 |

**Returns:** `void`

### `clearSelection`

**Signature:** `clearSelection () → {void}`

取消所有选中数据元素

**Returns:** `void`

### `co`

**Signature:** `co (data) → {boolean}`

判断data对象是否被选中，[contains](ht.SelectionModel.md#contains)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 要判断的data对象 |

**Returns:** `boolean`

### `contains`

**Signature:** `contains (data) → {boolean}`

判断data对象是否被选中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 要判断的data对象 |

**Returns:** `boolean`

### `cs`

**Signature:** `cs () → {void}`

取消所有选中数据元素，[clearSelection](ht.SelectionModel.md#clearSelection)的缩写

**Returns:** `void`

### `dm`

**Signature:** `dm () → { ht.DataModel }`

获取[getDataModel](ht.SelectionModel.md#getDataModel)的缩写

**Returns:** `[ht.DataModel](ht.DataModel.md)`

### `each`

**Signature:** `each (func, scope) → {void}`

提供一个回调函数遍历此选中模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | Object |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `fd`

**Signature:** `fd () → { ht.Data }`

返回首个被选中的数据元素，如果没有选中数据元素则返回空，此方法是[getFirstData](ht.SelectionModel.md#getFirstData)的缩写

**Returns:** `[ht.Data](ht.Data.md)`

### `getDataModel`

**Signature:** `getDataModel () → { ht.DataModel }`

获取[DataModel](ht.DataModel.md)

**Returns:** `[ht.DataModel](ht.DataModel.md)`

### `getFilterFunc`

**Signature:** `getFilterFunc () → {void}`

返回选中过滤器函数

有些数据元素不希望被用户选中，可以通过设置此过滤器实现

**Returns:** `void`

### `getFirstData`

**Signature:** `getFirstData () → { ht.Data }`

返回首个被选中的数据元素，如果没有选中数据元素则返回空

**Returns:** `[ht.Data](ht.Data.md)`

### `getLastData`

**Signature:** `getLastData () → { ht.Data }`

返回最后被选中的数据元素，如果没有选中数据元素则返回空

**Returns:** `[ht.Data](ht.Data.md)`

### `getSelection`

**Signature:** `getSelection () → { ht.List }`

获取所有被选中数据元素集合，注意不可直接对返回的集合进行增删操作，

如果需要增删操作，应使用toSelection方法

**Returns:** `[ht.List](ht.List.md)`

### `getSelectionMode`

**Signature:** `getSelectionMode () → {string}`

获取选中模式

**Returns:** `string`

### `isEmpty`

**Signature:** `isEmpty () → {boolean}`

判断是否有选中的数据元素

**Returns:** `boolean`

### `isSelectable`

**Signature:** `isSelectable (data) → {boolean}`

判断数据元素是否可被选中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 要判断的数据元素 |

**Returns:** `boolean`

### `ld`

**Signature:** `ld () → { ht.Data }`

返回最后被选中的数据元素，如果没有选中数据元素则返回空，[getLastData](ht.SelectionModel.md#getLastData)的缩写

**Returns:** `[ht.Data](ht.Data.md)`

### `mp`

**Signature:** `mp (listener, scope, ahead) → {void}`

增加自身属性变化事件监听器，[addPropertyChangeListener](ht.SelectionModel.md#addPropertyChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `ms`

**Signature:** `ms (listener, scope, ahead) → {void}`

增加监听器，监听选中变化事件，[addSelectionChangeListener](ht.SelectionModel.md#addSelectionChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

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

**Signature:** `removeSelection (datas) → {void}`

取消选中数据元素，参数可为单个数据元素，也可为List或Array数组

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `datas` | [ht.Data](ht.Data.md)
\|

Array.<[ht.Data](ht.Data.md)>
\|

[ht.List](ht.List.md) | 数据元素 |

**Returns:** `void`

### `removeSelectionChangeListener`

**Signature:** `removeSelectionChangeListener (listener, scope) → {void}`

删除监听选中变化事件的监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `rs`

**Signature:** `rs (datas) → {void}`

取消选中数据元素，参数可为单个数据元素，也可为List或Array数组，[removeSelection](ht.SelectionModel.md#removeSelection)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `datas` | [ht.Data](ht.Data.md)
\|

Array.<[ht.Data](ht.Data.md)>
\|

[ht.List](ht.List.md) | 数据元素 |

**Returns:** `void`

### `sa`

**Signature:** `sa () → {void}`

选中DataModel中的所有数据元素，[selectAll](ht.SelectionModel.md#selectAll)的缩写

**Returns:** `void`

### `selectAll`

**Signature:** `selectAll () → {void}`

选中DataModel中的所有数据元素

**Returns:** `void`

### `setFilterFunc`

**Signature:** `setFilterFunc (func) → {void}`

设置选中过滤器函数

有些数据元素不希望被用户选中，可以通过设置此过滤器实现

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | function | 选中过滤器函数 |

**Returns:** `void`

### `setSelection`

**Signature:** `setSelection (datas) → { ht.List }`

设置选中数据元素，参数可为单个数据元素，也可为List或Array数组

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `datas` | Array.<any>
\|

[ht.Data](ht.Data.md)
\|

[ht.List](ht.List.md) | 数据元素 |

**Returns:** `[ht.List](ht.List.md)`

### `setSelectionMode`

**Signature:** `setSelectionMode (mode) → {void}`

设置选中模式，可选值：

- none:不可选中

- single:只能选中一个数据元素

- multiple:可以选中多个数据元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `mode` | string | 选中模式 |

**Returns:** `void`

### `size`

**Signature:** `size () → {number}`

获取选中模型中数据元素的个数

**Returns:** `number`

### `ss`

**Signature:** `ss (datas) → { ht.List }`

设置选中数据元素，参数可为单个数据元素，也可为List或Array数组，[setSelection](ht.SelectionModel.md#setSelection)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `datas` | [ht.Data](ht.Data.md)
\|

Array.<[ht.Data](ht.Data.md)>
\|

[ht.List](ht.List.md) | 数据元素 |

**Returns:** `[ht.List](ht.List.md)`

### `toSelection`

**Signature:** `toSelection (matchFunc, scope) → { ht.List }`

以matchFunc为过滤函数构建新的元素集合并返回

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `matchFunc` | function | <optional> |
| `scope` | any | <optional> |

**Returns:** `[ht.List](ht.List.md)`

### `ump`

**Signature:** `ump (listener, scope) → {void}`

删除自身属性变化事件监听器，[removePropertyChangeListener](ht.SelectionModel.md#removePropertyChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `ums`

**Signature:** `ums (listener, scope) → {void}`

删除监听选中变化事件的监听器，[removeSelectionChangeListener](ht.SelectionModel.md#removeSelectionChangeListener)的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`
