import 'package:re_editor/re_editor.dart';

/// Does nothing outside the browser: the editor's own shortcuts work there.
void Function() attachEditorBridge({
  required CodeLineEditingController Function() controller,
  required bool Function() isActive,
}) =>
    () {};
