# ht.cesium.GisPreviewEditor(options)

- URL: https://www.hightopo.com/guide/doc/ht.cesium.GisPreviewEditor.html
- Version: v8.1.5
- Kind: api

## Members

### `dm3d`

**Signature:** `dm3d : ht.DataModel`

当前绑定的 DataModel / SelectionModel。

### `editor`

**Signature:** `editor :any`

宿主编辑器扩展字段。

### `editor3d`

**Signature:** `editor3d : ht.graph3d.EditInteractor`

HT 编辑交互器。

### `g3d`

**Signature:** `g3d : ht.graph3d.Graph3dView`

### `gG3d`

**Signature:** `gG3d : ht.graph3d.Graph3dView`

当前绑定的 Graph3dView。

### `gisMap`

**Signature:** `gisMap : ht.cesium.Map`

当前绑定的 Cesium Map。

### `global`

**Signature:** `global :any`

### `inHTEditMode`

**Signature:** `inHTEditMode :boolean`

### `isActive`

**Signature:** `isActive :boolean`

交互状态标识。

### `map`

**Signature:** `map : ht.cesium.Map`

### `sm3d`

**Signature:** `sm3d : ht.SelectionModel`

## Methods

### `destroy`

**Signature:** `destroy () → {any}`

销毁交互器及其事件监听。

**Returns:** `any`

### `enableCesiumEvent`

**Signature:** `enableCesiumEvent (enabled) → {void}`

启用或关闭 Cesium 事件透传。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `enabled` | boolean |  |

**Returns:** `void`

### `enableEdit`

**Signature:** `enableEdit (map, enabled) → {void}`

启用或关闭 GIS 编辑环境。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `map` | [ht.cesium.Map](ht.cesium.Map.md) |  |
| `enabled` | boolean | <optional> |

**Returns:** `void`

### `enterCesiumNodeEdit`

**Signature:** `enterCesiumNodeEdit (data) → {void}`

进入 Cesium 节点编辑状态。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `void`

### `exitEditMode`

**Signature:** `exitEditMode () → {void}`

退出当前编辑模式。

**Returns:** `void`

### `flyToData`

**Signature:** `flyToData (data, options, boundingSphere) → {void}`

飞行定位到指定数据。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |
| `options` | any | <optional> |
| `boundingSphere` | BoundingSphere | <optional> |

**Returns:** `void`

### `getDefaultInteractor`

**Signature:** `getDefaultInteractor () → {any}`

获取默认 3D 交互器。

**Returns:** `any`

### `getVersion`

**Signature:** `getVersion () → {string}`

**Returns:** `string`

### `handleDoubleClickData`

**Signature:** `handleDoubleClickData (data) → {void}`

双击数据处理。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) |  |

**Returns:** `void`

### `handleEditModeChange`

**Signature:** `handleEditModeChange (e) → {void}`

宿主编辑模式变更处理。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | any |  |

**Returns:** `void`

### `handleGisEvent`

**Signature:** `handleGisEvent (e, fireG3dEvent) → {void}`

通用 GIS 事件处理。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | [ht.cesium.GisEditorInteractiveEvent](ht.cesium.md#.GisEditorInteractiveEvent) |  |
| `fireG3dEvent` | boolean | <optional> |

**Returns:** `void`

### `handleHTmodeZoomEvent`

**Signature:** `handleHTmodeZoomEvent (e) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | any |  |

**Returns:** `void`

### `handleInteractive3d`

**Signature:** `handleInteractive3d (e) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | [ht.cesium.GisEditorInteractiveEvent](ht.cesium.md#.GisEditorInteractiveEvent) |  |

**Returns:** `void`

### `handleKeyDownEvent`

**Signature:** `handleKeyDownEvent (event) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any |  |

**Returns:** `void`

### `handleKeyUpEvent`

**Signature:** `handleKeyUpEvent (event) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any |  |

**Returns:** `void`

### `hideGizmo`

**Signature:** `hideGizmo () → {void}`

**Returns:** `void`

### `inAddingNodeState`

**Signature:** `inAddingNodeState () → {boolean}`

当前是否处于新增 HT 图元状态。

**Returns:** `boolean`

### `interactorModeGIS`

**Signature:** `interactorModeGIS () → {boolean}`

当前是否处于 GIS 交互模式。

**Returns:** `boolean`

### `interactorModeHT`

**Signature:** `interactorModeHT () → {boolean}`

当前是否处于 HT 交互模式。

**Returns:** `boolean`

### `onDown`

**Signature:** `onDown (movement, data) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `movement` | any | <optional> |
| `data` | [ht.Data](ht.Data.md) | <optional> |

**Returns:** `void`

### `onMiddleDown`

**Signature:** `onMiddleDown (movement) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `movement` | any | <optional> |

**Returns:** `void`

### `onMiddleUp`

**Signature:** `onMiddleUp (movement) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `movement` | any | <optional> |

**Returns:** `void`

### `onMouseMove`

**Signature:** `onMouseMove (e) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | [ht.cesium.GisEditorInteractiveEvent](ht.cesium.md#.GisEditorInteractiveEvent) |  |

**Returns:** `void`

### `onMouseWheel`

**Signature:** `onMouseWheel (e) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | [ht.cesium.GisEditorInteractiveEvent](ht.cesium.md#.GisEditorInteractiveEvent) |  |

**Returns:** `void`

### `onRightDown`

**Signature:** `onRightDown (movement, data) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `movement` | any | <optional> |
| `data` | [ht.Data](ht.Data.md) | <optional> |

**Returns:** `void`

### `onRightUp`

**Signature:** `onRightUp (movement) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `movement` | any | <optional> |

**Returns:** `void`

### `onShiftMiddleDown`

**Signature:** `onShiftMiddleDown (movement) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `movement` | any | <optional> |

**Returns:** `void`

### `onSmSelectionChange`

**Signature:** `onSmSelectionChange (event) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | any |  |

**Returns:** `void`

### `onUp`

**Signature:** `onUp (movement) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `movement` | any | <optional> |

**Returns:** `void`

### `prepareGisEnv`

**Signature:** `prepareGisEnv () → {void}`

初始化 GIS 编辑环境。

**Returns:** `void`

### `resetCameraUp`

**Signature:** `resetCameraUp () → {void}`

重置相机上方向。

**Returns:** `void`

### `restoreInteractorMode`

**Signature:** `restoreInteractorMode () → {void}`

恢复当前场景记录的交互模式。

**Returns:** `void`

### `restoreLocalInteractorMode`

**Signature:** `restoreLocalInteractorMode () → {void}`

恢复本地存储记录的交互模式。

**Returns:** `void`

### `setActive`

**Signature:** `setActive (active) → {void}`

设置当前交互器是否激活。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `active` | boolean |  |

**Returns:** `void`

### `setAddingNodeMode`

**Signature:** `setAddingNodeMode (enabled) → {void}`

设置是否处于新增 HT 图元状态。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `enabled` | boolean |  |

**Returns:** `void`

### `setEditInteractor3dEnabled`

**Signature:** `setEditInteractor3dEnabled (enabled) → {void}`

启用或关闭 3D 编辑交互器。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `enabled` | boolean |  |

**Returns:** `void`

### `setEditor`

**Signature:** `setEditor (editor) → {void}`

绑定宿主编辑器实例。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `editor` | any |  |

**Returns:** `void`

### `setEditShapeMode`

**Signature:** `setEditShapeMode (enabled) → {void}`

设置是否正在编辑 HT 图元。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `enabled` | boolean |  |

**Returns:** `void`

### `setInteractorMode`

**Signature:** `setInteractorMode (mode) → {void}`

设置 GIS / HT 交互模式。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `mode` | string |  |

**Returns:** `void`

### `setInteractors`

**Signature:** `setInteractors (interactors) → {void}`

设置 Graph3dView 使用的交互器列表。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `interactors` | Array.<any> |  |

**Returns:** `void`

### `showGizmo`

**Signature:** `showGizmo () → {void}`

显示 / 隐藏编辑辅助控件。

**Returns:** `void`

### `simulateMouseEvent`

**Signature:** `simulateMouseEvent () → {void}`

模拟一次鼠标事件，用于刷新交互状态。

**Returns:** `void`

### `startRefreshDrawCanvas`

**Signature:** `startRefreshDrawCanvas (interval) → {void}`

开始 / 停止刷新绘制画布。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `interval` | number | <optional> |

**Returns:** `void`

### `stopRefreshDrawCanvas`

**Signature:** `stopRefreshDrawCanvas () → {void}`

**Returns:** `void`

### `useGISInteractor`

**Signature:** `useGISInteractor (force) → {void}`

切换到 GIS 交互模式。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `force` | boolean | <optional> |

**Returns:** `void`

### `useHTInteractor`

**Signature:** `useHTInteractor (data, force) → {void}`

切换到 HT 交互模式。

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.Data](ht.Data.md) | <optional> |
| `force` | boolean | <optional> |

**Returns:** `void`
