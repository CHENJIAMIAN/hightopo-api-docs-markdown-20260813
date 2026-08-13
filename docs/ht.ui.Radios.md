# ht.ui.Radios()

- URL: https://www.hightopo.com/guide/doc/ht.ui.Radios.html
- Version: v8.1.5
- Kind: api

## Methods

### `add`

**Signature:** `add (button) → {void}`

增加按钮

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `button` | [ht.ui.ToggleButton](ht.ui.ToggleButton.md) | 按钮 |

**Returns:** `void`

### `addPropertyChangeListener`

**Signature:** `addPropertyChangeListener (listener, scope, ahead) → {void}`

增加属性事件变化监听函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | Object |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `clear`

**Signature:** `clear () → {void}`

清除内部所有的按钮

**Returns:** `void`

### `firePropertyChange`

**Signature:** `firePropertyChange (property, oldValue, newValue, compareFunc) → {boolean}`

派发属性变化事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string |  |
| `oldValue` | any |  |
| `newValue` | any |  |
| `compareFunc` | Object | <optional> |

**Returns:** `boolean`

### `fp`

**Signature:** `fp (property, oldValue, newValue, compareFunc) → {boolean}`

派发属性变化事件，[firePropertyChange](ht.ui.Radios.md#firePropertyChange) 的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string |  |
| `oldValue` | any |  |
| `newValue` | any |  |
| `compareFunc` | Object | <optional> |

**Returns:** `boolean`

### `getButtons`

**Signature:** `getButtons () → {Array.< ht.ui.ToggleButton >}`

获取所有被管理的按钮

**Returns:** `Array.<[ht.ui.ToggleButton](ht.ui.ToggleButton.md)>`

### `getSelectedButton`

**Signature:** `getSelectedButton () → { ht.ui.ToggleButton }`

获取选中的按钮

**Returns:** `[ht.ui.ToggleButton](ht.ui.ToggleButton.md)`

### `getSelectedValue`

**Signature:** `getSelectedValue () → {string}`

获取当前选中按钮对应的 value

**Returns:** `string`

### `isEmptiable`

**Signature:** `isEmptiable () → {boolean}`

单选框是否可置空；如果为 false，表示必须选中一个单选框

**Returns:** `boolean`

### `mp`

**Signature:** `mp (listener, scope, ahead) → {void}`

增加属性事件变化监听函数，[addPropertyChangeListener](ht.ui.Radios.md#addPropertyChangeListener) 的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | Object |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `off`

**Signature:** `off (name, listener, scope) → {void}`

删除事件监听

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `listener` | Object |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `on`

**Signature:** `on (name, listener, scope, ahead) → {void}`

增加事件监听

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `listener` | Object |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `onOnce`

**Signature:** `onOnce (name, listener, scope, ahead) → {void}`

增加一次性事件监听(监听器执行一次，然后马上被删除)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `listener` | Object |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `remove`

**Signature:** `remove (button) → {void}`

移除按钮

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `button` | [ht.ui.ToggleButton](ht.ui.ToggleButton.md) | 按钮 |

**Returns:** `void`

### `removePropertyChangeListener`

**Signature:** `removePropertyChangeListener (listener, scope) → {void}`

删除属性事件变化监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | Object |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `setEmptiable`

**Signature:** `setEmptiable (emptiable) → {void}`

设置单选框是否可置空；如果为 false，表示必须选中一个单选框

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `emptiable` | boolean | 是否可置空 |

**Returns:** `void`

### `setSelectedValue`

**Signature:** `setSelectedValue (value) → {void}`

根据 value 设置选中按钮

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | string | 按钮对应的 value |

**Returns:** `void`

### `ump`

**Signature:** `ump (listener, scope) → {void}`

删除属性事件变化监听器，[removePropertyChangeListener](ht.ui.Radios.md#removePropertyChangeListener) 的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | Object |  |
| `scope` | any | <optional> |

**Returns:** `void`
