#!/usr/bin/env python3
"""One heavy job at a time on this computer. Windows, macOS and Linux, no packages needed.

    python3 turn.py -- blender -b -P shot.py              wait for the turn, then run at low priority
    python3 turn.py --prio 2 -- <short test>              lower number goes first (default 5), long waiting counts too
    python3 turn.py --lane cpu -- ffmpeg ...              a second line for processor work
    python3 turn.py --show                                who is waiting

Every agent and session on the computer must start graphics work through this file."""
import argparse, os, subprocess, sys, time
ROOT = os.environ.get("STUDIO_TURN_DIR") or os.path.join(os.path.expanduser("~"), ".studio", "turn")
WIN = os.name == "nt"


def grab(f):
    try:
        if WIN:
            import msvcrt
            f.seek(0); msvcrt.locking(f.fileno(), msvcrt.LK_NBLCK, 1)
        else:
            import fcntl
            fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
        return True
    except OSError:
        return False                      # the system frees the lock by itself when its owner dies


def waiting(q):
    out = []
    for name in sorted(os.listdir(q)):
        p = os.path.join(q, name)
        try:
            if time.time() - os.path.getmtime(p) < 60: out.append(name)
            else: os.remove(p)            # not touched for a minute: its process is gone
        except OSError: pass
    return out


def main():
    a = argparse.ArgumentParser(); a.add_argument("--prio", type=int, default=5, choices=range(1, 10)); a.add_argument("--lane", default="gpu"); a.add_argument("--show", action="store_true")
    argv = sys.argv[1:]; cut = argv.index("--") if "--" in argv else len(argv); o = a.parse_args(argv[:cut]); cmd = argv[cut + 1:]
    q = os.path.join(ROOT, o.lane); os.makedirs(q, exist_ok=True)
    if o.show: print("\n".join(waiting(q)) or "nobody waits"); return 0
    if not cmd: a.error("nothing to run: put the command after --")
    me = "%017.3f_p%d_%d" % (time.time() + o.prio * 600, o.prio, os.getpid())  # each step is worth 10 minutes of waiting: nobody waits for ever
    mine = os.path.join(q, me); open(mine, "w").close()
    lock = open(os.path.join(ROOT, o.lane + ".lock"), "a+")
    try:
        while True:
            os.utime(mine)
            if waiting(q)[0] == me and grab(lock): break
            time.sleep(1)
    finally:
        os.remove(mine)
    if WIN: return subprocess.run(cmd, creationflags=0x00004000).returncode                 # below normal priority
    return subprocess.run(["nice", "-n", "10"] + cmd).returncode


if __name__ == "__main__":
    sys.exit(main())
