# AWKH MCP Personal Edition

<!-- mcp-name: io.github.awkh1314/awkh-mcp-personal -->

**Let your AI assistant inspect your computer without a cloud control plane.**

[简体中文](README.zh-CN.md) · [Security](SECURITY.md) · [License](LICENSE)

![MCP](https://img.shields.io/badge/MCP-stdio-3578e5) ![Python](https://img.shields.io/badge/Python-3.11%2B-blue) ![License](https://img.shields.io/badge/License-Noncommercial-orange)

![Recorded example of a real local MCP session](docs/demo.gif)

AWKH Personal is a source-available, local MCP server for personal device diagnostics and explicitly configured automation. It does not need a VPS, account, API key, hosted dashboard, or public listening port.

- **Read-only by default:** OS and memory, disk capacity, bounded file listing/stat/hash and process list.
- **Local stdio:** the MCP client starts the process; no AWKH cloud connection.
- **Owner-defined tasks (opt-in):** select a fixed task by name rather than letting an AI invent arbitrary shell commands.
- **Real receipts:** execution success, errors, and elapsed time, rather than treating dispatch as completion.

This is the standalone personal preview, not the AWKH commercial or hosted backend.

## Quick start

Python 3.11 or newer. Use a normal user account, not root/Administrator. Create a dedicated working directory; never authorize your entire home or drive.

```sh
git clone https://github.com/awkh1314/awkh-mcp-personal.git
cd awkh-mcp-personal
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e .
mkdir -p demo-workspace
python examples/demo.py
```

Windows PowerShell:

```powershell
git clone https://github.com/awkh1314/awkh-mcp-personal.git
cd awkh-mcp-personal
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -e .
.\.venv\Scripts\python.exe examples\demo.py
```

The demo actually starts the server and calls tools over MCP stdio. It writes synthetic sample data to a temporary folder and does not read your personal files.

## Connect an MCP client

For Cursor or Claude Desktop, add the entry in your client's local MCP JSON configuration. Use absolute paths for the Python executable and the dedicated directory:

```json
{
  "mcpServers": {
    "awkh-personal": {
      "command": "/absolute/path/to/awkh-mcp-personal/.venv/bin/python",
      "args": ["-m", "awkh_personal", "--root", "/absolute/path/to/workspace"]
    }
  }
}
```

For Codex, a corresponding TOML entry is:

```toml
[mcp_servers.awkh-personal]
command = "/absolute/path/to/awkh-mcp-personal/.venv/bin/python"
args = ["-m", "awkh_personal", "--root", "/absolute/path/to/workspace"]
```

Windows uses the absolute path to `.venv\Scripts\python.exe`; escape backslashes in JSON/TOML strings. See [example files](examples/). Client-specific UI/setup has not been individually integration-tested.

Try asking: “List files in my approved workspace and calculate the SHA-256 of hello.txt.” This example does not send file contents.

## Capabilities

| Tool | What it does |
|---|---|
| system_info | OS, CPU architecture, available memory |
| disk_usage | Capacity of the configured workspace's disk |
| filesystem_list | Bounded directory listing; up to 500 entries |
| filesystem_stat | Relative-path metadata |
| filesystem_hash | SHA-256 of a regular file, up to 64 MiB |
| process_list | Process names, states, memory; no command arguments, environments or usernames |
| local_tasks / run_local_task | Optional, locally configured fixed commands |

Enable optional tasks with `--tasks /absolute/path/to/tasks.local.json`, using a config that you author and audit. See [Chinese full guide](README.zh-CN.md) for the format and caveats. Commands run with your own user permissions, are not OS-sandboxed and may access resources beyond the workspace; configure only trusted short foreground commands.

## Security and privacy

This server does not collect telemetry or require secrets. Your MCP client may process the returned data according to its own settings. File path controls reject common hidden/secret paths, traversal and links, but **are not an OS sandbox** and do not fully protect against untrusted concurrent filesystem mutations, hard links or mount changes. Use a known dedicated workspace, standard account, trusted client and no public stdio proxy.

## Status and tests

Preview 0.1.0. Linux/Python 3.12 end-to-end stdio and 14 tests verified; Windows and macOS remain preview until individually verified.

```sh
python -m unittest discover -s tests -v
```

If this project helps your workflow, a GitHub Star or a reproducible issue helps other personal users find it. Feedback is welcome, especially platform-specific test results.

## License

[PolyForm Noncommercial 1.0.0](LICENSE). Noncommercial use, modification and distribution are allowed under the license terms; commercial use requires separate authorization. **Source-available, not OSI open source.** This license covers this personal edition only, not any AWKH commercial backend or hosted service. Dependencies retain their respective licenses.
