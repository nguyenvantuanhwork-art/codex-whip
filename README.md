# Codex Whip

An unofficial, open-source desktop desk toy for Codex users. Click or press **Space** on the canvas to flick a cartoon whip at a terminal icon. **Copy nudge** copies a short message in Vietnamese or English; paste and send it yourself if useful. This tool cannot speed up Codex or control any Codex session.

## Run from source

Requires **Python 3.10+ with Tk**. No pip packages. On Windows, open a terminal in this folder:

```powershell
py codex_whip.py
```

On Linux/macOS: `python3 codex_whip.py`. If Tk is missing, install it for your Python distribution; verify with `python -m tkinter` (or `py -m tkinter` on Windows). **Pin** requests always-on-top from the window manager; **Reduce motion** shows a brief static impact pose.

## Scope and privacy

This version runs as a small resizable window, not a systemwide transparent overlay. No global shortcuts, keyboard injection, telemetry, network calls, reading project data, command execution, or automatic pasting. Nothing is sent to Codex from this app. It only writes to the clipboard when you press Copy.

## Verify

```sh
python codex_whip.py --check
python -m unittest -v
```

MIT. The visual idea is inspired by [OpenWhip](https://github.com/GitFrog1111/OpenWhip); the implementation, UI and drawings here are independent. Not affiliated with OpenAI.
