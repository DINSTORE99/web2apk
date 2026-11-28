
import os
import sys
import json
import shutil
import html

# =====================================
# DIN WEB2APK - PROJECT CONFIGURATION
# =====================================

if len(sys.argv) < 6:
    raise SystemExit(
        "Usage: configure.py URL APP_NAME PACKAGE THEME FULLSCREEN"
    )

url, name, package, theme, fullscreen = sys.argv[1:6]

src = "android-template"
out = "android-build"

# =====================================
# VALIDATE TEMPLATE
# =====================================

if not os.path.isdir(src):
    raise SystemExit("ERROR: android-template folder not found")

# Required files
required_files = [
    "app/build.gradle",
    "app/src/main/AndroidManifest.xml",
]

for file in required_files:
    path = os.path.join(src, file)
    if not os.path.isfile(path):
        raise SystemExit(f"ERROR: Missing template file: {path}")

# Find MainActivity.java automatically
activity_source = None

for root, dirs, files in os.walk(src):
    if "MainActivity.java" in files:
        activity_source = os.path.join(root, "MainActivity.java")
        break

if activity_source is None:
    raise SystemExit(
        "ERROR: MainActivity.java not found inside android-template"
    )

# =====================================
# CREATE ANDROID BUILD DIRECTORY
# =====================================

if os.path.exists(out):
    shutil.rmtree(out)

shutil.copytree(src, out)

# =====================================
# REPLACE FILE CONTENT
# =====================================

def replace_file(relative_path, mapping):
    path = os.path.join(out, relative_path)

    if not os.path.isfile(path):
        raise SystemExit(f"ERROR: File not found: {path}")

    with open(path, "r", encoding="utf-8") as file:
        content = file.read()

    for old, new in mapping.items():
        content = content.replace(old, new)

    with open(path, "w", encoding="utf-8") as file:
        file.write(content)


# =====================================
# APPLICATION CONFIGURATION
# =====================================

safe_name = html.escape(name, quote=True)

replace_file(
    "app/build.gradle",
    {
        "__PACKAGE__": package
    }
)

replace_file(
    "app/src/main/AndroidManifest.xml",
    {
        "__APP_NAME__": safe_name
    }
)

# =====================================
# JAVA PACKAGE DIRECTORY
# =====================================

java_dir = os.path.join(
    out,
    "app",
    "src",
    "main",
    "java",
    *package.split(".")
)

os.makedirs(java_dir, exist_ok=True)

# =====================================
# CONFIGURE MAIN ACTIVITY
# =====================================

with open(activity_source, "r", encoding="utf-8") as file:
    activity = file.read()

activity = activity.replace("__PACKAGE__", package)
activity = activity.replace("__URL__", json.dumps(url))
activity = activity.replace("__THEME__", theme)
activity = activity.replace(
    "__FULLSCREEN__",
    "true" if fullscreen.lower() == "true" else "false"
)

# Check unresolved placeholders
remaining = [
    "__PACKAGE__",
    "__URL__",
    "__THEME__",
    "__FULLSCREEN__"
]

for placeholder in remaining:
    if placeholder in activity:
        raise SystemExit(
            f"ERROR: Placeholder not replaced: {placeholder}"
        )

activity_output = os.path.join(
    java_dir,
    "MainActivity.java"
)

with open(activity_output, "w", encoding="utf-8") as file:
    file.write(activity)

print("================================")
print("DIN WEB2APK CONFIGURATION")
print("================================")
print("Website URL :", url)
print("App Name    :", name)
print("Package     :", package)
print("Theme       :", theme)
print("Fullscreen  :", fullscreen)
print("Template    :", src)
print("Output      :", out)
print("Activity    :", activity_output)
print("STATUS      : SUCCESS")
print("================================")
