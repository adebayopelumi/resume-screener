"""ResumeInt desktop app — launches Streamlit and opens a native macOS window."""
import threading
import subprocess
import time
import sys
import os
import webview

APP_DIR = os.path.dirname(os.path.abspath(__file__))
PORT = 8502


def start_streamlit():
    subprocess.Popen(
        [sys.executable, "-m", "streamlit", "run", "app.py",
         "--server.headless", "true",
         "--server.port", str(PORT),
         "--server.runOnSave", "false"],
        cwd=APP_DIR,
    )


def wait_for_server(timeout=20):
    import urllib.request
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            urllib.request.urlopen(f"http://localhost:{PORT}", timeout=1)
            return True
        except Exception:
            time.sleep(0.5)
    return False


if __name__ == "__main__":
    t = threading.Thread(target=start_streamlit, daemon=True)
    t.start()

    wait_for_server()

    window = webview.create_window(
        title="ResumeInt — NLP Resume Screener",
        url=f"http://localhost:{PORT}",
        width=1280,
        height=860,
        resizable=True,
        min_size=(900, 600),
    )
    webview.start(gui="cocoa")
