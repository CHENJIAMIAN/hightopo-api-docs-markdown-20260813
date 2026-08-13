# ht.ui.Default

- URL: https://www.hightopo.com/guide/doc/ht.ui.Default.html
- Version: v8.1.5
- Kind: api

## Methods

### `.addLocaleCategory`

**Signature:** `static addLocaleCategory (locale, category, config) → {void}`

添加国际化内容

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `locale` | string | 语言 |
| `category` | string | 类别 |
| `config` | any | 国际化对象 |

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

### `.confirm`

**Signature:** `static confirm (content, title, type, acceptInput, okCallback, cancelCallback) → { ht.ui.Confirm }`

创建并显示 Confirm

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `content` | any | <optional> |
| `title` | string | <optional> |
| `type` | string | <optional> |
| `acceptInput` | boolean | <optional> |
| `okCallback` | function | <optional> |
| `cancelCallback` | function | <optional> |

**Returns:** `[ht.ui.Confirm](ht.ui.Confirm.md)`

### `.errorMessage`

**Signature:** `static errorMessage (content, title, icon, region, fixedWidth, duration) → { ht.ui.Message }`

显示错误消息 showMessage 快捷方式，省略了 icon 参数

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

### `.getBreakableTextSize`

**Signature:** `static getBreakableTextSize (font, text) → {Object}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `font` | string |  |
| `text` | string |  |

**Returns:** `Object`

### `.getColorMode`

**Signature:** `static getColorMode () → {string|"default"}`

获取颜色模式

**Returns:** `string`

### `.getLocale`

**Signature:** `static getLocale () → {string}`

获取当前语言

**Returns:** `string`

### `.getLocaleString`

**Signature:** `static getLocaleString (text, params, defaultValue) → {any}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `text` | string | <optional> |
| `params` | Array.<string>
\|

[IndefiniteQuantityConfig](global.md#IndefiniteQuantityConfig) | <optional> |
| `defaultValue` | string | <optional> |

**Returns:** `any`

### `.getUITheme`

**Signature:** `static getUITheme () → {any}`

获取主题配色

**Returns:** `any`

### `.infoMessage`

**Signature:** `static infoMessage (content, title, icon, region, fixedWidth, duration) → { ht.ui.Message }`

显示提示消息 showMessage 快捷方式，省略了 icon 参数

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

### `.invalidateLocale`

**Signature:** `static invalidateLocale (view) → {void}`

刷新组件国际化

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `view` | [ht.ui.View](ht.ui.View.md) | <optional> |

**Returns:** `void`

### `.isCorrectGradientPack`

**Signature:** `static isCorrectGradientPack (gradientPack) → {boolean}`

是否是正确的渐变集合

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `gradientPack` | any | 渐变集合 |

**Returns:** `boolean`

### `.overrideLocaleCategory`

**Signature:** `static overrideLocaleCategory (locale, category, config) → {void}`

覆盖国际化内容

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `locale` | string | 语言 |
| `category` | string | 类别 |
| `config` | any | 国际化对象 |

**Returns:** `void`

### `.registerLocale`

**Signature:** `static registerLocale (locale, configs) → {void}`

注册国际化语言

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `locale` | string |  |
| `configs` | any | <optional> |

**Returns:** `void`

### `.removeLocaleCategory`

**Signature:** `static removeLocaleCategory (locale, category) → {void}`

删除国际化内容

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `locale` | string | 语言 |
| `category` | string | 类别 |

**Returns:** `void`

### `.S`

**Signature:** `static S (text, params, defaultValue) → {any}`

获取本地化字符串对象

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `text` | string | <optional> |
| `params` | Array.<string>
\|

[IndefiniteQuantityConfig](global.md#IndefiniteQuantityConfig) | <optional> |
| `defaultValue` | string | <optional> |

**Returns:** `any`

### `.setColorMode`

**Signature:** `static setColorMode (colorMode, view) → {void}`

设置颜色模式，传入 view 可指定只对此组件及其子孙组件应用

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `colorMode` | string | 颜色模式 |
| `view` | [ht.ui.View](ht.ui.View.md) | 组件 |

**Returns:** `void`

### `.setColorMode1`

**Signature:** `static setColorMode (theme, replace, view) → {void}`

设置主题配色，传入 view 可指定只对此组件及其子孙组件应用

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `theme` | string |  |
| `replace` | boolean | <optional> |
| `view` | [ht.ui.View](ht.ui.View.md) | <optional> |

**Returns:** `void`

### `.setLocale`

**Signature:** `static setLocale (locale) → {void}`

设置当前语言

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `locale` | string | 语言 |

**Returns:** `void`

### `.setUniformLabelWidth`

**Signature:** `static setUniformLabelWidth (list, config) → {void}`

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `list` | [ht.List](ht.List.md) |  |
| `config` | any | <optional> |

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

### `.simpleConfirm`

**Signature:** `static simpleConfirm (content, type, okCallback, cancelCallback) → { ht.ui.Confirm }`

创建并显示简易 Confirm

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `content` | any | <optional> |
| `type` | string | <optional> |
| `okCallback` | function | <optional> |
| `cancelCallback` | function | <optional> |

**Returns:** `[ht.ui.Confirm](ht.ui.Confirm.md)`

### `.successMessage`

**Signature:** `static successMessage (content, title, icon, region, fixedWidth, duration) → { ht.ui.Message }`

显示成功消息 showMessage 快捷方式，省略了 icon 参数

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

### `.toDrawable`

**Signature:** `static toDrawable (value, cacheable) → { ht.ui.drawable.Drawable }`

将 #aabbcc, a.png 等转成 Drawable

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `value` | any |  |
| `cacheable` | boolean | <optional> |

**Returns:** `[ht.ui.drawable.Drawable](ht.ui.drawable.Drawable.md)`

### `.unregisterLocale`

**Signature:** `static unregisterLocale (locale) → {void}`

注销国际化语言

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `locale` | string | 语言 |

**Returns:** `void`

### `.warnMessage`

**Signature:** `static warnMessage (content, title, icon, region, fixedWidth, duration) → { ht.ui.Message }`

显示警告消息 showMessage 快捷方式，省略了 icon 参数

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
