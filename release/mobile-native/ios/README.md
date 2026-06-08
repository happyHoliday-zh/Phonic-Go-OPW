# Phonic Go OPW iOS Shell

这是一个原生 iOS `WKWebView` 壳工程，已经把当前 H5 小程序资源嵌入到 `PhonicGoOPW/public`。

## 打开方式

1. 用 Xcode 打开 `mobile-native/ios/PhonicGoOPW.xcodeproj`
2. 选择模拟器或真机
3. 运行工程

## 输出

- Debug 安装包：通过 Xcode 直接 Run 到模拟器或真机
- Release IPA：
  `Product > Archive`

## 说明

- 默认首页：`index.html`
- 小关页：`play.html`
- 已配置：
  - `NSMicrophoneUsageDescription`
  - `NSSpeechRecognitionUsageDescription`

- 如果后续要上真机/分发，需要在 Xcode 里补自己的 Team 和签名证书。
