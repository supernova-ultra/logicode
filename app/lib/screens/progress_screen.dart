import 'package:flutter/cupertino.dart';
import 'package:go_router/go_router.dart';

import '../core/l10n.dart';
import '../core/models.dart';
import '../core/languages.dart';
import '../core/services.dart';
import '../core/theme.dart';
import '../widgets/common.dart';

class ProgressScreen extends StatelessWidget {
  const ProgressScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final sv = AppScope.of(context);
    final wide = isWide(context);
    final hPad = wide ? Gap.xxl : Gap.l;

    return CupertinoPageScaffold(
      backgroundColor: p.bg,
      child: ListenableBuilder(
        listenable: sv.progress,
        builder: (context, _) {
          final all = sv.repo.index.problems;
          final subs = sv.progress.submissions;
          final solved = all.where((x) => sv.progress.isSolved(x.slug)).length;
          final accepted = subs.where((x) => x.result.accepted).length;

          final tiles = [
            _StatTile(icon: CupertinoIcons.checkmark_seal_fill, color: p.success, label: s.t('progress.solved'), value: '$solved / ${all.length}'),
            _StatTile(icon: CupertinoIcons.flame_fill, color: p.warning, label: s.t('progress.streak'), value: s.f('progress.streak.days', {'n': sv.progress.streak})),
            _StatTile(icon: CupertinoIcons.paperplane_fill, color: p.accent, label: s.t('progress.submissions'), value: '${subs.length}'),
            _StatTile(
              icon: CupertinoIcons.percent,
              color: p.teal,
              label: s.t('progress.acceptance'),
              value: subs.isEmpty ? '—' : '${(accepted * 100 / subs.length).round()}%',
            ),
          ];

          return CustomScrollView(slivers: [
            CupertinoSliverNavigationBar(largeTitle: Text(s.t('progress.title')), backgroundColor: p.bg.withValues(alpha: 0.9), border: null),
            SliverToBoxAdapter(
              child: Center(
                child: ConstrainedBox(
                  constraints: const BoxConstraints(maxWidth: 1040),
                  child: Padding(
                    padding: EdgeInsets.fromLTRB(hPad, Gap.s, hPad, Gap.xxl * 2),
                    child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                      LayoutBuilder(builder: (context, box) {
                        final cols = box.maxWidth > 700 ? 4 : 2;
                        final w = (box.maxWidth - Gap.m * (cols - 1)) / cols;
                        return Wrap(spacing: Gap.m, runSpacing: Gap.m, children: [
                          for (final t in tiles) SizedBox(width: w, child: t),
                        ]);
                      }),
                      const SizedBox(height: Gap.xl),
                      SectionLabel(s.t('progress.activity')),
                      AppCard(child: _Heatmap(days: sv.progress.activeDays, subs: subs)),
                      const SizedBox(height: Gap.xl),
                      if (subs.isEmpty)
                        AppCard(
                          child: EmptyState(
                            icon: CupertinoIcons.sparkles,
                            title: s.t('progress.empty'),
                            action: AppButton(label: s.t('progress.start'), onPressed: () => context.go('/problems')),
                          ),
                        )
                      else ...[
                        _twoColumns(
                          wide,
                          Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                            SectionLabel(s.t('progress.byTopic')),
                            AppCard(child: _TopicBars()),
                          ]),
                          Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                            SectionLabel(s.t('progress.languages')),
                            AppCard(child: _LangBars()),
                          ]),
                        ),
                        const SizedBox(height: Gap.xl),
                        SectionLabel(s.t('progress.recent')),
                        AppCard(
                          padding: EdgeInsets.zero,
                          child: Column(children: [
                            for (var i = 0; i < subs.length && i < 12; i++) ...[
                              _RecentRow(index: i),
                              if (i < subs.length - 1 && i < 11) const Hairline(indent: Gap.l + 30),
                            ],
                          ]),
                        ),
                      ],
                    ]),
                  ),
                ),
              ),
            ),
          ]);
        },
      ),
    );
  }

  Widget _twoColumns(bool wide, Widget a, Widget b) => wide
      ? Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Expanded(child: a),
          const SizedBox(width: Gap.l),
          Expanded(child: b),
        ])
      : Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [a, const SizedBox(height: Gap.xl), b]);
}

class _StatTile extends StatelessWidget {
  final IconData icon;
  final Color color;
  final String label;
  final String value;
  const _StatTile({required this.icon, required this.color, required this.label, required this.value});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    return AppCard(
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Container(
          width: 34,
          height: 34,
          decoration: BoxDecoration(color: color.withValues(alpha: 0.14), borderRadius: BorderRadius.circular(9)),
          child: Icon(icon, size: 18, color: color),
        ),
        const SizedBox(height: Gap.m),
        Text(value, style: AppText.ui(22, weight: FontWeight.w700, color: p.text)),
        const SizedBox(height: 2),
        Text(label, maxLines: 1, overflow: TextOverflow.ellipsis, style: AppText.ui(13, color: p.text2)),
      ]),
    );
  }
}

/// Activity calendar: one column per week (Monday on top), one square per day.
/// Month names run along the top, weekday names down the left. Hovering or
/// tapping a day shows its date, week number and how many submissions it had.
class _Heatmap extends StatefulWidget {
  final Set<String> days;
  final List<Submission> subs;
  const _Heatmap({required this.days, required this.subs});

  @override
  State<_Heatmap> createState() => _HeatmapState();
}

class _HeatmapState extends State<_Heatmap> {
  DateTime? _picked;

  static const _gap = 4.0;
  static const _labelW = 26.0;
  static const _headerH = 18.0;

  static String _key(DateTime d) => '${d.year}-${d.month}-${d.day}';
  static DateTime _date(DateTime d) => DateTime(d.year, d.month, d.day);

  /// ISO 8601 week number (weeks start on Monday; week 1 holds the first Thursday).
  static int _isoWeek(DateTime d) {
    final thursday = d.add(Duration(days: 4 - d.weekday));
    final jan1 = DateTime(thursday.year, 1, 1);
    return (thursday.difference(jan1).inDays ~/ 7) + 1;
  }

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final today = _date(DateTime.now());

    // Submissions per day; days older than the stored history still count as active.
    final count = <String, int>{};
    final ok = <String, int>{};
    for (final x in widget.subs) {
      final k = _key(x.at);
      count[k] = (count[k] ?? 0) + 1;
      if (x.result.accepted) ok[k] = (ok[k] ?? 0) + 1;
    }
    int level(DateTime d) {
      final n = count[_key(d)] ?? (widget.days.contains(_key(d)) ? 1 : 0);
      if (n == 0) return 0;
      if (n == 1) return 1;
      if (n <= 3) return 2;
      if (n <= 6) return 3;
      return 4;
    }

    Color shade(int l) => l == 0 ? p.surface2 : p.success.withValues(alpha: const <double>[0, 0.32, 0.55, 0.78, 1.0][l]);

    return LayoutBuilder(builder: (context, box) {
      // As many weeks as fit at a comfortable cell size: 18 at least, a year at most.
      final avail = box.maxWidth - _labelW;
      final weeks = ((avail + _gap) / (14 + _gap)).floor().clamp(18, 53);
      final cell = ((avail - (weeks - 1) * _gap) / weeks).clamp(8.0, 22.0);
      final start = today.subtract(Duration(days: (weeks - 1) * 7 + today.weekday - 1));
      final picked = _picked ?? today;
      final step = cell + _gap;

      // A month label over the first week column that contains the 1st of that month.
      // The month the grid starts in is named too, unless its label would crowd the next one.
      // January also shows the year.
      final marks = <(int, DateTime)>[];
      for (var w = 0; w < weeks; w++) {
        final monday = start.add(Duration(days: w * 7));
        for (var d = 0; d < 7; d++) {
          final day = monday.add(Duration(days: d));
          if (day.day == 1) marks.add((w, day));
        }
      }
      if (marks.isEmpty || marks.first.$1 >= 3) marks.insert(0, (0, start));
      final months = <Widget>[
        for (final (w, first) in marks)
          Positioned(
            left: _labelW + w * step,
            top: 0,
            child: Text(
              _monthShort(s, first.month) + (first.month == 1 ? ' ${first.year}' : ''),
              style: AppText.ui(11, color: p.text2),
            ),
          ),
      ];

      final rows = <String>[for (var i = 1; i <= 7; i++) _weekdayShort(s, i)];
      final gridW = _labelW + weeks * step - _gap;

      final grid = SizedBox(
        width: gridW,
        height: _headerH + 7 * step - _gap,
        child: Stack(children: [
          ...months,
          for (var d = 0; d < 7; d++)
            Positioned(
              left: 0,
              top: _headerH + d * step,
              width: _labelW - 4,
              height: cell,
              child: Align(
                alignment: Alignment.centerLeft,
                // Monday, Wednesday, Friday and Sunday — every other row, like a wall calendar.
                child: d.isEven ? Text(rows[d], style: AppText.ui(10, color: p.text3)) : const SizedBox.shrink(),
              ),
            ),
          for (var w = 0; w < weeks; w++)
            for (var d = 0; d < 7; d++)
              Builder(builder: (_) {
                final day = start.add(Duration(days: w * 7 + d));
                if (day.isAfter(today)) return const SizedBox.shrink();
                final isToday = day == today;
                final isPicked = day == picked;
                return Positioned(
                  left: _labelW + w * step,
                  top: _headerH + d * step,
                  child: MouseRegion(
                    cursor: SystemMouseCursors.click,
                    onEnter: (_) => setState(() => _picked = day),
                    child: GestureDetector(
                      onTap: () => setState(() => _picked = day),
                      child: Container(
                        width: cell,
                        height: cell,
                        decoration: BoxDecoration(
                          color: shade(level(day)),
                          borderRadius: BorderRadius.circular(cell * 0.28),
                          border: isPicked
                              ? Border.all(color: p.text, width: 1.5)
                              : isToday
                                  ? Border.all(color: p.success, width: 1.5)
                                  : null,
                        ),
                      ),
                    ),
                  ),
                );
              }),
        ]),
      );

      final n = count[_key(picked)] ?? 0;
      final accepted = ok[_key(picked)] ?? 0;
      final active = n > 0 || widget.days.contains(_key(picked));
      final info = [
        _longDate(s, picked),
        s.f('heat.week', {'n': _isoWeek(picked)}),
        n > 0
            ? s.f('heat.subs', {'n': n, 'ok': accepted})
            : active
                ? s.t('heat.active')
                : s.t('heat.none'),
      ].join('  ·  ');

      return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        SingleChildScrollView(scrollDirection: Axis.horizontal, reverse: true, child: grid),
        const SizedBox(height: Gap.m),
        Wrap(
          alignment: WrapAlignment.spaceBetween,
          crossAxisAlignment: WrapCrossAlignment.center,
          spacing: Gap.l,
          runSpacing: Gap.s,
          children: [
            Text(info, style: AppText.ui(13, color: p.text2)),
            Row(mainAxisSize: MainAxisSize.min, children: [
              Text(s.t('heat.less'), style: AppText.ui(11, color: p.text3)),
              const SizedBox(width: 6),
              for (var l = 0; l <= 4; l++)
                Container(
                  width: 11,
                  height: 11,
                  margin: const EdgeInsets.only(right: 3),
                  decoration: BoxDecoration(color: shade(l), borderRadius: BorderRadius.circular(3)),
                ),
              const SizedBox(width: 3),
              Text(s.t('heat.more'), style: AppText.ui(11, color: p.text3)),
            ]),
          ],
        ),
      ]);
    });
  }

  static String _monthShort(S s, int m) => s.t('month.short.$m');
  static String _weekdayShort(S s, int d) => s.t('weekday.short.$d');

  static String _longDate(S s, DateTime d) => s.f('heat.date', {
        'd': d.day,
        'month': s.t('month.long.${d.month}'),
        'y': d.year,
        'wd': s.t('weekday.long.${d.weekday}'),
      });
}

class _Bar extends StatelessWidget {
  final String label;
  final int value;
  final int total;
  final Color color;
  const _Bar({required this.label, required this.value, required this.total, required this.color});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 6),
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        Row(children: [
          Expanded(child: Text(label, style: AppText.ui(14, weight: FontWeight.w500, color: p.text))),
          Text('$value / $total', style: AppText.ui(13, color: p.text2)),
        ]),
        const SizedBox(height: 6),
        ClipRRect(
          borderRadius: BorderRadius.circular(4),
          child: Stack(children: [
            Container(height: 6, color: p.surface2),
            FractionallySizedBox(widthFactor: total == 0 ? 0 : (value / total).clamp(0, 1), child: Container(height: 6, color: color)),
          ]),
        ),
      ]),
    );
  }
}

class _TopicBars extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final sv = AppScope.of(context);
    final total = <String, int>{};
    final done = <String, int>{};
    for (final pr in sv.repo.index.problems) {
      for (final t in pr.tags) {
        total[t] = (total[t] ?? 0) + 1;
        if (sv.progress.isSolved(pr.slug)) done[t] = (done[t] ?? 0) + 1;
      }
    }
    final tags = total.keys.toList()..sort((a, b) => total[b]!.compareTo(total[a]!));
    return Column(children: [
      for (final t in tags.take(10))
        _Bar(label: loc(sv.repo.index.tags[t] ?? {'en': t}, s), value: done[t] ?? 0, total: total[t]!, color: p.accent),
    ]);
  }
}

class _LangBars extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    final sv = AppScope.of(context);
    final subs = sv.progress.submissions;
    final ok = <String, int>{};
    final all = <String, int>{};
    for (final x in subs) {
      all[x.lang] = (all[x.lang] ?? 0) + 1;
      if (x.result.accepted) ok[x.lang] = (ok[x.lang] ?? 0) + 1;
    }
    return Column(children: [
      for (final l in CodeLang.all)
        _Bar(label: l.name, value: ok[l.id] ?? 0, total: all[l.id] ?? 0, color: l.color),
    ]);
  }
}

class _RecentRow extends StatelessWidget {
  final int index;
  const _RecentRow({required this.index});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final sv = AppScope.of(context);
    final sub = sv.progress.submissions[index];
    final pr = sv.repo.summary(sub.slug);
    final ok = sub.result.accepted;
    return Tappable(
      onTap: pr == null ? null : () => context.push('/p/${sub.slug}'),
      child: Padding(
        padding: const EdgeInsets.symmetric(horizontal: Gap.l, vertical: 12),
        child: Row(children: [
          Icon(ok ? CupertinoIcons.checkmark_circle_fill : CupertinoIcons.xmark_circle_fill, size: 20, color: ok ? p.success : p.danger),
          const SizedBox(width: 10),
          Expanded(
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(pr == null ? sub.slug : '${pr.id}. ${loc(pr.title, s)}',
                  maxLines: 1, overflow: TextOverflow.ellipsis, style: AppText.ui(15, weight: FontWeight.w500, color: p.text)),
              Text('${s.t('verdict.${sub.result.verdict}')} · ${CodeLang.byId(sub.lang).name}',
                  style: AppText.ui(12.5, color: ok ? p.success : p.text2)),
            ]),
          ),
          Text(relativeTime(sub.at, s), style: AppText.ui(12.5, color: p.text2)),
        ]),
      ),
    );
  }
}
