"""Bounded, read-only project technology detection. Never executes project code."""
from __future__ import annotations
import argparse, json, os, platform
from pathlib import Path
from typing import Any
HERE=Path(__file__).resolve()
CATALOG=HERE.parent/"TOOLCHAIN_CATALOG.json"
IGNORED={".git","node_modules",".venv","venv","env","__pycache__","build","builds","dist","target","vendor","Pods","DerivedData",".idea",".next",".dart_tool"}
MAX_FILES=20000
MAX_DEPTH=10
MAX_MARKER_BYTES=65536

def detect_project(root: str|Path, catalog_path: str|Path=CATALOG)->dict[str,Any]:
 base=Path(root).expanduser().resolve()
 if not base.is_dir(): raise ValueError(f"Not a project directory: {base}")
 catalog=json.loads(Path(catalog_path).read_text(encoding="utf-8"))
 rules=catalog.get("marker_rules",{})
 hits={key:set() for key in rules}
 suffixes={}
 marker_files=set()
 scanned=0
 truncated=False
 for current,dirs,files in os.walk(base,followlinks=False):
  current_path=Path(current)
  depth=len(current_path.relative_to(base).parts)
  dirs[:]=sorted(d for d in dirs if d not in IGNORED and not (current_path/d).is_symlink())
  if depth>=MAX_DEPTH: dirs[:]=[]
  for filename in sorted(files):
   scanned+=1
   if scanned>MAX_FILES: truncated=True; break
   path=current_path/filename
   rel=path.relative_to(base).as_posix()
   suffix=path.suffix.lower()
   if suffix: suffixes[suffix]=suffixes.get(suffix,0)+1
   if filename in {"CMakeLists.txt","pyproject.toml","requirements.txt","setup.py","Pipfile","package.json","tsconfig.json","pubspec.yaml","Cargo.toml","go.mod","pom.xml","build.gradle","build.gradle.kts","Gemfile","composer.json","Package.swift","Dockerfile","docker-compose.yml","compose.yaml","compose.yml","Chart.yaml","kustomization.yaml","platformio.ini","colcon.meta","package.xml"} or suffix in {".sln",".vcxproj",".tf",".sql",".pro",".pri",".csproj",".fsproj"}:
    marker_files.add(rel)
   for tech,patterns in rules.items():
    if filename in patterns or any(p.startswith("*.") and filename.endswith(p[1:]) for p in patterns):
     hits[tech].add(rel)
    elif filename in {"CMakeLists.txt","package.json","pubspec.yaml","build.gradle","build.gradle.kts","pom.xml"}:
     try:
      if path.stat().st_size>MAX_MARKER_BYTES: continue
      body=path.read_text(encoding="utf-8",errors="replace").lower()
     except OSError: continue
     needles={"C++":["project(","add_executable("],"Qt":["qt6","qt5","qt_add_executable"],"JavaScript/TypeScript":["react","vue","angular","typescript","next","vite"],"Flutter/Dart":["sdk: flutter"],"Java/Kotlin":["org.springframework","kotlin","com.android.application"]}.get(tech,[])
     if any(x in body for x in needles): hits[tech].add(rel)
  if truncated: break
 language_map={".py":"Python",".js":"JavaScript",".jsx":"JavaScript",".ts":"TypeScript",".tsx":"TypeScript",".cpp":"C++",".cc":"C++",".cxx":"C++",".h":"C/C++",".hpp":"C++",".cs":".NET",".java":"Java",".kt":"Kotlin",".go":"Go",".rs":"Rust",".dart":"Dart",".html":"HTML",".css":"CSS",".sql":"SQL",".swift":"Swift",".rb":"Ruby",".php":"PHP"}
 languages={}
 for suffix,count in suffixes.items():
  if suffix in language_map:
   lang=language_map[suffix]; languages[lang]=languages.get(lang,0)+count
 return {"schema_version":1,"project_root":str(base),"platform":platform.system(),"files_scanned":min(scanned,MAX_FILES),"scan_truncated":truncated,
 "detected_technologies":[{"name":k,"evidence":sorted(v)[:20]} for k,v in hits.items() if v],
 "language_file_counts":dict(sorted(languages.items())),"marker_files":sorted(marker_files)[:200],
 "safety":{"read_only":True,"executes_project_code":False,"network_access":False,"ignored_directories":sorted(IGNORED),"max_files":MAX_FILES,"max_depth":MAX_DEPTH}}

def main()->int:
 p=argparse.ArgumentParser(description=__doc__); p.add_argument("--root",default="."); p.add_argument("--output"); a=p.parse_args()
 try:
  result=detect_project(a.root); rendered=json.dumps(result,indent=2)
  if a.output: Path(a.output).write_text(rendered+"\n",encoding="utf-8")
  print(rendered); return 0
 except Exception as exc: print(f"ERROR: {exc}"); return 2
if __name__=="__main__": raise SystemExit(main())
