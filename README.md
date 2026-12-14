# PowerToys Run Browse

> A small keyboard-first launcher for the web searches and clipboard actions you repeat every day.

PowerToys Run Browse gives common destinations a memorable shortcut. Type one command, add a phrase when you need one, and open the right search or helper without reaching for bookmarks or navigating a menu.

It is intentionally lightweight: a Python script, a set of readable shortcuts, and an optional local language-model connection for clipboard-based grammar cleanup.

[![PowerToys Run Browse in action](readme-images/powertoys-run-browse.gif)](https://github.com/engrbugs/powertoys-run-browse)

*A quick look at the launcher workflow.*

## Why it is useful

The time savings come from removing tiny interruptions:

- `q definition` opens a Google definition search
- `y ambient music` opens the matching YouTube results
- `g python pathlib` searches GitHub
- `s list comprehension` searches Stack Overflow
- `4 mellifluous` opens OneLook's reverse dictionary
- `8 tomorrow` opens the matching Google Calendar day
- `C 1` copies a grammar-fixing prompt using the current clipboard text
- `X1` sends clipboard text to the configured local grammar helper, when available

The result is not a new browser or a replacement for PowerToys Run. It is a thin personal command layer that makes a familiar Windows launcher more useful.

## How it works

```mermaid
flowchart LR
    A[Alt+Space] --> B[Type shortcut and phrase]
    B --> C{Destination}
    C --> D[Search engine]
    C --> E[Calendar date]
    C --> F[Clipboard prompt]
    C --> G[Optional local LLM]
    D --> H[Open browser]
    E --> H
    F --> I[Copy result to clipboard]
    G --> I
```

## Included shortcuts

| Shortcut | Opens or performs |
| --- | --- |
| `q` | Google definition search |
| `w` | Google thesaurus search |
| `y` | YouTube search |
| `4` | OneLook reverse dictionary |
| `p` | Google pronunciation search |
| `g` | GitHub search |
| `s` | Stack Overflow search |
| `8` | Google Calendar, including phrases such as `today` or `tomorrow` |
| `R` / `T` / `L` / `B` | Reddit, Twitter, Ludwig, or Bible |
| `C` | Choose a reusable ChatGPT prompt and copy it |
| `C1` | Copy the grammar-fix prompt using clipboard text |
| `X1` | Run the optional local auto-grammar flow |

Shortcuts are defined near the top of `qq.py`, so adding or changing a destination does not require a framework or a build step.

When the launcher starts, it prints a compact grouped menu and a `Ready >` prompt. The default shortcut is marked with `*`; entering a phrase without a shortcut uses the default definition search.

## Setup

### Requirements

- Windows
- Python 3
- [Microsoft PowerToys](https://learn.microsoft.com/windows/powertoys/) for the Run launcher
- Dependencies in [`requirements.txt`](requirements.txt)

Install the dependencies:

```powershell
py -m pip install -r requirements.txt
```

Create a launchable shortcut to `qq.py`, name the shortcut `qq`, and place it in:

```text
C:\ProgramData\Microsoft\Windows\Start Menu\Programs
```

Then press `Alt+Space`, type `qq`, and enter a shortcut plus an optional search phrase.

## Clean local configuration

Copy [`config.example.py`](config.example.py) to `config.py` when you want to customize the LLM connection:

```powershell
Copy-Item config.example.py config.py
```

Then edit `config.py`:

```python
SERVER_URL = "http://your-llm-server:5000"
SERVER_AUTH_KEY = None  # Set to your API key if the endpoint requires bearer authentication.
LLM_MODEL = "your-model-name"
DEFAULT_CONTEXT_TOKENS = 8192
MAX_INPUT_CONTEXT_RATIO = 0.4
```

The launcher works without `config.py`; browser shortcuts and copy-only prompts use the built-in defaults. `config.py` is ignored by Git so machine-specific settings stay local.
For endpoints that require bearer authentication, set `SERVER_AUTH_KEY` in `config.py` to your API key.

## Optional local grammar helper

The `X1` shortcut reads the current clipboard, builds a preservation-focused correction prompt, and sends it to the configured LLM endpoint. That endpoint can be a local LLM server or a compatible hosted/API endpoint. It supports several common HTTP API shapes and copies the returned correction back to the clipboard.

This feature is optional. Browser shortcuts and the copy-only prompt helpers do not require an LLM server. If you use `X1`, review `SERVER_URL` and `LLM_MODEL` for your own local setup before running it.

## Latest update · local LLM / API shortcut

The local LLM/API shortcut is configured in `qq.py` with the following defaults:

```python
SERVER_URL = "http://192.168.1.88:5000"
TARGET_TPS = 50
LLM_MODEL = "local-model"
DEFAULT_CONTEXT_TOKENS = 8192
MAX_INPUT_CONTEXT_RATIO = 0.4
EXIT_PAUSE_SECONDS = 2
```

Use `X1` from PowerToys Run to send the current clipboard text to that endpoint for automatic grammar cleanup. The helper detects the model context window when possible, avoids sending oversized clipboard contents, and copies the corrected result back to the clipboard.

The checked-in configuration currently points to a private local-network address. A compatible API endpoint can be substituted when that integration is ready; update `SERVER_URL`, `LLM_MODEL`, and any authentication handling required by the provider before using it.

## Project layout

- `qq.py` — shortcut registry, browser routing, calendar parsing, prompts, and optional local-model calls
- `config.example.py` — safe starting point for local LLM/API settings
- `config.py` — your private machine-specific configuration (not committed)
- `clipboard.py` — small clipboard helper
- `requirements.txt` — runtime dependencies
- `readme-images/` — usage animation

PowerToys Run Browse is a personal productivity utility: small enough to understand, easy to customize, and useful precisely because it stays close to the way you already work.
