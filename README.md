<div align="center">

<img src="https://antigravity.google/assets/image/antigravity-logo.png" alt="Antigravity CLI" width="80">

# agy-statusline

**A rich, real-time two-line status bar for [Antigravity CLI](https://antigravity.google)**

[![Python](https://img.shields.io/badge/Python-3.6+-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows-0078D4?style=flat-square&logo=windows&logoColor=white)](https://www.microsoft.com/windows)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

[中文文档](README.zh.md)

> **Repository:** [github.com/OkamiFeng/agy-statusline](https://github.com/OkamiFeng/agy-statusline)

</div>

---

![agy-statusline screenshot](statusline.png)

---

## What is this?

**agy-statusline** is a custom `statusLine` script for [Antigravity CLI](https://antigravity.google) (Google's AI coding assistant). It renders a beautiful two-line status bar at the bottom of your terminal, surfacing everything you care about — at a glance, every turn.

> **Platform note:** This script was developed and tested on **Windows**. It may work on macOS/Linux but is not guaranteed.

## Features

| Segment | Details |
|---|---|
| **Agent State** | `IDLE / THINKING / WORKING / TOOL_USE` with distinct color coding |
| **Tool Approval** ⚠️ | Flashes `PENDING APPROVAL` in red when waiting for your confirmation |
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

## Requirements

- [Antigravity CLI](https://antigravity.google) installed and running
- **Python 3.6+** available in PATH

## Installation

### Step 1 — Copy the script

Copy `statusline.py` to your Antigravity CLI config directory:

```
%USERPROFILE%\.gemini\antigravity-cli\statusline.py
```

For example: `C:\Users\YourName\.gemini\antigravity-cli\statusline.py`

### Step 2 — Edit `settings.json`

Open `%USERPROFILE%\.gemini\antigravity-cli\settings.json` and add a `statusLine` block:

```json
{
  "statusLine": {
    "type": "command",
    "command": "python C:/Users/YourName/.gemini/antigravity-cli/statusline.py",
    "enabled": true
  }
}
```

> ⚠️ Use the **full absolute path** with **forward slashes**. Replace `YourName` with your actual Windows username.

### Step 3 — Restart Antigravity CLI

Quit and relaunch the CLI. The statusline will appear at the bottom of the terminal.

> **Note:** The statusline requires at least **one conversation turn** to display correctly.  
> It is **normal** to see an error or garbled output before you send your first message — this is expected behavior as the CLI hasn't piped any JSON data to the script yet.

### One-click installer (Windows PowerShell)

Alternatively, run the included installer script which copies the file and patches `settings.json` automatically:

```powershell
git clone https://github.com/OkamiFeng/agy-statusline.git
cd agy-statusline
.\install.ps1
```

## How it works

Antigravity CLI pipes a JSON payload to your `statusLine` command on every turn. `statusline.py` reads this payload from `stdin`, parses all available fields, and prints a formatted two-line ANSI string to `stdout`. The CLI then renders that string at the bottom of the terminal.

For the full list of available JSON fields, see the [official statusLine documentation](https://antigravity.google/docs).

## Customization

All rendering logic lives in `statusline.py` — a single self-contained script. Feel free to:

- Add or remove segments by editing the `LINE1_L / LINE1_R / LINE2_L / LINE2_R` variables
- Change colors by tweaking the ANSI color constants near line 205
- Adjust the rainbow color palette in `make_rainbow()`

## License

MIT
