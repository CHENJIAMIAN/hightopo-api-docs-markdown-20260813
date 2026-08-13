# ht.ui.TableRow(properties)

- URL: https://www.hightopo.com/guide/doc/ht.ui.TableRow.html
- Version: v8.1.5
- Kind: api

## Methods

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

### `addView`

**Signature:** `addView (view, params, index) → {void}`

添加子组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `view` | [ht.ui.View](ht.ui.View.md) |  |
| `params` | any | <optional> |
| `index` | number | <optional> |

**Returns:** `void`

### `clear`

**Signature:** `clear () → {void}`

删除所有子组件

**Returns:** `void`

### `findViewById`

**Signature:** `findViewById (id, recursive) → { ht.ui.View }`

遍历子组件列表根据 id 查找匹配的子组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string
\|

number | 子组件 id |
| `recursive` | boolean | 是否递归查找 |

**Returns:** `[ht.ui.View](ht.ui.View.md)`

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

派发属性变化事件，{firePropertyChange} 的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string |  |
| `oldValue` | any |  |
| `newValue` | any |  |
| `compareFunc` | Object | <optional> |

**Returns:** `boolean`

### `getChildLayoutParams`

**Signature:** `getChildLayoutParams (child) → {any}`

获取子组件的 layoutParams

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `child` | [ht.ui.View](ht.ui.View.md) |  |

**Returns:** `any`

### `getChildren`

**Signature:** `getChildren () → { ht.List }`

获取子组件列表

**Returns:** `[ht.List](ht.List.md)`

### `getId`

**Signature:** `getId () → {any}`

获取唯一标识

**Returns:** `any`

### `getMatchedStyles`

**Signature:** `getMatchedStyles () → {any}`

获取组件匹配到的样式

**Returns:** `any`

### `getParent`

**Signature:** `getParent () → { ht.ui.TableLayout }`

获取父容器，即所属的 TableLayout

**Returns:** `[ht.ui.TableLayout](ht.ui.TableLayout.md)`

### `getPreferredHeight`

**Signature:** `getPreferredHeight () → {number}`

获取行首选高度

**Returns:** `number`

### `getPropertyValue`

**Signature:** `getPropertyValue (name) → {void}`

取属性的值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 属性名 |

**Returns:** `void`

### `getStyle`

**Signature:** `getStyle () → {string}`

获取组件的样式名；如果有多个样式名，以空格分开，如：'header title'；注意此样式是指 HT 的样式，而非 CSS 样式

**Returns:** `string`

### `getStyleProperties`

**Signature:** `getStyleProperties () → {any}`

获取样式属性映射表，格式为：{'preferredHeight': true ...}

**Returns:** `any`

### `getStyleValue`

**Signature:** `getStyleValue (property) → {any}`

获取样式属性对应的样式值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string | 属性名 |

**Returns:** `any`

### `getWeight`

**Signature:** `getWeight () → {number}`

获取行权重值，默认为 0.1

**Returns:** `number`

### `isStyleProperty`

**Signature:** `isStyleProperty (property) → {boolean}`

判断属性是否是样式属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `property` | string | 属性名 |

**Returns:** `boolean`

### `isVisible`

**Signature:** `isVisible () → {boolean}`

判断行是否可见

**Returns:** `boolean`

### `mp`

**Signature:** `mp (listener, scope, ahead) → {void}`

增加属性事件变化监听函数，{addPropertyChangeListener} 的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | Object |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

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

### `removeView`

**Signature:** `removeView (view) → {void}`

删除子组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `view` | [ht.ui.View](ht.ui.View.md) | 要删除的子组件 |

**Returns:** `void`

### `removeViewAt`

**Signature:** `removeViewAt (index) → {void}`

删除子组件列表中对应下标为 index 的子组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `index` | number | 子组件下标 |

**Returns:** `void`

### `setId`

**Signature:** `setId (id) → {void}`

设置唯一标识

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string
\|

number | 唯一标识 |

**Returns:** `void`

### `setPreferredHeight`

**Signature:** `setPreferredHeight (height) → {void}`

设置行首选高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `height` | number | 高度值 |

**Returns:** `void`

### `setPropertyValue`

**Signature:** `setPropertyValue (name, value) → {void}`

设置属性值并派发事件，自定义 set 函数内部应该调用此函数设值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 属性名 |
| `value` | any | 属性值 |

**Returns:** `void`

### `setStyle`

**Signature:** `setStyle (styleName) → {void}`

设置组件的样式名；如果有多个样式名，以空格分开，如：'header title'；注意此样式是指 HT 的样式，而非 CSS 样式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `styleName` | string | 样式名 |

**Returns:** `void`

### `setVisible`

**Signature:** `setVisible (visible) → {void}`

设置行是否可见

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `visible` | boolean | 是否可见 |

**Returns:** `void`

### `setWeight`

**Signature:** `setWeight (weight) → {void}`

设置行高度权重；如果布局器的总高度大于所有行的首选高度之和，那么剩余的高度就根据权重分配，如多余出 100px 的高度，

第一行的权重值为 0.1，第二行的权重值为 0.4，那么第一行获得 100 × 0.1 / (0.1 + 0.4) = 20px，第二行获得 100 × 0.4 / (0.1 + 0.4) = 80px；

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `weight` | number | 权重值 |

**Returns:** `void`

### `ump`

**Signature:** `ump (listener, scope) → {void}`

删除属性事件变化监听器，{removePropertyChangeListener} 的缩写

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | Object |  |
| `scope` | any | <optional> |

**Returns:** `void`
