#!/usr/bin/env python3
"""Connect this second brain to Claude Code. Python standard library only.

  python3 install.py --dry-run     show what would change
  python3 install.py               install rules, agents, skills and hooks
  python3 install.py --service     also keep the brain server running (Linux, macOS)
  python3 install.py --also FILE   write the rules into another tool's file too,
                                   for example ~/.codex/AGENTS.md

Safe to run again. Existing agents, skills and hooks with the same name are kept
unless you pass --force. Every changed or replaced file is backed up first.
settings.json keeps everything it has (model, keys). Two hooks are added, and
Claude Code's own memory is pointed at wiki/memories unless you already set it.
"""
import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
import time
from pathlib import Path
from xml.sax.saxutils import escape

BRAIN = Path(__file__).resolve().parent
HARNESS = BRAIN / "harness"
START, END = "<!-- second-brain:start -->", "<!-- second-brain:end -->"
STAMP = time.strftime("%Y%m%d-%H%M%S")
SERVICE = "second-brain"
SEPARATE = """## Separate memory is on
This overrides every other rule and skill about saving. Keep what you learn about a project in that project's own memory. Write to the wiki, `wiki/memories/` included, only when the human asks for it in that session. Reading the wiki first stays the rule."""


def fill(text):
    return text.replace("{{BRAIN}}", BRAIN.as_posix())


class Installer:
    def __init__(self, home, dry, force, separate_memory=None):
        self.home, self.dry, self.force = home, dry, force
        # The choice is remembered in the installed rules, so an update cannot undo it.
        rules = home / "CLAUDE.md"
        chosen = rules.is_file() and SEPARATE.splitlines()[0] in rules.read_text(encoding="utf-8")
        self.separate_memory = chosen if separate_memory is None else separate_memory

    def say(self, what, path):
        print(f"{'would ' if self.dry else ''}{what}: {path}")

    def backup(self, path):
        """Copy to a backup folder, never beside the original: a copied skill would load twice."""
        target = self.home / "second-brain-backups" / STAMP / path.name
        if path.is_relative_to(self.home):
            target = self.home / "second-brain-backups" / STAMP / path.relative_to(self.home)
        target.parent.mkdir(parents=True, exist_ok=True)
        if path.is_dir():
            shutil.copytree(path, target)
        else:
            shutil.copy2(path, target)
        target.parent.chmod(0o700)

    def write(self, path, text):
        if path.is_file() and path.read_text(encoding="utf-8") == text:
            return self.say("keep (up to date)", path)
        self.say("update" if path.exists() else "create", path)
        if self.dry:
            return
        if path.exists():
            self.backup(path)
        path.parent.mkdir(parents=True, exist_ok=True)
        # Written in place, so the file keeps its permissions.
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(text)

    def block(self, path):
        """Put the rules between two markers and leave the rest of the file alone."""
        rules = fill((HARNESS / "CLAUDE.global.md").read_text(encoding="utf-8")).strip()
        if self.separate_memory:
            rules += "\n\n" + SEPARATE
        body = f"{START}\n{rules}\n{END}"
        old = path.read_text(encoding="utf-8") if path.is_file() else ""
        if old.count(START) != old.count(END) or old.count(START) > 1:
            sys.exit(f"{path} has damaged second-brain markers. Repair or remove them, then run again.")
        if START in old:
            head, rest = old.split(START, 1)
            new = head + body + rest.split(END, 1)[1]
        else:
            new = f"{old.rstrip()}\n\n{body}\n" if old.strip() else body + "\n"
        self.write(path, new)

    def tree(self, source, target):
        """Install one agent file, hook file or skill folder."""
        files = [source] if source.is_file() else [p for p in sorted(source.rglob("*")) if p.is_file()]
        wanted = {target if source.is_file() else target / p.relative_to(source): fill(p.read_text(encoding="utf-8")) for p in files}
        if target.exists() and not self.force:
            same = all(p.is_file() and p.read_text(encoding="utf-8") == text for p, text in wanted.items())
            return self.say("keep (up to date)" if same else "KEEP YOURS (differs; --force replaces it)", target)
        for path, text in wanted.items():
            self.write(path, text)

    def settings(self):
        path = self.home / "settings.json"
        try:
            data = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
        except ValueError as error:
            sys.exit(f"{path} is not valid JSON ({error}). Nothing was written to it. Repair it, then run again.")
        hooks = data.setdefault("hooks", {}) if isinstance(data, dict) else None
        if not isinstance(hooks, dict):
            sys.exit(f"{path} does not have the expected shape. Nothing was written to it.")
        changed = False
        # The wiki is the main memory: Claude Code's own notes go there too, unless you chose otherwise.
        shared = (BRAIN / "wiki" / "memories").as_posix()
        if self.separate_memory:
            if data.get("autoMemoryDirectory") == shared:
                del data["autoMemoryDirectory"]
                changed = True
            print("note: separate memory is on. Notes already in wiki/memories stay there; move them yourself.")
        elif "autoMemoryDirectory" not in data and "autoMemoryEnabled" not in data:
            data["autoMemoryDirectory"] = shared
            print("note: Claude Code's memory of ALL projects goes to wiki/memories, which the server can read "
                  "and git commits. --separate-memory turns this off.")
            changed = True
        for event, matcher, name in (
            ("SessionStart", "startup|resume|clear|compact", "planning-reminder"),
            ("PreToolUse", "Bash", "shell-read-guard"),
        ):
            command = f'bash "{(self.home / "hooks" / name).as_posix()}"'
            groups = hooks.setdefault(event, [])
            if command not in [h.get("command") for g in groups for h in g.get("hooks", [])]:
                groups.append({"matcher": matcher, "hooks": [{"type": "command", "command": command, "timeout": 5}]})
                changed = True
        if changed:
            self.write(path, json.dumps(data, indent=2, ensure_ascii=False) + "\n")
        else:
            self.say("keep (up to date)", path)

    def run(self, also):
        self.block(self.home / "CLAUDE.md")
        for path in also:
            self.block(Path(path).expanduser().resolve())
        for kind in ("agents", "hooks", "skills"):
            for source in sorted((HARNESS / kind).iterdir()):
                if not source.name.startswith("LICENSE"):
                    self.tree(source, self.home / kind / source.name)
        self.settings()


def service_file(system, home, host, port):
    """Path, text and start commands of the user service for this system."""
    server = BRAIN / "server" / "brain_server.py"
    if system == "Linux":
        def quote(value):
            return '"' + str(value).replace("\\", "\\\\").replace('"', '\\"').replace("%", "%%") + '"'
        text = (
            "[Unit]\nDescription=Second brain MCP server (read-only)\n\n"
            "[Service]\n"
            f"Environment={quote(f'BRAIN_HOST={host}')} {quote(f'BRAIN_PORT={port}')}\n"
            f"ExecStart={quote(sys.executable)} {quote(server)}\n"
            "Restart=always\nRestartSec=5\n\n"
            "[Install]\nWantedBy=default.target\n"
        )
        return home / f".config/systemd/user/{SERVICE}.service", text, [
            ["systemctl", "--user", "daemon-reload"],
            ["systemctl", "--user", "enable", f"{SERVICE}.service"],
            ["systemctl", "--user", "restart", f"{SERVICE}.service"],
        ]
    if system == "Darwin":
        label = f"local.{SERVICE}"
        path = home / f"Library/LaunchAgents/{label}.plist"
        log = escape(str(home / f"Library/Logs/{SERVICE}.log"))
        text = (
            '<?xml version="1.0" encoding="UTF-8"?>\n'
            '<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">\n'
            '<plist version="1.0"><dict>\n'
            f"<key>Label</key><string>{label}</string>\n"
            f"<key>ProgramArguments</key><array><string>{escape(sys.executable)}</string><string>{escape(str(server))}</string></array>\n"
            f"<key>EnvironmentVariables</key><dict><key>BRAIN_HOST</key><string>{escape(host)}</string>"
            f"<key>BRAIN_PORT</key><string>{port}</string></dict>\n"
            "<key>RunAtLoad</key><true/><key>KeepAlive</key><true/>\n"
            f"<key>StandardErrorPath</key><string>{log}</string>\n"
            "</dict></plist>\n"
        )
        return path, text, [["launchctl", "unload", str(path)], ["launchctl", "load", "-w", str(path)]]
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--force", action="store_true", help="replace agents, skills and hooks of the same name")
    memory = parser.add_mutually_exclusive_group()
    memory.add_argument("--separate-memory", dest="separate", action="store_true", default=None,
                        help="keep each project's memory out of the wiki; remembered for later runs")
    memory.add_argument("--shared-memory", dest="separate", action="store_false",
                        help="go back to one shared memory in the wiki (the default)")
    parser.add_argument("--also", action="append", default=[], metavar="FILE")
    parser.add_argument("--service", action="store_true")
    parser.add_argument("--host", default="127.0.0.1", help="address for the server (default 127.0.0.1)")
    parser.add_argument("--port", type=int, default=8765)
    parser.add_argument("--claude-home", default=os.environ.get("CLAUDE_CONFIG_DIR") or "~/.claude", help=argparse.SUPPRESS)
    args = parser.parse_args()

    installer = Installer(Path(args.claude_home).expanduser().resolve(), args.dry_run, args.force, args.separate)
    installer.run(args.also)

    if args.service:
        service = service_file(platform.system(), Path.home(), args.host, args.port)
        if service is None:
            print("\nNo service on this system. Start the server yourself: python server/brain_server.py")
        else:
            path, text, commands = service
            installer.write(path, text)
            for command in commands:
                print(("would run: " if args.dry_run else "run: ") + " ".join(command))
                if not args.dry_run:
                    # "unload" fails when nothing was loaded yet; that is fine.
                    subprocess.run(command, check="unload" not in command)
    print("\nNext, connect Claude Code to the server (once per computer):")
    print(f"  claude mcp add --scope user --transport http second-brain http://{args.host}:{args.port}/mcp")


if __name__ == "__main__":
    main()
