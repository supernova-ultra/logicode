import 'package:flutter/cupertino.dart';

import '../../core/l10n.dart';
import '../../core/languages.dart';
import '../../core/models.dart';
import '../../core/services.dart';
import '../../core/theme.dart';
import '../../widgets/common.dart';
import '../../widgets/rich_text.dart';
import 'workspace.dart';

/// The editorial. Locked until the user confirms, to encourage trying first.
class SolutionPanel extends StatefulWidget {
  final Workspace ws;

  /// Called by "Now I'll write it myself": the screen shows the editor.
  final VoidCallback onRetry;
  const SolutionPanel({super.key, required this.ws, required this.onRetry});

  @override
  State<SolutionPanel> createState() => _SolutionPanelState();
}

class _SolutionPanelState extends State<SolutionPanel> {
  late String _lang = widget.ws.lang;

  ProblemDetail get problem => widget.ws.problem;

  @override
  Widget build(BuildContext context) {
    final sv = AppScope.of(context);
    return ListenableBuilder(
      listenable: sv.progress,
      builder: (context, _) =>
          sv.progress.solutionUnlocked(problem.slug) || sv.progress.isSolved(problem.slug) ? _content(context) : _locked(context),
    );
  }

  Widget _locked(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final sv = AppScope.of(context);
    final hintsLeft = problem.hints.length - sv.progress.hintsShown(problem.slug);
    return Center(
      child: SingleChildScrollView(
        padding: const EdgeInsets.all(Gap.xxl),
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 420),
          child: Column(mainAxisSize: MainAxisSize.min, children: [
            Container(
              width: 72,
              height: 72,
              decoration: BoxDecoration(color: p.accentSoft, shape: BoxShape.circle),
              child: Icon(CupertinoIcons.lock_fill, size: 32, color: p.accent),
            ),
            const SizedBox(height: Gap.l),
            Text(s.t('solution.locked.title'),
                textAlign: TextAlign.center, style: AppText.ui(20, weight: FontWeight.w700, color: p.text)),
            const SizedBox(height: Gap.s),
            Text(s.t('solution.locked.body'),
                textAlign: TextAlign.center, style: AppText.ui(15, color: p.text2, height: 1.45)),
            const SizedBox(height: Gap.xl),
            if (hintsLeft > 0) ...[
              AppButton(
                label: '${s.t('problem.showHint')} ${sv.progress.hintsShown(problem.slug) + 1}',
                icon: CupertinoIcons.lightbulb_fill,
                kind: ButtonKind.tinted,
                expand: true,
                onPressed: () {
                  sv.progress.showHint(problem.slug, sv.progress.hintsShown(problem.slug) + 1);
                  final h = problem.hints[sv.progress.hintsShown(problem.slug) - 1];
                  showCupertinoDialog<void>(
                    context: context,
                    barrierDismissible: true,
                    builder: (ctx) => CupertinoAlertDialog(
                      title: Text(s.f('problem.hint', {'n': sv.progress.hintsShown(problem.slug)})),
                      content: Padding(padding: const EdgeInsets.only(top: 8), child: Text(loc(h, s))),
                      actions: [
                        CupertinoDialogAction(
                          isDefaultAction: true,
                          onPressed: () => Navigator.pop(ctx),
                          child: Text(s.t('common.ok')),
                        ),
                      ],
                    ),
                  );
                },
              ),
              const SizedBox(height: Gap.s),
            ],
            AppButton(
              label: s.t('solution.locked.button'),
              kind: ButtonKind.plain,
              onPressed: () async {
                final ok = await confirm(
                  context,
                  title: s.t('solution.confirm.title'),
                  body: s.t('solution.confirm.body'),
                  ok: s.t('solution.confirm.ok'),
                );
                if (ok) sv.progress.unlockSolution(problem.slug);
              },
            ),
          ]),
        ),
      ),
    );
  }

  Widget _content(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    return ListView(
      padding: const EdgeInsets.fromLTRB(Gap.xl, Gap.xl, Gap.xl, Gap.xxl * 2),
      children: [
        AppMarkdown(loc(problem.editorial, s)),
        if (problem.timeComplexity != null) ...[
          const SizedBox(height: Gap.l),
          Row(children: [
            _ComplexityChip(label: s.t('solution.time'), value: problem.timeComplexity!),
            const SizedBox(width: Gap.s),
            _ComplexityChip(label: s.t('solution.space'), value: problem.spaceComplexity ?? '—'),
          ]),
        ],
        const SizedBox(height: Gap.xl),
        Text(s.t('solution.code'), style: AppText.ui(17, weight: FontWeight.w700, color: p.text)),
        const SizedBox(height: Gap.m),
        SingleChildScrollView(
          scrollDirection: Axis.horizontal,
          child: CupertinoSlidingSegmentedControl<String>(
            groupValue: _lang,
            backgroundColor: p.surface2,
            thumbColor: p.isDark ? p.surface3 : p.surface,
            onValueChanged: (v) => setState(() => _lang = v ?? _lang),
            children: {
              for (final l in CodeLang.all)
                l.id: Padding(
                  padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 2),
                  child: Text(l.name, style: AppText.ui(13, weight: FontWeight.w500, color: p.text)),
                ),
            },
          ),
        ),
        const SizedBox(height: Gap.m),
        CodeBlock(code: problem.solutions[_lang] ?? '', langId: _lang),
        const SizedBox(height: Gap.xl),
        AppButton(
          label: s.t('solution.retry'),
          icon: CupertinoIcons.pencil,
          expand: true,
          onPressed: widget.onRetry,
        ),
      ],
    );
  }
}

class _ComplexityChip extends StatelessWidget {
  final String label;
  final String value;
  const _ComplexityChip({required this.label, required this.value});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
      decoration: BoxDecoration(color: p.surface2, borderRadius: BorderRadius.circular(Radii.m)),
      child: Row(mainAxisSize: MainAxisSize.min, children: [
        Text('$label  ', style: AppText.ui(13.5, color: p.text2)),
        Text(value, style: AppText.mono(14, color: p.text, weight: FontWeight.w600)),
      ]),
    );
  }
}

/// Local submission history for one problem.
class SubmissionsPanel extends StatelessWidget {
  final Workspace ws;
  final VoidCallback onLoaded;
  const SubmissionsPanel({super.key, required this.ws, required this.onLoaded});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final sv = AppScope.of(context);
    return ListenableBuilder(
      listenable: sv.progress,
      builder: (context, _) {
        final subs = sv.progress.submissionsFor(ws.slug);
        if (subs.isEmpty) {
          return EmptyState(icon: CupertinoIcons.clock, title: s.t('submissions.empty'));
        }
        return ListView.separated(
          padding: const EdgeInsets.all(Gap.l),
          itemCount: subs.length,
          separatorBuilder: (_, _) => const SizedBox(height: Gap.s),
          itemBuilder: (context, i) {
            final sub = subs[i];
            final ok = sub.result.accepted;
            final lang = CodeLang.byId(sub.lang);
            return AppCard(
              padding: const EdgeInsets.symmetric(horizontal: Gap.l, vertical: Gap.m),
              onTap: () => _show(context, sub),
              child: Row(children: [
                Icon(ok ? CupertinoIcons.checkmark_circle_fill : CupertinoIcons.xmark_circle_fill,
                    color: ok ? p.success : p.danger, size: 22),
                const SizedBox(width: Gap.m),
                Expanded(
                  child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                    Text(s.t('verdict.${sub.result.verdict}'),
                        style: AppText.ui(15, weight: FontWeight.w600, color: ok ? p.success : p.danger)),
                    const SizedBox(height: 2),
                    Text(
                      '${lang.name} · ${relativeTime(sub.at, s)}'
                      '${sub.result.runtimeMs != null ? ' · ${sub.result.runtimeMs!.toStringAsFixed(1)} ms' : ''}'
                      '${!ok && sub.result.total > 0 ? ' · ${sub.result.passed}/${sub.result.total}' : ''}',
                      style: AppText.ui(13, color: p.text2),
                    ),
                  ]),
                ),
                Icon(CupertinoIcons.chevron_right, size: 15, color: p.text3),
              ]),
            );
          },
        );
      },
    );
  }

  void _show(BuildContext context, Submission sub) {
    final s = S.of(context);
    showCupertinoModalPopup<void>(
      context: context,
      builder: (ctx) {
        final p = Palette.of(ctx);
        return Container(
          height: MediaQuery.sizeOf(ctx).height * 0.75,
          decoration: BoxDecoration(color: p.surface, borderRadius: const BorderRadius.vertical(top: Radius.circular(16))),
          child: SafeArea(
            top: false,
            child: Column(children: [
              const SizedBox(height: 8),
              Container(width: 36, height: 5, decoration: BoxDecoration(color: p.surface3, borderRadius: BorderRadius.circular(3))),
              Padding(
                padding: const EdgeInsets.fromLTRB(Gap.l, Gap.m, Gap.l, Gap.m),
                child: Row(children: [
                  Expanded(
                    child: Text('${CodeLang.byId(sub.lang).name} · ${s.t('verdict.${sub.result.verdict}')}',
                        style: AppText.ui(17, weight: FontWeight.w600, color: p.text)),
                  ),
                  IconTap(CupertinoIcons.xmark, color: p.text2, onTap: () => Navigator.pop(ctx)),
                ]),
              ),
              Expanded(
                child: SingleChildScrollView(
                  padding: const EdgeInsets.symmetric(horizontal: Gap.l),
                  child: CodeBlock(code: sub.code, langId: sub.lang),
                ),
              ),
              Padding(
                padding: const EdgeInsets.all(Gap.l),
                child: AppButton(
                  label: s.t('submissions.restore'),
                  icon: CupertinoIcons.arrow_down_doc,
                  expand: true,
                  onPressed: () {
                    ws.loadCode(sub.lang, sub.code);
                    Navigator.pop(ctx);
                    onLoaded();
                  },
                ),
              ),
            ]),
          ),
        );
      },
    );
  }
}
