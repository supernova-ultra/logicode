import 'package:flutter/cupertino.dart';
import 'package:flutter/services.dart';
import 'package:re_editor/re_editor.dart';

import '../../core/l10n.dart';
import '../../core/models.dart';
import '../../core/services.dart';
import '../../core/theme.dart';
import '../../widgets/code_field.dart';
import '../../widgets/common.dart';
import '../problem/editor_panel.dart' show SymbolBar;
import 'blocks.dart';

/// Opens a scratch editor with [code]: change it, give it input, run it.
Future<void> openPlayground(BuildContext context, {required String lang, required String code, String stdin = ''}) {
  return Navigator.of(context, rootNavigator: true).push(CupertinoPageRoute<void>(
    fullscreenDialog: true,
    builder: (_) => Playground(lang: lang, code: code, stdin: stdin),
  ));
}

class Playground extends StatefulWidget {
  final String lang;
  final String code;
  final String stdin;
  const Playground({super.key, required this.lang, required this.code, this.stdin = ''});

  @override
  State<Playground> createState() => _PlaygroundState();
}

class _PlaygroundState extends State<Playground> {
  late final _editor = CodeLineEditingController.fromText(widget.code, const CodeLineOptions(indentSize: 4));
  late final _stdin = TextEditingController(text: widget.stdin);
  final _focus = FocusNode();
  bool _running = false;
  ProgramOutcome? _out;
  String? _error;

  @override
  void dispose() {
    _editor.dispose();
    _stdin.dispose();
    _focus.dispose();
    super.dispose();
  }

  Future<void> _run() async {
    if (_running) return;
    setState(() {
      _running = true;
      _error = null;
    });
    final offline = S.of(context).t('learn.offline');
    try {
      _out = await AppScope.of(context).judge.runProgram(widget.lang, _editor.text, stdin: _stdin.text);
    } on JudgeException catch (e) {
      _out = null;
      _error = e.kind == 'network' ? offline : e.message;
    } finally {
      if (mounted) setState(() => _running = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final keyboard = MediaQuery.viewInsetsOf(context).bottom > 0;
    final o = _out;
    final result = _error != null
        ? OutputBox(text: _error!, error: true, label: s.t('learn.error'))
        : o == null
            ? null
            : o.compileError
                ? OutputBox(text: o.compileOutput, error: true, label: s.t('learn.compilerSays'))
                : OutputBox(
                    text: o.stdout + (o.stderr.isNotEmpty ? '\n${o.stderr}' : ''),
                    error: o.status != 'ok',
                    label: o.status == 'ok' ? s.t('learn.output') : s.t('verdict.${o.status}'),
                  );
    final side = Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Text(s.t('learn.stdin'), style: AppText.ui(13, weight: FontWeight.w600, color: p.text2)),
      const SizedBox(height: 6),
      CupertinoTextField(
        controller: _stdin,
        maxLines: 4,
        minLines: 2,
        placeholder: s.t('learn.stdinHint'),
        style: AppText.mono(14, color: p.text),
        padding: const EdgeInsets.all(10),
        decoration: BoxDecoration(color: p.surface2, borderRadius: BorderRadius.circular(Radii.s)),
      ),
      const SizedBox(height: 10),
      ?result,
    ]);
    return CallbackShortcuts(
      bindings: {
        const SingleActivator(LogicalKeyboardKey.enter, control: true): _run,
        const SingleActivator(LogicalKeyboardKey.enter, meta: true): _run,
      },
      child: CupertinoPageScaffold(
        backgroundColor: p.bg,
        navigationBar: CupertinoNavigationBar(
          backgroundColor: p.surface.withValues(alpha: 0.92),
          leading: IconTap(CupertinoIcons.xmark, size: 20, onTap: () => Navigator.pop(context)),
          middle: Text(s.t('learn.playground')),
          trailing: AppButton(
            label: s.t('learn.run'),
            icon: CupertinoIcons.play_fill,
            dense: true,
            kind: ButtonKind.success,
            loading: _running,
            onPressed: _run,
          ),
        ),
        child: SafeArea(
          child: LayoutBuilder(builder: (context, box) {
            final editor = Container(
              decoration: BoxDecoration(
                color: p.editorBg,
                borderRadius: BorderRadius.circular(Radii.m),
                border: Border.all(color: p.separator, width: 0.5),
              ),
              clipBehavior: Clip.antiAlias,
              child: CodeField(controller: _editor, focusNode: _focus, langId: widget.lang),
            );
            if (box.maxWidth > 820) {
              return Padding(
                padding: const EdgeInsets.all(Gap.m),
                child: Row(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                  Expanded(flex: 3, child: editor),
                  const SizedBox(width: Gap.m),
                  Expanded(flex: 2, child: SingleChildScrollView(child: side)),
                ]),
              );
            }
            return Column(children: [
              Expanded(child: Padding(padding: const EdgeInsets.fromLTRB(Gap.s, Gap.s, Gap.s, 0), child: editor)),
              if (keyboard)
                SymbolBar(editor: _editor)
              else
                ConstrainedBox(
                  constraints: BoxConstraints(maxHeight: box.maxHeight * 0.45),
                  child: SingleChildScrollView(padding: const EdgeInsets.all(Gap.m), child: side),
                ),
            ]);
          }),
        ),
      ),
    );
  }
}
