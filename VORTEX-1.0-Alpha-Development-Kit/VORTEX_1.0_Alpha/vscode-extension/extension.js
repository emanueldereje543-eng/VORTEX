const vscode = require("vscode");
const path = require("path");
function activate(context) {
  const disposable = vscode.commands.registerCommand("vortex.runFile", () => {
    const editor = vscode.window.activeTextEditor;
    if (!editor) return;
    const folders = vscode.workspace.workspaceFolders;
    if (!folders) {
      vscode.window.showErrorMessage("Open the VORTEX project folder first.");
      return;
    }
    const root = folders[0].uri.fsPath;
    const runner = path.join(root, "vortex.py");
    const file = editor.document.fileName;
    const terminal = vscode.window.createTerminal("VORTEX");
    terminal.show();
    terminal.sendText(`python "${runner}" run "${file}"`);
  });
  context.subscriptions.push(disposable);
}
function deactivate() {}
module.exports = { activate, deactivate };
