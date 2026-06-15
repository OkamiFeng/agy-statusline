<div align="center">

<img src="https://antigravity.google/assets/image/antigravity-logo.png" alt="Antigravity CLI" width="80">

# agy-statusline

**专为 [Antigravity CLI](https://antigravity.google) 打造的富信息实时双行状态栏**

[![Python](https://img.shields.io/badge/Python-3.6+-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows-0078D4?style=flat-square&logo=windows&logoColor=white)](https://www.microsoft.com/windows)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

[English](README.md)

> **仓库地址：** [github.com/OkamiFeng/agy-statusline](https://github.com/OkamiFeng/agy-statusline)

</div>

---

![agy-statusline 截图](statusline.png)

---

## 这是什么？

**agy-statusline** 是专为 [Antigravity CLI](https://antigravity.google)（Google 的 AI 编程助手）定制的 `statusLine` 脚本。它在终端底部渲染一个漂亮的双行状态栏，让你在每一轮对话中都能一眼掌握最关键的信息。

> **平台说明：** 本脚本在 **Windows** 上开发并测试通过。在 macOS/Linux 上可能可以运行，但不作保证。

## 功能一览

| 信息块 | 说明 |
|---|---|
| **Agent 状态** | `IDLE / THINKING / WORKING / TOOL_USE`，带颜色区分 |
| **工具待确认** ⚠️ | 等待你确认操作时，红色高亮显示 `PENDING APPROVAL` |
| **对话轮数** 💬 | 本次会话累计的对话轮数 |
| **已用时** ⏳ | 会话开始至今的经过时间 |
| **模型** 🧠 | 当前使用的模型名称（斜体，紫色） |
| **上下文条** | 10格填充进度条 + 使用百分比 + 已用/总 Token 数 |
| **本轮用量** | 本轮输入 ↓ 和输出 ↑ 的 Token 数 |
| **缓存命中率** ⚡ | 当前消息的缓存读取百分比 |
| **累计 Token** | 整个会话的总输入/输出 Token 数 |
| **订阅套餐** ✦ | 你的订阅等级，显示为柔和彩虹色 |
| **版本** | CLI 版本号 |
| **Artifacts / Subagents / Tasks** | 实时数量及详情 |
| **待处理消息数** | 尚未处理的用户排队消息数 |
| **沙箱状态** | ON/OFF 及网络访问状态 |
| **窄屏模式** | 终端宽度小于 60 时自动切换为紧凑布局 |

## 环境要求

- 已安装并运行 [Antigravity CLI](https://antigravity.google)
- PATH 中有 **Python 3.6+**

## 安装方法

### 第一步 — 复制脚本

将 `statusline.py` 复制到 Antigravity CLI 的配置目录：

```
%USERPROFILE%\.gemini\antigravity-cli\statusline.py
```

例如：`C:\Users\你的用户名\.gemini\antigravity-cli\statusline.py`

### 第二步 — 编辑 `settings.json`

打开 `%USERPROFILE%\.gemini\antigravity-cli\settings.json`，添加 `statusLine` 配置块：

```json
{
  "statusLine": {
    "type": "command",
    "command": "python C:/Users/你的用户名/.gemini/antigravity-cli/statusline.py",
    "enabled": true
  }
}
```

> ⚠️ 请使用**完整绝对路径**，并使用**正斜杠 `/`**。将 `你的用户名` 替换为你实际的 Windows 用户名。

### 第三步 — 重启 Antigravity CLI

退出并重新启动 CLI，状态栏将出现在终端底部。

> **注意：** 状态栏需要至少**发送一条对话消息**后才能正确显示。  
> 在发送第一条消息之前看到错误或乱码输出是**正常现象** — 这是因为 CLI 还没有向脚本传入任何 JSON 数据。

### 一键安装（Windows PowerShell）

也可以使用内置的安装脚本，它会自动复制文件并修改 `settings.json`：

```powershell
git clone https://github.com/OkamiFeng/agy-statusline.git
cd agy-statusline
.\install.ps1
```

## 工作原理

Antigravity CLI 在每一轮对话中都会将一个 JSON 数据包通过管道传给你的 `statusLine` 命令。`statusline.py` 从 `stdin` 读取该数据包，解析所有字段，并将格式化后的双行 ANSI 字符串输出到 `stdout`。CLI 随后将这段输出渲染到终端底部。

## 自定义

所有渲染逻辑都在 `statusline.py` 中，刻意保持为单文件便于修改：

- 通过编辑 `LINE1_L / LINE1_R / LINE2_L / LINE2_R` 变量来增删信息块
- 修改约第 205 行附近的 ANSI 颜色常量来调整配色
- 调整 `make_rainbow()` 中的调色板

## 许可证

MIT
