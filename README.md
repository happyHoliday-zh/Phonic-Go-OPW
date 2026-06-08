# Phonic Go

一个可直接拷贝到其他机器使用的自然拼读小游戏。项目是纯静态页面，不依赖外网字体或第三方服务；其中 OPW1 使用本地素材，OPW2-OPW5 使用已整理好的教材图片和音频链接。

## 现在支持什么

- 单选分组：首页一次只练一个分组
- 自动播题：进入每一题会自动播放一次发音
- 同音多选：同一个发音对应多个拼写时，必须全部选对才进入下一题
- 本地音频：原有自然拼读分组和 `OPW1` 使用本地 `mp3`
- 教材扩展：已加入 `OPW1` 到 `OPW5` 的 `Sounds` 和 `Vocabulary`
- 统一出题：词汇题每局随机抽 20 个词，且同一题的选项要么全是图片，要么全是单词
- 局部离线：原有分组和 `OPW1` 可离线打开，`OPW2-OPW5` 需要联网加载教材图片和音频
- 局域网访问：可在同一 Wi‑Fi 下让手机或其他电脑访问
- `OPW1 Sounds` 到 `OPW5 Sounds`：按册练习该册发音重点
- `OPW1 Vocabulary` 到 `OPW5 Vocabulary`：按册练习该册词汇

## 拷贝到其他机器怎么用

只需要把整个 `Phonic-Go` 文件夹完整复制过去，不要漏掉 `individualsound`、`opw1-assets`、`opw1-data.js` 和 `opw-books-data.js`。

目录结构：

```text
Phonic-Go/
├── index.html
├── opw1-data.js
├── opw-books-data.js
├── opw1-assets/
├── serve.py
├── start.command
├── start.sh
├── start.bat
└── individualsound/
```

## 方式 1：直接打开，零依赖

适合单机本地使用。

1. 双击 `index.html`
2. 用浏览器打开后直接开始游戏

说明：
- 这种方式不需要安装 Python 或 Node
- 如果浏览器限制自动播放，点一次 `Start Game` 之后后续题目一般会正常播音
- 如果练习 `OPW2-OPW5`，请保证网络可用
- 这种方式不能给同局域网其他设备访问

## 方式 2：局域网访问，推荐

适合让手机、平板或其他电脑一起访问。

### macOS

1. 双击 `start.command`
2. 终端会显示本机地址和局域网地址
3. 同一 Wi‑Fi 下的其他设备打开显示出的 `LAN IP`

如果第一次双击提示权限问题，可在终端执行：

```bash
chmod +x start.command start.sh
```

然后再双击。

### Windows

1. 双击 `start.bat`
2. 如果电脑装了 Python，会自动启动服务
3. 浏览器打开终端里显示的地址

### Linux / macOS 终端

```bash
cd Phonic-Go
python3 serve.py --port 8080
```

或：

```bash
cd Phonic-Go
./start.sh
```

## 游戏规则

1. 首页选择一个发音组
2. 点击 `Start Game`
3. 每题会自动播放一次发音
4. 单音题选一个答案即可
5. 同音题需要把所有正确拼写都选出来
6. 进度条按当前分组的实际题量计算
7. 词汇题每局随机抽 20 个词，且图片题会更常见
8. 图片题只显示图片，不显示单词

## 当前分组题量

- `Short Vowels`: 5 题
- `Magic-e (Long Vowels)`: 4 题
- `R-Controlled Vowels`: 3 题
- `Vowel Teams`: 3 题
- `More Vowel Teams`: 3 题
- `OPW1 Sounds`: 26 题
- `OPW1 Vocabulary`: 20 题
- `OPW2 Sounds`: 8 题
- `OPW2 Vocabulary`: 20 题
- `OPW3 Sounds`: 8 题
- `OPW3 Vocabulary`: 20 题
- `OPW4 Sounds`: 8 题
- `OPW4 Vocabulary`: 20 题
- `OPW5 Sounds`: 8 题
- `OPW5 Vocabulary`: 20 题

## 如果要自定义内容

### 修改分组

编辑 [index.html](/Users/cloud/Desktop/game/Phonic-Go-OPW1-5/index.html) 中的 `LEGACY_GROUPS`，或调整 `opw-books-data.js` 中的教材数据。

### 替换音频

1. 把新的 `mp3` 放进 `individualsound/`
2. 保持文件名和 `GROUPS` 里的 `file` 或 `files` 一致
3. 刷新页面即可

## 兼容性

- 推荐浏览器：Chrome、Edge、Safari
- 需要支持现代 JavaScript 和 HTML5 音频

## 备注

- 这个版本已经去掉了 Google Fonts 外链，复制到离线机器也能正常显示
- `OPW2-OPW5` 的素材来源于已整理的公开教材词表页，因此首次使用这些分组时需要联网
- 如果你要发给别人，直接打包整个 `Phonic-Go` 文件夹即可
