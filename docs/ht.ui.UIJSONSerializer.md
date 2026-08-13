# ht.ui.UIJSONSerializer()

- URL: https://www.hightopo.com/guide/doc/ht.ui.UIJSONSerializer.html
- Version: v8.1.5
- Kind: api

## Methods

### `deserialize`

**Signature:** `deserialize (json, setDataId) → { ht.ui.View }`

反序列化组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `json` | any |  |
| `setDataId` | boolean | <optional> |

**Returns:** `[ht.ui.View](ht.ui.View.md)`

### `deserializeProperty`

**Signature:** `deserializeProperty (json, name, instance) → {any}`

反序列化属性值，可重写自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `json` | string | 属性值 json |
| `name` | string | 属性名 |
| `instance` | any | 属性所属的类实例 |

**Returns:** `any`

### `isRef`

**Signature:** `isRef (value, name, instance) → {boolean}`

是否是引用类型；序列化某个类实例时，通过此函数判断是否是引用类型，如果是引用类型将其序列化结果放置到引用块中，可重写自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | any | 属性值 |
| `name` | string | 属性名 |
| `instance` | any | 属性所属的类实例 |

**Returns:** `boolean`

### `serialize`

**Signature:** `serialize (view, space) → {string}`

序列化组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `view` | [ht.ui.View](ht.ui.View.md) |  |
| `space` | string
\|

number | <optional> |

**Returns:** `string`

### `serializeProperty`

**Signature:** `serializeProperty (value, name, instance) → {any}`

序列化属性值，可重写自定义

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | any | 属性值 |
| `name` | string | 属性名 |
| `instance` | any | 属性所属的类实例 |

**Returns:** `any`

### `toJSON`

**Signature:** `toJSON (view) → {any}`

序列化组件，返回值为 Object 类型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `view` | [ht.ui.View](ht.ui.View.md) | 要序列化的组件 |

**Returns:** `any`
