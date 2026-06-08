# Phonic Go OPW Native Mobile Projects

这个目录包含两套原生壳工程：

- `android/`
  Android Studio 工程，使用 `WebView` 加载本地 H5 资源
- `ios/`
  Xcode 工程，使用 `WKWebView` 加载本地 H5 资源

## 当前状态

- H5 资源已嵌入 Android 和 iOS 工程
- 根首页默认打开 `index.html`
- 小关答题页为 `play.html`

## 重要说明

- 这台机器当前没有完整 Android SDK / Gradle / Xcode GUI，因此这里生成的是可打开、可继续编译的原生工程
- Android 最终输出：
  - `APK`
  - `AAB`
- iOS 最终输出：
  - 真机调试包
  - `IPA`（需要 Apple 签名）

## 推荐验证顺序

1. 先用 Android Studio 打开 `android/`，运行到模拟器或真机
2. 再用 Xcode 打开 `ios/PhonicGoOPW.xcodeproj`，运行到模拟器或真机

## 已知提示

- H5 内的浏览器语音识别在原生 WebView 里兼容性可能弱于手机浏览器
- 如果后续要把“发音识别”做成正式商用体验，建议下一步接原生语音识别桥接
