# Phonic Go OPW Android Shell

这是一个原生 Android WebView 壳工程，已经把当前 H5 小程序资源嵌入到 `app/src/main/assets/public`。

## 打开方式

1. 用 Android Studio 打开 `mobile-native/android`
2. 等待 Gradle Sync 完成
3. 运行到模拟器或真机

## 输出

- Debug APK:
  `app/build/outputs/apk/debug/app-debug.apk`
- Release APK / AAB:
  在 Android Studio 里执行 `Build > Generate Signed Bundle / APK`

## 说明

- 默认首页：`index.html`
- 小关页：`play.html`
- 已申请：
  - `INTERNET`
  - `RECORD_AUDIO`

- 如果 WebView 内的浏览器语音识别兼容性不够稳定，建议后续接入原生语音能力桥接。
