import 'package:flutter/cupertino.dart';
import 'package:flutter/services.dart';
import 'package:go_router/go_router.dart';

import '../../core/l10n.dart';
import '../../core/models.dart';
import '../../core/services.dart';
import '../../core/theme.dart';
import '../../widgets/common.dart';
import '../../widgets/split_view.dart';
import 'console_panel.dart';
import 'description_panel.dart';
import 'editor_panel.dart';
import 'solution_panel.dart';
import 'workspace.dart';

class ProblemScreen extends StatefulWidget {
  final String slug;
  const ProblemScreen({super.key, required this.slug});

  @override
  State<ProblemScreen> createState() => _ProblemScreenState();
}

class _ProblemScreenState extends State<ProblemScreen> {
  Workspace? _ws;
  Object? _error;

  /// Left panel tab on wide screens: 0 description, 1 solution, 2 submissions.
  int _leftTab = 0;

  /// Page on phones: 0 description, 1 code, 2 result, 3 solution.
  int _page = 0;
  final _editorFocus = FocusNode();

  @override
  void initState() {
    super.initState();
    _load();
  }

  Future<void> _load() async {
    final sv = AppScope.of(context);
    try {
      final d = await sv.repo.detail(widget.slug);
      if (!mounted) return;
      setState(() => _ws = Workspace(d, sv));
    } catch (e) {
      if (mounted) setState(() => _error = e);
    }
  }

  @override
  void dispose() {
    _ws?.dispose();
    _editorFocus.dispose();
    super.dispose();
  }

  void _goTo(ProblemSummary? p) {
    if (p != null) context.pushReplacement('/p/${p.slug}');
  }

  Future<void> _run() async {
    final ws = _ws!;
    if (!isWide(context)) setState(() => _page = 2);
    _editorFocus.unfocus();
    await ws.run();
  }

  Future<void> _submit() async {
    final ws = _ws!;
    if (!isWide(context)) setState(() => _page = 2);
    _editorFocus.unfocus();
    await ws.submit();
    if (mounted && ws.result?.accepted == true) {
      HapticFeedback.mediumImpact();
    }
  }

  void _showEditor() {
    setState(() {
      _leftTab = 0;
      _page = 1;
    });
    _editorFocus.requestFocus();
  }

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    if (_error != null) {
      return CupertinoPageScaffold(
        navigationBar: CupertinoNavigationBar(backgroundColor: p.bg),
        backgroundColor: p.bg,
        child: EmptyState(icon: CupertinoIcons.question_circle, title: s.t('problem.notFound')),
      );
    }
    final ws = _ws;
    if (ws == null) {
      return CupertinoPageScaffold(backgroundColor: p.bg, child: const Center(child: CupertinoActivityIndicator()));
    }
    final body = isWide(context) ? _wide(ws) : _narrow(ws);
    return CallbackShortcuts(
      bindings: {
        const SingleActivator(LogicalKeyboardKey.enter, control: true): _run,
        const SingleActivator(LogicalKeyboardKey.enter, meta: true): _run,
        const SingleActivator(LogicalKeyboardKey.enter, control: true, shift: true): _submit,
        const SingleActivator(LogicalKeyboardKey.enter, meta: true, shift: true): _submit,
      },
      child: body,
    );
  }

  // ------------------------------------------------------------------ wide

  Widget _wide(Workspace ws) {
    final p = Palette.of(context);
    final s = S.of(context);
    final sv = AppScope.of(context);
    final (prev, next) = sv.repo.neighbours(ws.slug);

    Widget panel(Widget child) => Container(
          decoration: BoxDecoration(
            color: p.surface,
            borderRadius: BorderRadius.circular(Radii.m),
            border: p.isDark ? null : Border.all(color: p.separator, width: 0.5),
          ),
          clipBehavior: Clip.antiAlias,
          child: child,
        );

    final leftTabs = [s.t('tab.description'), s.t('tab.solution'), s.t('tab.submissions')];
    final left = panel(Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Padding(
        padding: const EdgeInsets.fromLTRB(Gap.m, Gap.s, Gap.m, Gap.s),
        child: Row(children: [
          for (var i = 0; i < leftTabs.length; i++)
            _PanelTab(label: leftTabs[i], selected: _leftTab == i, onTap: () => setState(() => _leftTab = i)),
        ]),
      ),
      const Hairline(),
      Expanded(
        child: IndexedStack(index: _leftTab, children: [
          DescriptionPanel(problem: ws.problem),
          SolutionPanel(ws: ws, onRetry: _showEditor),
          SubmissionsPanel(ws: ws, onLoaded: () => setState(() => _leftTab = 0)),
        ]),
      ),
    ]));

    final editor = panel(Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Container(
        height: 46,
        padding: const EdgeInsets.symmetric(horizontal: Gap.s),
        child: ListenableBuilder(
          listenable: ws,
          builder: (context, _) => Row(children: [
            LanguageButton(ws: ws),
            const Spacer(),
            _FontSize(),
            IconTap(CupertinoIcons.arrow_counterclockwise, size: 18, color: p.text2, tooltip: s.t('editor.reset'), onTap: () => confirmReset(context, ws)),
          ]),
        ),
      ),
      const Hairline(),
      Expanded(child: CodeEditorView(ws: ws, focusNode: _editorFocus)),
    ]));

    return CupertinoPageScaffold(
      backgroundColor: p.bg,
      child: SafeArea(
        child: Column(children: [
          Container(
            height: 54,
            padding: const EdgeInsets.symmetric(horizontal: Gap.m),
            child: Row(children: [
              IconTap(CupertinoIcons.chevron_left, tooltip: s.t('common.back'), onTap: () => context.canPop() ? context.pop() : context.go('/problems')),
              const SizedBox(width: 4),
              IconTap(CupertinoIcons.arrow_left, size: 17, color: p.text2, tooltip: s.t('problem.prev'), onTap: prev == null ? null : () => _goTo(prev)),
              IconTap(CupertinoIcons.arrow_right, size: 17, color: p.text2, tooltip: s.t('problem.next'), onTap: next == null ? null : () => _goTo(next)),
              const SizedBox(width: Gap.s),
              Expanded(
                child: Text('${ws.problem.summary.id}. ${loc(ws.problem.summary.title, s)}',
                    maxLines: 1, overflow: TextOverflow.ellipsis, style: AppText.ui(16, weight: FontWeight.w600, color: p.text)),
              ),
              ListenableBuilder(
                listenable: ws,
                builder: (context, _) => Row(children: [
                  AppButton(
                    label: s.t('editor.run'),
                    icon: CupertinoIcons.play_fill,
                    kind: ButtonKind.tinted,
                    dense: true,
                    loading: ws.running,
                    onPressed: ws.busy ? null : _run,
                  ),
                  const SizedBox(width: Gap.s),
                  AppButton(
                    label: s.t('editor.submit'),
                    icon: CupertinoIcons.cloud_upload_fill,
                    kind: ButtonKind.success,
                    dense: true,
                    loading: ws.submitting,
                    onPressed: ws.busy ? null : _submit,
                  ),
                ]),
              ),
            ]),
          ),
          Expanded(
            child: Padding(
              padding: const EdgeInsets.fromLTRB(Gap.s, 0, Gap.s, Gap.s),
              child: SplitView(
                initial: 0.42,
                minFirst: 320,
                minSecond: 420,
                first: left,
                second: SplitView(
                  axis: Axis.vertical,
                  initial: 0.6,
                  minFirst: 160,
                  minSecond: 120,
                  first: editor,
                  second: panel(ConsolePanel(ws: ws, onNext: next == null ? null : () => _goTo(next))),
                ),
              ),
            ),
          ),
        ]),
      ),
    );
  }

  // ---------------------------------------------------------------- narrow

  Widget _narrow(Workspace ws) {
    final p = Palette.of(context);
    final s = S.of(context);
    final sv = AppScope.of(context);
    final (_, next) = sv.repo.neighbours(ws.slug);
    final keyboard = MediaQuery.viewInsetsOf(context).bottom > 0;

    final actions = ListenableBuilder(
      listenable: ws,
      builder: (context, _) => Container(
        padding: const EdgeInsets.fromLTRB(Gap.m, Gap.s, Gap.m, Gap.s),
        decoration: BoxDecoration(
          color: p.surface,
          border: Border(top: BorderSide(color: p.separator, width: 0.5)),
        ),
        child: SafeArea(
          top: false,
          child: Row(children: [
            LanguageButton(ws: ws),
            const SizedBox(width: 4),
            IconTap(CupertinoIcons.arrow_counterclockwise, size: 18, color: p.text2, onTap: () => confirmReset(context, ws)),
            const Spacer(),
            AppButton(
              label: s.t('editor.run'),
              icon: CupertinoIcons.play_fill,
              kind: ButtonKind.tinted,
              dense: true,
              loading: ws.running,
              onPressed: ws.busy ? null : _run,
            ),
            const SizedBox(width: Gap.s),
            AppButton(
              label: s.t('editor.submit'),
              icon: CupertinoIcons.cloud_upload_fill,
              kind: ButtonKind.success,
              dense: true,
              loading: ws.submitting,
              onPressed: ws.busy ? null : _submit,
            ),
          ]),
        ),
      ),
    );

    final pages = [
      DescriptionPanel(problem: ws.problem),
      Column(children: [
        Expanded(child: ColoredBox(color: p.editorBg, child: CodeEditorView(ws: ws, focusNode: _editorFocus))),
        if (keyboard) SymbolBar(editor: ws.editor) else actions,
      ]),
      Column(children: [
        Expanded(
          child: ListenableBuilder(
            listenable: ws,
            builder: (context, _) => ListView(
              padding: const EdgeInsets.all(Gap.l),
              children: [
                AppCard(child: ResultView(ws: ws, onNext: next == null ? null : () => _goTo(next))),
                const SizedBox(height: Gap.xl),
                SectionLabel(s.t('tab.testcases')),
                AppCard(child: TestCasesEditor(ws: ws)),
                const SizedBox(height: Gap.l),
                AppButton(
                  label: '${s.t('tab.submissions')} (${sv.progress.submissionsFor(ws.slug).length})',
                  icon: CupertinoIcons.clock,
                  kind: ButtonKind.plain,
                  onPressed: () => _openSubmissions(ws),
                ),
              ],
            ),
          ),
        ),
        if (!keyboard) actions,
      ]),
      SolutionPanel(ws: ws, onRetry: _showEditor),
    ];

    return CupertinoPageScaffold(
      backgroundColor: p.bg,
      navigationBar: CupertinoNavigationBar(
        backgroundColor: p.surface.withValues(alpha: 0.92),
        border: Border(bottom: BorderSide(color: p.separator, width: 0.5)),
        // Always present: a problem opened from a link has nothing to pop to.
        leading: IconTap(CupertinoIcons.chevron_left,
            size: 22, tooltip: s.t('common.back'), onTap: () => context.canPop() ? context.pop() : context.go('/problems')),
        middle: Text('${ws.problem.summary.id}. ${loc(ws.problem.summary.title, s)}', maxLines: 1, overflow: TextOverflow.ellipsis),
        trailing: next == null ? null : IconTap(CupertinoIcons.forward, size: 20, onTap: () => _goTo(next)),
      ),
      child: SafeArea(
        bottom: false,
        child: Column(children: [
          Container(
            width: double.infinity,
            color: p.surface.withValues(alpha: 0.92),
            padding: const EdgeInsets.fromLTRB(Gap.m, Gap.xs, Gap.m, Gap.s),
            child: ListenableBuilder(
              listenable: ws,
              builder: (context, _) => CupertinoSlidingSegmentedControl<int>(
                groupValue: _page,
                backgroundColor: p.surface2,
                thumbColor: p.isDark ? p.surface3 : p.surface,
                onValueChanged: (v) {
                  if (v == null) return;
                  if (v != 1) _editorFocus.unfocus();
                  setState(() => _page = v);
                },
                children: {
                  0: _seg(s.t('tab.description'), p),
                  1: _seg(s.t('tab.code'), p),
                  2: _seg(s.t('tab.result'), p,
                      dot: ws.result == null || ws.busy ? null : (ws.result!.accepted ? p.success : p.danger)),
                  3: _seg(s.t('tab.solution'), p),
                },
              ),
            ),
          ),
          Expanded(child: IndexedStack(index: _page, children: pages)),
        ]),
      ),
    );
  }

  Widget _seg(String t, Palette p, {Color? dot}) => Padding(
        padding: const EdgeInsets.symmetric(vertical: 3),
        child: Row(mainAxisSize: MainAxisSize.min, children: [
          Text(t, style: AppText.ui(13.5, weight: FontWeight.w600, color: p.text)),
          if (dot != null) ...[
            const SizedBox(width: 5),
            Container(width: 6, height: 6, decoration: BoxDecoration(color: dot, shape: BoxShape.circle)),
          ],
        ]),
      );

  void _openSubmissions(Workspace ws) {
    showCupertinoModalPopup<void>(
      context: context,
      builder: (ctx) {
        final p = Palette.of(ctx);
        return Container(
          height: MediaQuery.sizeOf(ctx).height * 0.7,
          decoration: BoxDecoration(color: p.bg, borderRadius: const BorderRadius.vertical(top: Radius.circular(16))),
          child: Column(children: [
            const SizedBox(height: 8),
            Container(width: 36, height: 5, decoration: BoxDecoration(color: p.surface3, borderRadius: BorderRadius.circular(3))),
            Expanded(
              child: SubmissionsPanel(
                ws: ws,
                onLoaded: () {
                  Navigator.pop(ctx);
                  setState(() => _page = 1);
                },
              ),
            ),
          ]),
        );
      },
    );
  }
}

class _PanelTab extends StatelessWidget {
  final String label;
  final bool selected;
  final VoidCallback onTap;
  const _PanelTab({required this.label, required this.selected, required this.onTap});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    return Tappable(
      onTap: onTap,
      child: AnimatedContainer(
        duration: const Duration(milliseconds: 150),
        margin: const EdgeInsets.only(right: 4),
        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 7),
        decoration: BoxDecoration(
          color: selected ? p.surface2 : const Color(0x00000000),
          borderRadius: BorderRadius.circular(8),
        ),
        child: Text(label, style: AppText.ui(14, weight: FontWeight.w600, color: selected ? p.text : p.text2)),
      ),
    );
  }
}

class _FontSize extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final settings = AppScope.of(context).settings;
    return Row(children: [
      IconTap(CupertinoIcons.textformat_size, size: 15, color: p.text2, onTap: () => settings.fontSize = settings.fontSize - 1),
      IconTap(CupertinoIcons.textformat_size, size: 20, color: p.text2, onTap: () => settings.fontSize = settings.fontSize + 1),
    ]);
  }
}
