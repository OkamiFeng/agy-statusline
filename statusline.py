#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import sys
import io
import json
import os
import time
import re

# Ensure UTF-8 output for Windows console compatibility
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

def fmt(n):
    if n >= 1048576:
        val = round(n / 1048576, 2)
        return f"{val}M"
    if n >= 1000:
        val = round(n / 1000, 1)
        return f"{val}k"
    return str(n)

def strip_ansi(text):
    ansi_escape = re.compile(r'\x1B(?:[@-Z\\-_]|\[[0-?]*[ -/]*[@-~])')
    return ansi_escape.sub('', text)

def get_char_width(c):
    # Emojis and Nerd Font glyphs that display as double-width
    if c in ('💬', '⚡', '🧠', '', '📁', '⏳', '👤', '⚠️'):
        return 2
    return 1

def get_str_width(s):
    return sum(get_char_width(c) for c in s)

def make_rainbow(text):
    # Soft rainbow colors (ANSI 256 color IDs)
    colors = [203, 215, 227, 119, 85, 39, 141, 207]
    result = ""
    color_idx = 0
    for char in text:
        if char == ' ':
            result += char
            continue
        color_id = colors[color_idx % len(colors)]
        result += f"\x1B[38;5;{color_id}m{char}"
        color_idx += 1
    result += "\x1B[0m"
    return result

def get_config_dir():
    script_dir = os.path.dirname(os.path.abspath(__file__))
    if os.path.exists(os.path.join(script_dir, "antigravity-oauth-token")):
        return script_dir
    home_dir = os.path.expanduser("~/.gemini/antigravity-cli")
    if os.path.exists(os.path.join(home_dir, "antigravity-oauth-token")):
        return home_dir
    return script_dir

def main():
    try:
        data = json.load(sys.stdin)
    except Exception as e:
        print(f"Error loading stdin: {e}", end='')
        return

    try:
        # Context window details
        cw = data.get('context_window', {})
        u = cw.get('used_percentage', 0.0)
        rem_pct = cw.get('remaining_percentage', 100.0 - u)
        i = cw.get('total_input_tokens', 0)
        o = cw.get('total_output_tokens', 0)
        k = cw.get('context_window_size', 1)
        used = int(u / 100 * k)
        
        # Current message usage
        current_usage = cw.get('current_usage', {})
        curr_in = current_usage.get('input_tokens', 0)
        curr_out = current_usage.get('output_tokens', 0)
        cache_create = current_usage.get('cache_creation_input_tokens', 0)
        cache_read = current_usage.get('cache_read_input_tokens', 0)

        # Terminal and Environment
        w = data.get('terminal_width', 80)
        product = data.get('product', 'antigravity-cli')
        m = data.get('model', {}).get('display_name', 'Unknown')
        model_id = data.get('model', {}).get('id', 'Unknown')
        p = data.get('plan_tier', 'free')
        s = data.get('agent_state', 'idle')
        v = data.get('version', '0.0.0')
        email = data.get('email', '')
        cwd = data.get('cwd', '')
        conv_id = data.get('conversation_id', 'unknown')

        # Agent Profile
        agent_data = data.get('agent')
        agent_name = ""
        if isinstance(agent_data, dict):
            agent_name = agent_data.get('name', '')
        elif agent_data is not None:
            agent_name = str(agent_data)

        # Workspace paths
        workspace = data.get('workspace', {})
        w_curr = workspace.get('current_dir', '')
        w_proj = workspace.get('project_dir', '')
        
        # VCS info
        vcs = data.get('vcs', {})
        vcs_branch = vcs.get('branch', '')
        vcs_client = vcs.get('client', '')
        vcs_dirty = vcs.get('dirty', False)
        vcs_type = vcs.get('type', '')

        # Artifacts
        artifacts = data.get('artifacts', [])
        artifact_count = data.get('artifact_count', len(artifacts))
        art_details = []
        for art in artifacts:
            uri = art.get('uri', '')
            art_name = os.path.basename(uri) if uri else 'unknown'
            art_details.append(f"{art_name}({art.get('status', 'done')})")
        
        # Tasks
        background_tasks = data.get('background_tasks', [])
        task_count = data.get('task_count', len(background_tasks))
        task_details = []
        for t in background_tasks:
            task_details.append(f"{t.get('name', 'task')}({t.get('status', 'running')})")
        
        # Subagents
        subagents = data.get('subagents', [])
        subagent_count = len(subagents)
        sub_details = []
        for sa in subagents:
            sub_details.append(f"{sa.get('name', 'agent')}({sa.get('role', 'role')}:{sa.get('status', 'running')})")
        
        # Sandbox status
        sandbox = data.get('sandbox', {})
        sandbox_enabled = sandbox.get('enabled', False)
        sandbox_net = sandbox.get('allow_network', False)
        
        # Pending count & Tool pending status
        pending_input_count = data.get('pending_input_count', 0)
        tool_confirmation_pending = data.get('tool_confirmation_pending', False)

        # Cache hit percentage
        cv = min(cache_read * 100 / max(i, 1), 100.0)
        if cv >= 99.95:
            ch = "{:.0f}".format(cv)
        elif cv >= 9.995:
            ch = "{:.1f}".format(cv)
        else:
            ch = "{:.2f}".format(cv)

        # Elapsed time tracking
        tf = os.path.join(os.environ.get('TEMP', '.'), f".agy_{conv_id[:8]}")
        if not os.path.exists(tf):
            try:
                with open(tf, 'w', encoding='utf-8') as f_time:
                    f_time.write(str(time.time()))
            except Exception:
                pass

        try:
            with open(tf, 'r', encoding='utf-8') as f_time:
                st = float(f_time.read().strip())
        except Exception:
            st = time.time()

        el = int(time.time() - st)
        h, rem = divmod(el, 3600)
        mi, se = divmod(rem, 60)
        ts = (f"{h}h" if h else "") + f"{mi:02d}m{se:02d}s"

        # Turns count from history
        script_dir = os.path.dirname(os.path.abspath(__file__))
        history_path = os.path.join(script_dir, "history.jsonl")
        if not os.path.exists(history_path):
            gemini_dir = os.path.dirname(script_dir)
            possible_dirs = ["antigravity-cli", "antigravity", "antigravity-ide"]
            for p_dir in possible_dirs:
                p_path = os.path.join(gemini_dir, p_dir, "history.jsonl")
                if os.path.exists(p_path):
                    history_path = p_path
                    break

        current_turns = 0
        if os.path.exists(history_path):
            try:
                with open(history_path, 'r', encoding='utf-8') as f_hist:
                    for line in f_hist:
                        line = line.strip()
                        if not line:
                            continue
                        try:
                            entry = json.loads(line)
                            if entry.get('conversationId') == conv_id:
                                current_turns += 1
                        except Exception:
                            pass
            except Exception:
                pass

        # ANSI Colors
        e = chr(27)
        R = e + '[0m'
        B = e + '[1m'
        D = e + '[2m'
        I = e + '[3m'

        FG_GREEN = e + '[92m'
        FG_YELLOW = e + '[93m'
        FG_CYAN = e + '[96m'
        FG_MAGENTA = e + '[95m'
        FG_WHITE = e + '[97m'
        FG_RED = e + '[91m'
        FG_GRAY = e + '[90m'

        CLR_ORANGE = e + '[38;5;208m'
        CLR_PURPLE = e + '[38;5;141m'
        CLR_PINK = e + '[38;5;211m'
        CLR_TEAL = e + '[38;5;43m'
        CLR_BLUE = e + '[38;5;39m'
        CLR_GOLD = e + '[38;5;220m'

        # ─── LINE 1 LEFT (靠左) ────────────────────────────────────────────────
        # State & Tool Pending Approval
        if tool_confirmation_pending:
            state_str = f"{FG_RED}{B}⚠️ PENDING APPROVAL{R}"
        else:
            state_icons = {'idle': '●', 'thinking': '◆', 'running': '⚙', 'working': '⚙', 'streaming': '◆', 'tool_use': '🔧', 'error': '⚠️'}
            state_colors = {'idle': FG_GREEN, 'thinking': FG_YELLOW, 'running': FG_CYAN, 'working': FG_CYAN, 'streaming': FG_YELLOW, 'tool_use': FG_MAGENTA, 'error': FG_RED}
            s_lower = s.lower()
            icon = state_icons.get(s_lower, '⏳')
            color = state_colors.get(s_lower, FG_WHITE)
            state_str = f"{color}{B}{icon} {s.upper()}{R}"

        LINE1_L = f"{FG_GRAY}╭─{R} {state_str} {D}|{R} 💬 {CLR_GOLD}{current_turns}{R} {D}|{R} ⏳ {FG_WHITE}{ts}{R}"

        # ─── LINE 1 RIGHT (靠右) ───────────────────────────────────────────────
        bw = 10
        fl = round(u / 100 * bw)
        fl = max(0, min(fl, bw))
        cc = FG_GREEN if u < 50 else (FG_YELLOW if u < 80 else FG_RED)
        fb = '█'
        eb = '░'
        bar = cc + fb * fl + D + eb * (bw - fl) + R

        msg_str = f"↓{CLR_ORANGE}{fmt(curr_in)}{R} {D}↑{R}{CLR_BLUE}{fmt(curr_out)}{R}"
        cache_str = f"⚡{FG_GREEN}{ch}%{R}"
        tot_str = f"↓{FG_YELLOW}{fmt(i)}{R} {D}↑{R}{FG_CYAN}{fmt(o)}{R}"

        LINE1_R = f"{CLR_PURPLE}{I}🧠 {m}{R}{bar} {cc}{u:.1f}%{R} {D}({fmt(used)}/{fmt(k)}){R} {D}|{R} {msg_str} {D}|{R} {cache_str} {D}|{R} {tot_str}"

        # ─── LINE 2 LEFT (靠左) ────────────────────────────────────────────────
        # 将 plan 名字前的图标更换为单宽度星光图标 ✦ (代表 Google AI / Gemini)
        plan_str = f"✦ {make_rainbow(p)}"
        ver_str = f"{FG_GRAY}v{v}{R}"

        LINE2_L = f"{FG_GRAY}╰─{R} {plan_str} {D}|{R} {ver_str}"

        # ─── LINE 2 RIGHT (靠右) ───────────────────────────────────────────────
        art_list_str = f"[{','.join(art_details)}]" if art_details else ""
        art_str = f"{FG_GRAY}artifacts{R} {CLR_GOLD}{artifact_count}{art_list_str}{R}"

        sub_list_str = f"[{','.join(sub_details)}]" if sub_details else ""
        sub_str = f"{FG_GRAY}subagents{R} {CLR_PINK}{subagent_count}{sub_list_str}{R}"

        task_list_str = f"[{','.join(task_details)}]" if task_details else ""
        task_str = f"{FG_GRAY}tasks{R} {CLR_ORANGE}{task_count}{task_list_str}{R}"

        pending_str = f"{FG_GRAY}pending{R} {CLR_ORANGE}{pending_input_count}{R}"

        net_status = "(net)" if sandbox_net else "(offline)"
        sb_str = f"{FG_GRAY}sandbox{R} {FG_GREEN if sandbox_enabled else FG_RED}{B}{'ON' if sandbox_enabled else 'OFF'}{R} {FG_GRAY}{net_status}{R}"

        LINE2_R = f"{art_str} {D}|{R} {sub_str} {D}|{R} {task_str} {D}|{R} {pending_str} {D}|{R} {sb_str}"

        # ─── Layout Output with Padding ───────────────────────────────────────
        if w >= 60:
            len_l1 = get_str_width(strip_ansi(LINE1_L))
            len_r1 = get_str_width(strip_ansi(LINE1_R))
            pad1 = max(1, w - len_l1 - len_r1)

            len_l2 = get_str_width(strip_ansi(LINE2_L))
            len_r2 = get_str_width(strip_ansi(LINE2_R))
            pad2 = max(1, w - len_l2 - len_r2)

            print(f"{LINE1_L}{' ' * pad1}{LINE1_R}\n{LINE2_L}{' ' * pad2}{LINE2_R}", end='')
        else:
            # Narrow layout fallback
            compact_line1 = f"{state_str} {CLR_PURPLE}🧠{m}{R}"
            compact_line2 = f"{FG_GRAY}ctx{R} {cc}{u:.1f}%{R} {FG_GRAY}·{R} {task_str}"
            print(f"{compact_line1}\n{compact_line2}", end='')

    except Exception as e:
        print(f"Statusline display error: {e}", end='')

if __name__ == '__main__':
    main()
