# ht.Request()

- URL: https://www.hightopo.com/guide/doc/ht.Request.html
- Version: v8.1.5
- Kind: api

## Methods

### `getClass`

**Signature:** `getClass () → {function}`

获取类声明(构造函数)

**Returns:** `function`

### `getClassName`

**Signature:** `getClassName () → {string}`

获取类全名

**Returns:** `string`

### `getMimeType`

**Signature:** `getMimeType () → {string}`

用于获取当前请求或响应的 MIME 类型

**Returns:** `string`

### `getResponseHeader`

**Signature:** `getResponseHeader (headerName) → {string}`

从 HTTP 响应中获取特定的头部信息

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `headerName` | string | 头部名称 |

**Returns:** `string`

### `getResponseText`

**Signature:** `getResponseText () → {string}`

获取 HTTP 响应的文本内容

**Returns:** `string`

### `getResponseType`

**Signature:** `getResponseType () → {string}`

用于获取 xhr 请求期望响应的数据类型

**Returns:** `string`

### `getStatus`

**Signature:** `getStatus () → {number}`

获取 HTTP 状态码

**Returns:** `number`

### `getSuperClass`

**Signature:** `getSuperClass () → {any}`

获取父类声明(构造函数)

**Returns:** `any`

### `getXhr`

**Signature:** `getXhr () → {XMLHttpRequest}`

获取底层 XMLHttpRequest (XHR) 对象

**Returns:** `XMLHttpRequest`

### `onerror`

**Signature:** `onerror () → {void}`

用于捕获和处理网络请求过程中发生的底层错误，可重写该方法来实现自定义的异常处理逻辑

**Returns:** `void`

### `onload`

**Signature:** `onload () → {void}`

在请求成功完成时执行的回调函数，可重写该方法来实现请求成功的处理逻辑

**Returns:** `void`

### `overrideMimeType`

**Signature:** `overrideMimeType (mimeType) → {void}`

在发送请求之前设置响应的 MIME 类型

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `mimeType` | string |  |

**Returns:** `void`

### `send`

**Signature:** `send (options) → {void}`

发送 HTTP 请求

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `options` | [RequestOptions](global.md#RequestOptions) | 请求的内容 |

**Returns:** `void`

### `setOverrideMimeType`

**Signature:** `setOverrideMimeType (mimeType) → {void}`

作用同 overrideMimeType

**Parameters**

| Name | Type | Description |
| --- | --- | --- |
| `mimeType` | string |  |

**Returns:** `void`
