# ht.JSONSerializer(dm)

- URL: https://www.hightopo.com/guide/doc/ht.JSONSerializer.html
- Version: v8.1.5
- Kind: api

## Members

### `dm`

**Signature:** `dm : ht.DataModel`

## Methods

### `deserialize`

**Signature:** `deserialize (json, rootParent, setId) → { ht.List }`

反序列化

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `json` | any |  |
| `rootParent` | [ht.Data](ht.Data.md) | <optional> |
| `setId` | boolean | <optional> |

**Returns:** `[ht.List](ht.List.md)`

### `deserialize1`

**Signature:** `deserialize (json, rootParent, finishFunc) → { ht.List }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `json` | any |  |
| `rootParent` | [ht.Data](ht.Data.md) | <optional> |
| `finishFunc` | Object | <optional> |

**Returns:** `[ht.List](ht.List.md)`

### `deserialize2`

**Signature:** `deserialize (json, rootParent, options) → { ht.List }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `json` | any |  |
| `rootParent` | [ht.Data](ht.Data.md) | <optional> |
| `options` | Object | <optional> |

**Returns:** `[ht.List](ht.List.md)`

### `deserializeData`

**Signature:** `deserializeData (data, json) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `json` | any |  |

**Returns:** `void`

### `getAttrs`

**Signature:** `getAttrs (data) → {any}`

函数返回 Object 类型的 map 对象，key 为要序列化的 attr 属性，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `any`

### `getClass`

**Signature:** `getClass () → {function}`

获取类声明(构造函数)

**Returns:** `function`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类全名

**Returns:** `string`

### `getProperties`

**Signature:** `getProperties (data) → {any}`

函数返回 Object 类型的 map 对象，key 为要序列化的 get/set 属性，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `any`

### `getStyles`

**Signature:** `getStyles (data) → {any}`

函数返回 Object 类型的 map 对象，key 为要序列化的 style 属性，可重载自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `any`

### `isSerializable`

**Signature:** `isSerializable (data) → {boolean}`

函数默认返回true代表序列化所有对象，重载该函数可自定义data是否参与序列化

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `boolean`

### `serialize`

**Signature:** `serialize () → {string}`

序列化数据模型内容，返回序列化后的字符串

**Returns:** `string`

### `serializeData`

**Signature:** `serializeData (data) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `void`

### `serializeValue`

**Signature:** `serializeValue (name, value, json) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `value` | any |  |
| `json` | any |  |

**Returns:** `void`

### `toJSON`

**Signature:** `toJSON () → {any}`

返回序列化后的对象

**Returns:** `any`
