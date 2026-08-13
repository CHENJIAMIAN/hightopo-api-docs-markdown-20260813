# ht.cesium.Map(graph3dView, options)

- URL: https://www.hightopo.com/guide/doc/ht.cesium.Map.html
- Version: v8.1.5
- Kind: api

## Members

### `backgroundColor`

**Signature:** `backgroundColor :string`

获取和设置地球背景颜色

### `baseMapLayer`

**Signature:** `baseMapLayer :any`

获取当前地图底图对象

### `cesiumPlugin`

**Signature:** `cesiumPlugin :any`

地图集成的 Cesium 扩展对象

### `cesiumScene`

**Signature:** `cesiumScene :any`

获取 Cesium Scene

### `cesiumViewer`

**Signature:** `cesiumViewer :any`

获取 Cesium Viewer

### `currentMap`

**Signature:** `currentMap :string`

获取当前的地图名称

### `dataModel`

**Signature:** `dataModel : ht.DataModel`

获取 DataModel

### `dm`

**Signature:** `dm : ht.DataModel`

获取 DataModel

### `earthBloom`

**Signature:** `earthBloom :boolean`

开启和关闭地球辉光

### `earthCameraLimit`

**Signature:** `earthCameraLimit :boolean`

开启和关闭地球操作相机限制

### `earthCameraLimitAngle`

**Signature:** `earthCameraLimitAngle :number`

获取和设置地球操作限制角度

### `earthClockTime`

**Signature:** `earthClockTime :string`

获取和设置地球时钟

### `earthDefaultCameraAnimation`

**Signature:** `earthDefaultCameraAnimation :Animation4Type`

获取和设置地球缺省相机动画过程参数

### `earthDefaultCameraOrientation`

**Signature:** `earthDefaultCameraOrientation :Orientation4Type`

获取和设置地球缺省相机方位

### `earthDepthTestAgainstTerrain`

**Signature:** `earthDepthTestAgainstTerrain :boolean`

开启和关闭地球地形深度检测

### `earthEffect`

**Signature:** `earthEffect :EarthEffect4Type`

获取和设置地球瓦片效果的信息

### `earthInitialCorrect`

**Signature:** `earthInitialCorrect :boolean`

开启和关闭地球初始化正北方向的纠正

### `earthLighting`

**Signature:** `earthLighting :boolean`

开启和关闭地球光照

### `earthVisible`

**Signature:** `earthVisible :boolean`

开启和关闭地球可视

### `earthVisibleDistance`

**Signature:** `earthVisibleDistance :number`

设置 HT 图元在地球上的可视距离

### `graph3dView`

**Signature:** `graph3dView : ht.graph3d.Graph3dView`

获取 Graph3dView

### `onlineMap`

**Signature:** `onlineMap :BaseMap4Type`

获取内置的在线地图类型名称

### `skyBox`

**Signature:** `skyBox :SkyBox4Type`

设置地球天空球（和地球背景颜色设置互斥）

### `terrainProvider`

**Signature:** `terrainProvider :any`

获取当前的地形图层

## Methods

### `add`

**Signature:** `add (data, callback) → {void}`

叠加数据到地图上

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.cesium.Point](ht.cesium.Point.md)
\|

[ht.cesium.Line](ht.cesium.Line.md)
\|

[ht.cesium.Polygon](ht.cesium.Polygon.md)
\|

[ht.cesium.Node](ht.cesium.Node.md)
\|

[ht.cesium.Points](ht.cesium.Points.md)
\|

[ht.cesium.Pipe](ht.cesium.Pipe.md)
\|

[ht.cesium.Wall](ht.cesium.Wall.md)
\|

[ht.cesium.Light](ht.cesium.Light.md)
\|

[ht.cesium.Scene](ht.cesium.Scene.md)
\|

[ht.cesium.Tiles](ht.cesium.Tiles.md)
\|

[ht.cesium.GeoJSON](ht.cesium.GeoJSON.md)
\|

[ht.cesium.ArcGIS](ht.cesium.ArcGIS.md)
\|

[ht.cesium.SuperMapLayer](ht.cesium.SuperMapLayer.md)
\|

[ht.cesium.Cloud](ht.cesium.Cloud.md)
\|

[ht.cesium.Heatmap](ht.cesium.Heatmap.md)
\|

[ht.cesium.Water](ht.cesium.Water.md)
\|

[ht.cesium.Radar](ht.cesium.Radar.md)
\|

[ht.cesium.TerrainClip](ht.cesium.TerrainClip.md)
\|

[ht.cesium.ClippingPlane](ht.cesium.ClippingPlane.md)
\|

[ht.cesium.MovingTrack](ht.cesium.MovingTrack.md)
\|

[ht.cesium.FloodAnalysis](ht.cesium.FloodAnalysis.md) |  |
| `callback` | function | <optional> |

**Returns:** `void`

### `addAnnotationLayer`

**Signature:** `addAnnotationLayer (annotationName, options) → {void}`

加载注记图层

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `annotationName` | string | 图层名称【TdtAnnotation 或 AAnnotation】 |
| `options` | any | 图层配置，一般包含授权 key |

**Returns:** `void`

### `addCameraInteractorListener`

**Signature:** `addCameraInteractorListener (listener) → {void}`

相机监听

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function | 监听函数 |

**Returns:** `void`

### `addCesium4HTDatasRecordById`

**Signature:** `addCesium4HTDatasRecordById (id, data) → {void}`

增加 cesium 元素的 HT 数据节点记录

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string | 唯一标识 |
| `data` | any | 数据节点 |

**Returns:** `void`

### `addCustomBaseMap`

**Signature:** `addCustomBaseMap (options, callback) → {void}`

新增自定义底图

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `options` | object |  |
| `callback` | function | <optional> |

**Returns:** `void`

### `addDataModelInteractorListener`

**Signature:** `addDataModelInteractorListener (listener) → {void}`

交互监听

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function | 监听函数 |

**Returns:** `void`

### `addGroundSkyBox`

**Signature:** `addGroundSkyBox (option) → {void}`

加载近景天空球

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `option` | SkyBox4Type | 天空球的配置 |

**Returns:** `void`

### `addSceneRain`

**Signature:** `addSceneRain () → {void}`

增加场景下雨

**Returns:** `void`

### `addSceneSnow`

**Signature:** `addSceneSnow () → {void}`

增加场景下雪

**Returns:** `void`

### `addTerrain`

**Signature:** `addTerrain (options, callback) → {void}`

加载地形

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `options` | Terrain4Type |  |
| `callback` | function | <optional> |

**Returns:** `void`

### `addToDOM`

**Signature:** `addToDOM (container) → {void}`

将地球追加到指定容器，缺省容器是 body

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `container` | string
\|

HTMLElement | <optional> |

**Returns:** `void`

### `clear`

**Signature:** `clear () → {void}`

清除地图上的数据

**Returns:** `void`

### `coordinate2World`

**Signature:** `coordinate2World (lng, lat, height, ellipsoid) → {any}`

将经纬度转换成世界坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `lng` | number |  |
| `lat` | number |  |
| `height` | number | <optional> |
| `ellipsoid` | any | <optional> |

**Returns:** `any`

### `createEarth`

**Signature:** `createEarth (callback, options) → {void}`

创建地球

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `callback` | function | <optional> |
| `options` | CesiumOptions4Type | <optional> |

**Returns:** `void`

### `deserialize`

**Signature:** `deserialize (json) → {void}`

反序列化地图数据

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `json` | any |  |

**Returns:** `void`

### `destroy`

**Signature:** `destroy () → {void}`

销毁地图实例对象

**Returns:** `void`

### `disableHTPostProcessing`

**Signature:** `disableHTPostProcessing () → {void}`

禁止 HT 的后处理效果

**Returns:** `void`

### `findCustomBaseMap`

**Signature:** `findCustomBaseMap (id) → {ImageryLayer}`

根据ID查找自定义底图

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | any |  |

**Returns:** `ImageryLayer`

### `flyTo`

**Signature:** `flyTo (options, callback, isFromCurrentView) → {void}`

飞行定位

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `options` | any |  |
| `callback` | function | <optional> |
| `isFromCurrentView` | boolean | <optional> |

**Returns:** `void`

### `flyToCoordinate`

**Signature:** `flyToCoordinate (options) → {void}`

根据经纬度范围飞行定位

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `options` | any | 经纬度和方位信息 |

**Returns:** `void`

### `flyToTarget`

**Signature:** `flyToTarget (target, options, callback) → {void}`

根据目标物的飞行定位

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `target` | [ht.cesium.Node](ht.cesium.Node.md)
\|

[ht.cesium.Wall](ht.cesium.Wall.md)
\|

[ht.cesium.Light](ht.cesium.Light.md)
\|

[ht.cesium.Scene](ht.cesium.Scene.md)
\|

[ht.cesium.Tiles](ht.cesium.Tiles.md)
\|

[ht.cesium.Water](ht.cesium.Water.md)
\|

[ht.cesium.Shape](ht.cesium.Shape.md)
\|

[ht.cesium.Polyline](ht.cesium.Polyline.md) |  |
| `options` | any | <optional> |
| `callback` | function | <optional> |

**Returns:** `void`

### `getClampHeightByLngLat`

**Signature:** `getClampHeightByLngLat (positions, callback) → {void}`

根据经纬度获取该位置的贴地高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `positions` | any |  |
| `callback` | function | <optional> |

**Returns:** `void`

### `getCurrentExtent`

**Signature:** `getCurrentExtent () → {CurrentExtent4Type}`

获取当前的视角范围

**Returns:** `CurrentExtent4Type`

### `getCurrentOrientation`

**Signature:** `getCurrentOrientation (isDegrees) → {CurrentOrientation4Type}`

当前方位信息获取（定位使用)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `isDegrees` | boolean | <optional> |

**Returns:** `CurrentOrientation4Type`

### `getDataById`

**Signature:** `getDataById (id) → {any}`

根据数据 uuid 获取数据节点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | any | 唯一标识 |

**Returns:** `any`

### `getHeightOnModel`

**Signature:** `getHeightOnModel (positions, callback, model) → {void}`

根据经纬度获取该位置模型上的贴地高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `positions` | Array.<Array.<number>> |  |
| `callback` | function | <optional> |
| `model` | any | <optional> |

**Returns:** `void`

### `getHeightOnTerrain`

**Signature:** `getHeightOnTerrain (positions, callback) → {void}`

根据经纬度获取该位置地形上的贴地高度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `positions` | Array.<Array.<number>> |  |
| `callback` | function | <optional> |

**Returns:** `void`

### `getImageryLayer4Level`

**Signature:** `getImageryLayer4Level (level) → {any}`

根据层级获取影像图层对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `level` | number | 层级 |

**Returns:** `any`

### `getLevel4ImageryLayer`

**Signature:** `getLevel4ImageryLayer (imageryLayer) → {number}`

根据影像图层对象获取对象的地图层级

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `imageryLayer` | any | 影像地图对象 |

**Returns:** `number`

### `getMapImage`

**Signature:** `getMapImage (type) → {string}`

获取当前地图截图数据 base64

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `type` | string | <optional> |

**Returns:** `string`

### `getOverviewMap`

**Signature:** `getOverviewMap () → { ht.cesium.OverviewMap }`

获取鹰眼图对象

**Returns:** `[ht.cesium.OverviewMap](ht.cesium.OverviewMap.md)`

### `getPositionHeight`

**Signature:** `getPositionHeight (position) → {number}`

根据经纬度获取该位置的贴地高度（粗略计算）

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `position` | Array.<number> | 经纬度位置[118.23,23.43] |

**Returns:** `number`

### `loadOfflineMap`

**Signature:** `loadOfflineMap (options) → {any}`

加载离线地图或以一张图片作为地图底图

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `options` | OfflineMap4Type | 配置 |

**Returns:** `any`

### `loadOnlineMap`

**Signature:** `loadOnlineMap (mapLayer) → {any}`

加载外部创建的地图底图

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `mapLayer` | any | 地图底图图层对象 |

**Returns:** `any`

### `mi`

**Signature:** `mi (listener) → {void}`

交互监听

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function | 监听函数 |

**Returns:** `void`

### `printMapImage`

**Signature:** `printMapImage (fileName, fileType) → {void}`

截屏下载当前地图

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `fileName` | string |  |
| `fileType` | string | <optional> |

**Returns:** `void`

### `removeAllCustomBaseMaps`

**Signature:** `removeAllCustomBaseMaps () → {void}`

删除所有自定义底图

**Returns:** `void`

### `removeAllLayer`

**Signature:** `removeAllLayer (includeBaseMap) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `includeBaseMap` | boolean | <optional> |

**Returns:** `void`

### `removeAnnotationLayer`

**Signature:** `removeAnnotationLayer () → {void}`

移除注记图层

**Returns:** `void`

### `removeCameraInteractorListener`

**Signature:** `removeCameraInteractorListener () → {void}`

移除相机监听函数

**Returns:** `void`

### `removeCesium4HTDatasRecordById`

**Signature:** `removeCesium4HTDatasRecordById (id) → {void}`

移除 cesium 元素的 HT 数据节点记录

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | string | 唯一标识 |

**Returns:** `void`

### `removeCustomBaseMap`

**Signature:** `removeCustomBaseMap (ids) → {void}`

删除指定自定义底图

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `ids` | Array.<string> | <optional> |

**Returns:** `void`

### `removeDataModelInteractorListener`

**Signature:** `removeDataModelInteractorListener (listener) → {void}`

移除交互监听函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function | 交互监听 |

**Returns:** `void`

### `removeGroundSkyBox`

**Signature:** `removeGroundSkyBox () → {void}`

移除近景天空球

**Returns:** `void`

### `removeLayer`

**Signature:** `removeLayer (levelOrLayer, isLevel) → {void}`

移除地图图层

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `levelOrLayer` | any |  |
| `isLevel` | boolean | <optional> |

**Returns:** `void`

### `removeSceneRain`

**Signature:** `removeSceneRain () → {void}`

移除下雨

**Returns:** `void`

### `removeSceneSnow`

**Signature:** `removeSceneSnow () → {void}`

移除下雪

**Returns:** `void`

### `removeTerrain`

**Signature:** `removeTerrain () → {void}`

移除地形

**Returns:** `void`

### `serialize`

**Signature:** `serialize () → {any}`

序列化地图数据

**Returns:** `any`

### `setBaseMap`

**Signature:** `setBaseMap (mapName, options) → {void}`

设置地图底图

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `mapName` | string | 地图底图名称 |
| `options` | any | 地图配置，部分地图底图需要 |

**Returns:** `void`

### `setBaseMapFilter`

**Signature:** `setBaseMapFilter (invert, color, mapLevel) → {void}`

设置底图滤镜

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `invert` | boolean |  |
| `color` | string
\|

Array.<number> |  |
| `mapLevel` | number | <optional> |

**Returns:** `void`

### `setCustomBaseMaps`

**Signature:** `setCustomBaseMaps (baseMapConfigs) → {void}`

设置自定义底图。

会清空之前的所有自定义底图

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `baseMapConfigs` | Array.<object> |  |

**Returns:** `void`

### `setDevicePixelRatio`

**Signature:** `setDevicePixelRatio (dbr, useBrowserRecommendedResolution) → {void}`

设置地球的分辨率

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `dbr` | number |  |
| `useBrowserRecommendedResolution` | boolean | <optional> |

**Returns:** `void`

### `setEarthRotation`

**Signature:** `setEarthRotation (isAutoRotation, angle) → {void}`

设置地球自动旋转

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `isAutoRotation` | boolean |  |
| `angle` | number | <optional> |

**Returns:** `void`

### `setHomeView`

**Signature:** `setHomeView (options, completeCallback) → {void}`

设置初始视图位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `options` | ViewOptions4Type | <optional> |
| `completeCallback` | function | <optional> |

**Returns:** `void`

### `setNSInteractionLimits`

**Signature:** `setNSInteractionLimits (isLimit) → {void}`

设置地球南北极的交互限制

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `isLimit` | boolean | <optional> |

**Returns:** `void`

### `setOverviewMap`

**Signature:** `setOverviewMap (overviewMap) → {void}`

设置鹰眼图

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `overviewMap` | [ht.cesium.OverviewMap](ht.cesium.OverviewMap.md) | 鹰眼图对象 |

**Returns:** `void`

### `setSceneBlackWhite`

**Signature:** `setSceneBlackWhite (isOpen, options) → {void}`

设置场景灰度化

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `isOpen` | boolean |  |
| `options` | PostProcessStage4Type | <optional> |

**Returns:** `void`

### `setSceneBloom`

**Signature:** `setSceneBloom (isOpen, options) → {void}`

设置场景的辉光

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `isOpen` | boolean |  |
| `options` | PostProcessStageComposite4Type | <optional> |

**Returns:** `void`

### `setSceneBlur`

**Signature:** `setSceneBlur (isOpen, options) → {void}`

场景模糊（高斯）

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `isOpen` | boolean |  |
| `options` | PostProcessStageComposite4Type | <optional> |

**Returns:** `void`

### `setSceneBrightness`

**Signature:** `setSceneBrightness (isOpen, options) → {void}`

场景亮度设置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `isOpen` | boolean |  |
| `options` | PostProcessStage4Type | <optional> |

**Returns:** `void`

### `setSceneDof`

**Signature:** `setSceneDof (isOpen, options) → {void}`

场景景深设置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `isOpen` | boolean |  |
| `options` | PostProcessStageComposite4Type | <optional> |

**Returns:** `void`

### `setSceneOutline`

**Signature:** `setSceneOutline (isOpen, options) → {void}`

设置场景物体的描边

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `isOpen` | boolean |  |
| `options` | PostProcessStageComposite4Type | <optional> |

**Returns:** `void`

### `setView`

**Signature:** `setView (options) → {void}`

根据经纬度或区间范围设置视图

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `options` | any | <optional> |

**Returns:** `void`

### `startRoamByPoint`

**Signature:** `startRoamByPoint (center, distance, pitchAngle, angleStep) → {void}`

开启定点漫游

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `center` | Array.<number> |  |
| `distance` | number | <optional> |
| `pitchAngle` | number | <optional> |
| `angleStep` | number | <optional> |

**Returns:** `void`

### `stopRoamByPoint`

**Signature:** `stopRoamByPoint () → {void}`

关闭定点漫游

**Returns:** `void`

### `syncCustomBaseMaps`

**Signature:** `syncCustomBaseMaps () → {void}`

根据 dm 中自定义底图的配置，同步这些底图到 Cesium

**Returns:** `void`

### `umi`

**Signature:** `umi (listener) → {void}`

移除交互监听

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function | 监听函数 |

**Returns:** `void`

### `world2Coordinate`

**Signature:** `world2Coordinate (x, y, z, ellipsoid) → {any}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number |  |
| `y` | number |  |
| `z` | number |  |
| `ellipsoid` | any | <optional> |

**Returns:** `any`

### `zoomIn`

**Signature:** `zoomIn (distance) → {void}`

放大

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `distance` | number | 放大距离 |

**Returns:** `void`

### `zoomOut`

**Signature:** `zoomOut (distance) → {void}`

缩小

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `distance` | number | 缩小距离 |

**Returns:** `void`
