# ht.List(array)

- URL: https://www.hightopo.com/guide/doc/ht.List.html
- Version: v8.1.5
- Kind: api

## Members

### `length`

**Signature:** `length :number`

## Methods

### `add`

**Signature:** `add (item, index) → {number|Array.<any>}`

添加元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `item` | T |  |
| `index` | number | <optional> |

**Returns:** `number`

### `addAll`

**Signature:** `addAll (array) → {void}`

将一批元素加入到当前集合中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `array` | [ht.List](ht.List.md)
\|

Array.<T> | 元素数组或集合 |

**Returns:** `void`

### `clear`

**Signature:** `clear () → {Array.<T>}`

清空集合

**Returns:** `Array.<T>`

### `contains`

**Signature:** `contains (item) → {boolean}`

判断当前集合是否包含参数元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `item` | T | 是否包含此元素 |

**Returns:** `boolean`

### `each`

**Signature:** `each (func, scope) → {void}`

提供一个回调函数遍历此集合

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | Object |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `empty`

**Signature:** `empty () → {void}`

清空列表

**Returns:** `void`

### `forEach`

**Signature:** `forEach (func, scope) → {void}`

提供一个回调函数遍历此集合

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | Object |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `get`

**Signature:** `get (index) → {T}`

返回索引位置的的元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `index` | number | 索引 |

**Returns:** `T`

### `getArray`

**Signature:** `getArray () → {Array.<T>}`

**Returns:** `Array.<T>`

### `getClass`

**Signature:** `getClass () → {function}`

获取类声明(构造函数)

**Returns:** `function`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类全名

**Returns:** `string`

### `getSuperClass`

**Signature:** `getSuperClass () → {any}`

获取父类声明(构造函数)

**Returns:** `any`

### `indexOf`

**Signature:** `indexOf (item) → {number}`

获得参数元素的索引

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `item` | T | 元素 |

**Returns:** `number`

### `isEmpty`

**Signature:** `isEmpty () → {boolean}`

判断集合是否为空

**Returns:** `boolean`

### `pop`

**Signature:** `pop () → {T}`

删除集合的最后一个元素并返回删除的元素。

**Returns:** `T`

### `push`

**Signature:** `push (item) → {void}`

向集合的末尾添加一个或多个元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `item` | T | 元素 |

**Returns:** `void`

### `remove`

**Signature:** `remove (item) → {number}`

将参数元素从集合中删除

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `item` | T | 要删除的元素 |

**Returns:** `number`

### `removeAt`

**Signature:** `removeAt (index) → {T}`

删除索引位置的元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `index` | number | 要删除的索引 |

**Returns:** `T`

### `reverse`

**Signature:** `reverse () → {void}`

将集合中的元素顺序倒序排序

**Returns:** `void`

### `reverseEach`

**Signature:** `reverseEach (func, scope) → {void}`

提供一个回调函数倒序遍历此集合

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | Object |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `set`

**Signature:** `set (index, item) → {T}`

设置索引处的元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `index` | number | 索引，如果此索引处存在元素则将其替换 |
| `item` | T | 新元素 |

**Returns:** `T`

### `shift`

**Signature:** `shift () → {any}`

删除集合的第一个元素，并返回第一个元素的值。

**Returns:** `any`

### `size`

**Signature:** `size () → {number}`

获取集合中的元素数

**Returns:** `number`

### `slice`

**Signature:** `slice (start, end) → { ht.List }`

提取集合中的部分元素组成一个新集合并返回

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `start` | number |  |
| `end` | number | <optional> |

**Returns:** `[ht.List](ht.List.md)`

### `sort`

**Signature:** `sort (sortFunc) → { ht.List }`

根据参数函数将元素排序

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `sortFunc` | any | 排序函数 |

**Returns:** `[ht.List](ht.List.md)`

### `toArray`

**Signature:** `toArray (mathFunc, scope) → {Array.<T>}`

以matchFunc为过滤函数构建新的元素数组

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `mathFunc` | Object | <optional> |
| `scope` | any | <optional> |

**Returns:** `Array.<T>`

### `toList`

**Signature:** `toList (mathFunc, scope) → { ht.List }`

以matchFunc为过滤函数构建新的元素集合

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `mathFunc` | Object | <optional> |
| `scope` | any | <optional> |

**Returns:** `[ht.List](ht.List.md)`

### `toString`

**Signature:** `toString () → {string}`

重写js默认的toString

**Returns:** `string`

### `unshift`

**Signature:** `unshift (item) → {void}`

向数组的开头添加一个或更多元素

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `item` | T | 元素 |

**Returns:** `void`
