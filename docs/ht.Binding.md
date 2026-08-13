# ht.Binding

- URL: https://www.hightopo.com/guide/doc/ht.Binding.html
- Version: v8.1.5
- Kind: api

## Types

### `.BindingRuleFunc`

**Signature:** `BindingRuleFunc`

### `.BindingRuleObject`

**Signature:** `BindingRuleObject`

### `.getterFunc`

**Signature:** `getterFunc (target) → {any}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `target` | any |  |

**Returns:** `any`

### `.setterFunc`

**Signature:** `setterFunc (target, value) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `target` | any |  |
| `value` | any |  |

**Returns:** `void`

## Methods

### `.findFinalRule`

**Signature:** `static findFinalRule (name, target) → { ht.Binding.BindingRuleObject }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `target` | any |  |

**Returns:** `[ht.Binding.BindingRuleObject](ht.Binding.md#.BindingRuleObject)`

### `.getBindingRule`

**Signature:** `static getBindingRule (name) → { ht.Binding.BindingRuleObject | ht.Binding.BindingRuleFunc }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |

**Returns:** `[ht.Binding.BindingRuleObject](ht.Binding.md#.BindingRuleObject)`

### `.setBindingRule`

**Signature:** `static setBindingRule (name, rule) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `rule` | [ht.Binding.BindingRuleObject](ht.Binding.md#.BindingRuleObject)
\|

[ht.Binding.BindingRuleFunc](ht.Binding.md#.BindingRuleFunc) |  |

**Returns:** `void`
