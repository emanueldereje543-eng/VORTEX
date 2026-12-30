#!/usr/bin/env python3
"""VORTEX 1.0 Alpha - compiler/toolchain foundation."""
import argparse, json, os, re, shutil, subprocess, sys
from pathlib import Path

VERSION = "1.0.0-alpha"

def parse_value(expr):
    expr = expr.strip()
    if (expr.startswith('"') and expr.endswith('"')) or (expr.startswith("'") and expr.endswith("'")):
        return expr[1:-1]
    if expr in ("true", "false"):
        return expr == "true"
    try:
        return int(expr) if re.fullmatch(r"-?\d+", expr) else float(expr)
    except ValueError:
        return expr

def compile_to_c(source):
    """Small native-code backend for the currently supported VORTEX subset."""
    out = ['#include <stdio.h>', '#include <string.h>', 'int main(void) {']
    for n, raw in enumerate(source.splitlines(), 1):
        s = raw.strip()
        if not s or s.startswith("#"):
            continue
        m = re.fullmatch(r'(say|print)\s+(.+)', s)
        if m:
            v = parse_value(m.group(2))
            if isinstance(v, str):
                escaped = v.replace("\\", "\\\\").replace('"', '\\"')
                out.append(f'  puts("{escaped}");')
            elif isinstance(v, bool):
                out.append(f'  puts("{str(v).lower()}");')
            else:
                out.append(f'  printf("%.10g\\n", (double)({v}));')
            continue
        m = re.fullmatch(r'let\s+([A-Za-z_]\w*)\s*=\s*(-?\d+(?:\.\d+)?)', s)
        if m:
            out.append(f'  double {m.group(1)} = {m.group(2)};')
            continue
        m = re.fullmatch(r'let\s+([A-Za-z_]\w*)\s*=\s*"((?:[^"\\\\]|\\\\.)*)"', s)
        if m:
            val = m.group(2).replace("\\", "\\\\").replace('"', '\\"')
            out.append(f'  const char *{m.group(1)} = "{val}";')
            continue
        m = re.fullmatch(r'say\s+([A-Za-z_]\w*)', s)
        if m:
            out.append(f'  printf("%s\\\\n", {m.group(1)});')
            continue
        raise ValueError(f"Line {n}: native compiler alpha does not support: {s}")
    out.append("  return 0;")
    out.append("}")
    return "\n".join(out) + "\n"

def run_file(path, trace=False):
    env = {}
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    for no, raw in enumerate(lines, 1):
        s = raw.strip()
        if not s or s.startswith("#"): continue
        if trace: print(f"[debug] line {no}: {s}", file=sys.stderr)
        m = re.fullmatch(r'(say|print)\s+(.+)', s)
        if m:
            v = parse_value(m.group(2))
            print(env.get(v, v) if isinstance(v, str) else v)
            continue
        m = re.fullmatch(r'let\s+(\w+)\s*=\s*(.+)', s)
        if m:
            env[m.group(1)] = parse_value(m.group(2)); continue
        raise ValueError(f"Line {no}: unsupported in alpha interpreter: {s}")

def main():
    p = argparse.ArgumentParser(prog="vortex", description="VORTEX programming language")
    sub = p.add_subparsers(dest="cmd", required=True)
    sub.add_parser("version")
    r = sub.add_parser("run"); r.add_argument("file"); r.add_argument("--debug", action="store_true")
    c = sub.add_parser("build"); c.add_argument("file"); c.add_argument("-o", "--output")
    i = sub.add_parser("init"); i.add_argument("name")
    pkg = sub.add_parser("install"); pkg.add_argument("package")
    sub.add_parser("doctor")
    a = p.parse_args()
    try:
        if a.cmd == "version": print("VORTEX", VERSION)
        elif a.cmd == "run": run_file(a.file, a.debug)
        elif a.cmd == "build":
            src = Path(a.file).read_text(encoding="utf-8")
            csrc = compile_to_c(src)
            out = Path(a.output or (Path(a.file).stem + ".c"))
            out.write_text(csrc, encoding="utf-8")
            compiler = shutil.which("clang") or shutil.which("gcc")
            if not compiler:
                print(f"Generated {out}. Install Clang or GCC to produce a native executable.")
                return
            exe = out.with_suffix(".exe" if os.name == "nt" else "")
            subprocess.run([compiler, str(out), "-O2", "-o", str(exe)], check=True)
            print(f"Built native executable: {exe}")
        elif a.cmd == "init":
            d = Path(a.name); d.mkdir(exist_ok=True)
            (d/"main.nxs").write_text('say "Hello from VORTEX!"\\n', encoding="utf-8")
            (d/"vortex.json").write_text(json.dumps({"name":a.name,"version":"0.1.0","dependencies":{}}, indent=2), encoding="utf-8")
            print(f"Created project: {d}")
        elif a.cmd == "install":
            print("Package install is not connected to a public registry yet.")
            print("For now, add trusted local modules under ./vortexlib/ and import support is planned.")
        elif a.cmd == "doctor":
            print("VORTEX:", VERSION)
            print("Python:", sys.version.split()[0])
            print("C compiler:", shutil.which("clang") or shutil.which("gcc") or "not found")
            print("Godot:", shutil.which("godot") or shutil.which("godot4") or "not found")
    except Exception as e:
        print("VORTEX ERROR:", e, file=sys.stderr); sys.exit(1)

if __name__ == "__main__":
    main()
