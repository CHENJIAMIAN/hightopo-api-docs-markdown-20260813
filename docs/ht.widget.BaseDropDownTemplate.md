# ht.widget.BaseDropDownTemplate(master)

- URL: https://www.hightopo.com/guide/doc/ht.widget.BaseDropDownTemplate.html
- Version: v8.1.5
- Kind: api

## Methods

### `getHeight`

**Signature:** `getHeight () → {number}`

重载此方法返回下拉框的高度

**Returns:** `number`

### `getValue`

**Signature:** `getValue () → {any}`

下拉框关闭时被回调，重载此方法返回下拉框的值

**Returns:** `any`

### `getView`

**Signature:** `getView () → {HTMLElement}`

重载此方法返回要显示在下拉框中的DOM元素

**Returns:** `HTMLElement`

### `getWidth`

**Signature:** `getWidth () → {number}`

重载此方法返回下拉框的宽度，如果没有重载此方法，下拉框的宽度和MultiComboBox的宽度保持一致

**Returns:** `number`

### `onClosed`

**Signature:** `onClosed () → {void}`

下拉框关闭时被回调，可以重载此方法做一些清理工作

**Returns:** `void`

### `onOpened`

**Signature:** `onOpened (value) → {void}`

此方法在下拉框弹开时被回调，重载此方法将 value 参数显示在下拉框中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | any |  |

**Returns:** `void`
