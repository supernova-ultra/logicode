import 'package:flutter/cupertino.dart';

import '../../core/l10n.dart';
import '../../core/models.dart';
import '../../core/services.dart';
import '../../core/theme.dart';
import '../../widgets/common.dart';
import '../../widgets/rich_text.dart';

class DescriptionPanel extends StatelessWidget {
  final ProblemDetail problem;
  const DescriptionPanel({super.key, required this.problem});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final sv = AppScope.of(context);
    final tags = sv.repo.index.tags;

    return ListenableBuilder(
      listenable: sv.progress,
      builder: (context, _) {
        final solved = sv.progress.isSolved(problem.slug);
        return ListView(
          padding: const EdgeInsets.fromLTRB(Gap.xl, Gap.xl, Gap.xl, Gap.xxl * 2),
          children: [
            Text('${problem.summary.id}. ${loc(problem.summary.title, s)}',
                style: AppText.ui(24, weight: FontWeight.w700, color: p.text, height: 1.25)),
            const SizedBox(height: Gap.m),
            Wrap(spacing: 8, runSpacing: 8, crossAxisAlignment: WrapCrossAlignment.center, children: [
              DifficultyBadge(problem.summary.difficulty),
              if (solved)
                Row(mainAxisSize: MainAxisSize.min, children: [
                  Icon(CupertinoIcons.checkmark_circle_fill, size: 16, color: p.success),
                  const SizedBox(width: 4),
                  Text(s.t('problem.solved'), style: AppText.ui(13, weight: FontWeight.w600, color: p.success)),
                ]),
              for (final t in problem.summary.tags)
                Container(
                  padding: const EdgeInsets.symmetric(horizontal: 9, vertical: 3),
                  decoration: BoxDecoration(color: p.surface2, borderRadius: BorderRadius.circular(Radii.pill)),
                  child: Text(loc(tags[t] ?? {'en': t}, s), style: AppText.ui(12.5, color: p.text2)),
                ),
            ]),
            const SizedBox(height: Gap.xl),
            AppMarkdown(loc(problem.statement, s)),
            const SizedBox(height: Gap.xl),
            for (var i = 0; i < problem.examples.length; i++) ...[
              _ExampleCard(n: i + 1, example: problem.examples[i]),
              const SizedBox(height: Gap.m),
            ],
            const SizedBox(height: Gap.m),
            Text(s.t('problem.constraints'), style: AppText.ui(17, weight: FontWeight.w700, color: p.text)),
            const SizedBox(height: Gap.s),
            for (final c in problem.constraints)
              Padding(
                padding: const EdgeInsets.only(bottom: 6),
                child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  Padding(
                    padding: const EdgeInsets.only(top: 8, right: 10, left: 2),
                    child: Container(width: 5, height: 5, decoration: BoxDecoration(color: p.text2, shape: BoxShape.circle)),
                  ),
                  Expanded(
                    child: Container(
                      padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 3),
                      decoration: BoxDecoration(color: p.surface2, borderRadius: BorderRadius.circular(6)),
                      child: Text(_pretty(c), style: AppText.mono(13.5, color: p.text)),
                    ),
                  ),
                ]),
              ),
            if (problem.hints.isNotEmpty) ...[
              const SizedBox(height: Gap.xl),
              _Hints(problem: problem),
            ],
          ],
        );
      },
    );
  }
}

/// Turns "10^4" into "10⁴" and "<=" into "≤" for display.
String _pretty(String c) {
  const sup = {'0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴', '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹', '-': '⁻'};
  var out = c.replaceAll('<=', '≤').replaceAll('>=', '≥').replaceAll('!=', '≠');
  out = out.replaceAllMapped(RegExp(r'\^(-?\d+)'), (m) => m.group(1)!.split('').map((ch) => sup[ch] ?? ch).join());
  return out;
}

class _ExampleCard extends StatelessWidget {
  final int n;
  final Example example;
  const _ExampleCard({required this.n, required this.example});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final label = AppText.ui(14, weight: FontWeight.w600, color: p.text2);
    final mono = AppText.mono(13.5, color: p.text);
    final input = example.input.entries.map((e) => '${e.key} = ${e.value}').join(', ');
    return Container(
      decoration: BoxDecoration(
        color: p.surface2.withValues(alpha: p.isDark ? 0.6 : 0.8),
        borderRadius: BorderRadius.circular(Radii.m),
      ),
      padding: const EdgeInsets.all(Gap.l),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Text(s.f('problem.example', {'n': n}), style: AppText.ui(15, weight: FontWeight.w700, color: p.text)),
        const SizedBox(height: 10),
        _kv(s.t('problem.input'), input, label, mono),
        const SizedBox(height: 6),
        _kv(s.t('problem.output'), example.output, label, mono),
        if (example.explanation != null) ...[
          const SizedBox(height: 8),
          Text('${s.t('problem.explanation')}:', style: label),
          const SizedBox(height: 2),
          AppMarkdown(loc(example.explanation!, s), fontSize: 14.5),
        ],
      ]),
    );
  }

  Widget _kv(String k, String v, TextStyle ks, TextStyle vs) => Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
        SizedBox(width: 72, child: Text('$k:', style: ks)),
        Expanded(child: Text(v, style: vs)),
      ]);
}

class _Hints extends StatelessWidget {
  final ProblemDetail problem;
  const _Hints({required this.problem});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final sv = AppScope.of(context);
    final shown = sv.progress.hintsShown(problem.slug).clamp(0, problem.hints.length);
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Row(children: [
        Icon(CupertinoIcons.lightbulb, size: 19, color: p.warning),
        const SizedBox(width: 6),
        Text(s.t('problem.hints'), style: AppText.ui(17, weight: FontWeight.w700, color: p.text)),
        const SizedBox(width: 6),
        Text('$shown / ${problem.hints.length}', style: AppText.ui(14, color: p.text2)),
      ]),
      const SizedBox(height: Gap.s),
      for (var i = 0; i < shown; i++)
        Padding(
          padding: const EdgeInsets.only(bottom: Gap.s),
          child: Container(
            padding: const EdgeInsets.all(Gap.m),
            decoration: BoxDecoration(
              color: p.warning.withValues(alpha: 0.1),
              borderRadius: BorderRadius.circular(Radii.m),
            ),
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(s.f('problem.hint', {'n': i + 1}), style: AppText.ui(13, weight: FontWeight.w700, color: p.warning)),
              const SizedBox(height: 4),
              AppMarkdown(loc(problem.hints[i], s), fontSize: 14.5),
            ]),
          ),
        ),
      if (shown < problem.hints.length)
        Align(
          alignment: Alignment.centerLeft,
          child: AppButton(
            label: '${s.t('problem.showHint')} ${shown + 1}',
            icon: CupertinoIcons.lightbulb_fill,
            kind: ButtonKind.tinted,
            dense: true,
            onPressed: () => sv.progress.showHint(problem.slug, shown + 1),
          ),
        ),
    ]);
  }
}
