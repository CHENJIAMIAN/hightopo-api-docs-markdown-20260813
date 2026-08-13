# ht.QuickFinder(dm, propertyName, accessType, valueFunc, filterFunc)

- URL: https://www.hightopo.com/guide/doc/ht.QuickFinder.html
- Version: v8.1.5
- Kind: api

## Methods

### `dispose`

**Signature:** `dispose () → {void}`

销毁组件

**Returns:** `void`

### `find`

**Signature:** `find (key) → { ht.List }`

根据关键字 key 查询 Data，返回 ht.List 实例

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `key` | any | 查询关键字 |

**Returns:** `[ht.List](ht.List.md)`

### `findFirst`

**Signature:** `findFirst (key) → {void}`

根据关键字 key 找到第一个匹配的 Data 并返回

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `key` | any | 查询关键字 |

**Returns:** `void`

### `getAccessType`

**Signature:** `getAccessType () → {string}`

获取查询类型

**Returns:** `string`

### `getClass`

**Signature:** `getClass () → {function}`

获取类声明(构造函数)

**Returns:** `function`

### `getDataModel`

**Signature:** `getDataModel () → { ht.DataModel }`

获取数据模型

**Returns:** `[ht.DataModel](ht.DataModel.md)`

### `getFilterFunc`

**Signature:** `getFilterFunc () → {function}`

获取过滤函数

**Returns:** `function`

### `getPropertyName`

**Signature:** `getPropertyName () → {any}`

获取映射的属性名称

**Returns:** `any`

### `getValue`

**Signature:** `getValue (data) → {any}`

获取属性值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | 查询节点 |

**Returns:** `any`

### `getValueFunc`

**Signature:** `getValueFunc () → {function}`

获取 获取属性值 函数

**Returns:** `function`
