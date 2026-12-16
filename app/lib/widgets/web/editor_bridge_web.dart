import 'dart:js_interop';

import 'package:re_editor/re_editor.dart';
import 'package:web/web.dart' as web;

/// Listens on the document (capture phase, so before the hidden input sees the
/// event) while [isActive] is true. Returns a function that removes the
/// listeners.
void Function() attachEditorBridge({
  required CodeLineEditingController Function() controller,
  required bool Function() isActive,
}) {
  void onKeyDown(web.KeyboardEvent e) {
    if (!isActive()) return;
    final mod = e.ctrlKey || e.metaKey;
    if (mod && !e.altKey && !e.shiftKey && e.key.toLowerCase() == 'a') {
      e.preventDefault();
      controller().selectAll();
    }
  }

  void onCopy(web.ClipboardEvent e) {
    if (!isActive()) return;
    final c = controller();
    if (c.selection.isCollapsed) return;
    e.clipboardData?.setData('text/plain', c.selectedText);
    e.preventDefault();
  }

  void onCut(web.ClipboardEvent e) {
    if (!isActive()) return;
    final c = controller();
    if (c.selection.isCollapsed) return;
    e.clipboardData?.setData('text/plain', c.selectedText);
    e.preventDefault();
    c.deleteSelection();
  }

  void onPaste(web.ClipboardEvent e) {
    if (!isActive()) return;
    final text = e.clipboardData?.getData('text/plain') ?? '';
    e.preventDefault();
    if (text.isEmpty) return;
    // Windows clipboards carry \r\n; the editor wants \n only.
    controller().replaceSelection(text.replaceAll('\r\n', '\n').replaceAll('\r', '\n'));
  }

  final key = onKeyDown.toJS;
  final copy = onCopy.toJS;
  final cut = onCut.toJS;
  final paste = onPaste.toJS;
  final doc = web.document;
  doc.addEventListener('keydown', key, true.toJS);
  doc.addEventListener('copy', copy, true.toJS);
  doc.addEventListener('cut', cut, true.toJS);
  doc.addEventListener('paste', paste, true.toJS);
  return () {
    doc.removeEventListener('keydown', key, true.toJS);
    doc.removeEventListener('copy', copy, true.toJS);
    doc.removeEventListener('cut', cut, true.toJS);
    doc.removeEventListener('paste', paste, true.toJS);
  };
}
