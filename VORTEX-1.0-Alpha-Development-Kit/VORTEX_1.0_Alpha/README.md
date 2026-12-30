# VORTEX 1.0 Alpha — Development Kit

This is a **working foundation / alpha**, not the finished all-in-one platform.

## Requirements
- Python 3.10+
- Optional: Clang or GCC for native executable builds
- Optional: Godot 4 for game projects (not bundled)
- Optional: AI frameworks such as PyTorch installed separately

## Windows quick start
Open this folder in VS Code, then Terminal:

```powershell
python vortex.py version
python vortex.py run examples/hello.nxs
python vortex.py run examples/hello.nxs --debug
python vortex.py build examples/native_demo.nxs
python vortex.py doctor
```

To create a project:

```powershell
python vortex.py init MyGame
```

## VS Code extension
Install `vscode-extension` by packaging it with `vsce` (see its README). The extension recognizes `.nxs`, highlights VORTEX syntax and offers **VORTEX: Run Current File**.

## Honest feature status
- Language CLI and `.nxs` source: included
- Basic interpreter: included (simple output and numeric/string variables)
- Native C backend: included for a small subset (`say`, numeric/string `let`)
- Debug trace: included (line-by-line trace, not a full interactive debugger)
- Project initializer: included
- Package manager: command placeholder only; no registry yet
- Godot integration: not implemented; use Godot separately
- AI/neural-network runtime: not implemented; integrate a supported ML framework separately
- Robotics drivers: not implemented
- Full 2D/3D engine: not implemented
- 15B+ model training: not included and not realistic on ordinary laptop hardware

This kit is intended as a base to develop and test. Do not describe it as a finished compiler, engine, AI platform, or robotics SDK.
