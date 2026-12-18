# Codex Whip

An unofficial, open-source desktop desk toy for Codex users. Click or press **Space** on the canvas to flick a cartoon whip at a terminal icon. **Copy nudge** copies a short message in Vietnamese or English; paste and send it yourself if useful. This tool cannot speed up Codex or control any Codex session.

## Install with pip

Requires **Python 3.10+ with Tk** and **Git** on PATH. This project is not on PyPI; install from this repository.

Windows PowerShell:

```powershell
py -m pip install "git+https://github.com/nguyenvantuanhwork-art/codex-whip.git"
codex-whip
```

Linux/macOS: use `python3 -m pip` instead of `py -m pip`. If the command is not on PATH, run `py -m codex_whip` on Windows or `python3 -m codex_whip` elsewhere. If pip reports an externally managed environment, use a virtual environment instead of modifying the system Python. Check Tk with `py -m tkinter` or `python3 -m tkinter`; Tk is part of the Python installation, not a pip dependency.

Use the same install command with `--upgrade` to update. To remove it, run `py -m pip uninstall codex-whip` or `python3 -m pip uninstall codex-whip`.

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
