import 'dart:async';

import 'package:flutter/cupertino.dart';
import 'package:flutter/services.dart';
import 'package:go_router/go_router.dart';
import 'package:re_editor/re_editor.dart';

import '../../core/course.dart';
import '../../core/l10n.dart';
import '../../core/models.dart';
import '../../core/services.dart';
import '../../core/theme.dart';
import '../../widgets/code_field.dart';
import '../../widgets/common.dart';
import '../../widgets/rich_text.dart';
import '../../widgets/split_view.dart';
import '../problem/editor_panel.dart' show SymbolBar;
import 'blocks.dart';

/// A practice task: statement on one side, editor and results on the other.
class TaskScreen extends StatefulWidget {
  final String course;
  final String lesson;
  final String task;
  const TaskScreen({super.key, required this.course, required this.lesson, required this.task});

  @override
  State<TaskScreen> createState() => _TaskScreenState();
}

class _TaskScreenState extends State<TaskScreen> {
  Course? _course;
  Lesson? _lesson;
  CourseTask? _t;
  bool _failed = false;
  CodeLineEditingController? _editor;
  final _focus = FocusNode();
  final _stdin = TextEditingController();
  Timer? _save;

  bool _running = false;
  bool _checking = false;
  ProgramOutcome? _run;
  TaskReport? _report;
  String? _error;
  int _page = 0; // narrow: 0 statement, 1 code, 2 result

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    if (_t == null && !_failed) _load();
  }

  Future<void> _load() async {
    final sv = AppScope.of(context);
    try {
      final c = await sv.courses.course(widget.course);
      final l = await sv.courses.lesson(widget.course, widget.lesson);
      final t = l.tasks.firstWhere((x) => x.id == widget.task);
      if (!mounted) return;
      final code = sv.learn.draft(t.id) ?? t.starter;
      final ed = CodeLineEditingController.fromText(code, const CodeLineOptions(indentSize: 4));
      ed.addListener(_onEdit);
      _stdin.text = t.examples.isEmpty ? '' : t.examples.first.$1;
      setState(() {
        _course = c;
        _lesson = l;
        _t = t;
        _editor = ed;
      });
    } catch (_) {
      if (mounted) setState(() => _failed = true);
    }
  }

  void _onEdit() {
    _save?.cancel();
    _save = Timer(const Duration(milliseconds: 400), _saveNow);
  }

  void _saveNow() {
    final t = _t, ed = _editor;
    if (t == null || ed == null) return;
    final sv = AppScope.of(context);
    if (ed.text == t.starter) {
      sv.learn.clearDraft(t.id);
    } else {
      sv.learn.saveDraft(t.id, ed.text);
    }
  }

  @override
  void dispose() {
    _save?.cancel();
    _editor?.removeListener(_onEdit);
    _editor?.dispose();
    _focus.dispose();
    _stdin.dispose();
    super.dispose();
  }

  bool get _busy => _running || _checking;

  Future<void> _runCode() async {
    if (_busy || _editor == null) return;
    _saveNow();
    setState(() {
      _running = true;
      _error = null;
      _report = null;
      if (!isWide(context)) _page = 2;
    });
    final offline = S.of(context).t('learn.offline');
    try {
      _run = await AppScope.of(context).judge.runProgram(_course!.language, _editor!.text, stdin: _stdin.text);
    } on JudgeException catch (e) {
      _run = null;
      _error = e.kind == 'network' ? offline : e.message;
    } finally {
      if (mounted) setState(() => _running = false);
    }
  }

  Future<void> _check() async {
    if (_busy || _editor == null) return;
    _saveNow();
    final sv = AppScope.of(context);
    final s = S.of(context);
    setState(() {
      _checking = true;
      _error = null;
      _run = null;
      if (!isWide(context)) _page = 2;
    });
    try {
      final r = await sv.judge.checkTask(_t!.id, _editor!.text);
      sv.learn.addAttempt(_t!.id);
      _report = r;
      if (r.accepted) {
        sv.learn.solveTask(_t!.id, _lesson!.id);
        if (mounted) showToast(context, s.t('learn.taskSolved'), icon: CupertinoIcons.star_fill);
      }
    } on JudgeException catch (e) {
      _report = null;
      _error = e.kind == 'network' ? s.t('learn.offline') : e.message;
    } finally {
      if (mounted) setState(() => _checking = false);
    }
  }

  void _reset() async {
    final s = S.of(context);
    final learn = AppScope.of(context).learn;
    final ok = await confirm(context, title: s.t('editor.reset.title'), body: s.t('editor.reset.body'), ok: s.t('editor.reset.ok'), destructive: true);
    if (ok && _editor != null) {
      _editor!.text = _t!.starter;
      learn.clearDraft(_t!.id);
    }
  }

  CourseTask? get _nextTask {
    final l = _lesson!;
    final i = l.tasks.indexWhere((x) => x.id == _t!.id);
    return i + 1 < l.tasks.length ? l.tasks[i + 1] : null;
  }

  void _goNext() {
    final n = _nextTask;
    if (n != null) {
      context.pushReplacement('/c/${widget.course}/${widget.lesson}/t/${n.id}');
    } else {
      context.pop();
    }
  }

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    if (_failed) {
      return CupertinoPageScaffold(
        navigationBar: CupertinoNavigationBar(backgroundColor: p.bg),
        child: EmptyState(icon: CupertinoIcons.hammer, title: s.t('learn.notFound')),
      );
    }
    if (_t == null) return CupertinoPageScaffold(backgroundColor: p.bg, child: const Center(child: CupertinoActivityIndicator()));
    final body = isWide(context) ? _wide() : _narrow();
    return CallbackShortcuts(
      bindings: {
        const SingleActivator(LogicalKeyboardKey.enter, control: true): _runCode,
        const SingleActivator(LogicalKeyboardKey.enter, meta: true): _runCode,
        const SingleActivator(LogicalKeyboardKey.enter, control: true, shift: true): _check,
        const SingleActivator(LogicalKeyboardKey.enter, meta: true, shift: true): _check,
      },
      child: body,
    );
  }

  Widget _buttons({bool compact = false}) {
    final s = S.of(context);
    return Row(mainAxisSize: MainAxisSize.min, children: [
      AppButton(
        label: compact ? '' : s.t('learn.run'),
        icon: CupertinoIcons.play_fill,
        kind: ButtonKind.tinted,
        dense: true,
        loading: _running,
        onPressed: _busy ? null : _runCode,
      ),
      const SizedBox(width: Gap.s),
      AppButton(
        label: s.t('learn.checkTask'),
        icon: CupertinoIcons.checkmark_seal_fill,
        kind: ButtonKind.success,
        dense: true,
        loading: _checking,
        onPressed: _busy ? null : _check,
      ),
    ]);
  }

  Widget _editorBox() {
    final p = Palette.of(context);
    return ColoredBox(color: p.editorBg, child: CodeField(controller: _editor!, focusNode: _focus, langId: _course!.language));
  }

  Widget _wide() {
    final p = Palette.of(context);
    final s = S.of(context);
    Widget panel(Widget child) => Container(
          alignment: Alignment.topCenter,
          decoration: BoxDecoration(
            color: p.surface,
            borderRadius: BorderRadius.circular(Radii.m),
            border: p.isDark ? null : Border.all(color: p.separator, width: 0.5),
          ),
          clipBehavior: Clip.antiAlias,
          child: child,
        );
    return CupertinoPageScaffold(
      backgroundColor: p.bg,
      child: SafeArea(
        child: Column(children: [
          Container(
            height: 54,
            padding: const EdgeInsets.symmetric(horizontal: Gap.m),
            child: Row(children: [
              IconTap(CupertinoIcons.chevron_left, tooltip: s.t('common.back'),
                  onTap: () => context.canPop() ? context.pop() : context.go('/c/${widget.course}/${widget.lesson}')),
              const SizedBox(width: Gap.s),
              Expanded(
                child: Text(_t!.title, maxLines: 1, overflow: TextOverflow.ellipsis, style: AppText.ui(16, weight: FontWeight.w600, color: p.text)),
              ),
              IconTap(CupertinoIcons.arrow_counterclockwise, size: 18, color: p.text2, tooltip: s.t('editor.reset'), onTap: _reset),
              const SizedBox(width: Gap.s),
              _buttons(),
            ]),
          ),
          Expanded(
            child: Padding(
              padding: const EdgeInsets.fromLTRB(Gap.s, 0, Gap.s, Gap.s),
              child: SplitView(
                initial: 0.4,
                minFirst: 320,
                minSecond: 420,
                first: panel(SingleChildScrollView(padding: const EdgeInsets.all(Gap.l), child: _statement())),
                second: SplitView(
                  axis: Axis.vertical,
                  initial: 0.62,
                  minFirst: 160,
                  minSecond: 140,
                  first: panel(_editorBox()),
                  second: panel(SingleChildScrollView(padding: const EdgeInsets.all(Gap.m), child: _console())),
                ),
              ),
            ),
          ),
        ]),
      ),
    );
  }

  Widget _narrow() {
    final p = Palette.of(context);
    final s = S.of(context);
    final keyboard = MediaQuery.viewInsetsOf(context).bottom > 0;
    final actions = Container(
      padding: const EdgeInsets.fromLTRB(Gap.m, Gap.s, Gap.m, Gap.s),
      decoration: BoxDecoration(color: p.surface, border: Border(top: BorderSide(color: p.separator, width: 0.5))),
      child: SafeArea(
        top: false,
        child: Row(children: [
          IconTap(CupertinoIcons.arrow_counterclockwise, size: 18, color: p.text2, onTap: _reset),
          const Spacer(),
          _buttons(),
        ]),
      ),
    );
    final pages = [
      SingleChildScrollView(padding: const EdgeInsets.all(Gap.l), child: _statement()),
      Column(children: [Expanded(child: _editorBox()), if (keyboard) SymbolBar(editor: _editor!)]),
      SingleChildScrollView(padding: const EdgeInsets.all(Gap.l), child: _console()),
    ];
    return CupertinoPageScaffold(
      backgroundColor: p.bg,
      navigationBar: CupertinoNavigationBar(
        backgroundColor: p.surface.withValues(alpha: 0.92),
        border: Border(bottom: BorderSide(color: p.separator, width: 0.5)),
        leading: IconTap(CupertinoIcons.chevron_left, size: 22,
            onTap: () => context.canPop() ? context.pop() : context.go('/c/${widget.course}/${widget.lesson}')),
        middle: Text(_t!.title, maxLines: 1, overflow: TextOverflow.ellipsis),
      ),
      child: SafeArea(
        bottom: false,
        child: Column(children: [
          Container(
            width: double.infinity,
            color: p.surface.withValues(alpha: 0.92),
            padding: const EdgeInsets.fromLTRB(Gap.l, Gap.s, Gap.l, Gap.s),
            child: CupertinoSlidingSegmentedControl<int>(
              groupValue: _page,
              children: {
                0: Padding(padding: const EdgeInsets.symmetric(vertical: 6), child: Text(s.t('learn.statement'))),
                1: Padding(padding: const EdgeInsets.symmetric(vertical: 6), child: Text(s.t('learn.code'))),
                2: Padding(padding: const EdgeInsets.symmetric(vertical: 6), child: Text(s.t('learn.result'))),
              },
              onValueChanged: (v) => setState(() => _page = v ?? 0),
            ),
          ),
          Expanded(child: IndexedStack(index: _page, children: pages)),
          if (!keyboard) actions,
        ]),
      ),
    );
  }

  // ---- statement
  Widget _statement() {
    final p = Palette.of(context);
    final s = S.of(context);
    final sv = AppScope.of(context);
    final t = _t!;
    return ListenableBuilder(
      listenable: sv.learn,
      builder: (context, _) {
        final solved = sv.learn.taskSolved(t.id);
        final hints = sv.learn.hintsShown(t.id);
        final attempts = sv.learn.attempts(t.id);
        final canSee = solved || attempts >= 3;
        final levelColor = [p.success, p.warning, p.danger][t.level - 1];
        return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
          Row(children: [
            Expanded(child: Text(t.title, style: AppText.ui(22, weight: FontWeight.w800, color: p.text))),
            if (solved)
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
                decoration: BoxDecoration(color: p.success.withValues(alpha: 0.15), borderRadius: BorderRadius.circular(6)),
                child: Row(mainAxisSize: MainAxisSize.min, children: [
                  Icon(CupertinoIcons.checkmark_alt, size: 14, color: p.success),
                  const SizedBox(width: 4),
                  Text(s.t('learn.solved'), style: AppText.ui(12.5, weight: FontWeight.w700, color: p.success)),
                ]),
              ),
          ]),
          const SizedBox(height: 6),
          Row(children: [
            for (var k = 0; k < 3; k++)
              Icon(k < t.level ? CupertinoIcons.star_fill : CupertinoIcons.star, size: 13, color: k < t.level ? levelColor : p.text3),
            const SizedBox(width: 6),
            Text(s.t('learn.level${t.level}'), style: AppText.ui(13, color: p.text2)),
          ]),
          const SizedBox(height: Gap.l),
          AppMarkdown(t.md, fontSize: 15.5),
          if (t.rules.isNotEmpty) ...[
            const SizedBox(height: Gap.l),
            Container(
              padding: const EdgeInsets.all(12),
              decoration: BoxDecoration(color: p.warning.withValues(alpha: 0.1), borderRadius: BorderRadius.circular(Radii.m)),
              child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Text(s.t('learn.rules'), style: AppText.ui(14, weight: FontWeight.w700, color: p.text)),
                const SizedBox(height: 6),
                for (final r in t.rules)
                  Padding(
                    padding: const EdgeInsets.only(bottom: 4),
                    child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                      Padding(padding: const EdgeInsets.only(top: 3), child: Icon(CupertinoIcons.exclamationmark_circle, size: 14, color: p.warning)),
                      const SizedBox(width: 6),
                      Expanded(child: AppMarkdown(r, fontSize: 14.5)),
                    ]),
                  ),
              ]),
            ),
          ],
          for (var i = 0; i < t.examples.length; i++) ...[
            const SizedBox(height: Gap.l),
            Text(s.f('learn.example', {'n': i + 1}), style: AppText.ui(14.5, weight: FontWeight.w700, color: p.text)),
            const SizedBox(height: 6),
            _ExampleIO(input: t.examples[i].$1, output: t.examples[i].$2),
          ],
          const SizedBox(height: Gap.xl),
          for (var i = 0; i < hints; i++)
            Padding(
              padding: const EdgeInsets.only(bottom: Gap.s),
              child: Callout(kind: 'tip', title: s.f('learn.hintN', {'n': i + 1}), md: t.hints[i]),
            ),
          Wrap(spacing: Gap.s, runSpacing: Gap.s, children: [
            if (hints < t.hints.length)
              AppButton(
                label: s.f('learn.showHint', {'n': hints + 1, 'of': t.hints.length}),
                icon: CupertinoIcons.lightbulb,
                kind: ButtonKind.tinted,
                dense: true,
                onPressed: () => sv.learn.showHint(t.id, hints + 1),
              ),
            AppButton(
              label: canSee ? s.t('learn.showSolution') : s.t('learn.solutionLocked'),
              icon: canSee ? CupertinoIcons.eye : CupertinoIcons.lock,
              kind: ButtonKind.plain,
              dense: true,
              onPressed: canSee ? () => _showSolution(t) : null,
            ),
          ]),
        ]);
      },
    );
  }

  void _showSolution(CourseTask t) {
    final p = Palette.of(context);
    final s = S.of(context);
    showCupertinoModalPopup<void>(
      context: context,
      builder: (ctx) => Container(
        height: MediaQuery.sizeOf(ctx).height * 0.8,
        decoration: BoxDecoration(color: p.bg, borderRadius: const BorderRadius.vertical(top: Radius.circular(16))),
        child: SafeArea(
          child: SingleChildScrollView(
            padding: const EdgeInsets.all(Gap.l),
            child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
              Row(children: [
                Expanded(child: Text(s.t('learn.solution'), style: AppText.ui(20, weight: FontWeight.w800, color: p.text))),
                IconTap(CupertinoIcons.xmark_circle_fill, color: p.text3, onTap: () => Navigator.pop(ctx)),
              ]),
              const SizedBox(height: Gap.m),
              CodePanel(code: t.solution.trimRight(), lang: _course!.language),
              if (t.explain.isNotEmpty) ...[
                const SizedBox(height: Gap.l),
                AppMarkdown(t.explain, fontSize: 15),
              ],
            ]),
          ),
        ),
      ),
    );
  }

  // ---- results
  Widget _console() {
    final p = Palette.of(context);
    final s = S.of(context);
    final r = _report;
    final o = _run;
    Widget? result;
    if (_error != null) {
      result = OutputBox(text: _error!, error: true, label: s.t('learn.error'));
    } else if (r != null) {
      result = _ReportView(r: r, onNext: r.accepted ? _goNext : null, hasNext: _nextTask != null);
    } else if (o != null) {
      result = o.compileError
          ? OutputBox(text: o.compileOutput, error: true, label: s.t('learn.compilerSays'))
          : OutputBox(
              text: o.stdout + (o.stderr.isNotEmpty ? '\n${o.stderr}' : ''),
              error: o.status != 'ok',
              stdin: _stdin.text,
              label: o.status == 'ok' ? s.t('learn.output') : s.t('verdict.${o.status}'),
            );
    }
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      if (result != null) ...[result, const SizedBox(height: Gap.l)],
      Text(s.t('learn.stdin'), style: AppText.ui(13, weight: FontWeight.w600, color: p.text2)),
      const SizedBox(height: 6),
      CupertinoTextField(
        controller: _stdin,
        maxLines: 5,
        minLines: 2,
        placeholder: s.t('learn.stdinHint'),
        style: AppText.mono(14, color: p.text),
        padding: const EdgeInsets.all(10),
        decoration: BoxDecoration(color: p.surface2, borderRadius: BorderRadius.circular(Radii.s)),
      ),
      const SizedBox(height: 6),
      Text(s.t('learn.runHint'), style: AppText.ui(12.5, color: p.text3, height: 1.4)),
    ]);
  }
}

class _ExampleIO extends StatelessWidget {
  final String input;
  final String output;
  const _ExampleIO({required this.input, required this.output});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    Widget box(String label, String text) => Expanded(
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(label, style: AppText.ui(12, weight: FontWeight.w600, color: p.text2)),
            const SizedBox(height: 4),
            Container(
              width: double.infinity,
              padding: const EdgeInsets.all(10),
              decoration: BoxDecoration(color: p.surface2, borderRadius: BorderRadius.circular(Radii.s)),
              child: Text(text.isEmpty ? '—' : text.trimRight(), style: AppText.mono(13.5, color: text.isEmpty ? p.text3 : p.text)),
            ),
          ]),
        );
    return IntrinsicHeight(
      child: Row(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        box(s.t('learn.input'), input),
        const SizedBox(width: Gap.s),
        box(s.t('learn.expectedOutput'), output),
      ]),
    );
  }
}

class _ReportView extends StatelessWidget {
  final TaskReport r;
  final VoidCallback? onNext;
  final bool hasNext;
  const _ReportView({required this.r, this.onNext, required this.hasNext});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final ok = r.accepted;
    final c = ok ? p.success : (r.verdict == 'rule' ? p.warning : p.danger);
    final title = r.verdict == 'rule' ? s.t('learn.ruleBroken') : s.t('verdict.${r.verdict}');
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Container(
        padding: const EdgeInsets.all(14),
        decoration: BoxDecoration(color: c.withValues(alpha: 0.12), borderRadius: BorderRadius.circular(Radii.m)),
        child: Row(children: [
          Icon(ok ? CupertinoIcons.checkmark_seal_fill : CupertinoIcons.xmark_octagon_fill, size: 26, color: c),
          const SizedBox(width: 12),
          Expanded(
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(title, style: AppText.ui(18, weight: FontWeight.w800, color: c)),
              const SizedBox(height: 2),
              Text(
                ok
                    ? s.t('learn.allPassed')
                    : r.verdict == 'rule'
                        ? (r.rule ?? '')
                        : s.f('learn.passedOf', {'p': r.passed, 'n': r.total}),
                style: AppText.ui(14, color: p.text, height: 1.4),
              ),
            ]),
          ),
        ]),
      ),
      if (ok) ...[
        const SizedBox(height: Gap.m),
        AppButton(
          label: hasNext ? s.t('learn.nextTask') : s.t('learn.backToLesson'),
          icon: CupertinoIcons.arrow_right,
          onPressed: onNext,
        ),
      ],
      if (r.verdict == 'compile_error') ...[
        const SizedBox(height: Gap.m),
        OutputBox(text: r.compileOutput, error: true, label: s.t('learn.compilerSays')),
        const SizedBox(height: 6),
        Text(s.t('learn.compileTip'), style: AppText.ui(13, color: p.text2, height: 1.4)),
      ],
      if (r.failedIndex != null) ...[
        const SizedBox(height: Gap.m),
        Text(
          r.failedHidden ? s.f('learn.failedHidden', {'n': r.failedIndex! + 1}) : s.f('learn.failedExample', {'n': r.failedIndex! + 1}),
          style: AppText.ui(14, weight: FontWeight.w600, color: p.text),
        ),
        const SizedBox(height: 8),
        if (r.input != null) ...[
          _Labeled(label: s.t('learn.input'), text: r.input!),
          const SizedBox(height: 6),
        ],
        if (r.expected != null) ...[
          _Labeled(label: s.t('learn.expectedOutput'), text: r.expected!, color: p.success),
          const SizedBox(height: 6),
        ],
        _Labeled(label: s.t('learn.yourOutput'), text: r.actual, color: p.danger),
        if (r.stderr.isNotEmpty) ...[
          const SizedBox(height: 6),
          OutputBox(text: r.stderr, error: true, label: s.t('learn.error')),
        ],
        if (r.verdict == 'wrong_answer' && r.expected != null) ...[
          const SizedBox(height: 8),
          Text(_diffHint(r.expected!, r.actual, s), style: AppText.ui(13.5, color: p.text2, height: 1.45)),
        ],
      ],
    ]);
  }

  /// A plain-language hint at what differs.
  static String _diffHint(String expected, String actual, S s) {
    final e = expected.trimRight(), a = actual.trimRight();
    if (a.isEmpty) return s.t('learn.diff.empty');
    if (e.toLowerCase() == a.toLowerCase()) return s.t('learn.diff.case');
    if (e.replaceAll(RegExp(r'\s+'), '') == a.replaceAll(RegExp(r'\s+'), '')) return s.t('learn.diff.space');
    final el = e.split('\n'), al = a.split('\n');
    if (el.length != al.length) return s.f('learn.diff.lines', {'e': el.length, 'a': al.length});
    for (var i = 0; i < el.length; i++) {
      if (el[i].trimRight() != al[i].trimRight()) return s.f('learn.diff.line', {'n': i + 1});
    }
    return '';
  }
}

class _Labeled extends StatelessWidget {
  final String label;
  final String text;
  final Color? color;
  const _Labeled({required this.label, required this.text, this.color});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      Text(label, style: AppText.ui(12, weight: FontWeight.w600, color: color ?? p.text2)),
      const SizedBox(height: 4),
      Container(
        width: double.infinity,
        padding: const EdgeInsets.all(10),
        decoration: BoxDecoration(
          color: p.surface2,
          borderRadius: BorderRadius.circular(Radii.s),
          border: color == null ? null : Border(left: BorderSide(color: color!, width: 3)),
        ),
        child: Text(text.isEmpty ? '—' : text.trimRight(), style: AppText.mono(13.5, color: p.text)),
      ),
    ]);
  }
}
