# ht.Default

- URL: https://www.hightopo.com/guide/doc/ht.Default.html
- Version: v8.1.5
- Kind: api

## Overview

工具对象，包含HT默认的配置参数和一些工具函数

不要直接修改这个对象的属性值，如果需要改变HT的默认配置，需要通过全局的htconfig变量名指定，HT系统只在初始化时读取htconfig的配置信息，

因此htconfig必须在引入ht.js包之前初始化好，运行状态时修改htconfig变量不会再起作用，示例代码如下：

## Members

### `.accordionViewCollapseIcon`

**Signature:** `static accordionViewCollapseIcon :string`

折叠组件关闭状态图标

### `.accordionViewExpandIcon`

**Signature:** `static accordionViewExpandIcon :string`

折叠组件展开状态图标

### `.accordionViewLabelColor`

**Signature:** `static accordionViewLabelColor :string`

折叠组件文字颜色

### `.accordionViewLabelFont`

**Signature:** `static accordionViewLabelFont :string`

折叠组件文字字体

### `.accordionViewSelectBackground`

**Signature:** `static accordionViewSelectBackground :string`

折叠组件选中背景

### `.accordionViewSelectWidth`

**Signature:** `static accordionViewSelectWidth :number`

折叠组件选中宽度

### `.accordionViewSeparatorColor`

**Signature:** `static accordionViewSeparatorColor :string`

折叠组件分隔条颜色

### `.accordionViewTitleBackground`

**Signature:** `static accordionViewTitleBackground :string`

折叠组件抬头背景

### `.animDuration`

**Signature:** `static animDuration :number`

默认动画周期毫秒数

### `.animEasing`

**Signature:** `static animEasing :function`

默认动画效果函数

### `.autoHideScrollBar`

**Signature:** `static autoHideScrollBar :boolean`

决定组件的滚动条默认是否自动隐藏，true为自动显示和隐藏，false则需要滚动时一直显示不会自动隐藏

### `.autoMakeVisible`

**Signature:** `static autoMakeVisible :boolean`

决定Data元素被选中时，组件是否自动滚动到Data元素可见位置

### `.baseZIndex`

**Signature:** `static baseZIndex :number`

指定组件基准 CSS 的 ZIndex 值，改值仅在将 HT 与其他第三方组件混合使用时根据需要设置

### `.blockMinSize`

**Signature:** `static blockMinSize :number`

默认设置 block 组合大小的最小限制

### `.checkDoubleClickTarget`

**Signature:** `static checkDoubleClickTarget :boolean`

检测节点双击派发时，是否检测两次点击到的是相同目标

### `.clickDelay`

**Signature:** `static clickDelay :number`

单击延迟, onClick 事件之后，延迟时间内如果有再次点击就判定为双击

### `.compStack`

**Signature:** `static compStack :Array.<any>`

矢量组件 comp 嵌套堆栈，矢量组件 comp 可嵌套定义，通过改参数能得到当前嵌套层次信息

### `.crossOrigin`

**Signature:** `static crossOrigin :string`

图片请求的时候跨域标记，默认空字符串等同 anonymous

### `.dashPattern`

**Signature:** `static dashPattern :Array.<number>`

连线或多边形等图形的默认虚线样式

### `.debugTipBackground`

**Signature:** `static debugTipBackground :string`

默认 debugTip 背景颜色

### `.debugTipLabelColor`

**Signature:** `static debugTipLabelColor :string`

默认 debugTip 文字颜色

### `.debugTipLabelFont`

**Signature:** `static debugTipLabelFont :string`

默认 debugTip 字体

### `.devicePixelRatio`

**Signature:** `static devicePixelRatio :number`

设备像素比，HT 系统自动取至 window.devicePixelRatio，某些特性情况需要为 mobile 应用牺牲精度节省内存时可以强制设置为较小值

### `.disabledBackground`

**Signature:** `static disabledBackground :string`

组件无效时的背景色

### `.disabledOpacity`

**Signature:** `static disabledOpacity :number`

组件无效时的透明度

### `.doubleClickRange`

**Signature:** `static doubleClickRange :number`

默认双击的两次点击间隔范围

### `.doubleClickSpeed`

**Signature:** `static doubleClickSpeed :number`

默认两次双击之间的间隔时间

### `.doubleTouchRange`

**Signature:** `static doubleTouchRange :number`

默认触摸双击的两次点击间隔范围

### `.edgeGroupAgentFunc`

**Signature:** `static edgeGroupAgentFunc :function`

此函数返回连线组的代理连线，edges为List类型的Edge对象数组，默认返回edges.get(0)，可重载自定义规则

### `.encodeStringKey`

**Signature:** `static encodeStringKey :string`

编码字符串键

### `.eventListenerOptionsFalse`

**Signature:** `static eventListenerOptionsFalse :any`

事件监听选项为 false

### `.eventListenerOptionsTrue`

**Signature:** `static eventListenerOptionsTrue :any`

事件监听选项为 true

### `.graph3dEnvmapCapabilityRequire`

**Signature:** `static graph3dEnvmapCapabilityRequire :number`

Vector 最大的缓存时间

### `.graph3dMaxVectorCacheTime`

**Signature:** `static graph3dMaxVectorCacheTime :number`

Vector 最大的缓存时间

### `.graph3dViewAttributes`

**Signature:** `static graph3dViewAttributes :any`

Graph3dView组件初始化WebGL上下文参数，一般无需改动

### `.graph3dViewAxisXColor`

**Signature:** `static graph3dViewAxisXColor :string`

Graph3dView组件显示x轴线颜色

### `.graph3dViewAxisYColor`

**Signature:** `static graph3dViewAxisYColor :string`

Graph3dView组件显示y轴线颜色

### `.graph3dViewAxisZColor`

**Signature:** `static graph3dViewAxisZColor :string`

Graph3dView组件显示z轴线颜色

### `.graph3dViewBatchBlendDisabled`

**Signature:** `static graph3dViewBatchBlendDisabled :boolean`

批量染色是否禁用

### `.graph3dViewBatchBrightnessDisabled`

**Signature:** `static graph3dViewBatchBrightnessDisabled :boolean`

批量亮度是否启用

### `.graph3dViewBatchColorDisabled`

**Signature:** `static graph3dViewBatchColorDisabled :boolean`

批量颜色是否禁用

### `.graph3dViewBatchInstancedDisabled`

**Signature:** `static graph3dViewBatchInstancedDisabled :boolean`

是否禁用批量同质

### `.graph3dViewBlockSelectable`

**Signature:** `static graph3dViewBlockSelectable :boolean`

Graph3dView组件是否允许选中 block 组合

### `.graph3dViewCenter`

**Signature:** `static graph3dViewCenter :Array.<number>`

Graph3dView组件投影呈现时，眼睛最终锁定的目标中心位置

### `.graph3dViewCenterAxisVisible`

**Signature:** `static graph3dViewCenterAxisVisible :boolean`

Graph3dView组件屏幕中心点x|y|z三个轴线是否可见

### `.graph3dViewDataNumWarningLine`

**Signature:** `static graph3dViewDataNumWarningLine :number`

节点数量警告线，超过会有告警提示

### `.graph3dViewEditHelperDisabled`

**Signature:** `static graph3dViewEditHelperDisabled :boolean`

是否关闭 EditHelper

### `.graph3dViewEditSizeColor`

**Signature:** `static graph3dViewEditSizeColor :string`

Graph3dView组件在编辑状态图元拉伸标识颜色

### `.graph3dViewEnvmapType`

**Signature:** `static graph3dViewEnvmapType :string`

设置环境光模式，new / legacy 两种模式

### `.graph3dViewEye`

**Signature:** `static graph3dViewEye :Array.<number>`

Graph3dView组件投影呈现时，眼睛观察点所在位置

### `.graph3dViewFar`

**Signature:** `static graph3dViewFar :number`

Graph3dView组件投影呈现内容的最远距离，该值可根据场景最远范围进行调节设置

### `.graph3dViewFirstPersonMode`

**Signature:** `static graph3dViewFirstPersonMode :boolean`

Graph3dView组件是否为第一人称交互方式

### `.graph3dViewFlowBlendMode`

**Signature:** `static graph3dViewFlowBlendMode :string`

流光染色模式。模式有：叠加RGB(addRGB)；叠加RGBA(addRGBA)；覆盖A(overrideA)；覆盖RGB(overrideRGB)；覆盖RGBA(overrideRGBA)；相乘RGB(multiplyRGB)；相乘RGBA(multiplyRGBA) .

### `.graph3dViewFogColor`

**Signature:** `static graph3dViewFogColor :string`

雾颜色

### `.graph3dViewFogDensity`

**Signature:** `static graph3dViewFogDensity :number`

雾化强度，默认值为：0.0005

### `.graph3dViewFogDisabled`

**Signature:** `static graph3dViewFogDisabled :boolean`

是否关闭雾化效果

### `.graph3dViewFogFar`

**Signature:** `static graph3dViewFogFar :number`

代表从该距离之后物体完全看不清

### `.graph3dViewFogMode`

**Signature:** `static graph3dViewFogMode :string`

雾化模式，可设置为线性linear、标准exp2两种模式

### `.graph3dViewFogNear`

**Signature:** `static graph3dViewFogNear :number`

代表从该距离起物体开始受雾效果影响

### `.graph3dViewFovy`

**Signature:** `static graph3dViewFovy :number`

Graph3dView组件在透视投影方式下的y轴张角弧度（Field of view）

### `.graph3dViewGridColor`

**Signature:** `static graph3dViewGridColor :string`

Graph3dView组件显示xz面的网格线颜色

### `.graph3dViewGridGap`

**Signature:** `static graph3dViewGridGap :number`

Graph3dView组件显示xz面的网格行列间距

### `.graph3dViewGridSize`

**Signature:** `static graph3dViewGridSize :number`

Graph3dView组件显示xz面的网格行列数

### `.graph3dViewGridVisible`

**Signature:** `static graph3dViewGridVisible :boolean`

Graph3dView组件是否允许显示xz面网格

### `.graph3dViewHeadlightAmbientIntensity`

**Signature:** `static graph3dViewHeadlightAmbientIntensity :number`

头灯环境光比例，默认为0.7，即无论灯的角度，头灯都会贡献70%的环境光，剩下30%根据灯的角度决定强弱

### `.graph3dViewHeadlightColor`

**Signature:** `static graph3dViewHeadlightColor :Array.<number>`

头灯颜色

### `.graph3dViewHeadlightDirection`

**Signature:** `static graph3dViewHeadlightDirection :string|Array.<number>`

头灯方向，跟随相机: camera，跟随阴影方向：shadow，任意方向：某一个点例如[0, -1, 0]。

### `.graph3dViewHeadlightDisabled`

**Signature:** `static graph3dViewHeadlightDisabled :boolean`

是否关闭头灯效果

### `.graph3dViewHeadlightGroup`

**Signature:** `static graph3dViewHeadlightGroup :number`

头灯所在的灯光组, 默认是0

### `.graph3dViewHeadlightIntensity`

**Signature:** `static graph3dViewHeadlightIntensity :number`

头灯强度，默认为1，大于1增强，小于1减弱

### `.graph3dViewHeadlightRange`

**Signature:** `static graph3dViewHeadlightRange :number`

头灯影响范围，默认为

`0`

代表可照射到无穷远处，如果设置了值则光照射效果随物体远离光影而衰减

### `.graph3dViewHeadlightRatioForPhysicalMaterial`

**Signature:** `static graph3dViewHeadlightRatioForPhysicalMaterial :number`

头灯材质系数，默认值为 0.5

### `.graph3dViewIntersectReverseCull`

**Signature:** `static graph3dViewIntersectReverseCull :boolean`

是否剔除背面的拾取

### `.graph3dViewMouseRoamable`

**Signature:** `static graph3dViewMouseRoamable :boolean`

Graph3dView组件在第一人称交互方式时，鼠标是否能漫游

### `.graph3dViewMoveStep`

**Signature:** `static graph3dViewMoveStep :number`

Graph3dView组件键盘控制移动的步进

### `.graph3dViewNear`

**Signature:** `static graph3dViewNear :number`

Graph3dView组件投影呈现内容的最近距离，该值在可接受的范围内尽量设置较大值有利于呈现精度

### `.graph3dViewOpaqueSortable`

**Signature:** `static graph3dViewOpaqueSortable :boolean`

默认是否开启对不透明的物体也启用排序

### `.graph3dViewOriginAxisVisible`

**Signature:** `static graph3dViewOriginAxisVisible :boolean`

Graph3dView组件原点x|y|z三个轴线是否可见

### `.graph3dViewOrtho`

**Signature:** `static graph3dViewOrtho :boolean`

Graph3dView组件是否显示为正交投影方式

### `.graph3dViewOrthoWidth`

**Signature:** `static graph3dViewOrthoWidth :number`

Graph3dView组件正交投影方式下屏幕宽度内显示的逻辑宽度值

### `.graph3dViewPannable`

**Signature:** `static graph3dViewPannable :boolean`

Graph3dView组件是否允许按Shift键进行手抓图平移

### `.graph3dViewPickerResolution`

**Signature:** `static graph3dViewPickerResolution :number`

当前 Picker 的绘制精度

### `.graph3dViewRectSelectable`

**Signature:** `static graph3dViewRectSelectable :boolean`

Graph3dView组件是否允许框选

### `.graph3dViewRectSelectBackground`

**Signature:** `static graph3dViewRectSelectBackground :string`

Graph3dView组件框选背景

### `.graph3dViewResettable`

**Signature:** `static graph3dViewResettable :boolean`

Graph3dView组件是否允许按空格键复位，复位调用了Graph3dView#reset()函数，该函数会重置Graph3dView的eye|center|up三个参数

### `.graph3dViewRotatable`

**Signature:** `static graph3dViewRotatable :boolean`

Graph3dView组件是否允许进行旋转中心或方位操作

### `.graph3dViewRotateMaxPhi`

**Signature:** `static graph3dViewRotateMaxPhi :number`

Graph3dView组件最大旋转度数

### `.graph3dViewRotateMinPhi`

**Signature:** `static graph3dViewRotateMinPhi :number`

Graph3dView组件最小旋转度数

### `.graph3dViewRotateStep`

**Signature:** `static graph3dViewRotateStep :number`

Graph3dView组件键盘控制旋转的步进

### `.graph3dViewShadowBias`

**Signature:** `static graph3dViewShadowBias :number`

阴影 bias 偏移

### `.graph3dViewShadowColor`

**Signature:** `static graph3dViewShadowColor :string`

### `.graph3dViewShadowDegreeX`

**Signature:** `static graph3dViewShadowDegreeX :number`

阴影 X 轴角度

### `.graph3dViewShadowDegreeZ`

**Signature:** `static graph3dViewShadowDegreeZ :number`

阴影 Y 轴角度

### `.graph3dViewShadowDisabled`

**Signature:** `static graph3dViewShadowDisabled :boolean`

是否关闭阴影效果

### `.graph3dViewShadowIntensity`

**Signature:** `static graph3dViewShadowIntensity :number`

阴影强度

### `.graph3dViewShadowQuality`

**Signature:** `static graph3dViewShadowQuality :string`

阴影质量 low：低，medium：中，high：高，ultra：极高

### `.graph3dViewShadowRadius`

**Signature:** `static graph3dViewShadowRadius :number`

阴影柔化半径

### `.graph3dViewShadowType`

**Signature:** `static graph3dViewShadowType :string`

阴影柔化类型 none：无，hard：硬，软：soft

### `.Graph3dViewSnapProperties`

**Signature:** `static Graph3dViewSnapProperties :string`

### `.graph3dViewSortable`

**Signature:** `static graph3dViewSortable :boolean`

Graph3dView组件是否允许透明排序

### `.Graph3dViewStateBindings`

**Signature:** `static Graph3dViewStateBindings :any`

### `.graph3dViewTransmissionEnabled`

**Signature:** `static graph3dViewTransmissionEnabled :boolean`

是否允许透射材质

### `.graph3dViewUp`

**Signature:** `static graph3dViewUp :Array.<number>`

Graph3dView组件投影呈现时，摄像镜头垂直朝上方向

### `.graph3dViewUvClipEnabled`

**Signature:** `static graph3dViewUvClipEnabled :boolean`

是否开启 UV 裁切使能

### `.graph3dViewWalkable`

**Signature:** `static graph3dViewWalkable :boolean`

Graph3dView组件是否允许前进后退操作

### `.graph3dViewZoomable`

**Signature:** `static graph3dViewZoomable :boolean`

Graph3dView组件是否允许缩放

### `.graphViewAutoScrollZone`

**Signature:** `static graphViewAutoScrollZone :number`

GraphView组件中拖动图元到边缘时会自动滚动，该参数决定开始自动滚动的区域范围，设置为0或负数则代表关闭自动滚动功能

### `.graphViewEditPointBackground`

**Signature:** `static graphViewEditPointBackground :string`

GraphView组件编辑点背景颜色

### `.graphViewEditPointBorderColor`

**Signature:** `static graphViewEditPointBorderColor :string`

GraphView组件编辑点边框颜色

### `.graphViewEditPointSize`

**Signature:** `static graphViewEditPointSize :number`

GraphView组件编辑点大小

### `.graphViewPannable`

**Signature:** `static graphViewPannable :boolean`

决定GraphView组件是否允许手抓图操作

### `.graphViewRectSelectable`

**Signature:** `static graphViewRectSelectable :boolean`

决定GraphView组件是否允许按Ctrl键进行框选操作

### `.graphViewRectSelectBackground`

**Signature:** `static graphViewRectSelectBackground :string`

GraphView组件框选背景颜色

### `.graphViewRectSelectBorderColor`

**Signature:** `static graphViewRectSelectBorderColor :string`

GraphView组件框选边框颜色

### `.graphViewResettable`

**Signature:** `static graphViewResettable :boolean`

决定GraphView组件按空格键是否允许复位，复位调用了GraphView#reset()函数，该函数默认会调用setZoom(1)和setTranslate(0, 0)

### `.graphViewScrollBarVisible`

**Signature:** `static graphViewScrollBarVisible :boolean`

决定GraphView组件是否显示滚动条

### `.graphViewZoomable`

**Signature:** `static graphViewZoomable :boolean`

GraphView组件是否允许缩放

### `.handleImageLoaded`

**Signature:** `static handleImageLoaded :function`

图片在加载之后的回调函数

### `.handleModelLoaded`

**Signature:** `static handleModelLoaded :function`

模型在加载之后的回调函数

### `.handleUnfoundImage`

**Signature:** `static handleUnfoundImage :function`

无法加载图片资源时会调用该函数，默认返回空，可自定义返回一个默认的图片

### `.handleUnfoundModel`

**Signature:** `static handleUnfoundModel :function`

无法加载模型资源时会调用该函数，默认为空，可自定义返回一个默认的模型

### `.hitMaxArea`

**Signature:** `static hitMaxArea :number`

进行框选判断时为了避免内存占用过大，HT会根据最大面积限制进行缩放判断，该参数一般无需改动

### `.hoverDelay`

**Signature:** `static hoverDelay :number`

悬停延迟，默认 600

### `.imageCacheSizeCap`

**Signature:** `static imageCacheSizeCap :number`

限制同一个图标最大允许缓存的像素点的数量，超过该数量则图标退化成不可缓存并给出控制台 error 提示，默认 250M 像素点

### `.imageCacheThreshold`

**Signature:** `static imageCacheThreshold :number`

图像缓存阈值

### `.imageGradient`

**Signature:** `static imageGradient :string`

默认图片的渐进色类型

### `.isTouchable`

**Signature:** `static isTouchable :boolean`

判断是否为触屏可 Touch 方式交互，HT系统一般会自动判断，对于极少数HT无法正确识别的系统下，可以通过配置强制指定

### `.labelColor`

**Signature:** `static labelColor :string`

默认文字颜色

### `.labelFont`

**Signature:** `static labelFont :string`

默认文字字体

### `.labelSelectColor`

**Signature:** `static labelSelectColor :string`

选中状态下文字颜色

### `.lineCap`

**Signature:** `static lineCap :string`

线条末端线帽的样式，可选值为butt|round|square

### `.lineJoin`

**Signature:** `static lineJoin :string`

当两条线交汇时创建边角的类型，可选参数为：bevel|round|miter

### `.listViewLabelColor`

**Signature:** `static listViewLabelColor :string`

列表组件文字颜色

### `.listViewLabelFont`

**Signature:** `static listViewLabelFont :string`

列表组件文字字体

### `.listViewLabelSelectColor`

**Signature:** `static listViewLabelSelectColor :string`

列表组件文字选中颜色

### `.listViewRowLineColor`

**Signature:** `static listViewRowLineColor :string`

列表组件行线颜色

### `.listViewRowLineVisible`

**Signature:** `static listViewRowLineVisible :boolean`

列表组件行线是否可见

### `.listViewSelectBackground`

**Signature:** `static listViewSelectBackground :string`

列表组件选中背景色

### `.mockTouch`

**Signature:** `static mockTouch :boolean`

是否开启 Touch 支持，默认为开启状态

### `.numberDigits`

**Signature:** `static numberDigits :number`

number 序列化时，数值类型数据的最大精度值，默认是 5

### `.numberListener`

**Signature:** `static numberListener :function`

数字类型监听器，该监听器将使得input文本输入框只允许输入数学相关字符

### `.paletteContentBackground`

**Signature:** `static paletteContentBackground :string`

指定调色板内容区域的背景色

### `.paletteContentLabelColor`

**Signature:** `static paletteContentLabelColor :string`

指定调色板内容区域的文字颜色

### `.paletteContentLabelFont`

**Signature:** `static paletteContentLabelFont :string`

指定调色板内容区域的文字字

### `.paletteItemHoverBorderColor`

**Signature:** `static paletteItemHoverBorderColor :string`

指定鼠标划过按钮元素时的边框颜色，默认为Color.highlight

### `.paletteItemSelectBackground`

**Signature:** `static paletteItemSelectBackground :string`

指定被选中的按钮元素的背景色，默认为Color.highlight

### `.paletteSeparatorColor`

**Signature:** `static paletteSeparatorColor :string`

指定标题栏分割线的颜色，默认为undefined

### `.paletteSeparatorWidth`

**Signature:** `static paletteSeparatorWidth :number`

指定标题栏分割线的宽度，默认为1

### `.paletteTitleBackground`

**Signature:** `static paletteTitleBackground :string`

指定调色板标题栏的背景色，默认为Color.titleBackground

### `.paletteTitleHeight`

**Signature:** `static paletteTitleHeight :number`

指定调色板标题栏的高度，默认为Default.widgetTitleHeight

### `.paletteTitleHoverBackground`

**Signature:** `static paletteTitleHoverBackground :string`

指定鼠标划过调色板标题栏时的背景色，默认为Color.titleBackground

### `.paletteTitleLabelColor`

**Signature:** `static paletteTitleLabelColor :string`

指定调色板标题栏的文字颜色，默认为Default.labelSelectColor

### `.paletteTitleLabelFont`

**Signature:** `static paletteTitleLabelFont :string`

指定调色板标题栏的文字字体，默认为Default.labelFont

### `.pinchZoomIncrement`

**Signature:** `static pinchZoomIncrement :number`

默认双指触屏Touch方式缩放步进

### `.pinchZoomThreshold`

**Signature:** `static pinchZoomThreshold :number`

默认双指触屏Touch方式缩放阈值

### `.propertyViewBackground`

**Signature:** `static propertyViewBackground :string`

属性组件背景

### `.propertyViewCollapseIcon`

**Signature:** `static propertyViewCollapseIcon :string`

属性组件合并图标

### `.propertyViewColumnLineColor`

**Signature:** `static propertyViewColumnLineColor :string`

属性组件列线颜色

### `.propertyViewColumnLineVisible`

**Signature:** `static propertyViewColumnLineVisible :boolean`

属性组件列线是否可见

### `.propertyViewExpandIcon`

**Signature:** `static propertyViewExpandIcon :string`

属性组件展开图标

### `.propertyViewLabelColor`

**Signature:** `static propertyViewLabelColor :string`

属性组件文字颜色

### `.propertyViewLabelFont`

**Signature:** `static propertyViewLabelFont :string`

属性组件文字字体

### `.propertyViewLabelSelectColor`

**Signature:** `static propertyViewLabelSelectColor :string`

属性组件文字选中颜色

### `.propertyViewRowLineColor`

**Signature:** `static propertyViewRowLineColor :string`

属性组件行线颜色

### `.propertyViewRowLineVisible`

**Signature:** `static propertyViewRowLineVisible :boolean`

属性组件行线是否可见

### `.propertyViewSelectBackground`

**Signature:** `static propertyViewSelectBackground :string`

属性组件选中背景色

### `.reinvalidateCount`

**Signature:** `static reinvalidateCount :number`

组件初次加载时界面宽高值可能会为0，HT会自动尝试等待下次延迟刷新，该参数指定尝试次数，一般无需改动

### `.scrollBarColor`

**Signature:** `static scrollBarColor :string`

滚动条默认颜色

### `.scrollBarInteractiveSize`

**Signature:** `static scrollBarInteractiveSize :number`

滚动条起作用区域默认大小

### `.scrollBarMinLength`

**Signature:** `static scrollBarMinLength :number`

滚动条默认最小长度

### `.scrollBarSize`

**Signature:** `static scrollBarSize :number`

滚动条默认宽度

### `.scrollBarTimeout`

**Signature:** `static scrollBarTimeout :number`

滚动条默认的隐藏间隔毫秒数

### `.scrollZoomIncrement`

**Signature:** `static scrollZoomIncrement :number`

默认滚轮缩放步进

### `.segmentResolution`

**Signature:** `static segmentResolution :number`

默认曲线分段微分数

### `.setFocusUseCapture`

**Signature:** `static setFocusUseCapture :boolean`

用于控制交互器在捕获阶段还是冒泡阶段执行 setFocus

### `.shapeResolution`

**Signature:** `static shapeResolution :number`

默认模型分段微分数

### `.shapeSide`

**Signature:** `static shapeSide :number`

默认模型边数

### `.sortFunc`

**Signature:** `static sortFunc :function`

默认排序函数

### `.splitViewDividerBackground`

**Signature:** `static splitViewDividerBackground :string`

分割组件分隔条背景

### `.splitViewDividerSize`

**Signature:** `static splitViewDividerSize :number`

分割组件分隔条宽度

### `.splitViewDragOpacity`

**Signature:** `static splitViewDragOpacity :number`

分割组件分隔条拖拽过程透明度

### `.splitViewToggleIcon`

**Signature:** `static splitViewToggleIcon :string`

分割组件展开合并图标

### `.tableHeaderBackground`

**Signature:** `static tableHeaderBackground :string`

表头组件背景

### `.tableHeaderColumnLineColor`

**Signature:** `static tableHeaderColumnLineColor :string`

表头组件列线颜色

### `.tableHeaderColumnLineVisible`

**Signature:** `static tableHeaderColumnLineVisible :boolean`

表头组件列线是否可见

### `.tableHeaderInsertColor`

**Signature:** `static tableHeaderInsertColor :string`

表头组件插入状态颜色

### `.tableHeaderLabelColor`

**Signature:** `static tableHeaderLabelColor :string`

表头组件文字颜色

### `.tableHeaderLabelFont`

**Signature:** `static tableHeaderLabelFont :string`

表头组件文字字体

### `.tableHeaderMoveBackground`

**Signature:** `static tableHeaderMoveBackground :string`

表头组件移动状态背景

### `.tableHeaderSortAscIcon`

**Signature:** `static tableHeaderSortAscIcon :string`

表头组件升序图标

### `.tableHeaderSortDescIcon`

**Signature:** `static tableHeaderSortDescIcon :string`

表头组件降序图标

### `.tableViewColumnLineColor`

**Signature:** `static tableViewColumnLineColor :string`

表格组件列线颜色

### `.tableViewColumnLineVisible`

**Signature:** `static tableViewColumnLineVisible :boolean`

表格组件列线是否可见

### `.tableViewLabelColor`

**Signature:** `static tableViewLabelColor :string`

表格组件文字颜色

### `.tableViewLabelFont`

**Signature:** `static tableViewLabelFont :string`

表格组件文字字体

### `.tableViewLabelSelectColor`

**Signature:** `static tableViewLabelSelectColor :string`

表格组件文字选中颜色

### `.tableViewRowLineColor`

**Signature:** `static tableViewRowLineColor :string`

表格组件行线颜色

### `.tableViewRowLineVisible`

**Signature:** `static tableViewRowLineVisible :boolean`

表格组件行线是否可见

### `.tableViewSelectBackground`

**Signature:** `static tableViewSelectBackground :string`

表格组件选中背景色

### `.tabViewInsertColor`

**Signature:** `static tabViewInsertColor :string`

页签组件插入状态颜色

### `.tabViewLabelColor`

**Signature:** `static tabViewLabelColor :string`

页签组件文字颜色

### `.tabViewLabelFont`

**Signature:** `static tabViewLabelFont :string`

页签组件文字字体

### `.tabViewMoveBackground`

**Signature:** `static tabViewMoveBackground :string`

页签组件移动状态背景

### `.tabViewSelectBackground`

**Signature:** `static tabViewSelectBackground :string`

页签组件选中背景

### `.tabViewSelectWidth`

**Signature:** `static tabViewSelectWidth :number`

页签组件选中宽度

### `.tabViewTabBackground`

**Signature:** `static tabViewTabBackground :string`

页签组件背景

### `.tabViewTabGap`

**Signature:** `static tabViewTabGap :number`

页签组件间距

### `.textExtraWidth`

**Signature:** `static textExtraWidth :number`

默认文本节点 ht.Text 额外宽度

### `.toolbarBackground`

**Signature:** `static toolbarBackground :string`

工具条组件背景

### `.toolbarItemGap`

**Signature:** `static toolbarItemGap :number`

工具条组件Item的间距

### `.toolbarLabelColor`

**Signature:** `static toolbarLabelColor :string`

工具条组件文字颜色

### `.toolbarLabelFont`

**Signature:** `static toolbarLabelFont :string`

工具条组件文字字体

### `.toolbarLabelSelectColor`

**Signature:** `static toolbarLabelSelectColor :string`

工具条组件文字选中颜色

### `.toolbarSelectBackground`

**Signature:** `static toolbarSelectBackground :string`

工具条组件选中背景色

### `.toolbarSeparatorColor`

**Signature:** `static toolbarSeparatorColor :string`

工具条组件的分隔条颜色

### `.toolTipBackground`

**Signature:** `static toolTipBackground :string`

ToolTip的背景颜色

### `.toolTipBorderRadius`

**Signature:** `static toolTipBorderRadius :string`

ToolTip的边框弧度

### `.toolTipContinual`

**Signature:** `static toolTipContinual :boolean`

组件的ToolTip显示的情况下，如果鼠标移动到新的位置时，ToolTip是否实时持续跟进

### `.toolTipDelay`

**Signature:** `static toolTipDelay :number`

组件的ToolTip显示的延迟间隔

### `.toolTipLabelColor`

**Signature:** `static toolTipLabelColor :string`

ToolTip的文字颜色

### `.toolTipLabelFont`

**Signature:** `static toolTipLabelFont :string`

ToolTip的文字字体

### `.toolTipShadowColor`

**Signature:** `static toolTipShadowColor :string`

ToolTip的阴影颜色

### `.touchMoveThreshold`

**Signature:** `static touchMoveThreshold :number`

默认触摸移动阈值

### `.treeTableViewCollapseIcon`

**Signature:** `static treeTableViewCollapseIcon :string`

树表格组件关闭状态图标

### `.treeTableViewColumnLineColor`

**Signature:** `static treeTableViewColumnLineColor :string`

树表格组件列线颜色

### `.treeTableViewColumnLineVisible`

**Signature:** `static treeTableViewColumnLineVisible :boolean`

树表格组件列线是否可见

### `.treeTableViewExpandIcon`

**Signature:** `static treeTableViewExpandIcon :string`

树表格组件展开状态图标

### `.treeTableViewLabelColor`

**Signature:** `static treeTableViewLabelColor :string`

树表组件文字颜色

### `.treeTableViewLabelFont`

**Signature:** `static treeTableViewLabelFont :string`

树表组件文字字体

### `.treeTableViewLabelSelectColor`

**Signature:** `static treeTableViewLabelSelectColor :string`

树表组件文字选中颜色

### `.treeTableViewRowLineColor`

**Signature:** `static treeTableViewRowLineColor :string`

树表格组件行线颜色

### `.treeTableViewRowLineVisible`

**Signature:** `static treeTableViewRowLineVisible :boolean`

树表格组件行线是否可见

### `.treeTableViewSelectBackground`

**Signature:** `static treeTableViewSelectBackground :string`

树表组件选中背景色

### `.treeViewCollapseIcon`

**Signature:** `static treeViewCollapseIcon :string`

树组件关闭状态图标

### `.treeViewExpandIcon`

**Signature:** `static treeViewExpandIcon :string`

树组件展开状态图标

### `.treeViewLabelColor`

**Signature:** `static treeViewLabelColor :string`

树组件文字颜色

### `.treeViewLabelFont`

**Signature:** `static treeViewLabelFont :string`

树组件文字字体

### `.treeViewLabelSelectColor`

**Signature:** `static treeViewLabelSelectColor :string`

树组件文字选中颜色

### `.treeViewRowLineColor`

**Signature:** `static treeViewRowLineColor :string`

树组件行线颜色

### `.treeViewRowLineVisible`

**Signature:** `static treeViewRowLineVisible :boolean`

树组件行线是否可见

### `.treeViewSelectBackground`

**Signature:** `static treeViewSelectBackground :string`

树组件选中背景色

### `.widgetHeaderHeight`

**Signature:** `static widgetHeaderHeight :number`

通用组件抬头高度，例如TabView，TableHeader和Toolbar等的头部高度

### `.widgetIndent`

**Signature:** `static widgetIndent :number`

通用组件缩进，例如树组件每一层的缩进

### `.widgetRowHeight`

**Signature:** `static widgetRowHeight :number`

通用组件行高，例如表格每行行高

### `.widgetTitleHeight`

**Signature:** `static widgetTitleHeight :number`

AccordionView和TabView等组件的Title默认高度

### `.zoomIncrement`

**Signature:** `static zoomIncrement :number`

默认缩放步进

### `.zoomMax`

**Signature:** `static zoomMax :number`

默认最大缩放倍数

### `.zoomMin`

**Signature:** `static zoomMin :number`

默认最小缩放倍数

## Methods

### `.addFontFace`

**Signature:** `static addFontFace (name, fontList, callback, remove) → {void}`

添加附加字体

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `fontList` | Array.<string> |  |
| `callback` | function | <optional> |
| `remove` | boolean | <optional> |

**Returns:** `void`

### `.addMethod`

**Signature:** `static addMethod (clazz, o, keepExist) → {any}`

向类中添加方法或属性值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `clazz` | any |  |
| `o` | any |  |
| `keepExist` | boolean | <optional> |

**Returns:** `any`

### `.addViewCreatedListener`

**Signature:** `static addViewCreatedListener (listener) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |

**Returns:** `void`

### `.alert`

**Signature:** `static alert (content, title, buttons, contentIcon, contentInput, fixedWidth) → { ht.ui.Alert }`

创建并显示 Alert

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `content` | any | <optional> |
| `title` | string | <optional> |
| `buttons` | Array.<any> | <optional> |
| `contentIcon` | any | <optional> |
| `contentInput` | [ht.ui.TextField](ht.ui.TextField.md)
\|

[ht.ui.MultiSelect](ht.ui.MultiSelect.md) | <optional> |
| `fixedWidth` | number | <optional> |

**Returns:** `[ht.ui.Alert](ht.ui.Alert.md)`

### `.animate`

**Signature:** `static animate (DOM) → { Animate }`

创建动画

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `DOM` | string
\|

HTMLDivElement | 可以是 css 选择器，也可以是 DOM 元素 |

**Returns:** `[Animate](global.md#Animate)`

### `.appendChild`

**Signature:** `static appendChild (parent, div, position) → {void}`

在父节点中追加子节点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `parent` | HTMLElement |  |
| `div` | HTMLElement |  |
| `position` | boolean | <optional> |

**Returns:** `void`

### `.appendToScreen`

**Signature:** `static appendToScreen (view) → {void}`

将指定视图对象或 dom 加入到 body 下，如果全屏时，则加入到全屏节点下

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `view` | any |  |

**Returns:** `void`

### `.beforeLoadURL`

**Signature:** `static beforeLoadURL (url) → {string}`

加载资源地址之前会调用，在这个方法里回去调用 ht.Default.convertURL 去处理 url 地址

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `url` | string | 资源地址 |

**Returns:** `string`

### `.brighter`

**Signature:** `static brighter (color, factor) → {string}`

返回比color更亮的颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |
| `factor` | number | <optional> |

**Returns:** `string`

### `.calculateClosestPoint`

**Signature:** `static calculateClosestPoint (points, segments, point) → {any}`

获取离 point 最近的点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `points` | [ht.List](ht.List.md) | 点集合 |
| `segments` | [ht.List](ht.List.md) | 线段类型集合 |
| `point` | object | 格式 {x: 72.5, y: 145} |

**Returns:** `any`

### `.calculateClosestPointOnLine`

**Signature:** `static calculateClosestPointOnLine (p1, p2, p) → {any}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `p1` | object |  |
| `p2` | object |  |
| `p` | object |  |

**Returns:** `any`

### `.calculateLength`

**Signature:** `static calculateLength (points, segments) → {number}`

计算长度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `points` | [ht.List](ht.List.md) | 点集合 |
| `segments` | [ht.List](ht.List.md) | 线段类型集合 |

**Returns:** `number`

### `.calculatePointLength`

**Signature:** `static calculatePointLength (points, segments, point, tolerance) → {number}`

获取点所在长度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `points` | [ht.List](ht.List.md) |  |
| `segments` | [ht.List](ht.List.md) |  |
| `point` | object |  |
| `tolerance` | number | <optional> |

**Returns:** `number`

### `.calculatePolylinePoints`

**Signature:** `static calculatePolylinePoints (node) → {Array.< ht.Math.Vector3 >}`

获取 ht.Polyline 节点（管道）在偏移旋转后 points 的绝对世界坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `node` | [ht.Node](ht.Node.md) |  |

**Returns:** `Array.<[ht.Math.Vector3](ht.Math.Vector3.md)>`

### `.calculateShapePoints`

**Signature:** `static calculateShapePoints (node) → {Array.< ht.Math.Vector3 >}`

获取 ht.Shape 节点（地板，墙面）在偏移旋转后 points 的绝对世界坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `node` | [ht.Node](ht.Node.md) |  |

**Returns:** `Array.<[ht.Math.Vector3](ht.Math.Vector3.md)>`

### `.callLater`

**Signature:** `static callLater (func, scope, args, delay) → {any}`

获取全局下一个id编号

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `func` | function |  |
| `scope` | any | <optional> |
| `args` | Array.<any> | <optional> |
| `delay` | number | <optional> |

**Returns:** `any`

### `.cancelLater`

**Signature:** `static cancelLater (id, timeout) → {void}`

清除动画 clearTimeout 或者 cancelAnimationFrame

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `id` | number |  |
| `timeout` | boolean | <optional> |

**Returns:** `void`

### `.checkLoadingImage`

**Signature:** `static checkLoadingImage (view) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `view` | any |  |

**Returns:** `void`

### `.clearFontFace`

**Signature:** `static clearFontFace () → {void}`

清空所有附加字体

**Returns:** `void`

### `.clone`

**Signature:** `static clone (obj) → {T}`

传入一个对象参数，以浅拷贝的方式返回一个新的复制对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `obj` | T | 要复制的对象 |

**Returns:** `T`

### `.compContextRestore`

**Signature:** `static compContextRestore (g) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D |  |

**Returns:** `void`

### `.compContextRotate`

**Signature:** `static compContextRotate (g, angle) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D |  |
| `angle` | number |  |

**Returns:** `void`

### `.compContextSave`

**Signature:** `static compContextSave (g) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D |  |

**Returns:** `void`

### `.compContextScale`

**Signature:** `static compContextScale (g, sx, sy) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D |  |
| `sx` | number |  |
| `sy` | number |  |

**Returns:** `void`

### `.compContextTransform`

**Signature:** `static compContextTransform (g, a, b, c, d, tx, ty) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D |  |
| `a` | number |  |
| `b` | number |  |
| `c` | number |  |
| `d` | number |  |
| `tx` | number |  |
| `ty` | number |  |

**Returns:** `void`

### `.compContextTranslate`

**Signature:** `static compContextTranslate (g, tx, ty) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D |  |
| `tx` | number |  |
| `ty` | number |  |

**Returns:** `void`

### `.containedInView`

**Signature:** `static containedInView (event, view) → {boolean}`

判断交互事件所处位置是否在View组件之上，一般用于Drog And Drop的拖拽操作判断

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | Event | 事件对象 |
| `view` | HTMLElement
\|

Object | 视图对象 |

**Returns:** `boolean`

### `.containsPoint`

**Signature:** `static containsPoint (rect, point) → {boolean}`

判断point是否包含在rect的矩形区域里

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `rect` | [Rect](global.md#Rect) | 矩形 |
| `point` | [Point](global.md#Point) | 点 |

**Returns:** `boolean`

### `.containsRect`

**Signature:** `static containsRect (rect1, rect2) → {boolean}`

判断矩形区域rect1是否包含矩形区域rect2

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `rect1` | [Rect](global.md#Rect) | 矩形1 |
| `rect2` | [Rect](global.md#Rect) | 矩形2 |

**Returns:** `boolean`

### `.convertColor`

**Signature:** `static convertColor (color, info) → {string}`

全局颜色转换函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |
| `info` | Object |  |

**Returns:** `string`

### `.convertImageSrc`

**Signature:** `static convertImageSrc (url, cb) → {void}`

自定义图片加载，请求图片资源的时候，需要加请求头等可以重载该方法

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `url` | string | 图片地址 |
| `cb` | function |  |

**Returns:** `void`

### `.convertURL`

**Signature:** `static convertURL (url) → {string|Object}`

转换路径

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `url` | string | 路径 |

**Returns:** `string`

### `.createBoxModel`

**Signature:** `static createBoxModel () → {any}`

构建六面体模型，该模型的六个面显示的颜色和贴图都将一样

**Returns:** `any`

### `.createCanvas`

**Signature:** `static createCanvas (parent, pointerEvents) → {HTMLCanvasElement}`

创建一个 Canvas 的 DOM对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `parent` | HTMLElement | <optional> |
| `pointerEvents` | boolean | <optional> |

**Returns:** `HTMLCanvasElement`

### `.createConeModel`

**Signature:** `static createConeModel (side, sideFrom, sideTo, from, to, bottom) → {any}`

构建圆锥体模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `side` | number | 总边数 |
| `sideFrom` | number | 起始边索引 |
| `sideTo` | number | 结束边索引 |
| `from` | number
\|

boolean | 是否有起始面 |
| `to` | number
\|

boolean | 是否有结束面 |
| `bottom` | number
\|

boolean | 是否有底部 |

**Returns:** `any`

### `.createCylinderModel`

**Signature:** `static createCylinderModel (side, sideFrom, sideTo, from, to, top, bottom) → {any}`

构建圆柱体模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `side` | number | 总边数 |
| `sideFrom` | number | 起始边索引 |
| `sideTo` | number
\|

boolean | 结束边索引 |
| `from` | number
\|

boolean | 是否有起始面 |
| `to` | number
\|

boolean | 是否有结束面 |
| `top` | number
\|

boolean | 是否有顶部 |
| `bottom` | number
\|

boolean | 是否有底部 |

**Returns:** `any`

### `.createDisabledDiv`

**Signature:** `static createDisabledDiv (image, bubbles) → {HTMLDivElement}`

创建一个灰色背景 Div

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `image` | URL | <optional> |
| `bubbles` | boolean | <optional> |

**Returns:** `HTMLDivElement`

### `.createDiv`

**Signature:** `static createDiv (hidden, parent) → {HTMLDivElement}`

创建一个 div

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `hidden` | boolean | <optional> |
| `parent` | HTMLElement | <optional> |

**Returns:** `HTMLDivElement`

### `.createEasing`

**Signature:** `static createEasing (easing) → {Object}`

根据字符串创建 easing 函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `easing` | string |  |

**Returns:** `Object`

### `.createEasingFunc`

**Signature:** `static createEasingFunc (easing) → { EasingFunc }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `easing` | string |  |

**Returns:** `[EasingFunc](global.md#EasingFunc)`

### `.createElement`

**Signature:** `static createElement (tagName, borderColor, font, value) → {Element}`

创建DOM对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `tagName` | string |  |
| `borderColor` | string | <optional> |
| `font` | string | <optional> |
| `value` | string | <optional> |

**Returns:** `Element`

### `.createExtrusionModel`

**Signature:** `static createExtrusionModel (array, segments, top, bottom, resolution, repeatUVLength, tall, elevation) → {any}`

根据xz平面多边形，挤压形成3D模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `array` | Array.<number> |  |
| `segments` | Array.<number> |  |
| `top` | boolean |  |
| `bottom` | boolean |  |
| `resolution` | number |  |
| `repeatUVLength` | number | <optional> |
| `tall` | number | <optional> |
| `elevation` | number | <optional> |

**Returns:** `any`

### `.createFrameModel`

**Signature:** `static createFrameModel (dx, dy, dz, params) → {any}`

构建框架体模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `dx` | number | x轴框厚度，默认值为0.07 |
| `dy` | number | y轴框厚度，默认值为0.07 |
| `dz` | number | z轴框厚度，默认值为0.07 |
| `params` | [FrameParams](global.md#FrameParams) | 为JSON结构对象参数 |

**Returns:** `any`

### `.createGradient`

**Signature:** `static createGradient (g, type, background, gradientColor, x, y, w, h) → {CanvasGradient}`

在指定区域，创建一个渐进色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `type` | string | 渐进类型，可取值：'linear.southwest','linear.southeast','linear.northwest','linear.northeast', 'linear.north','linear.south','linear.west','linear.east', 'radial.center','radial.southwest','radial.southeast','radial.northwest','radial.northeast', 'radial.north','radial.south','radial.west','radial.east', 'spread.horizontal','spread.vertical','spread.diagonal','spread.antidiagonal', 'spread.north','spread.south','spread.west','spread.east' |
| `background` | string | 背景色 |
| `gradientColor` | string | 渐进色 |
| `x` | number | 绘制开始的x坐标 |
| `y` | number | 绘制开始的y坐标 |
| `w` | number | 绘制的宽度 |
| `h` | number | 绘制的高度 |

**Returns:** `CanvasGradient`

### `.createGradientImage`

**Signature:** `static createGradientImage (size, colors, colorStopList, rotation) → {HTMLCanvasElement}`

创建一个渐变图像，返回 canvas

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `size` | number |  |
| `colors` | Array.<string> |  |
| `colorStopList` | Array.<number> |  |
| `rotation` | number | <optional> |

**Returns:** `HTMLCanvasElement`

### `.createMatrix`

**Signature:** `static createMatrix (array, matrix) → {any}`

将一组JSON描述的缩放、移动和旋转等操作转换成对应的变化矩阵

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `array` | Array.<number> |  |
| `matrix` | any |  |

**Returns:** `any`

### `.createParallelogramModel`

**Signature:** `static createParallelogramModel (top, bottom) → {any}`

构建平行四边形体模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `top` | boolean | 是否有顶部 |
| `bottom` | boolean | 是否有底部 |

**Returns:** `any`

### `.createRectModel`

**Signature:** `static createRectModel (top, bottom) → {any}`

构建矩形体模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `top` | boolean | 是否有顶部 |
| `bottom` | boolean | 是否有底部 |

**Returns:** `any`

### `.createRightTriangleModel`

**Signature:** `static createRightTriangleModel (top, bottom) → {any}`

构建直角三角形体模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `top` | boolean | 是否有顶部 |
| `bottom` | boolean | 是否有底部 |

**Returns:** `any`

### `.createRingModel`

**Signature:** `static createRingModel (array, segments, resolution, top, bottom, side, sideFrom, sideTo, from, to) → {any}`

根据xy平面的曲线，环绕一周形成3D模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `array` | Array.<number> |  |
| `segments` | Array.<number> | <optional> |
| `resolution` | number | <optional> |
| `top` | boolean | <optional> |
| `bottom` | boolean | <optional> |
| `side` | number | <optional> |
| `sideFrom` | number | <optional> |
| `sideTo` | number | <optional> |
| `from` | boolean | <optional> |
| `to` | boolean | <optional> |

**Returns:** `any`

### `.createRoundRectModel`

**Signature:** `static createRoundRectModel (top, bottom) → {any}`

构建圆角矩形体模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `top` | boolean | 是否有顶部 |
| `bottom` | boolean | 是否有底部 |

**Returns:** `any`

### `.createSmoothConeModel`

**Signature:** `static createSmoothConeModel (bottom, resolution, start, arc, radius) → {any}`

构建光滑圆锥体模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `bottom` | number | 是否有底部 |
| `resolution` | number | 微分段数 |
| `start` | number | 起始角度，默认为 0 |
| `arc` | number | 总弧度，默认为 Math.PI * 2 |
| `radius` | number | 底部半径，默认为 0.5 |

**Returns:** `any`

### `.createSmoothCylinderModel`

**Signature:** `static createSmoothCylinderModel (resolution, top, bottom, topRadius, bottomRadius, start, arc, height) → {any}`

构建光滑圆柱体模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `resolution` | number | 圆柱微分段数 |
| `top` | number | 是否有顶部 |
| `bottom` | number | 是否有底部 |
| `topRadius` | number | 顶部半径，默认为 0.5 |
| `bottomRadius` | number | 底部半径，默认为 0.5 |
| `start` | number | 起始角度，默认为 0 |
| `arc` | number | 总弧度，默认为 Math.PI * 2 |
| `height` | number | 圆柱高度，默认为 1 |

**Returns:** `any`

### `.createSmoothRingModel`

**Signature:** `static createSmoothRingModel (array, segments, vResolution, start, arc, hResolution) → {any}`

根据xy平面的曲线，环绕一周形成光滑3D模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `array` | Array.<number> |  |
| `segments` | Array.<number> |  |
| `vResolution` | number | <optional> |
| `start` | number | <optional> |
| `arc` | number | <optional> |
| `hResolution` | number | <optional> |

**Returns:** `any`

### `.createSmoothSphereModel`

**Signature:** `static createSmoothSphereModel (hResolution, vResolution, hStart, hArc, vStart, vArc, radius) → {any}`

构建光滑球体模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `hResolution` | number | <optional> |
| `vResolution` | number | <optional> |
| `hStart` | number | <optional> |
| `hArc` | number | <optional> |
| `vStart` | number | <optional> |
| `vArc` | number | <optional> |
| `radius` | number | <optional> |

**Returns:** `any`

### `.createSmoothTorusModel`

**Signature:** `static createSmoothTorusModel (radius, tubeRadius, hResolution, vResolution, start, arc) → {any}`

构建光滑圆环体模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `radius` | number | 圆环半径位置 |
| `tubeRadius` | number | 截面圆形半径大小 |
| `hResolution` | number | 圆环水平方向微分段数 |
| `vResolution` | number | 截面圆形微分段数 |
| `start` | number | 起始角度，默认为0 |
| `arc` | number | 总弧度，默认为Math.PI*2 |

**Returns:** `any`

### `.createSphereModel`

**Signature:** `static createSphereModel (side, sideFrom, sideTo, from, to, resolution) → {any}`

构建球体模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `side` | number | <optional> |
| `sideFrom` | number | <optional> |
| `sideTo` | number | <optional> |
| `from` | number | <optional> |
| `to` | number | <optional> |
| `resolution` | number | <optional> |

**Returns:** `any`

### `.createStarModel`

**Signature:** `static createStarModel (top, bottom) → {any}`

构建星形体模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `top` | boolean | 是否有顶部 |
| `bottom` | boolean | 是否有底部 |

**Returns:** `any`

### `.createTorusModel`

**Signature:** `static createTorusModel (side, sideFrom, sideTo, from, to, radius, resolution) → {any}`

构建圆环体模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `side` | number | 总边数 |
| `sideFrom` | number | 起始边索引 |
| `sideTo` | number | 结束边索引 |
| `from` | number | 是否有起始面 |
| `to` | number | 是否有结束面 |
| `radius` | number | 圆环的管半径，默认值为0.17，可取值范围0~2.5 |
| `resolution` | number | 截面圆形微分段数 |

**Returns:** `any`

### `.createTrapezoidModel`

**Signature:** `static createTrapezoidModel (top, bottom) → {any}`

构建梯形体模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `top` | boolean | 是否有顶部 |
| `bottom` | boolean | 是否有底部 |

**Returns:** `any`

### `.createTriangleModel`

**Signature:** `static createTriangleModel (top, bottom) → {any}`

构建三角形体模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `top` | boolean | 是否有顶部 |
| `bottom` | boolean | 是否有底部 |

**Returns:** `any`

### `.createView`

**Signature:** `static createView (hidden) → {HTMLDivElement}`

创建一个 div

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `hidden` | boolean | <optional> |

**Returns:** `HTMLDivElement`

### `.darker`

**Signature:** `static darker (color, factor) → {string}`

返回比color更暗的颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string |  |
| `factor` | number | <optional> |

**Returns:** `string`

### `.decodeString`

**Signature:** `static decodeString (str) → {string}`

字符串解码

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `str` | string | 字符串 |

**Returns:** `string`

### `.def`

**Signature:** `static def (className, superClass, methods) → {void}`

定义类

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `className` | any | 类名，如果为字符串，自动注册到HT的classMap中，一般使用函数(构造函数)即可 |
| `superClass` | any | 要继承的父类 |
| `methods` | any | 方法和变量声明 |

**Returns:** `void`

### `.doConnectAction`

**Signature:** `static doConnectAction (view, node1, node2) → {boolean}`

执行连接动作操作

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `view` | [ht.graph.GraphView](ht.graph.GraphView.md) | view 视图 |
| `node1` | [ht.Node](ht.Node.md) | 节点 |
| `node2` | [ht.Node](ht.Node.md) | 目标节点 |

**Returns:** `boolean`

### `.drawBorder`

**Signature:** `static drawBorder (g, borderColor, x, y, width, height, borderWidth) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D | 画笔对象 |
| `borderColor` | string |  |
| `x` | number | 矩形左上角x坐标 |
| `y` | number | 矩形左上角y坐标 |
| `width` | number | 矩形宽度 |
| `height` | number | 矩形高度 |
| `borderWidth` | number | 边框宽度 |

**Returns:** `void`

### `.drawBreakableText`

**Signature:** `static drawBreakableText (g, lines, rect, font, color, align, decoration, letterGap, strokeWidth, strokeColor) → {void}`

绘制文字

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D |  |
| `lines` | Array.<string> |  |
| `rect` | [Rect](global.md#Rect) |  |
| `font` | string |  |
| `color` | string |  |
| `align` | "center"
\|

"left"
\|

"right" | <optional> |
| `decoration` | "underline"
\|

"overline"
\|

"strikethrough" | <optional> |
| `letterGap` | number | <optional> |
| `strokeWidth` | number | <optional> |
| `strokeColor` | string | <optional> |

**Returns:** `void`

### `.drawCenterImage`

**Signature:** `static drawCenterImage (g, img, x, y, data, view, color) → {void}`

以x,y为中心绘制img图片

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D |  |
| `img` | any |  |
| `x` | number |  |
| `y` | number |  |
| `data` | [ht.Data](ht.Data.md) | <optional> |
| `view` | any | <optional> |
| `color` | string | <optional> |

**Returns:** `void`

### `.drawImage`

**Signature:** `static drawImage (g, image, x, y, width, height, data, view, blendColor, blendMode, imageState) → {void}`

绘制图片

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D |  |
| `image` | any |  |
| `x` | number |  |
| `y` | number |  |
| `width` | number |  |
| `height` | number |  |
| `data` | [ht.Data](ht.Data.md) | <optional> |
| `view` | any | <optional> |
| `blendColor` | string | <optional> |
| `blendMode` | "multiply"
\|

"override"
\|

"override_rgb"
\|

"override_a" | <optional> |
| `imageState` | string | <optional> |

**Returns:** `void`

### `.drawPoints`

**Signature:** `static drawPoints (g, points, segments, closePath) → {void}`

绘制一段曲线路径，此方法会调用 beginPath 重新开启一段路径

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D |  |
| `points` | Array.<[Point](global.md#Point)> |  |
| `segments` | Array.<number> | <optional> |
| `closePath` | boolean | <optional> |

**Returns:** `void`

### `.drawRoundRect`

**Signature:** `static drawRoundRect (g, x, y, width, height, topLeftRadius, topRightRadius, bottomLeftRadius, bottomRightRadius) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D |  |
| `x` | number |  |
| `y` | number |  |
| `width` | number |  |
| `height` | number |  |
| `topLeftRadius` | number | <optional> |
| `topRightRadius` | number | <optional> |
| `bottomLeftRadius` | number | <optional> |
| `bottomRightRadius` | number | <optional> |

**Returns:** `void`

### `.drawStretchImage`

**Signature:** `static drawStretchImage (g, img, stretch, x, y, w, h, data, view, color, clip, blendMode, imageState) → {void}`

在矩形位置内绘制图片

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D |  |
| `img` | any |  |
| `stretch` | string |  |
| `x` | number |  |
| `y` | number |  |
| `w` | number |  |
| `h` | number |  |
| `data` | [ht.Data](ht.Data.md) | <optional> |
| `view` | [ht.graph3d.Graph3dView](ht.graph3d.Graph3dView.md)
\|

[ht.graph.GraphView](ht.graph.GraphView.md) | <optional> |
| `color` | string | <optional> |
| `clip` | boolean | <optional> |
| `blendMode` | "multiply"
\|

"override"
\|

"override_rgb"
\|

"override_a" | <optional> |
| `imageState` | string | <optional> |

**Returns:** `void`

### `.drawText`

**Signature:** `static drawText (g, value, font, color, x, y, width, height, align, vAlign, decoration) → {void}`

绘制文字

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D |  |
| `value` | string |  |
| `font` | string |  |
| `color` | string |  |
| `x` | number |  |
| `y` | number |  |
| `width` | number |  |
| `height` | number |  |
| `align` | "center"
\|

"left"
\|

"right" | <optional> |
| `vAlign` | "top"
\|

"bottom"
\|

"middle" | <optional> |
| `decoration` | "underline"
\|

"overline"
\|

"strikethrough" | <optional> |

**Returns:** `void`

### `.encodeString`

**Signature:** `static encodeString (str) → {string}`

字符串编码

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `str` | string | 字符串 |

**Returns:** `string`

### `.endsWith`

**Signature:** `static endsWith (string, ends) → {boolean}`

判断一个字符串是否以指定字符串结尾，如果是则返回 true，否则返回 false

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `string` | string | 字符串 |
| `ends` | string | 结尾字符串 |

**Returns:** `boolean`

### `.errorMessage`

**Signature:** `static errorMessage (content, title, icon, region, fixedWidth, duration) → { ht.ui.Message }`

显示错误消息 showMessage 快捷方式，省略了 icon 参数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `content` | string | <optional> |
| `title` | string | <optional> |
| `icon` | string | <optional> |
| `region` | string | <optional> |
| `fixedWidth` | number | <optional> |
| `duration` | number | <optional> |

**Returns:** `[ht.ui.Message](ht.ui.Message.md)`

### `.extendClass`

**Signature:** `static extendClass (clazz, obj) → {void}`

类继承

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `clazz` | any | 类 |
| `obj` | any | 被继承对象 |

**Returns:** `void`

### `.fetch`

**Signature:** `static fetch (xhr, options) → {void}`

发起获取资源的请求方法

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `xhr` | any |  |
| `options` | any |  |

**Returns:** `void`

### `.findView`

**Signature:** `static findView (str) → {any}`

获取当前视图

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `str` | string | <optional> |

**Returns:** `any`

### `.getBatchInfo`

**Signature:** `static getBatchInfo (name) → {any}`

获取已注册的批量信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 批量名 |

**Returns:** `any`

### `.getBatchInfoMap`

**Signature:** `static getBatchInfoMap () → {any}`

获取批量信息对象

**Returns:** `any`

### `.getCachedImage`

**Signature:** `static getCachedImage (g, img, stretch, width, scaleX, height, scaleY, data, view, color, imageState) → {HTMLCanvasElement}`

获取缓存图片

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `g` | CanvasRenderingContext2D |  |
| `img` | any |  |
| `stretch` | "fill"
\|

"center"
\|

"uniform"
\|

"centerUniform"
\|

"cover" |  |
| `width` | number |  |
| `scaleX` | number |  |
| `height` | number |  |
| `scaleY` | number |  |
| `data` | [ht.Node](ht.Node.md) |  |
| `view` | [ht.graph.GraphView](ht.graph.GraphView.md) |  |
| `color` | string | <optional> |
| `imageState` | string | <optional> |

**Returns:** `HTMLCanvasElement`

### `.getClass`

**Signature:** `static getClass (name) → {any}`

传入全路径类字符串名称，返回类定义(构造函数)

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 类名 |

**Returns:** `any`

### `.getClassMap`

**Signature:** `static getClassMap () → {any}`

返回所有HT预定义类的json结构信息，key为类全路径名，value为类声明(构造函数)

**Returns:** `any`

### `.getClientPoint`

**Signature:** `static getClientPoint (e) → { Point }`

返回client属性坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | 事件对象 |

**Returns:** `[Point](global.md#Point)`

### `.getCommonEasing`

**Signature:** `static getCommonEasing (easingName) → {function}`

根据缓动名称获取缓动函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `easingName` | string | 缓动名称。格式如 'Linear' |

**Returns:** `function`

### `.getCompType`

**Signature:** `static getCompType (type) → {function|any}`

获得注册的矢量组件类型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `type` | string | 类型名称 |

**Returns:** `function`

### `.getCompTypeMap`

**Signature:** `static getCompTypeMap () → {any}`

获取所有已注册的组件

**Returns:** `any`

### `.getConnectAction`

**Signature:** `static getConnectAction (gv, actionType) → {any}`

获取连接类型信息，若无 actionType 则返回 gv 正使用的连接动作

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gv` | [ht.graph.GraphView](ht.graph.GraphView.md) |  |
| `actionType` | string | <optional> |

**Returns:** `any`

### `.getCurrentComp`

**Signature:** `static getCurrentComp () → {any}`

返回当前矢量组件comp，即function compStack[0]，一般用于矢量值绑定func动态调用时使用

**Returns:** `any`

### `.getCurrentKeyCodeMap`

**Signature:** `static getCurrentKeyCodeMap () → {any}`

返回当前键盘按键信息，key为键的keyCode，如果按下则值为true

**Returns:** `any`

### `.getDistance`

**Signature:** `static getDistance (p1, p2) → {number}`

获取三维两点之间距离，或向量长度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `p1` | Array.<number>
\|

[Point3d](global.md#Point3d) | 第一个点的坐标(格式：{x: x, y: y, z: z})或第一个向量(格式：[x, y, z]) |
| `p2` | Array.<number>
\|

[Point3d](global.md#Point3d) | 第二个点的坐标(格式：{x: x, y: y, z})或第二个向量(格式：[x, y, z]) |

**Returns:** `number`

### `.getDistance1`

**Signature:** `static getDistance (p1, p2) → {number}`

获取二维之间距离，或向量长度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `p1` | Array.<number>
\|

[Point](global.md#Point) | 第一个点的坐标(格式：{x: x, y: y})或第一个向量(格式：[x, y]) |
| `p2` | Array.<number>
\|

[Point](global.md#Point) | 第二个点的坐标(格式：{x: x, y: y})或第二个向量(格式：[x, y]) |

**Returns:** `number`

### `.getEdgeType`

**Signature:** `static getEdgeType (type) → {function}`

获取连线类型函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `type` | string | 连线类型名 |

**Returns:** `function`

### `.getFontFaceMap`

**Signature:** `static getFontFaceMap () → {any}`

获取添加的所有附加字体

**Returns:** `any`

### `.getGisAltitudes`

**Signature:** `static getGisAltitudes (coords, g3d, level) → {Promise}`

异步：根据经纬度获取高度，需要在线使用

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `coords` | Array.<Array.<number>> | <optional> |
| `g3d` | [ht.graph3d.Graph3dView](ht.graph3d.Graph3dView.md) | <optional> |
| `level` | number | <optional> |

**Returns:** `Promise`

### `.getGisPlaneNormal`

**Signature:** `static getGisPlaneNormal (coordinate) → { ht.Math.Vector3 }`

获得点坐在位置平面的法线

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `coordinate` | Array.<number> | [经度，纬度，高度] |

**Returns:** `[ht.Math.Vector3](ht.Math.Vector3.md)`

### `.getGisPlaneQuaternion`

**Signature:** `static getGisPlaneQuaternion (coordinate, heading, pitch, roll) → { ht.Math.Quaternion }`

获得node旋转到 坐在点的平面法线 方向的 4元数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `coordinate` | Array.<number> |  |
| `heading` | number | <optional> |
| `pitch` | number | <optional> |
| `roll` | number | <optional> |

**Returns:** `[ht.Math.Quaternion](ht.Math.Quaternion.md)`

### `.getGradientOffset`

**Signature:** `static getGradientOffset (from, to, percent) → {string|Array.<any>}`

获取两个颜色或渐进间的过渡值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `from` | string
\|

Array.<any> |  |
| `to` | string
\|

Array.<any> |  |
| `percent` | number |  |

**Returns:** `string`

### `.getHdrTexture`

**Signature:** `static getHdrTexture (name, callback) → {any}`

获得已注册 hdr

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `callback` | function | <optional> |

**Returns:** `any`

### `.getHdrTextureMap`

**Signature:** `static getHdrTextureMap () → {any}`

获得所有注册 hdr 的信息对象

**Returns:** `any`

### `.getId`

**Signature:** `static getId () → {number|string}`

获取全局下一个id编号

**Returns:** `number`

### `.getImage`

**Signature:** `static getImage (name) → {HTMLImageElement|HTMLCanvasElement|any}`

获得已注册的图片

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 图片名 |

**Returns:** `HTMLImageElement`

### `.getImage1`

**Signature:** `static getImage (name, callback) → {HTMLImageElement|HTMLCanvasElement|any}`

获得已注册的图片

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 图片名 |
| `callback` | Object | 回调，v8.0.2 起支持 |

**Returns:** `HTMLImageElement`

### `.getImage2`

**Signature:** `static getImage (name, color, blendMode) → {HTMLImageElement|HTMLCanvasElement|any}`

获得已注册的图片

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `color` | string |  |
| `blendMode` | string | <optional> |

**Returns:** `HTMLImageElement`

### `.getImage3`

**Signature:** `static getImage (name, color, blendMode, callback) → {HTMLImageElement|HTMLCanvasElement|any}`

获得已注册的图片

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 图片名 |
| `color` | string | 染色 |
| `blendMode` | string | 模式有：叠加RGB(addRGB)；叠加RGBA(addRGBA)；覆盖A(overrideA)；覆盖RGB(overrideRGB)；覆盖RGBA(overrideRGBA)；相乘RGB(multiplyRGB)；相乘RGBA(multiplyRGBA) |
| `callback` | Object | 回调，v8.0.2 起支持 |

**Returns:** `HTMLImageElement`

### `.getImageMap`

**Signature:** `static getImageMap () → {any}`

获得所有注册图片的信息对象

**Returns:** `any`

### `.getInternal`

**Signature:** `static getInternal () → {any}`

获取内部所有方法

**Returns:** `any`

### `.getLineCacheInfo`

**Signature:** `static getLineCacheInfo (points, segments, resolution) → {Array.< LineCacheInfo >}`

获取管线信息缓存

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `points` | [ht.List](ht.List.md) |  |
| `segments` | [ht.List](ht.List.md) |  |
| `resolution` | number | <optional> |

**Returns:** `Array.<[LineCacheInfo](global.md#LineCacheInfo)>`

### `.getLineLength`

**Signature:** `static getLineLength (cache) → {number}`

获取管线的长度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `cache` | any | 线段信息，由 ht.Default.getLineCacheInfo 获取 |

**Returns:** `number`

### `.getLineOffset`

**Signature:** `static getLineOffset (cache, offset, isTangent) → {Object}`

获取管线相对偏移的位置及朝向

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `cache` | any |  |
| `offset` | number |  |
| `isTangent` | boolean | <optional> |

**Returns:** `Object`

### `.getLogicalPoint`

**Signature:** `static getLogicalPoint (e, view, translateX, translateY, zoomX, zoomY) → { Point }`

获取交互点的逻辑坐标，使用视图对象上的此方法更为便捷

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | MouseEvent
\|

TouchEvent
\|

[Point](global.md#Point) | 事件对象 |
| `view` | [ht.graph.GraphView](ht.graph.GraphView.md)
\|

[ht.graph3d.Graph3dView](ht.graph3d.Graph3dView.md) | 视图对象 |
| `translateX` | number | 水平偏移 |
| `translateY` | number | 垂直偏移 |
| `zoomX` | number | 水平缩放 |
| `zoomY` | number | 垂直缩放 |

**Returns:** `[Point](global.md#Point)`

### `.getMaterial`

**Signature:** `static getMaterial (name, callback) → {any}`

根据传入的名称获取 Material

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `callback` | Object | <optional> |

**Returns:** `any`

### `.getMaterialDefaultStyle`

**Signature:** `static getMaterialDefaultStyle () → {any}`

获得材质默认支持类型

**Returns:** `any`

### `.getMaterialMap`

**Signature:** `static getMaterialMap () → {any}`

获取所有已注册的 Material

**Returns:** `any`

### `.getMesh`

**Signature:** `static getMesh (name) → {any}`

根据传入的名称获取 Mesh

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |

**Returns:** `any`

### `.getMeshMap`

**Signature:** `static getMeshMap () → {any}`

获取所有已注册的 Mesh

**Returns:** `any`

### `.getModel`

**Signature:** `static getModel (name) → {any}`

根据传入的名称获取 model

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 名称 |

**Returns:** `any`

### `.getModelMap`

**Signature:** `static getModelMap () → {any}`

获取所有已注册的 model

**Returns:** `any`

### `.getMSMap`

**Signature:** `static getMSMap () → {any}`

**Returns:** `any`

### `.getNodeRect`

**Signature:** `static getNodeRect () → {any}`

获取连线类型映射表

**Returns:** `any`

### `.getPagePoint`

**Signature:** `static getPagePoint (e) → { Point }`

返回page属性坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | 事件对象 |

**Returns:** `[Point](global.md#Point)`

### `.getParentComp`

**Signature:** `static getParentComp () → {any}`

返回当前矢量组件上一层comp，即function compStack[1]，一般用于矢量值绑定func动态调用时使用

**Returns:** `any`

### `.getPercentAngle`

**Signature:** `static getPercentAngle (points, segments, percent) → {number}`

获取百分比位置的弧度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `points` | [ht.List](ht.List.md) | 点集合 |
| `segments` | [ht.List](ht.List.md) | 线段类型集合 |
| `percent` | number | 百分比，取值 0~100 |

**Returns:** `number`

### `.getPercentPositionOnPoints`

**Signature:** `static getPercentPositionOnPoints (points, segments, percent) → {any}`

获取直线百分比上位置的点信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `points` | [ht.List](ht.List.md) | 点集合 |
| `segments` | [ht.List](ht.List.md) | 线段类型集合 |
| `percent` | number | 百分比，取值 0~100 |

**Returns:** `any`

### `.getPercentPositionOnPoints1`

**Signature:** `static getPercentPositionOnPoints (points, segments, percent) → {any}`

获取百分比上位置的点信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `points` | [ht.List](ht.List.md) | 点集合 |
| `segments` | [ht.List](ht.List.md) | 线段类型集合 |
| `percent` | number | 百分比，取值 0~100 |

**Returns:** `any`

### `.getPosition`

**Signature:** `static getPosition (position, rect, tarSize) → { Point }`

获取相对位置的坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `position` | number |  |
| `rect` | [Rect](global.md#Rect) |  |
| `tarSize` | number | <optional> |

**Returns:** `[Point](global.md#Point)`

### `.getPosition3dGap`

**Signature:** `static getPosition3dGap () → {number}`

3d label 偏移距离, 可以重载控制 label 的偏移

**Returns:** `number`

### `.getPropertyValue`

**Signature:** `static getPropertyValue (data, type, name) → {any}`

获取属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.DataModel](ht.DataModel.md)
\|

[ht.Data](ht.Data.md) | 节点或 dataModel |
| `type` | "style"
\|

"attr"
\|

"field" | 属性类型，dataModel 不支持 style 类型 |
| `name` | string | 属性名称 |

**Returns:** `any`

### `.getRenderedGisAltitudes`

**Signature:** `static getRenderedGisAltitudes (coords, g3d, rayAltitude) → {Array.<number>}`

输入经纬度坐标数组，输出每个坐标对应的地面上的海拔高度列表

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `coords` | Array.<Array.<number>> |  |
| `g3d` | [ht.graph3d.Graph3dView](ht.graph3d.Graph3dView.md) | <optional> |
| `rayAltitude` | number | <optional> |

**Returns:** `Array.<number>`

### `.getRenderedGisGroundP3`

**Signature:** `static getRenderedGisGroundP3 (coords, g3d, rayAltitude) → {Array.<number>}`

输入经纬度坐标数组，输出每个坐标对应的地面上的点的 p3

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `coords` | Array.<Array.<number>> |  |
| `g3d` | [ht.graph3d.Graph3dView](ht.graph3d.Graph3dView.md) |  |
| `rayAltitude` | number | <optional> |

**Returns:** `Array.<number>`

### `.getRenderLayerInfo`

**Signature:** `static getRenderLayerInfo (layerName) → {any}`

获取渲染层级，HT内部预定义了两个layer信息，分别是main和top，两个层级对应的priority分别是：main：10000，top：10000000

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `layerName` | string | 层级名 |

**Returns:** `any`

### `.getScreenPoint`

**Signature:** `static getScreenPoint (x, y, view) → { Point }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `x` | number |  |
| `y` | number |  |
| `view` | [ht.graph.GraphView](ht.graph.GraphView.md)
\|

[ht.graph3d.Graph3dView](ht.graph3d.Graph3dView.md) |  |

**Returns:** `[Point](global.md#Point)`

### `.getShader`

**Signature:** `static getShader (name) → {string}`

根据传入的名称获取 shader

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 名称 |

**Returns:** `string`

### `.getShaderMap`

**Signature:** `static getShaderMap () → {any}`

获取所有已注册的 shader

**Returns:** `any`

### `.getShape3dModel`

**Signature:** `static getShape3dModel (name, callback) → {any}`

返回所注册的3D模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | any |  |
| `callback` | Object | <optional> |

**Returns:** `any`

### `.getShape3dModelFromMemory`

**Signature:** `static getShape3dModelFromMemory (name) → {any}`

从注册列表中获取 3D 模型，该方法直接从注册列表中获取，避免发起 http 请求

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 模型名 |

**Returns:** `any`

### `.getShape3dModelMap`

**Signature:** `static getShape3dModelMap () → {any}`

获得所有注册模型的信息对象

**Returns:** `any`

### `.getShapeModelAnimation`

**Signature:** `static getShapeModelAnimation (model, name) → { modelAnimations }`

根据名称获取模型上的动画数据

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `model` | string | 模型 |
| `name` | string |  |

**Returns:** `[modelAnimations](global.md#modelAnimations)`

### `.getShapeModelAnimationNameList`

**Signature:** `static getShapeModelAnimationNameList (model) → {Array.<string>}`

获取模型上所有动画名称集合

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `model` | string | 模型 |

**Returns:** `Array.<string>`

### `.getShapeModelAnimations`

**Signature:** `static getShapeModelAnimations (model) → {Array.< modelAnimations >}`

获取模型上的动画数据

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `model` | string | 模型 |

**Returns:** `Array.<[modelAnimations](global.md#modelAnimations)>`

### `.getShapeModelDefaultAnimationName`

**Signature:** `static getShapeModelDefaultAnimationName (model) → {string}`

获取模型上默认动画的名称

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `model` | string | 模型 |

**Returns:** `string`

### `.getTarget`

**Signature:** `static getTarget (e) → {HTMLElement}`

根据事件对象获取 dom 节点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | MouseEvent
\|

TouchEvent
\|

[Point](global.md#Point) | 鼠标事件 |

**Returns:** `HTMLElement`

### `.getter`

**Signature:** `static getter (name) → {string}`

根据传入名称 property 返回一个 getProperty 方法名，v8.0.3 起支持 is:xxx

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |

**Returns:** `string`

### `.getTextSize`

**Signature:** `static getTextSize (font, text) → { Size2d }`

计算文字的尺寸

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `font` | string | 文字字体，如:12px Arial |
| `text` | string | 文字内容 |

**Returns:** `[Size2d](global.md#Size2d)`

### `.getTgaTexture`

**Signature:** `static getTgaTexture (name, callback) → {any}`

获得已注册 tga

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `callback` | function | <optional> |

**Returns:** `any`

### `.getTgaTextureMap`

**Signature:** `static getTgaTextureMap () → {any}`

获得所有注册 tga 的信息对象

**Returns:** `any`

### `.getToolTipDiv`

**Signature:** `static getToolTipDiv () → {HTMLElement}`

返回ToolTip的相应div对象，可获取进行风格自定义

**Returns:** `HTMLElement`

### `.getTouchCount`

**Signature:** `static getTouchCount (e) → {number}`

获取当前Touch手指个数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | 事件对象 |

**Returns:** `number`

### `.getTrackType`

**Signature:** `static getTrackType (name) → {any}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |

**Returns:** `any`

### `.getVersion`

**Signature:** `static getVersion () → {string}`

获得HT的版本号

**Returns:** `string`

### `.getViewAt`

**Signature:** `static getViewAt (event, filter) → { ht.ui.View }`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `event` | UIEvent |  |
| `filter` | Object | <optional> |

**Returns:** `[ht.ui.View](ht.ui.View.md)`

### `.getWindowInfo`

**Signature:** `static getWindowInfo () → {Object}`

获取窗口信息

**Returns:** `Object`

### `.gisCalculateAzimuth`

**Signature:** `static gisCalculateAzimuth (lon1, lat1, lon2, lat2) → {number}`

计算线段相对于正北方向的夹角（方位角）

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `lon1` | number | 线段的第一个点的经度 |
| `lat1` | number | 线段的第一个点的纬度 |
| `lon2` | number | 线段的第二个点的经度 |
| `lat2` | number | 线段的第二个点的纬度 |

**Returns:** `number`

### `.gisCalculateLinePitch`

**Signature:** `static gisCalculateLinePitch (startCoord, endCoord) → {number}`

计算线段 (startCoord -> endCoord) 与地平面的夹角

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `startCoord` | Array.<number> | [120, 30, 0] |
| `endCoord` | Array.<number> | [120, 30, 100] |

**Returns:** `number`

### `.gisGetFarPlaneCenter`

**Signature:** `static gisGetFarPlaneCenter (camera) → {Array.<number>}`

计算并获取 Cesium 相机远端平面中心点的世界坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `camera` | any |  |

**Returns:** `Array.<number>`

### `.gisToPosition3d`

**Signature:** `static gisToPosition3d (coordinate, ellipsoid) → {any}`

将经纬度坐标转为世界坐标

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `coordinate` | Array.<number> |  |
| `ellipsoid` | Ellipsoid | <optional> |

**Returns:** `any`

### `.graph3dViewProcessMaterial`

**Signature:** `static graph3dViewProcessMaterial (material, node) → {any}`

所有材质对象都会执行一遍该处理，可进行统一干预

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `material` | any |  |
| `node` | [ht.Node](ht.Node.md) | <optional> |

**Returns:** `any`

### `.grow`

**Signature:** `static grow (rect, extendX, extendY) → {void}`

改变rect大小，上下左右分别扩展extend的大小

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `rect` | [Rect](global.md#Rect) |  |
| `extendX` | number |  |
| `extendY` | number | <optional> |

**Returns:** `void`

### `.handleCompTypeLoaded`

**Signature:** `static handleCompTypeLoaded (url, json) → {void}`

组件在加载之后的回调，可重载

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `url` | string | 组件地址 |
| `json` | any | 组件json |

**Returns:** `void`

### `.handleFontFacesLoaded`

**Signature:** `static handleFontFacesLoaded () → {void}`

处理附加字体加载完成，可重载

**Returns:** `void`

### `.handleHdrTextureLoaded`

**Signature:** `static handleHdrTextureLoaded (name, resource) → {void}`

处理 hdr 加载完成，可重载

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `resource` | any |  |

**Returns:** `void`

### `.handleMaterialLoaded`

**Signature:** `static handleMaterialLoaded () → {void}`

处理 Material 加载完成，可重载

**Returns:** `void`

### `.handleMeshLoaded`

**Signature:** `static handleMeshLoaded () → {void}`

处理 Mesh 加载完成，可重载

**Returns:** `void`

### `.handleRefGraphLoaded`

**Signature:** `static handleRefGraphLoaded (refgraph, list, json) → {void}`

RefGraph 在加载之后的回调函数，可重载

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `refgraph` | [ht.RefGraph](ht.RefGraph.md) |  |
| `list` | [ht.List](ht.List.md) | 节点集合 |
| `json` | any |  |

**Returns:** `void`

### `.handleShaderLoaded`

**Signature:** `static handleShaderLoaded (name, resource) → {void}`

处理 shader 加载完成，可重载

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `resource` | any |  |

**Returns:** `void`

### `.handleTgaTextureLoaded`

**Signature:** `static handleTgaTextureLoaded (name, resource) → {void}`

处理 tga 加载完成，可重载

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `resource` | any |  |

**Returns:** `void`

### `.handleUnfoundHdrTexture`

**Signature:** `static handleUnfoundHdrTexture (name) → {void}`

处理 hdr 加载失败，可重载

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 名称 |

**Returns:** `void`

### `.handleUnfoundMaterial`

**Signature:** `static handleUnfoundMaterial () → {void}`

处理 Material 加载失败，可重载

**Returns:** `void`

### `.handleUnfoundMesh`

**Signature:** `static handleUnfoundMesh () → {void}`

处理 Mesh 加载失败，可重载

**Returns:** `void`

### `.handleUnfoundShader`

**Signature:** `static handleUnfoundShader () → {void}`

处理 shader 加载失败，可重载

**Returns:** `void`

### `.handleUnfoundTgaTexture`

**Signature:** `static handleUnfoundTgaTexture (name) → {void}`

处理 tga 加载失败，可重载

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 名称 |

**Returns:** `void`

### `.hideToolTip`

**Signature:** `static hideToolTip () → {boolean}`

隐藏正在显示的ToolTip

**Returns:** `boolean`

### `.infoMessage`

**Signature:** `static infoMessage (content, title, icon, region, fixedWidth, duration) → { ht.ui.Message }`

显示提示消息 showMessage 快捷方式，省略了 icon 参数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `content` | string | <optional> |
| `title` | string | <optional> |
| `icon` | string | <optional> |
| `region` | string | <optional> |
| `fixedWidth` | number | <optional> |
| `duration` | number | <optional> |

**Returns:** `[ht.ui.Message](ht.ui.Message.md)`

### `.initContext`

**Signature:** `static initContext (canvas, option) → {CanvasRenderingContext2D}`

初始化 canvas 的 2d 上下文

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `canvas` | HTMLCanvasElement |  |
| `option` | any | <optional> |

**Returns:** `CanvasRenderingContext2D`

### `.intersection`

**Signature:** `static intersection (rect1, rect2) → { Rect }`

获得两个矩形的相交区域

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `rect1` | [Rect](global.md#Rect) | 矩形1 |
| `rect2` | [Rect](global.md#Rect) | 矩形2 |

**Returns:** `[Rect](global.md#Rect)`

### `.intersectionLineLine`

**Signature:** `static intersectionLineLine (a1x, a1y, a2x, a2y, b1x, b1y, b2x, b2y, segment) → { Point }`

获取 2D 上两条线之间的交点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `a1x` | number |  |
| `a1y` | number |  |
| `a2x` | number |  |
| `a2y` | number |  |
| `b1x` | number |  |
| `b1y` | number |  |
| `b2x` | number |  |
| `b2y` | number |  |
| `segment` | Array.<number> | <optional> |

**Returns:** `[Point](global.md#Point)`

### `.intersectionLineRect`

**Signature:** `static intersectionLineRect (p1, p2, r) → { Point }`

获取 2D 上线和面的交点信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `p1` | [Point](global.md#Point) | 点 |
| `p2` | [Point](global.md#Point) | 点 |
| `r` | [Rect](global.md#Rect) | 面 |

**Returns:** `[Point](global.md#Point)`

### `.intersectsRect`

**Signature:** `static intersectsRect (rect1, rect2) → {boolean}`

判断矩形区域rect1和矩形区域rect2是否相交

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `rect1` | [Rect](global.md#Rect) | 矩形1 |
| `rect2` | [Rect](global.md#Rect) | 矩形2 |

**Returns:** `boolean`

### `.isArray`

**Signature:** `static isArray (obj) → {obj}`

判断是否为数组

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `obj` | any | 判断对象 |

**Returns:** `obj`

### `.isBoolean`

**Signature:** `static isBoolean (obj) → {boolean}`

判断对象是否为 boolean 类型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `obj` | any | 对象 |

**Returns:** `boolean`

### `.isCtrlDown`

**Signature:** `static isCtrlDown (e) → {boolean}`

判断Ctrl键是否被按下

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | <optional> |

**Returns:** `boolean`

### `.isDelete`

**Signature:** `static isDelete (e) → {boolean}`

判断键盘是否按下 Delete 键

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | <optional> |

**Returns:** `boolean`

### `.isDoubleClick`

**Signature:** `static isDoubleClick (e) → {boolean}`

判断是否为双击事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | 事件对象 |

**Returns:** `boolean`

### `.isDown`

**Signature:** `static isDown (e) → {boolean}`

判断键盘是否按下方向下键

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | <optional> |

**Returns:** `boolean`

### `.isDragging`

**Signature:** `static isDragging () → {boolean}`

判断目前是否处于拖拽状态

**Returns:** `boolean`

### `.isEmptyObject`

**Signature:** `static isEmptyObject (obj) → {boolean}`

判断对象是否为空

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `obj` | any |  |

**Returns:** `boolean`

### `.isEnter`

**Signature:** `static isEnter (e) → {boolean}`

判断键盘是否按下 Enter 键

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | <optional> |

**Returns:** `boolean`

### `.isEsc`

**Signature:** `static isEsc (e) → {boolean}`

判断键盘四否按下 Esc 键

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | <optional> |

**Returns:** `boolean`

### `.isFunction`

**Signature:** `static isFunction (obj) → {obj}`

判断是否为函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `obj` | any | 判断对象 |

**Returns:** `obj`

### `.isImageComplete`

**Signature:** `static isImageComplete (image, node, view) → {boolean}`

判断图片有没有加载

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `image` | string |  |
| `node` | [ht.Node](ht.Node.md) | <optional> |
| `view` | [ht.graph.GraphView](ht.graph.GraphView.md) | <optional> |

**Returns:** `boolean`

### `.isInput`

**Signature:** `static isInput (e) → {boolean}`

判断对象是否为 INPUT / TEXTAREA / SELECT 节点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | any | <optional> |

**Returns:** `boolean`

### `.isIsolating`

**Signature:** `static isIsolating () → {boolean}`

判断目前系统是否处于隔离状态，处于隔离状态时host吸附和Group组等图元间的联动关系将会被停止

**Returns:** `boolean`

### `.isLeft`

**Signature:** `static isLeft (e) → {boolean}`

判断键盘是否按下方向左键

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | <optional> |

**Returns:** `boolean`

### `.isLeftButton`

**Signature:** `static isLeftButton (e) → {boolean}`

判断是否鼠标左键被按下

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | 事件对象 |

**Returns:** `boolean`

### `.isLoading`

**Signature:** `static isLoading () → {boolean}`

判断当前是否有资源正在加载

**Returns:** `boolean`

### `.isMiddleButton`

**Signature:** `static isMiddleButton (e) → {boolean}`

判断是否鼠标中键被按下

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | 事件对象 |

**Returns:** `boolean`

### `.isMouseEvent`

**Signature:** `static isMouseEvent (e) → {boolean}`

判断是否是鼠标事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | any | <optional> |

**Returns:** `boolean`

### `.isNumber`

**Signature:** `static isNumber (o) → {o}`

传入参数是否是数值

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `o` | any |  |

**Returns:** `o`

### `.isObject`

**Signature:** `static isObject (obj) → {boolean}`

传入参数是否是对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `obj` | any |  |

**Returns:** `boolean`

### `.isRight`

**Signature:** `static isRight (e) → {boolean}`

判断键盘是否按下方向右键

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | <optional> |

**Returns:** `boolean`

### `.isRightButton`

**Signature:** `static isRightButton (e) → {boolean}`

判断是否鼠标右键被按下

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | 事件对象 |

**Returns:** `boolean`

### `.isSelectAll`

**Signature:** `static isSelectAll (e) → {boolean}`

判断键盘是否按下 ctrl + A

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | <optional> |

**Returns:** `boolean`

### `.isShiftDown`

**Signature:** `static isShiftDown (e) → {boolean}`

判断Shift键是否被按下

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | <optional> |

**Returns:** `boolean`

### `.isSpace`

**Signature:** `static isSpace (e) → {boolean}`

判断键盘是否按下空格键

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | <optional> |

**Returns:** `boolean`

### `.isString`

**Signature:** `static isString (obj) → {obj}`

多段传入参数是否是字符串

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `obj` | any |  |

**Returns:** `obj`

### `.isToolTipShowing`

**Signature:** `static isToolTipShowing () → {boolean}`

判断ToolTip是否正在显示状态

**Returns:** `boolean`

### `.isTouchEvent`

**Signature:** `static isTouchEvent (e) → {boolean}`

判断是否是 touch 事件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | UIEvent | 事件对象 |

**Returns:** `boolean`

### `.isUp`

**Signature:** `static isUp (e) → {boolean}`

判断键盘是否按下方向上键

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | <optional> |

**Returns:** `boolean`

### `.layout`

**Signature:** `static layout (dom, rect) → {void}`

dom 节点使用矩形区域做布局

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `dom` | HTMLElement | DOM 节点 |
| `rect` | [Rect](global.md#Rect) | 矩形区域 |

**Returns:** `void`

### `.layout1`

**Signature:** `static layout (dom, x, y, width, height) → {void}`

dom 节点使用矩形区域做布局

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `dom` | HTMLElement |  |
| `x` | number |  |
| `y` | number |  |
| `width` | number |  |
| `height` | number |  |

**Returns:** `void`

### `.loadFbx`

**Signature:** `static loadFbx (fbxUrl, params) → {void}`

根据 url 加载 fbx 模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `fbxUrl` | string | fbx模型路径 |
| `params` | [LoadFbxParams](global.md#LoadFbxParams) | 解析模型参数 |

**Returns:** `void`

### `.loadFontFace`

**Signature:** `static loadFontFace (url, callback) → {void}`

加载字体

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `url` | string |  |
| `callback` | function | <optional> |

**Returns:** `void`

### `.loadGltf`

**Signature:** `static loadGltf (gltfUrl, params) → {void}`

根据 url 加载 gltf 模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gltfUrl` | string | gltf 模型路径 |
| `params` | [LoadGltfParams](global.md#LoadGltfParams) | 解析模型参数 |

**Returns:** `void`

### `.loadJS`

**Signature:** `static loadJS (urls, callback) → {void}`

加载 js 文件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `urls` | Array.<string> |  |
| `callback` | function | 回调 |

**Returns:** `void`

### `.loadObj`

**Signature:** `static loadObj (objUrl, mtlUrl, params) → {boolean}`

用于加载模型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `objUrl` | string | obj文件路径 |
| `mtlUrl` | string | mtl文件路径 |
| `params` | [LoadObjParams](global.md#LoadObjParams) | JSON 结构参数 |

**Returns:** `boolean`

### `.makeStateFul`

**Signature:** `static makeStateFul (prototype, bindings, snapProperties) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `prototype` | any |  |
| `bindings` | any |  |
| `snapProperties` | any | <optional> |

**Returns:** `void`

### `.moveDatas`

**Signature:** `static moveDatas (nodeList, x, y) → {void}`

移动节点

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `nodeList` | Array.<[ht.Node](ht.Node.md)> | 节点数字 |
| `x` | number | x轴移动距离 |
| `y` | number | y轴移动距离 |

**Returns:** `void`

### `.parse`

**Signature:** `static parse (str, option) → {any}`

解析 json 数据

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `str` | string |  |
| `option` | any | <optional> |

**Returns:** `any`

### `.parseFbx`

**Signature:** `static parseFbx (fbxContent, params) → {any}`

解析出 fbx 模型信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `fbxContent` | string
\|

ArrayBuffer | fbx 模型 |
| `params` | [ParseFbxParams](global.md#ParseFbxParams) |  |

**Returns:** `any`

### `.parseGltf`

**Signature:** `static parseGltf (gltfContent, params, callback) → {any}`

- 解析出 gltf 模型信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gltfContent` | ArrayBuffer |  |
| `params` | [ParseGltfParams](global.md#ParseGltfParams) |  |
| `callback` | function | <optional> |

**Returns:** `any`

### `.parseObj`

**Signature:** `static parseObj (objStr, mtlStr, params) → {any}`

解析 obj 和 mtl 文件loadObjParams

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `objStr` | string | obj文件路径 |
| `mtlStr` | string | mtl文件路径 |
| `params` | [ParseObjParams](global.md#ParseObjParams) | JSON 结构参数 |

**Returns:** `any`

### `.position3dToGis`

**Signature:** `static position3dToGis (p3, ellipsoid) → {any}`

将世界坐标转为经纬度

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `p3` | Array.<number> |  |
| `ellipsoid` | Ellipsoid | <optional> |

**Returns:** `any`

### `.preventDefault`

**Signature:** `static preventDefault (e) → {void}`

阻止事件的默认行为，常用于屏蔽触屏上默认DoubleTap缩放等行为

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `e` | Event | 事件对象 |

**Returns:** `void`

### `.registerEditInteractor3dModel`

**Signature:** `static registerEditInteractor3dModel (name, models) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `models` | any |  |

**Returns:** `void`

### `.registerEditInteractor3dModelFactory`

**Signature:** `static registerEditInteractor3dModelFactory (name, models) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `models` | any |  |

**Returns:** `void`

### `.registerEditInteractor3dModule`

**Signature:** `static registerEditInteractor3dModule (moduleName, module, beforeModule) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `moduleName` | string |  |
| `module` | any |  |
| `beforeModule` | string | <optional> |

**Returns:** `void`

### `.registerHeartbeat`

**Signature:** `static registerHeartbeat (callback, priority, onError) → {any}`

注册全局心跳函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `callback` | function |  |
| `priority` | number | <optional> |
| `onError` | function | <optional> |

**Returns:** `any`

### `.removeFontFace`

**Signature:** `static removeFontFace (font, del) → {void}`

移除附加字体

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `font` | any | 字体 |
| `del` | boolean | 是否 delete |

**Returns:** `void`

### `.removeHTML`

**Signature:** `static removeHTML (domElement) → {boolean}`

删除指定的DOM对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `domElement` | HTMLElement | DOM对象 |

**Returns:** `boolean`

### `.removeViewCreatedListener`

**Signature:** `static removeViewCreatedListener (listener) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listener` | function |  |

**Returns:** `void`

### `.setBatchInfo`

**Signature:** `static setBatchInfo (name, batchInfo) → {void}`

注册3d图元的批量信息，用于优化大数据量图元绘制性能，详细用法请参考批量手册

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 批量名 |
| `batchInfo` | any | 批量信息 |

**Returns:** `void`

### `.setBatchInfoMap`

**Signature:** `static setBatchInfoMap (name, info) → {void}`

根据批量名称设置批量数据信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 批量名称 |
| `info` | any | 批量信息 |

**Returns:** `void`

### `.setCanvas`

**Signature:** `static setCanvas (canvas, width, height, ratio) → {void}`

初始化一个 canvas 的尺寸

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `canvas` | HTMLCanvasElement |  |
| `width` | number |  |
| `height` | number |  |
| `ratio` | number | <optional> |

**Returns:** `void`

### `.setCompType`

**Signature:** `static setCompType (type, func) → {void}`

注册矢量组件类型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `type` | string | 类型名称 |
| `func` | any | 绘制函数，例：function(g, rect, comp, data, view)(); |

**Returns:** `void`

### `.setConnectAction`

**Signature:** `static setConnectAction (actionType, action, extraInfo) → {void}`

注册连接动作

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `actionType` | string |  |
| `action` | [ConnectActionFunc](global.md#ConnectActionFunc) |  |
| `extraInfo` | [ConnectActionExtraInfo](global.md#ConnectActionExtraInfo) | <optional> |

**Returns:** `void`

### `.setDevicePixelRatio`

**Signature:** `static setDevicePixelRatio (ratio) → {void}`

设置分辨率

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `ratio` | number |  |

**Returns:** `void`

### `.setEdgeType`

**Signature:** `static setEdgeType (type, func) → {void}`

注册连线类型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `type` | string | 连线类型名 |
| `func` | function | 决定连线走向的函数 |

**Returns:** `void`

### `.setHdrTexture`

**Signature:** `static setHdrTexture (name, url) → {void}`

注册 hdr

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 名称 |
| `url` | string | 资源路径 |

**Returns:** `void`

### `.setImage`

**Signature:** `static setImage (name, img) → {void}`

注册图片

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `img` | any | <optional> |

**Returns:** `void`

### `.setImage1`

**Signature:** `static setImage (name, width, height, img) → {void}`

注册图片

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `width` | number | <optional> |
| `height` | number | <optional> |
| `img` | any | <optional> |

**Returns:** `void`

### `.setImageCacheRule`

**Signature:** `static setImageCacheRule (url, cache) → {void}`

全局注册缓存的逻辑，这个方法更适用于项目已经完成要做后期优化，这样可以不用再去修改矢量内容，复杂的图纸运用，而不会因为定义在矢量上全局受影响

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `url` | string |  |
| `cache` | boolean
\|

function | <optional> |

**Returns:** `void`

### `.setIsolating`

**Signature:** `static setIsolating (isolating) → {void}`

设置系统的隔离状态，处于隔离状态时host吸附和Group组等图元间的联动关系将会被停止

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `isolating` | boolean | 新的状态 |

**Returns:** `void`

### `.setMaterial`

**Signature:** `static setMaterial (name, material) → {void}`

注册材质，请参考材质手册

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 材质名 |
| `material` | any |  |

**Returns:** `void`

### `.setMesh`

**Signature:** `static setMesh (name, Obj) → {void}`

注册 Mesh

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 名称 |
| `Obj` | [MeshConfig](global.md#MeshConfig) |  |

**Returns:** `void`

### `.setModel`

**Signature:** `static setModel (name, Obj) → {void}`

注册 Model

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `Obj` | [ModelConfig](global.md#ModelConfig) |  |

**Returns:** `void`

### `.setPropertyValue`

**Signature:** `static setPropertyValue (data, type, name, value) → {void}`

设置属性

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | [ht.DataModel](ht.DataModel.md)
\|

[ht.Data](ht.Data.md) | 节点或 dataModel |
| `type` | "style"
\|

"attr"
\|

"field" | 属性类型，dataModel 不支持 style 类型 |
| `name` | string | 属性名称 |
| `value` | any | 属性值 |

**Returns:** `void`

### `.setRenderLayerInfo`

**Signature:** `static setRenderLayerInfo (layerName, info) → {void}`

注册|修改渲染层级，HT内部预定义了两个layer信息，分别是main和top，两个层级对应的priority分别是：main：10000，top：10000000

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `layerName` | string |  |
| `info` | [RenderLayerInfo](global.md#RenderLayerInfo) | info 可定义属性有：priority优先等级，数值类型，值越大表示越上层；ignore是否忽略该层级的渲染，布尔类型； |

**Returns:** `void`

### `.setShader`

**Signature:** `static setShader (name, url, fs) → {void}`

注册 shader

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `url` | string |  |
| `fs` | any | <optional> |

**Returns:** `void`

### `.setShape3dModel`

**Signature:** `static setShape3dModel (name, model) → {void}`

注册3D模型，请参考modeling建模手册

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 模型名 |
| `model` | any | 模型内容 |

**Returns:** `void`

### `.setter`

**Signature:** `static setter (name) → {string}`

根据传入名称 property 返回一个 setProperty 方法名

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |

**Returns:** `string`

### `.setTgaTexture`

**Signature:** `static setTgaTexture (name, url) → {void}`

注册 tga

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string | 名称 |
| `url` | string | 资源路径 |

**Returns:** `void`

### `.setTrackType`

**Signature:** `static setTrackType (name, type) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `name` | string |  |
| `type` | any |  |

**Returns:** `void`

### `.showMessage`

**Signature:** `static showMessage (content, title, icon, region, fixedWidth, duration) → { ht.ui.Message }`

显示消息提醒

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `content` | any | <optional> |
| `title` | string | <optional> |
| `icon` | string | <optional> |
| `region` | string | <optional> |
| `fixedWidth` | number | <optional> |
| `duration` | number | <optional> |

**Returns:** `[ht.ui.Message](ht.ui.Message.md)`

### `.showToolTip`

**Signature:** `static showToolTip (eventOrPoint, innerHTML) → {void}`

显示ToolTip

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `eventOrPoint` | Event
\|

[Point3d](global.md#Point3d) | 鼠标事件对象或点坐标 |
| `innerHTML` | string | ToolTip的内容 |

**Returns:** `void`

### `.startAnim`

**Signature:** `static startAnim (paramObj) → { AnimInstance }`

启动动画

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `paramObj` | [AnimOption](global.md#AnimOption) | 动画配置对象，请参考入门手册中的动画属性 |

**Returns:** `[AnimInstance](global.md#AnimInstance)`

### `.startDragging`

**Signature:** `static startDragging (interactor, e) → {void}`

启动拖拽，自定义交互时可能用到

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `interactor` | any | 交互器 |
| `e` | Event | 事件对象 |

**Returns:** `void`

### `.stringify`

**Signature:** `static stringify (json, space, encode) → {string}`

将对象序列化为字符串

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `json` | any |  |
| `space` | string
\|

number | <optional> |
| `encode` | boolean | <optional> |

**Returns:** `string`

### `.successMessage`

**Signature:** `static successMessage (content, title, icon, region, fixedWidth, duration) → { ht.ui.Message }`

显示成功消息 showMessage 快捷方式，省略了 icon 参数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `content` | string | <optional> |
| `title` | string | <optional> |
| `icon` | string | <optional> |
| `region` | string | <optional> |
| `fixedWidth` | number | <optional> |
| `duration` | number | <optional> |

**Returns:** `[ht.ui.Message](ht.ui.Message.md)`

### `.toBoundaries`

**Signature:** `static toBoundaries (points, segments, resolution) → {Array.<number>}`

将不连续曲线转化成Graph3dView#setBoundaries(bs)需要的参数格式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `points` | Array.<[Point3d](global.md#Point3d)> | 曲线上的点坐标数组 |
| `segments` | Array.<number> | 曲线上的线段类型数组 |
| `resolution` | number | 曲线微分数 |

**Returns:** `Array.<number>`

### `.toCanvas`

**Signature:** `static toCanvas (image, width, height, stretch, data, view, color, ratio, blendMode) → {HTMLCanvasElement}`

将图片转换成Canvas对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `image` | any |  |
| `width` | number | <optional> |
| `height` | number | <optional> |
| `stretch` | string | <optional> |
| `data` | [ht.Data](ht.Data.md) | <optional> |
| `view` | any | <optional> |
| `color` | string | <optional> |
| `ratio` | number | <optional> |
| `blendMode` | string | <optional> |

**Returns:** `HTMLCanvasElement`

### `.toColorData`

**Signature:** `static toColorData (color) → {Array.<number>}`

将颜色转换为rgba格式

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 旧格式的颜色 |

**Returns:** `Array.<number>`

### `.toggleFullscreen`

**Signature:** `static toggleFullscreen (view) → {void}`

切换 HT 视图组件的全屏显示状态

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `view` | any | HT 视图组件，比如 ht.graph.GraphView, ht.widget.TreeView, ht.widget.BorderPane 等 |

**Returns:** `void`

### `.toGrayColor`

**Signature:** `static toGrayColor (color) → {string}`

传入一个颜色，获取灰化后的颜色

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `color` | string | 颜色 |

**Returns:** `string`

### `.toRoundedCorner`

**Signature:** `static toRoundedCorner (listOrNode, radius) → {any}`

将一组折线曲线化

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `listOrNode` | Array.<any>
\|

[ht.List](ht.List.md)
\|

[ht.Shape](ht.Shape.md) | 节点或者点数组 |
| `radius` | number | 拐角弧度， |

**Returns:** `any`

### `.transformVec`

**Signature:** `static transformVec (vec, matrix) → {any}`

将指定矢量或顶点，通过矩阵转换运算出变化后的新矢量或顶点位置

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `vec` | any |  |
| `matrix` | any |  |

**Returns:** `any`

### `.traverse`

**Signature:** `static traverse (data, preCallback, postCallback, childrenKey) → {void}`

深度遍历工具函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `data` | any |  |
| `preCallback` | function | <optional> |
| `postCallback` | function | <optional> |
| `childrenKey` | string | <optional> |

**Returns:** `void`

### `.unionPoint`

**Signature:** `static unionPoint (p1, p2) → { Rect }`

将点组合成矩形

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `p1` | [Point](global.md#Point)
\|

Array.<[Point](global.md#Point)> |  |
| `p2` | [Point](global.md#Point) | <optional> |

**Returns:** `[Rect](global.md#Rect)`

### `.unionRect`

**Signature:** `static unionRect (rect1, rect2) → { Rect }`

将两个矩形区域union融合成新的矩形区域

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `rect1` | [Rect](global.md#Rect) | 第一个矩形区域 |
| `rect2` | [Rect](global.md#Rect) | 第二个矩形区域 |

**Returns:** `[Rect](global.md#Rect)`

### `.unregisterHeartbeat`

**Signature:** `static unregisterHeartbeat (callback) → {void}`

取消注册全局心跳函数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `callback` | function | 心跳回调函数 |

**Returns:** `void`

### `.updateToolTipContent`

**Signature:** `static updateToolTipContent (content) → {void}`

更新 tooltip 的内容

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `content` | string | 内容 |

**Returns:** `void`

### `.warnMessage`

**Signature:** `static warnMessage (content, title, icon, region, fixedWidth, duration) → { ht.ui.Message }`

显示警告消息 showMessage 快捷方式，省略了 icon 参数

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `content` | string | <optional> |
| `title` | string | <optional> |
| `icon` | string | <optional> |
| `region` | string | <optional> |
| `fixedWidth` | number | <optional> |
| `duration` | number | <optional> |

**Returns:** `[ht.ui.Message](ht.ui.Message.md)`

### `.xhrLoad`

**Signature:** `static xhrLoad (urls, callback, option) → {void}`

异步加载文件

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `urls` | string
\|

Array.<string> |  |
| `callback` | function |  |
| `option` | any | <optional> |

**Returns:** `void`
