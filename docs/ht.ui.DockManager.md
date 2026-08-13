# ht.ui.DockManager(viewGroup)

- URL: https://www.hightopo.com/guide/doc/ht.ui.DockManager.html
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

### `clearEmptyLayout`

**Signature:** `clearEmptyLayout () → {void}`

清除空的布局器

**Returns:** `void`

### `createDialog`

**Signature:** `createDialog (viewConfig, info) → {void}`

创建 Dialog

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `viewConfig` | [DockManagerViewConfig](global.md#DockManagerViewConfig) |  |
| `info` | any | <optional> |

**Returns:** `void`

### `createSplitLayout`

**Signature:** `createSplitLayout (viewConfig, info) → {void}`

创建 SplitLayout

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `viewConfig` | [DockManagerViewConfig](global.md#DockManagerViewConfig) |  |
| `info` | any | <optional> |

**Returns:** `void`

### `createTabLayout`

**Signature:** `createTabLayout (viewConfig) → {void}`

创建 TabLayout

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `viewConfig` | [DockManagerViewConfig](global.md#DockManagerViewConfig) |  |

**Returns:** `void`

### `drawFloatTip`

**Signature:** `drawFloatTip (floatG, width, height, status) → {void}`

绘制浮动拖拽提示

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `floatG` | CanvasRenderingContext2D | 绘制浮动拖拽提示的 canvas 画笔 |
| `width` | number | canvas 宽度 |
| `height` | number | canvas 高度交互状态 |
| `status` | string | 交互状态 normal/hover |

**Returns:** `void`

### `figureLayoutConfig`

**Signature:** `figureLayoutConfig () → {Array.< DockManagerViewConfig >}`

计算布局配置

**Returns:** `Array.<[DockManagerViewConfig](global.md#DockManagerViewConfig)>`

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

### `floatHitTest`

**Signature:** `floatHitTest (canvas, nativeEvent) → {boolean}`

判断交互位置是否在浮动拖拽提示上

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `canvas` | HTMLCanvasElement | 绘制浮动拖拽提示的 canvas |
| `nativeEvent` | MouseEvent
\|

TouchEvent | 交互事件信息 |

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

### `getCanvasG`

**Signature:** `getCanvasG (canvas, width, height) → {CanvasRenderingContext2D}`

获取绘制浮动拖拽提示的 canvas 画笔

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `canvas` | HTMLCanvasElement | 绘制浮动拖拽提示的 canvas |
| `width` | number | canvas 宽度 |
| `height` | number | canvas 高度 |

**Returns:** `CanvasRenderingContext2D`

### `getInsertLineColor`

**Signature:** `getInsertLineColor () → {string}`

获取拖拽插入线的颜色

**Returns:** `string`

### `getLayoutConfig`

**Signature:** `getLayoutConfig () → {Array.< DockManagerViewConfig >}`

获取布局配置

**Returns:** `Array.<[DockManagerViewConfig](global.md#DockManagerViewConfig)>`

### `getLayoutConfigJSON`

**Signature:** `getLayoutConfigJSON () → {string}`

获取布局配置

**Returns:** `string`

### `getMaskBackground`

**Signature:** `getMaskBackground () → {string}`

获取拖拽提示遮罩的背景颜色

**Returns:** `string`

### `getRootHitSize`

**Signature:** `getRootHitSize () → {number}`

获取拖拽到根容器时的点击范围

**Returns:** `number`

### `getRootMaskBackground`

**Signature:** `getRootMaskBackground () → {string}`

获取拖拽到根容器时提示遮罩的背景颜色

**Returns:** `string`

### `getViewGroup`

**Signature:** `getViewGroup () → { ht.ui.RelativeLayout }`

获取绑定的 RelativeLayout 布局器对象

**Returns:** `[ht.ui.RelativeLayout](ht.ui.RelativeLayout.md)`

### `hide`

**Signature:** `hide (id) → {void}`

隐藏面板

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string
\|

number
\|

[ht.ui.View](ht.ui.View.md) | 组件或组件 id |

**Returns:** `void`

### `invalidateLayoutConfig`

**Signature:** `invalidateLayoutConfig () → {void}`

更新布局配置

**Returns:** `void`

### `invalidateLayoutConfig1`

**Signature:** `invalidateLayoutConfig () → {void}`

无效当前布局配置，下次刷新时会重新构建

**Returns:** `void`

### `isInFloat`

**Signature:** `isInFloat (view) → { ht.ui.Dialog }`

判断是否处于浮动状态，是则获取到所在 Dialog

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `view` | [ht.ui.View](ht.ui.View.md) | 组件 |

**Returns:** `[ht.ui.Dialog](ht.ui.Dialog.md)`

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

### `setInsertLineColor`

**Signature:** `setInsertLineColor (color) → {void}`

设置拖拽插入线的颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色，如 '#ff0000' |

**Returns:** `void`

### `setLayoutConfig`

**Signature:** `setLayoutConfig (layoutConfig) → {void}`

设置布局配置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `layoutConfig` | Array.<[DockManagerViewConfig](global.md#DockManagerViewConfig)> | 布局配置 |

**Returns:** `void`

### `setLayoutConfigJSON`

**Signature:** `setLayoutConfigJSON (layoutConfigJSON) → {void}`

设置布局配置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `layoutConfigJSON` | string | 布局配置 |

**Returns:** `void`

### `setMaskBackground`

**Signature:** `setMaskBackground (color) → {void}`

设置拖拽提示遮罩的背景颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 背景颜色，如 '#ff0000' |

**Returns:** `void`

### `setRootHitSize`

**Signature:** `setRootHitSize (size) → {void}`

设置拖拽到根容器时的点击范围

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `size` | number | 点击范围 |

**Returns:** `void`

### `setRootMaskBackground`

**Signature:** `setRootMaskBackground (color) → {void}`

设置拖拽到根容器时提示遮罩的背景颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 背景颜色，如 '#ff0000' |

**Returns:** `void`

### `setViewGroup`

**Signature:** `setViewGroup (viewGroup) → {void}`

绑定 RelativeLayout 布局器并在此布局器上启用 dock 功能

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `viewGroup` | [ht.ui.RelativeLayout](ht.ui.RelativeLayout.md) |  |

**Returns:** `void`

### `show`

**Signature:** `show (id) → {void}`

显示面板

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string
\|

number
\|

[ht.ui.View](ht.ui.View.md) | 组件或组件 id |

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

### `validateLayout`

**Signature:** `validateLayout () → {void}`

重新布局

**Returns:** `void`
