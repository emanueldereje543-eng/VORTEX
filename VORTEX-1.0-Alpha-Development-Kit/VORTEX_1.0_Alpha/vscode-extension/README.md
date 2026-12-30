# Publishing the VORTEX VS Code extension

1. Replace `YOUR_PUBLISHER_ID` in package.json with your Marketplace publisher ID.
2. Install Node.js.
3. Run `npm install -g @vscode/vsce`.
4. In this folder run `vsce package` to create a `.vsix`.
5. Create a publisher and Personal Access Token in the Visual Studio Marketplace publisher portal.
6. Publish with `vsce publish` after reviewing Microsoft's current publishing requirements.

This extension recognizes `.nxs`, highlights syntax and runs the current file using the VORTEX CLI. It does not bundle the compiler/runtime; install the VORTEX project separately.
