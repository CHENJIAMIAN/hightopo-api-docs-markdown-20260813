# ht.Notifier2()

- URL: https://www.hightopo.com/guide/doc/ht.Notifier2.html
- Version: v8.1.5
- Kind: api

## Methods

### `add`

**Signature:** `add (listener, scope, priority) → {void}`

增加监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `priority` | number | <optional> |

**Returns:** `void`

### `contains`

**Signature:** `contains (listener, scope) → {boolean}`

是否包含此监听器函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `boolean`

### `fire`

**Signature:** `fire (event) → {void}`

派发事件，依次调用所有的监听器函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any | 事件对象 |

**Returns:** `void`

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

### `remove`

**Signature:** `remove (listener, scope) → {void}`

删除监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`
