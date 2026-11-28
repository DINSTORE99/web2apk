
import os
import sys
import json
import shutil
import html

# Ambil input dari GitHub Actions
if len(sys.argv) < 6:
    raise SystemExit(
        "Penggunaan: configure.py URL NAMA PACKAGE WARNA FULLSCREEN"
    )

url, name, package, theme, fullscreen = sys.argv[1:6]

src = "android-template"
out = "android-build"

# Periksa template
if not os.path.isdir(src):
    raise FileNotFoundError("Folder android-template tidak ditemukan")

required_files = [
    "app/build.gradle",
    "app/src/main/AndroidManifest.xml"
]

for file in required_files:
    path = os.path.join(src, file)
    if not os.path.isfile(path):
        raise FileNotFoundError(f"File template tidak ditemukan: {path}")

# Cari MainActivity.java
activity_source = None

for root, dirs, files in os.walk(src):
    if "MainActivity.java" in files:
        activity_source = os.path.join(root, "MainActivity.java")
        break

if not activity_source:
    raise FileNotFoundError(
        "MainActivity.java tidak ditemukan di android-template"
    )

with open(activity_source, "r", encoding="utf-8") as f:
    activity = f.read()

# Bersihkan folder hasil build sebelumnya
if os.path.exists(out):
    shutil.rmtree(out)

# Salin template
shutil.copytree(src, out)

def replace_file(path, mapping):
    full_path = os.path.join(out, path)

    if not os.path.isfile(full_path):
        raise FileNotFoundError(f"File tidak ditemukan: {full_path}")

    with open(full_path, "r", encoding="utf-8") as f:
        content = f.read()

    for old, new in mapping.items():
        content = content.replace(old, new)

    with open(full_path, "w", encoding="utf-8") as f:
        f.write(content)

# Ganti package name
replace_file(
    "app/build.gradle",
    {
        "__PACKAGE__": package
    }
)

# Ganti nama aplikasi
replace_file(
    "app/src/main/AndroidManifest.xml",
    {
        "__APP_NAME__": html.escape(name, quote=True)
    }
)

# Siapkan MainActivity sesuai package name
java_dir = os.path.join(
    out,
    "app",
    "src",
    "main",
    "java",
    *package.split(".")
)

os.makedirs(java_dir, exist_ok=True)

# Ganti placeholder URL tanpa menambahkan tanda kutip
activity = activity.replace("__PACKAGE__", package)
activity = activity.replace("__URL__", json.dumps(url)[1:-1])
activity = activity.replace("__THEME__", theme)
activity = activity.replace(
    "__FULLSCREEN__",
    "true" if fullscreen.lower() == "true" else "false"
)

# Hapus MainActivity bawaan template agar tidak duplikat
for root, dirs, files in os.walk(
    os.path.join(out, "app", "src", "main", "java")
):
    if "MainActivity.java" in files:
        os.remove(os.path.join(root, "MainActivity.java"))

# Tulis MainActivity hasil konfigurasi
activity_path = os.path.join(java_dir, "MainActivity.java")

with open(activity_path, "w", encoding="utf-8") as f:
    f.write(activity)

print("================================")
print("ANDROID PROJECT BERHASIL DIATUR")
print("================================")
print("URL       :", url)
print("APP NAME  :", name)
print("PACKAGE   :", package)
print("THEME     :", theme)
print("FULLSCREEN:", fullscreen)
print("ACTIVITY  :", activity_path)
print("================================")
