import 'package:flutter/cupertino.dart';
import 'package:re_editor/re_editor.dart';

import '../../core/l10n.dart';
import '../../core/languages.dart';
import '../../core/theme.dart';
import '../../widgets/code_field.dart';
import '../../widgets/common.dart';
import 'workspace.dart';

class CodeEditorView extends StatelessWidget {
  final Workspace ws;
  final FocusNode focusNode;
  const CodeEditorView({super.key, required this.ws, required this.focusNode});

  @override
  Widget build(BuildContext context) {
    return ListenableBuilder(
      listenable: ws,
      builder: (context, _) => CodeField(controller: ws.editor, focusNode: focusNode, langId: ws.lang),
    );
  }
}

/// Keys that are hard to reach on a phone keyboard.
class SymbolBar extends StatelessWidget {
  final CodeLineEditingController editor;
  const SymbolBar({super.key, required this.editor});

  static const _symbols = ['(', ')', '{', '}', '[', ']', ';', ':', '=', '<', '>', '"', "'", '.', ',', '+', '-', '*', '/', '%', '!', '&', '|', '_', '#'];

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    Widget key(Widget child, VoidCallback onTap, {double width = 38}) => Padding(
          padding: const EdgeInsets.symmetric(horizontal: 2.5),
          child: Tappable(
            onTap: onTap,
            pressedOpacity: 0.4,
            child: Container(
              width: width,
              height: 36,
              alignment: Alignment.center,
              decoration: BoxDecoration(
                color: p.surface,
                borderRadius: BorderRadius.circular(7),
                boxShadow: [BoxShadow(color: const Color(0x22000000), offset: const Offset(0, 1), blurRadius: 0.5)],
              ),
              child: child,
            ),
          ),
        );
    return Container(
      height: 48,
      decoration: BoxDecoration(
        color: p.isDark ? const Color(0xFF2C2C2E) : const Color(0xFFD1D3D9),
        border: Border(top: BorderSide(color: p.separator, width: 0.5)),
      ),
      child: ListView(
        scrollDirection: Axis.horizontal,
        padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 6),
        children: [
          key(Icon(CupertinoIcons.arrow_right_to_line, size: 17, color: p.text), editor.applyIndent, width: 48),
          key(Icon(CupertinoIcons.arrow_uturn_left, size: 17, color: p.text), editor.undo),
          key(Icon(CupertinoIcons.arrow_uturn_right, size: 17, color: p.text), editor.redo),
          for (final s in _symbols)
            key(Text(s, style: AppText.mono(17, color: p.text, weight: FontWeight.w500)), () => editor.replaceSelection(s)),
        ],
      ),
    );
  }
}

/// Pill showing the current language; opens a picker.
class LanguageButton extends StatelessWidget {
  final Workspace ws;
  const LanguageButton({super.key, required this.ws});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final lang = CodeLang.byId(ws.lang);
    return Tappable(
      onTap: () => pickLanguage(context, ws.lang, ws.switchLang),
      child: Container(
        height: 34,
        padding: const EdgeInsets.symmetric(horizontal: 11),
        decoration: BoxDecoration(color: p.surface2, borderRadius: BorderRadius.circular(9)),
        child: Row(mainAxisSize: MainAxisSize.min, children: [
          Container(width: 8, height: 8, decoration: BoxDecoration(color: lang.color, shape: BoxShape.circle)),
          const SizedBox(width: 7),
          Text(lang.name, style: AppText.ui(14, weight: FontWeight.w600, color: p.text)),
          const SizedBox(width: 4),
          Icon(CupertinoIcons.chevron_up_chevron_down, size: 13, color: p.text2),
        ]),
      ),
    );
  }
}

Future<void> pickLanguage(BuildContext context, String current, ValueChanged<String> onPick) {
  final s = S.of(context);
  return showCupertinoModalPopup<void>(
    context: context,
    builder: (ctx) => CupertinoActionSheet(
      title: Text(s.t('editor.language')),
      actions: [
        for (final l in CodeLang.all)
          CupertinoActionSheetAction(
            isDefaultAction: l.id == current,
            onPressed: () {
              Navigator.pop(ctx);
              onPick(l.id);
            },
            child: Row(mainAxisAlignment: MainAxisAlignment.center, children: [
              Container(width: 9, height: 9, decoration: BoxDecoration(color: l.color, shape: BoxShape.circle)),
              const SizedBox(width: 10),
              Text(l.name),
              if (l.id == current) ...[const SizedBox(width: 8), const Icon(CupertinoIcons.checkmark_alt, size: 18)],
            ]),
          ),
      ],
      cancelButton: CupertinoActionSheetAction(onPressed: () => Navigator.pop(ctx), child: Text(s.t('common.cancel'))),
    ),
  );
}

Future<void> confirmReset(BuildContext context, Workspace ws) async {
  final s = S.of(context);
  final ok = await confirm(
    context,
    title: s.t('editor.reset.title'),
    body: s.t('editor.reset.body'),
    ok: s.t('editor.reset.ok'),
    destructive: true,
  );
  if (ok) ws.resetCode();
}
