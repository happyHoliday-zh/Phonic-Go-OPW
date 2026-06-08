# Phonic Go

一个可直接拷贝到其他机器使用的自然拼读小游戏。项目是纯静态页面，音频资源全部在本地目录中，不依赖外网字体或第三方服务。

## 现在支持什么

- 单选分组：首页一次只练一个分组
- 自动播题：进入每一题会自动播放一次发音
- 同音多选：同一个发音对应多个拼写时，必须全部选对才进入下一题
- 本地音频：所有题目都使用本地 `mp3`
- 离线可用：断网也能打开
- 局域网访问：可在同一 Wi‑Fi 下让手机或其他电脑访问
- `OPW1 Sounds`：Oxford Phonics World 1 字母发音练习
- `OPW1 Vocabulary`：Oxford Phonics World 1 词汇练习，每局随机 20 词，选项统一为图片或单词

## 拷贝到其他机器怎么用

只需要把整个 `Phonic-Go` 文件夹完整复制过去，不要漏掉 `individualsound`、`opw1-assets` 和 `opw1-data.js`。

目录结构：

```text
Phonic-Go/
├── index.html
├── opw1-data.js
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
7. `OPW1 Vocabulary` 每局随机抽 20 个词，且图片题会更常见

## 当前分组题量

- `Short Vowels`: 5 题
- `Magic-e (Long Vowels)`: 4 题
- `R-Controlled Vowels`: 3 题
- `Vowel Teams`: 3 题
- `More Vowel Teams`: 3 题
- `OPW1 Sounds`: 26 题
- `OPW1 Vocabulary`: 20 题

## 如果要自定义内容

### 修改分组

编辑 [index.html](/Users/cloud/Desktop/game/Phonic-Go-OPW/index.html) 中的 `GROUPS` 数组。

### 替换音频

1. 把新的 `mp3` 放进 `individualsound/`
2. 保持文件名和 `GROUPS` 里的 `file` 或 `files` 一致
3. 刷新页面即可

## 兼容性

- 推荐浏览器：Chrome、Edge、Safari
- 需要支持现代 JavaScript 和 HTML5 音频

## 备注

- 这个版本已经去掉了 Google Fonts 外链，复制到离线机器也能正常显示
- 如果你要发给别人，直接打包整个 `Phonic-Go` 文件夹即可
