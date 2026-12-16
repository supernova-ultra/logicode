import 'package:flutter/cupertino.dart';
import 'package:flutter/foundation.dart' show kIsWeb;
import 'package:flutter/services.dart';
import 'package:re_editor/re_editor.dart';

import '../core/languages.dart';
import '../core/services.dart';
import '../core/syntax.dart';
import '../core/theme.dart';
import 'web/editor_bridge.dart';

/// The editor's default keys, except that Ctrl/Cmd+Enter is left to the
/// screen around it (run / submit) instead of inserting a line break.
class _EditorKeys extends CodeShortcutsActivatorsBuilder {
  const _EditorKeys();
  static const _defaults = DefaultCodeShortcutsActivatorsBuilder();

  @override
  List<ShortcutActivator>? build(CodeShortcutType type) {
    if (type == CodeShortcutType.newLine) {
      return const [
        SingleActivator(LogicalKeyboardKey.enter),
        SingleActivator(LogicalKeyboardKey.enter, shift: true),
        SingleActivator(LogicalKeyboardKey.numpadEnter),
      ];
    }
    return _defaults.build(type);
  }
}

/// On the web, copy/cut/paste keys must reach the browser, whose native events
/// [attachEditorBridge] handles; the editor's own actions would read the
/// clipboard through a permission prompt instead.
final Map<Type, Action<Intent>>? _webClipboardPassThrough = kIsWeb
    ? {
        CodeShortcutCopyIntent: DoNothingAction(consumesKey: false),
        CodeShortcutCutIntent: DoNothingAction(consumesKey: false),
        CodeShortcutPasteIntent: DoNothingAction(consumesKey: false),
        CodeShortcutSelectAllIntent: DoNothingAction(consumesKey: false),
      }
    : null;

/// A code editor with highlighting, line numbers, folding and the app's
/// clipboard handling. Used by problems, lessons and the playground.
class CodeField extends StatefulWidget {
  final CodeLineEditingController controller;
  final FocusNode focusNode;
  final String langId;
  final double? fontSize;
  final EdgeInsets padding;
  final bool readOnly;
  const CodeField({
    super.key,
    required this.controller,
    required this.focusNode,
    required this.langId,
    this.fontSize,
    this.padding = const EdgeInsets.fromLTRB(4, 10, 16, 120),
    this.readOnly = false,
  });

  @override
  State<CodeField> createState() => _CodeFieldState();
}

class _CodeFieldState extends State<CodeField> {
  late final _toolbar = MobileSelectionToolbarController(builder: _toolbarBuilder);
  late final void Function() _detachBridge;

  @override
  void initState() {
    super.initState();
    _detachBridge = attachEditorBridge(
      controller: () => widget.controller,
      isActive: () => mounted && widget.focusNode.hasFocus,
    );
  }

  @override
  void dispose() {
    _detachBridge();
    super.dispose();
  }

  Widget _toolbarBuilder({
    required BuildContext context,
    required TextSelectionToolbarAnchors anchors,
    required CodeLineEditingController controller,
    required VoidCallback onDismiss,
    required VoidCallback onRefresh,
  }) {
    final loc = CupertinoLocalizations.of(context);
    Widget btn(String text, VoidCallback f) => CupertinoTextSelectionToolbarButton.text(
          text: text,
          onPressed: () {
            f();
            onDismiss();
          },
        );
    return CupertinoTextSelectionToolbar(
      anchorAbove: anchors.primaryAnchor,
      anchorBelow: anchors.secondaryAnchor ?? anchors.primaryAnchor,
      children: [
        if (!controller.selection.isCollapsed) btn(loc.cutButtonLabel, controller.cut),
        if (!controller.selection.isCollapsed) btn(loc.copyButtonLabel, controller.copy),
        if (!widget.readOnly) btn(loc.pasteButtonLabel, controller.paste),
        btn(loc.selectAllButtonLabel, controller.selectAll),
      ],
    );
  }

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final sv = AppScope.of(context);
    return ListenableBuilder(
      listenable: sv.settings,
      builder: (context, _) {
        final lang = CodeLang.byId(widget.langId);
        final size = widget.fontSize ?? sv.settings.fontSize;
        final mono = AppText.mono(size, color: p.text3);
        return CodeEditor(
          controller: widget.controller,
          focusNode: widget.focusNode,
          readOnly: widget.readOnly,
          toolbarController: _toolbar,
          shortcutsActivatorsBuilder: const _EditorKeys(),
          shortcutOverrideActions: _webClipboardPassThrough,
          wordWrap: false,
          autocompleteSymbols: true,
          padding: widget.padding,
          style: CodeEditorStyle(
            fontSize: size,
            fontFamily: AppText.monoFamily,
            fontHeight: 1.55,
            textColor: p.isDark ? const Color(0xFFDCE1F2) : const Color(0xFF24292F),
            backgroundColor: p.editorBg,
            selectionColor: p.accent.withValues(alpha: 0.24),
            highlightColor: p.warning.withValues(alpha: 0.25),
            cursorColor: p.accent,
            cursorWidth: 2,
            cursorLineColor: p.isDark ? const Color(0x0DFFFFFF) : const Color(0x085856D6),
            chunkIndicatorColor: p.text3,
            codeTheme: CodeHighlightTheme(
              languages: {lang.id: CodeHighlightThemeMode(mode: lang.mode)},
              theme: codeTheme(p),
            ),
          ),
          indicatorBuilder: (context, editing, chunk, notifier) => Row(children: [
            DefaultCodeLineNumber(
              controller: editing,
              notifier: notifier,
              textStyle: mono,
              focusedTextStyle: mono.copyWith(color: p.text2),
              minNumberCount: 2,
            ),
            DefaultCodeChunkIndicator(width: 18, controller: chunk, notifier: notifier),
          ]),
        );
      },
    );
  }
}
