# ht.ui.DragHelper()

- URL: https://www.hightopo.com/guide/doc/ht.ui.DragHelper.html
- Version: v8.1.5
- Kind: api

## Methods

### `acceptDragDrop`

**Signature:** `acceptDragDrop (targetView, cursor) → {void}`

接受拖拽

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `targetView` | [ht.ui.View](ht.ui.View.md) |  |
| `cursor` | any | <optional> |

**Returns:** `void`

### `cancelDrag`

**Signature:** `cancelDrag (event) → {void}`

取消拖拽过程

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any | <optional> |

**Returns:** `void`

### `doDrag`

**Signature:** `doDrag (view, data, image, offsetX, offsetY) → {void}`

开始拖拽组件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `view` | [ht.ui.View](ht.ui.View.md) |  |
| `data` | any | <optional> |
| `image` | any | <optional> |
| `offsetX` | number | <optional> |
| `offsetY` | number | <optional> |

**Returns:** `void`

### `isDragging`

**Signature:** `isDragging (view) → {boolean}`

判断组件是否正在拖拽

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `view` | [ht.ui.View](ht.ui.View.md) | <optional> |

**Returns:** `boolean`
