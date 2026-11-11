"""Build ResumeInt.app macOS bundle."""
import os, shutil, stat

APP = os.path.expanduser("~/Applications/ResumeInt.app")
CONTENTS = f"{APP}/Contents"
MACOS    = f"{CONTENTS}/MacOS"
RESOURCES= f"{CONTENTS}/Resources"
PROJ     = os.path.expanduser("~/resume-screener")
PYTHON   = os.path.expanduser("~/miniconda3/envs/resume-screener/bin/python")

for d in [MACOS, RESOURCES]:
    os.makedirs(d, exist_ok=True)

# ── Launcher script ──────────────────────────────────────────────────────────
launcher = f"""#!/bin/bash
cd "{PROJ}"
exec "{PYTHON}" "{PROJ}/desktop.py"
"""
launcher_path = f"{MACOS}/ResumeInt"
with open(launcher_path, "w") as f:
    f.write(launcher)
st = os.stat(launcher_path)
os.chmod(launcher_path, st.st_mode | stat.S_IEXEC | stat.S_IXGRP | stat.S_IXOTH)

# ── Info.plist ───────────────────────────────────────────────────────────────
plist = """<?xml version="1.0" encoding="UTF-8"?>
<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN"
  "http://www.apple.com/DTDs/PropertyList-1.0.dtd">
<plist version="1.0">
<dict>
  <key>CFBundleName</key>             <string>ResumeInt</string>
  <key>CFBundleDisplayName</key>      <string>ResumeInt</string>
  <key>CFBundleIdentifier</key>       <string>com.adebayopelumi.resumeint</string>
  <key>CFBundleVersion</key>          <string>1.0.0</string>
  <key>CFBundleExecutable</key>       <string>ResumeInt</string>
  <key>CFBundleIconFile</key>         <string>AppIcon</string>
  <key>CFBundlePackageType</key>      <string>APPL</string>
  <key>NSHighResolutionCapable</key>  <true/>
  <key>LSMinimumSystemVersion</key>   <string>11.0</string>
  <key>NSAppTransportSecurity</key>
  <dict>
    <key>NSAllowsLocalNetworking</key> <true/>
  </dict>
</dict>
</plist>
"""
with open(f"{CONTENTS}/Info.plist", "w") as f:
    f.write(plist)

# ── Icon ─────────────────────────────────────────────────────────────────────
icns_src = f"{PROJ}/ResumeInt.icns"
if os.path.exists(icns_src):
    shutil.copy(icns_src, f"{RESOURCES}/AppIcon.icns")
    print("Icon copied.")
else:
    print("Warning: ResumeInt.icns not found, skipping icon.")

print(f"\nApp built at: {APP}")
print("Drag it to /Applications or double-click to launch.")
