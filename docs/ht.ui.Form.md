# ht.ui.Form(viewGroup)

- URL: https://www.hightopo.com/guide/doc/ht.ui.Form.html
- Version: v8.1.5
- Kind: api

## Methods

### `addChangeListener`

**Signature:** `addChangeListener (listener, scope, ahead) → {void}`

增加数据变化监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | Object |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `clearValidateErrors`

**Signature:** `clearValidateErrors () → {void}`

清空验证信息

**Returns:** `void`

### `getFormDataNames`

**Signature:** `getFormDataNames () → {Array.<string>}`

获取所有的表单组件名称

**Returns:** `Array.<string>`

### `getFormView`

**Signature:** `getFormView (name) → { ht.ui.View |Array.< ht.ui.View >}`

根据名称获取对应的表单组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 表单组件的 formDataName |

**Returns:** `[ht.ui.View](ht.ui.View.md)`

### `getFormViewMap`

**Signature:** `getFormViewMap () → {any}`

获取 表单组件名称-表单组件 映射表

**Returns:** `any`

### `getItem`

**Signature:** `getItem (name) → {any}`

根据表单组件的名称获取对应的数据值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 表单组件的 formDataName |

**Returns:** `any`

### `getJSON`

**Signature:** `getJSON () → {any}`

获取由表单组件的名称和值组装成的 JSON 数据

**Returns:** `any`

### `getViewGroup`

**Signature:** `getViewGroup () → { ht.ui.ViewGroup }`

获取容器对象

**Returns:** `[ht.ui.ViewGroup](ht.ui.ViewGroup.md)`

### `isFormDataNameWarnDisabled`

**Signature:** `isFormDataNameWarnDisabled () → {boolean}`

获取是否禁用了 formDataName 重复检测

**Returns:** `boolean`

### `removeChangeListener`

**Signature:** `removeChangeListener (listener, scope) → {void}`

删除数据变化监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | Object |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `setFormDataNameWarnDisabled`

**Signature:** `setFormDataNameWarnDisabled (disabled) → {void}`

设置是否禁用 formDataName 重复检测，默认为 flase;

除 ToggleButton、CheckBox、RadioButton 之外其它组件的 formDataName 属性如果重复，浏览器会在控制台打印警告，

如果要关闭警告，请调用此 API 并将参数设为 true

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `disabled` | boolean | 是否禁用 |

**Returns:** `void`

### `setItem`

**Signature:** `setItem (name, value) → {void}`

设置 JSON 数据中表单组件的名称对应的数据值，这会同步修改组件的值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 表单组件的 formDataName |
| `value` | any | 数据值 |

**Returns:** `void`

### `setJSON`

**Signature:** `setJSON (json) → {void}`

设置 JSON 数据，同步更新容器中的表单组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `json` | any | JSON 对象 |

**Returns:** `void`

### `setViewGroup`

**Signature:** `setViewGroup (viewGroup) → {void}`

设置容器对象；递归遍历此容器对象并获取表单组件，为表单组件增加属性变化监听器以及时更新 JSON

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `viewGroup` | [ht.ui.ViewGroup](ht.ui.ViewGroup.md) | 容器对象 |

**Returns:** `void`

### `validateForm`

**Signature:** `validateForm () → {boolean}`

表单验证，如果验证失败返回 true

**Returns:** `boolean`
