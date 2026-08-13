# ht.widget.TreeTablePane(treeTableView)

- URL: https://www.hightopo.com/guide/doc/ht.widget.TreeTablePane.html
- Version: v8.1.5
- Kind: api

## Methods

### `addColumns`

**Signature:** `addColumns (columns) → {void}`

以json的方式配置树表中的列(新增)，内部调用treeTableView的addColumns方法

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `columns` | Array.<any> | json列 |

**Returns:** `void`

### `addToDOM`

**Signature:** `addToDOM (parentNode) → {void}`

将视图插入到 dom 中

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `parentNode` | HTMLDivElement | <optional> |

**Returns:** `void`

### `addViewListener`

**Signature:** `addViewListener (listener, scope, ahead) → {void}`

监听视图事件，如布局、刷新等

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |
| `ahead` | boolean | <optional> |

**Returns:** `void`

### `getColumnModel`

**Signature:** `getColumnModel () → { ht.DataModel }`

获取列模型， 列模型用于存储Column列对象信息，内部调用treeTableView的getColumnModel方法

**Returns:** `[ht.DataModel](ht.DataModel.md)`

### `getDataModel`

**Signature:** `getDataModel () → { ht.DataModel }`

获取绑定的数据模型，内部调用treeTableView的getDataModel方法

**Returns:** `[ht.DataModel](ht.DataModel.md)`

### `getHeight`

**Signature:** `getHeight () → {number}`

获取布局高度

**Returns:** `number`

### `getTableHeader`

**Signature:** `getTableHeader () → { ht.widget.TableHeader }`

获取表头组件

**Returns:** `[ht.widget.TableHeader](ht.widget.TableHeader.md)`

### `getTableView`

**Signature:** `getTableView () → { ht.widget.TreeTableView }`

获取数表格组件

**Returns:** `[ht.widget.TreeTableView](ht.widget.TreeTableView.md)`

### `getView`

**Signature:** `getView () → {HTMLDivElement}`

获取组件的根层div

**Returns:** `HTMLDivElement`

### `getWidth`

**Signature:** `getWidth () → {number}`

获取布局宽度

**Returns:** `number`

### `invalidate`

**Signature:** `invalidate (delay) → {void}`

无效组件，并调用延时刷新

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `delay` | number | <optional> |

**Returns:** `void`

### `isDisabled`

**Signature:** `isDisabled () → {boolean}`

组件是否处于不可用状态，处于此状态时不能进行任何操作并且会遮挡一层蒙板

**Returns:** `boolean`

### `iv`

**Signature:** `iv (delay) → {void}`

无效组件，并调用延时刷新

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `delay` | number | <optional> |

**Returns:** `void`

### `removeFromDOM`

**Signature:** `removeFromDOM () → {void}`

将组件从父节点中移除

**Returns:** `void`

### `removeViewListener`

**Signature:** `removeViewListener (listener, scope) → {void}`

删除视图事件监听器

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |
| `scope` | any | <optional> |

**Returns:** `void`

### `setColumns`

**Signature:** `setColumns (v) → {void}`

以json的方式配置树表中的列(设置)，内部调用treeTableView的setColumns方法

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | Array.<any> |  |

**Returns:** `void`

### `setDisabled`

**Signature:** `setDisabled (value, iconUrl) → {void}`

设置组件是否处于不可用状态，处于不可用状态时不能进行任何操作并且会遮挡一层蒙板

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | boolean | 是否禁用组件 |
| `iconUrl` | string | 蒙板上显示的icon的路径 |

**Returns:** `void`

### `setHeight`

**Signature:** `setHeight (v) → {void}`

设置布局高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number | 高度值 |

**Returns:** `void`

### `setWidth`

**Signature:** `setWidth (v) → {void}`

设置布局宽度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `v` | number | 宽度值 |

**Returns:** `void`

### `validate`

**Signature:** `validate () → {void}`

立刻刷新组件

**Returns:** `void`
