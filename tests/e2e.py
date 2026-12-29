"""End-to-end test: real GUI and FFmpeg, the Lua script runs against a mock Resolve.

Needs: PySide6, lupa, ffmpeg with libx264 and libx265.
"""
import os, subprocess, sys, tempfile, threading, time
from pathlib import Path

home = Path(tempfile.mkdtemp(prefix="rmb-test-"))
os.environ["HOME"] = str(home)
os.environ["QT_QPA_PLATFORM"] = "offscreen"
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import resolve_media_bridge as rmb
from lupa import LuaRuntime
from PySide6.QtWidgets import QApplication

state = {"current": "Other", "imported": [], "stop": False}


def lua_thread():
    class File:
        def __init__(self, path, mode):
            self.f = open(path, "r" if mode == 1 else "w", encoding="utf-8")
        def ReadLine(self, _s=None): return self.f.readline() or None
        def WriteLine(self, _s, text): self.f.write(text + "\n")
        def Close(self, _s=None): self.f.close()

    L = LuaRuntime(unpack_returned_tuples=True)
    g = L.globals()
    g.py_open = lambda p, m: File(p, m) if m == 2 or os.path.exists(p) else None
    g.py_current = lambda: state["current"]
    g.py_import = lambda p: state["imported"].append((state["current"], p))
    def wait(_):
        if state["stop"]:
            raise SystemExit
        time.sleep(0.2)
    g.py_wait = wait
    L.execute('''
      local function wrap(f) if not f then return nil end
        return { ReadLine=function() return f:ReadLine() end,
                 WriteLine=function(_,t) f.WriteLine(nil,t) end,
                 Close=function() f.Close() end } end
      fu = { OpenFile=function(_,p,m) return wrap(py_open(p,m)) end }
      bmd = { wait=function(s) py_wait(s) end }
      local folder = { GetClipList=function() return {} end, GetSubFolderList=function() return {} end }
      local pool = { GetRootFolder=function() return folder end,
                     ImportMedia=function(_,t) py_import(t[1]) return {1} end }
      local project = { GetName=function() return py_current() end, GetMediaPool=function() return pool end }
      local pm = { GetCurrentProject=function() return project end,
                   GetProjectListInCurrentFolder=function() return {"Other","My project"} end }
      resolve = { GetProjectManager=function() return pm end }
    ''')
    try:
        L.execute(rmb.SCRIPT.read_text())
    except BaseException:
        pass


app = QApplication([])
app.setStyleSheet(rmb.STYLE)
rmb.install_script()
src = home / "Videos"
src.mkdir()
ff = ["ffmpeg", "-v", "error", "-y"]
# vertical 10-bit HEVC with two audio tracks, H.264 4:4:4, and a broken file
subprocess.run(ff + ["-f", "lavfi", "-i", "testsrc2=size=1080x1920:rate=30", "-f", "lavfi",
    "-i", "sine", "-t", "2", "-map", "0", "-map", "1", "-map", "1", "-c:v", "libx265",
    "-pix_fmt", "yuv420p10le", "-x265-params", "log-level=error", "-c:a", "aac",
    str(src / "vertical video.mp4")], check=True)
subprocess.run(ff + ["-f", "lavfi", "-i", "testsrc2=size=1279x719:rate=30000/1001", "-t", "2",
    "-c:v", "libx264", "-pix_fmt", "yuv444p", str(src / "clip.mkv")], check=True)
# phone recordings: M4A with cover-less AAC, MP3, Opus, and an audio-only MP4
for name, codec in [("memo.m4a", "aac"), ("song.mp3", "libmp3lame"),
                    ("voice.opus", "libopus"), ("audio only.mp4", "aac")]:
    subprocess.run(ff + ["-f", "lavfi", "-i", "sine=sample_rate=44100", "-t", "2",
                         "-c:a", codec, str(src / name)], check=True)
(src / "broken.mp4").write_bytes(b"not a video")

thread = threading.Thread(target=lua_thread, daemon=True)
thread.start()
w = rmb.Window()
w.show()


def pump(until, timeout=90):
    end = time.time() + timeout
    while time.time() < end:
        app.processEvents()
        if until():
            return True
        time.sleep(0.02)
    return False


statuses = lambda: [j["status"] for j in w.store.rows()]
assert pump(lambda: w.project.count() == 2), "project list"
w.project.setCurrentText("My project")
w.add([str(p) for p in sorted(src.iterdir())])
assert pump(lambda: sorted(statuses()) == ["error"] + ["waiting"] * 6), statuses()
assert not state["imported"], "must not import into another project"
w.grab().save(str(home / "screenshot.png"))
state["current"] = "My project"
assert pump(lambda: sorted(statuses()) == ["done"] * 6 + ["error"]), statuses()
assert len(state["imported"]) == 6
for _, p in state["imported"]:
    print(Path(p).name, subprocess.run(["ffprobe", "-v", "error", "-show_entries",
        "stream=codec_name,profile,width,height,r_frame_rate", "-of", "compact=p=0", p],
        capture_output=True, text=True).stdout)
assert not list(rmb.MEDIA.glob("*.part"))
# same video in a second project: no new conversion
before = len(list(rmb.MEDIA.glob("*.*")))
w.project.setCurrentText("Other")
state["current"] = "Other"
w.add([str(src / "clip.mkv"), str(src / "audio only.mp4")])
assert pump(lambda: statuses().count("done") == 8), statuses()
assert len(list(rmb.MEDIA.glob("*.*"))) == before
state["stop"] = True
for code in rmb.LANGUAGES:
    w.language.setCurrentIndex(w.language.findData(code))
    app.processEvents()
print("ALL OK")
