<div align="center">

<img src="https://img.shields.io/badge/Antigravity_CLI-statusline-blueviolet?style=for-the-badge&logo=python&logoColor=white" alt="agy-statusline">

**agy-statusline** · A rich, real-time status bar for [Antigravity CLI](https://github.com/google-deepmind/antigravity-cli)

[English](#english) · [中文](#中文)

</div>

---

## English

### What is this?

**agy-statusline** is a custom `statusLine` script for Antigravity CLI (the Google DeepMind AI coding assistant). It renders a beautiful two-line status bar in your terminal, surfacing the information you care about most — at a glance, every turn.

### Preview

```
╭─ ● IDLE | 💬 42 | ⏳ 01m23s                🧠 Claude Sonnet 4.6 (Thinking)██████████░░  8.4%  ↓63k ↑346 | ⚡32.90% | ↓88k ↑61k
╰─ ✦ P r o  | v2026.04.15               artifacts 0 | subagents 0 | tasks 0 | pending 0 | sandbox OFF (offline)
```

### Features

| Segment | Details |
|---|---|
| **Agent State** | `IDLE / THINKING / WORKING / TOOL_USE` with color coding |
| **Tool Approval** | Flashes `⚠️ PENDING APPROVAL` in red when waiting for your confirmation |
| **Turns** 💬 | Total conversation turns in this session |
| **Elapsed Time** ⏳ | Time elapsed since the session started |
| **Model** 🧠 | Active model name (italic, purple) |
| **Context Bar** | 10-block fill bar + percentage + used/total tokens |
| **Message Usage** | Per-turn input ↓ and output ↑ token counts |
| **Cache Hit** ⚡ | Cache read percentage for the current message |
| **Cumulative Tokens** | Session-total input/output tokens |
| **Plan Tier** ✦ | Your subscription tier in soft rainbow colors |
| **Version** | CLI version string |
| **Artifacts / Subagents / Tasks** | Live counts with details |
| **Pending Input** | Queued user messages not yet processed |
| **Sandbox Status** | ON/OFF and network access indicator |
| **Narrow fallback** | Compact layout for terminals < 60 chars wide |

### Requirements

- **Antigravity CLI** installed and configured
- **Python 3.6+** available in PATH

### Installation

#### Linux / macOS (one-liner)

```bash
git clone https://github.com/YOUR_USERNAME/agy-statusline.git
cd agy-statusline
bash install.sh
```

#### Windows (PowerShell)

```powershell
git clone https://github.com/YOUR_USERNAME/agy-statusline.git
cd agy-statusline
.\install.ps1
```

#### Manual

1. Copy `statusline.py` to `~/.gemini/antigravity-cli/statusline.py`
2. Add the following to `~/.gemini/antigravity-cli/settings.json`:

```json
{
  "statusLine": {
    "type": "command",
    "command": "python3 ~/.gemini/antigravity-cli/statusline.py",
    "enabled": true
  }
}
```

> **Windows users:** replace `python3` with `python`, and use a full absolute path such as `C:/Users/YOU/.gemini/antigravity-cli/statusline.py`.

3. Restart Antigravity CLI.

### How it works

Antigravity CLI pipes a JSON payload to your `statusLine` command on every turn. `statusline.py` reads this payload from `stdin`, parses all available fields, and prints a formatted two-line string to `stdout`. The CLI then renders that output at the bottom of the terminal.

See [`ref/statusline.md`](ref/statusline.md) for the full list of available JSON fields.

### Customization

All rendering logic is in `statusline.py`. The file is intentionally kept as a single self-contained script. Feel free to:

- Add or remove segments by editing the `LINE1_L / LINE1_R / LINE2_L / LINE2_R` variables
- Change colors by tweaking the ANSI color constants near line 205
- Adjust the rainbow color palette in `make_rainbow()`

### License

MIT

---

## 中文

### 这是什么？

**agy-statusline** 是专为 Antigravity CLI（Google DeepMind AI 编程助手）定制的 `statusLine` 脚本。它在终端底部渲染一个漂亮的两行状态栏，让你在每一轮对话中都能一眼掌握最关键的信息。

### 预览

```
╭─ ● IDLE | 💬 42 | ⏳ 01m23s                🧠 Claude Sonnet 4.6 (Thinking)██████████░░  8.4%  ↓63k ↑346 | ⚡32.90% | ↓88k ↑61k
╰─ ✦ P r o  | v2026.04.15               artifacts 0 | subagents 0 | tasks 0 | pending 0 | sandbox OFF (offline)
```

### 功能一览

| 信息块 | 说明 |
|---|---|
| **Agent 状态** | `IDLE / THINKING / WORKING / TOOL_USE`，带颜色区分 |
| **工具待确认** | 等待你确认操作时，红色高亮显示 `⚠️ PENDING APPROVAL` |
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

### 环境要求

- 已安装并配置 **Antigravity CLI**
- PATH 中有 **Python 3.6+**

### 安装方式

#### Linux / macOS（一键安装）

```bash
git clone https://github.com/YOUR_USERNAME/agy-statusline.git
cd agy-statusline
bash install.sh
```

#### Windows（PowerShell）

```powershell
git clone https://github.com/YOUR_USERNAME/agy-statusline.git
cd agy-statusline
.\install.ps1
```

#### 手动安装

1. 将 `statusline.py` 复制到 `~/.gemini/antigravity-cli/statusline.py`
2. 在 `~/.gemini/antigravity-cli/settings.json` 中添加以下配置：

```json
{
  "statusLine": {
    "type": "command",
    "command": "python3 ~/.gemini/antigravity-cli/statusline.py",
    "enabled": true
  }
}
```

> **Windows 用户：** 将 `python3` 替换为 `python`，并使用完整绝对路径，例如 `C:/Users/你的用户名/.gemini/antigravity-cli/statusline.py`。

3. 重启 Antigravity CLI。

### 工作原理

Antigravity CLI 在每一轮对话中都会将一个 JSON 数据包通过管道传给你的 `statusLine` 命令。`statusline.py` 从 `stdin` 读取该数据包，解析所有字段，并将格式化后的两行字符串输出到 `stdout`。CLI 随后将这段输出渲染到终端底部。

完整的 JSON 字段说明请参见 [`ref/statusline.md`](ref/statusline.md)。

### 自定义

所有渲染逻辑都在 `statusline.py` 中，刻意保持为单文件便于修改：

- 通过编辑 `LINE1_L / LINE1_R / LINE2_L / LINE2_R` 变量来增删信息块
- 修改约第 205 行附近的 ANSI 颜色常量来调整配色
- 调整 `make_rainbow()` 中的调色板

### 许可证

MIT
