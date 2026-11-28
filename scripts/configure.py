import os, shutil, sys, json
url, name, package, theme, fullscreen = sys.argv[1:6]
src = "android-template"
out = "android-build"
if os.path.exists(out): shutil.rmtree(out)
shutil.copytree(src, out)
def replace(path, mapping):
    p=os.path.join(out,path)
    s=open(p,encoding="utf-8").read()
    for a,b in mapping.items(): s=s.replace(a,b)
    open(p,"w",encoding="utf-8").write(s)
replace("app/build.gradle", {"__PACKAGE__":package})
replace("app/src/main/AndroidManifest.xml", {"__APP_NAME__":name.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")})
java_dir=os.path.join(out,"app","src","main","java",*package.split("."))
os.makedirs(java_dir,exist_ok=True)
activity=open(os.path.join(src,"MainActivity.java"),encoding="utf-8").read()
activity=activity.replace("__PACKAGE__",package).replace("__URL__",json.dumps(url)).replace("__THEME__",theme).replace("__FULLSCREEN__", "true" if fullscreen=="true" else "false")
open(os.path.join(java_dir,"MainActivity.java"),"w",encoding="utf-8").write(activity)
