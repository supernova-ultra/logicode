import 'dart:math';

import 'package:flutter/cupertino.dart';
import 'package:go_router/go_router.dart';

import '../core/l10n.dart';
import '../core/models.dart';
import '../core/services.dart';
import '../core/theme.dart';
import '../widgets/common.dart';

const _difficulties = ['beginner', 'easy', 'medium', 'hard'];

enum StatusFilter { all, solved, todo }

class ProblemsScreen extends StatefulWidget {
  const ProblemsScreen({super.key});

  @override
  State<ProblemsScreen> createState() => _ProblemsScreenState();
}

class _ProblemsScreenState extends State<ProblemsScreen> {
  final _search = TextEditingController();
  String? _difficulty;
  String? _tag;
  StatusFilter _status = StatusFilter.all;

  @override
  void initState() {
    super.initState();
    _search.addListener(() => setState(() {}));
  }

  @override
  void dispose() {
    _search.dispose();
    super.dispose();
  }

  bool get _filtered => _difficulty != null || _tag != null || _status != StatusFilter.all || _search.text.isNotEmpty;

  List<ProblemSummary> _visible(AppServices sv, S s) {
    final q = _search.text.trim().toLowerCase();
    final tags = sv.repo.index.tags;
    return sv.repo.index.problems.where((p) {
      if (_difficulty != null && p.difficulty != _difficulty) return false;
      if (_tag != null && !p.tags.contains(_tag)) return false;
      if (_status == StatusFilter.solved && !sv.progress.isSolved(p.slug)) return false;
      if (_status == StatusFilter.todo && sv.progress.isSolved(p.slug)) return false;
      if (q.isEmpty) return true;
      if ('${p.id}' == q) return true;
      if (p.title.values.any((t) => t.toLowerCase().contains(q))) return true;
      return p.tags.any((t) => (tags[t]?.values ?? const <String>[]).any((l) => l.toLowerCase().contains(q)));
    }).toList();
  }

  void _open(String slug) => context.push('/p/$slug');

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
          final list = _visible(sv, s);
          return CustomScrollView(
            slivers: [
              CupertinoSliverNavigationBar(
                largeTitle: Text(s.t('nav.problems')),
                backgroundColor: p.bg.withValues(alpha: 0.9),
                border: null,
                trailing: IconTap(
                  CupertinoIcons.shuffle,
                  tooltip: s.t('list.random'),
                  onTap: () {
                    final pool = sv.repo.index.problems.where((x) => !sv.progress.isSolved(x.slug)).toList();
                    final from = pool.isEmpty ? sv.repo.index.problems : pool;
                    if (from.isNotEmpty) _open(from[Random().nextInt(from.length)].slug);
                  },
                ),
              ),
              SliverToBoxAdapter(
                child: _Constrained(
                  padding: EdgeInsets.fromLTRB(hPad, Gap.s, hPad, 0),
                  child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                    _Overview(onOpen: _open),
                    const SizedBox(height: Gap.xl),
                    CupertinoSearchTextField(
                      controller: _search,
                      placeholder: s.t('list.search'),
                      style: AppText.ui(16, color: p.text),
                      backgroundColor: p.isDark ? p.surface : p.surface3.withValues(alpha: 0.7),
                      borderRadius: BorderRadius.circular(11),
                      padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 10),
                    ),
                    const SizedBox(height: Gap.m),
                    _filterRow(p, s),
                    const SizedBox(height: Gap.m),
                    _tagRow(sv, p, s),
                    const SizedBox(height: Gap.l),
                    Padding(
                      padding: const EdgeInsets.only(bottom: Gap.s),
                      child: Row(children: [
                        Expanded(
                          child: SectionLabel(
                            s.f('list.count', {'n': list.length}),
                            padding: const EdgeInsets.symmetric(horizontal: 4),
                            trailing: _filtered
                                ? Tappable(
                                    onTap: () => setState(() {
                                      _difficulty = null;
                                      _tag = null;
                                      _status = StatusFilter.all;
                                      _search.clear();
                                    }),
                                    child: Padding(
                                      padding: const EdgeInsets.only(right: Gap.m),
                                      child: Text(s.t('list.clearFilters'),
                                          style: AppText.ui(13.5, weight: FontWeight.w500, color: p.accent)),
                                    ),
                                  )
                                : null,
                          ),
                        ),
                        _statusControl(p, s),
                      ]),
                    ),
                  ]),
                ),
              ),
              if (list.isEmpty)
                SliverToBoxAdapter(
                  child: EmptyState(
                    icon: CupertinoIcons.search,
                    title: s.t('list.empty.title'),
                    body: s.t('list.empty.body'),
                  ),
                )
              else
                SliverList.builder(
                  itemCount: list.length,
                  itemBuilder: (context, i) => _Constrained(
                    padding: EdgeInsets.symmetric(horizontal: hPad),
                    child: _ProblemRow(
                      problem: list[i],
                      first: i == 0,
                      last: i == list.length - 1,
                      wide: wide,
                      onTap: () => _open(list[i].slug),
                    ),
                  ),
                ),
              const SliverToBoxAdapter(child: SizedBox(height: Gap.xxl * 2)),
            ],
          );
        },
      ),
    );
  }

  Widget _filterRow(Palette p, S s) {
    return SingleChildScrollView(
      scrollDirection: Axis.horizontal,
      clipBehavior: Clip.none,
      child: Row(children: [
        TagChip(s.t('diff.all'), selected: _difficulty == null, onTap: () => setState(() => _difficulty = null)),
        for (final d in _difficulties) ...[
          const SizedBox(width: 8),
          TagChip(
            s.t('diff.$d'),
            selected: _difficulty == d,
            leading: Container(
              width: 8,
              height: 8,
              decoration: BoxDecoration(
                shape: BoxShape.circle,
                color: _difficulty == d ? p.onAccent : p.difficulty(d),
              ),
            ),
            onTap: () => setState(() => _difficulty = _difficulty == d ? null : d),
          ),
        ],
      ]),
    );
  }

  Widget _statusControl(Palette p, S s) => CupertinoSlidingSegmentedControl<StatusFilter>(
        groupValue: _status,
        backgroundColor: p.isDark ? p.surface : p.surface3.withValues(alpha: 0.7),
        thumbColor: p.isDark ? p.surface3 : p.surface,
        onValueChanged: (v) => setState(() => _status = v ?? StatusFilter.all),
        children: {
          StatusFilter.all: _seg(s.t('list.status.all'), p),
          StatusFilter.solved: _seg(s.t('list.status.solved'), p),
          StatusFilter.todo: _seg(s.t('list.status.todo'), p),
        },
      );

  Widget _seg(String t, Palette p) => Padding(
        padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 2),
        child: Text(t, style: AppText.ui(13, weight: FontWeight.w500, color: p.text)),
      );

  Widget _tagRow(AppServices sv, Palette p, S s) {
    final counts = <String, int>{};
    for (final pr in sv.repo.index.problems) {
      for (final t in pr.tags) {
        counts[t] = (counts[t] ?? 0) + 1;
      }
    }
    final tags = counts.keys.toList()..sort((a, b) => counts[b]!.compareTo(counts[a]!));
    return SingleChildScrollView(
      scrollDirection: Axis.horizontal,
      clipBehavior: Clip.none,
      child: Row(children: [
        Icon(CupertinoIcons.tag, size: 16, color: p.text2),
        const SizedBox(width: 8),
        for (final t in tags) ...[
          TagChip(
            '${loc(sv.repo.index.tags[t] ?? {'en': t}, s)} · ${counts[t]}',
            selected: _tag == t,
            onTap: () => setState(() => _tag = _tag == t ? null : t),
          ),
          const SizedBox(width: 8),
        ],
      ]),
    );
  }
}

class _Constrained extends StatelessWidget {
  final Widget child;
  final EdgeInsetsGeometry padding;
  const _Constrained({required this.child, required this.padding});

  @override
  Widget build(BuildContext context) => Center(
        child: ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 1040),
          child: Padding(padding: padding, child: child),
        ),
      );
}

/// Progress summary and a "continue" shortcut.
class _Overview extends StatelessWidget {
  final ValueChanged<String> onOpen;
  const _Overview({required this.onOpen});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final sv = AppScope.of(context);
    final all = sv.repo.index.problems;
    final solved = all.where((x) => sv.progress.isSolved(x.slug)).length;

    // Continue where the user stopped, otherwise the first unsolved problem.
    ProblemSummary? next;
    final last = sv.progress.lastSlug();
    if (last != null && !sv.progress.isSolved(last)) next = sv.repo.summary(last);
    next ??= all.where((x) => !sv.progress.isSolved(x.slug)).firstOrNull;

    final stats = AppCard(
      child: Row(children: [
        ProgressRing(
          value: all.isEmpty ? 0 : solved / all.length,
          size: 86,
          stroke: 8,
          color: p.accent,
          track: p.surface2,
          child: Column(mainAxisSize: MainAxisSize.min, children: [
            Text('$solved', style: AppText.ui(22, weight: FontWeight.w700, color: p.text, height: 1.1)),
            Text('/ ${all.length}', style: AppText.ui(12, color: p.text2)),
          ]),
        ),
        const SizedBox(width: Gap.l),
        Expanded(
          child: Column(children: [
            for (final d in _difficulties)
              Padding(
                padding: const EdgeInsets.symmetric(vertical: 3.5),
                child: _DiffBar(
                  difficulty: d,
                  solved: all.where((x) => x.difficulty == d && sv.progress.isSolved(x.slug)).length,
                  total: all.where((x) => x.difficulty == d).length,
                ),
              ),
          ]),
        ),
      ]),
    );

    final cont = next == null
        ? null
        : AppCard(
            onTap: () => onOpen(next!.slug),
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, mainAxisSize: MainAxisSize.min, children: [
              Row(children: [
                Icon(CupertinoIcons.play_circle_fill, color: p.accent, size: 20),
                const SizedBox(width: 6),
                Text(
                  last == next.slug ? s.t('list.continue') : s.t('list.next'),
                  style: AppText.ui(13.5, weight: FontWeight.w600, color: p.accent),
                ),
              ]),
              const SizedBox(height: 10),
              Text('${next.id}. ${loc(next.title, s)}',
                  maxLines: 2,
                  overflow: TextOverflow.ellipsis,
                  style: AppText.ui(17, weight: FontWeight.w600, color: p.text)),
              const SizedBox(height: 8),
              DifficultyBadge(next.difficulty),
            ]),
          );

    if (isWide(context)) {
      return IntrinsicHeight(
        child: Row(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
          Expanded(flex: 3, child: stats),
          if (cont != null) ...[const SizedBox(width: Gap.l), Expanded(flex: 2, child: cont)],
        ]),
      );
    }
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      stats,
      if (cont != null) ...[const SizedBox(height: Gap.m), cont],
    ]);
  }
}

class _DiffBar extends StatelessWidget {
  final String difficulty;
  final int solved;
  final int total;
  const _DiffBar({required this.difficulty, required this.solved, required this.total});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final c = p.difficulty(difficulty);
    return Row(children: [
      SizedBox(
        width: 104,
        child: Text(s.t('diff.$difficulty'), style: AppText.ui(13.5, weight: FontWeight.w500, color: p.text)),
      ),
      Expanded(
        child: ClipRRect(
          borderRadius: BorderRadius.circular(4),
          child: Stack(children: [
            Container(height: 6, color: p.surface2),
            FractionallySizedBox(
              widthFactor: total == 0 ? 0 : solved / total,
              child: Container(height: 6, color: c),
            ),
          ]),
        ),
      ),
      SizedBox(
        width: 64,
        child: Text('$solved/$total',
            textAlign: TextAlign.right, style: AppText.ui(12.5, color: p.text2, weight: FontWeight.w500)),
      ),
    ]);
  }
}

class _ProblemRow extends StatelessWidget {
  final ProblemSummary problem;
  final bool first;
  final bool last;
  final bool wide;
  final VoidCallback onTap;
  const _ProblemRow({required this.problem, required this.first, required this.last, required this.wide, required this.onTap});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final sv = AppScope.of(context);
    final solved = sv.progress.isSolved(problem.slug);
    final attempted = sv.progress.isAttempted(problem.slug);
    final tags = problem.tags.map((t) => loc(sv.repo.index.tags[t] ?? {'en': t}, s)).join(' · ');
    const r = Radius.circular(Radii.l);
    return Tappable(
      onTap: onTap,
      pressedOpacity: 0.6,
      child: Container(
        decoration: BoxDecoration(
          color: p.surface,
          borderRadius: BorderRadius.vertical(top: first ? r : Radius.zero, bottom: last ? r : Radius.zero),
        ),
        child: Column(children: [
          Padding(
            padding: const EdgeInsets.fromLTRB(Gap.l, 13, Gap.l, 13),
            child: Row(children: [
              SizedBox(
                width: 22,
                child: solved
                    ? Icon(CupertinoIcons.checkmark_circle_fill, size: 20, color: p.success)
                    : attempted
                        ? Icon(CupertinoIcons.circle_lefthalf_fill, size: 19, color: p.warning)
                        : Icon(CupertinoIcons.circle, size: 19, color: p.text3),
              ),
              const SizedBox(width: 12),
              Expanded(
                child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  Text.rich(
                    TextSpan(children: [
                      TextSpan(text: '${problem.id}. ', style: AppText.ui(15.5, color: p.text2)),
                      TextSpan(text: loc(problem.title, s)),
                    ]),
                    maxLines: 2,
                    overflow: TextOverflow.ellipsis,
                    style: AppText.ui(15.5, weight: FontWeight.w500, color: p.text),
                  ),
                  if (!wide) ...[
                    const SizedBox(height: 3),
                    Text(tags, maxLines: 1, overflow: TextOverflow.ellipsis, style: AppText.ui(12.5, color: p.text2)),
                  ],
                ]),
              ),
              if (wide)
                SizedBox(
                  width: 300,
                  child: Text(tags,
                      maxLines: 1,
                      overflow: TextOverflow.ellipsis,
                      textAlign: TextAlign.right,
                      style: AppText.ui(13, color: p.text2)),
                ),
              const SizedBox(width: Gap.m),
              SizedBox(width: wide ? 104 : null, child: Align(alignment: Alignment.centerRight, child: DifficultyBadge(problem.difficulty, compact: !wide))),
              const SizedBox(width: 6),
              Icon(CupertinoIcons.chevron_right, size: 15, color: p.text3),
            ]),
          ),
          if (!last) const Hairline(indent: Gap.l + 34),
        ]),
      ),
    );
  }
}
