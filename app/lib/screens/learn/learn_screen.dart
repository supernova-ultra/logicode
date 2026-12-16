import 'package:flutter/cupertino.dart';
import 'package:go_router/go_router.dart';

import '../../core/course.dart';
import '../../core/l10n.dart';
import '../../core/services.dart';
import '../../core/theme.dart';
import '../../widgets/common.dart';

/// Short badge text for a language.
String langBadge(String lang) => switch (lang) {
      'kotlin' => 'KT',
      'java' => 'JV',
      'cpp' => 'C++',
      'python' => 'PY',
      'javascript' => 'JS',
      'rust' => 'RS',
      _ => lang.substring(0, 2).toUpperCase(),
    };

class LangBadge extends StatelessWidget {
  final String lang;
  final Color color;
  final double size;
  const LangBadge({super.key, required this.lang, required this.color, this.size = 52});

  @override
  Widget build(BuildContext context) {
    return Container(
      width: size,
      height: size,
      alignment: Alignment.center,
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(size * 0.28),
        gradient: LinearGradient(
          begin: Alignment.topLeft,
          end: Alignment.bottomRight,
          colors: [color, Color.lerp(color, const Color(0xFF000000), 0.25)!],
        ),
        boxShadow: [BoxShadow(color: color.withValues(alpha: 0.35), blurRadius: 12, offset: const Offset(0, 4))],
      ),
      child: Text(langBadge(lang),
          style: AppText.mono(size * 0.32, weight: FontWeight.w700, color: const Color(0xFFFFFFFF))),
    );
  }
}

/// The catalogue of language courses.
class LearnScreen extends StatelessWidget {
  const LearnScreen({super.key});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final sv = AppScope.of(context);
    final wide = isWide(context);
    final hPad = wide ? Gap.xxl : Gap.l;
    final courses = sv.courses.index;
    return CupertinoPageScaffold(
      backgroundColor: p.bg,
      child: ListenableBuilder(
        listenable: sv.learn,
        builder: (context, _) => CustomScrollView(slivers: [
          CupertinoSliverNavigationBar(
            largeTitle: Text(s.t('nav.learn')),
            backgroundColor: p.bg.withValues(alpha: 0.9),
            border: null,
          ),
          SliverToBoxAdapter(
            child: Center(
              child: ConstrainedBox(
                constraints: const BoxConstraints(maxWidth: 1100),
                child: Padding(
                  padding: EdgeInsets.fromLTRB(hPad, Gap.s, hPad, Gap.xxl),
                  child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                    Text(s.t('learn.subtitle'), style: AppText.ui(16, color: p.text2, height: 1.45)),
                    const SizedBox(height: Gap.xl),
                    LayoutBuilder(builder: (context, box) {
                      final cols = box.maxWidth > 900 ? 3 : (box.maxWidth > 560 ? 2 : 1);
                      final w = (box.maxWidth - (cols - 1) * Gap.l) / cols;
                      return Wrap(spacing: Gap.l, runSpacing: Gap.l, children: [
                        for (final c in courses) SizedBox(width: w, child: _CourseCard(info: c)),
                      ]);
                    }),
                  ]),
                ),
              ),
            ),
          ),
        ]),
      ),
    );
  }
}

class _CourseCard extends StatelessWidget {
  final CourseInfo info;
  const _CourseCard({required this.info});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final sv = AppScope.of(context);
    final course = sv.courses.loaded(info.id);
    final progress = course == null ? 0.0 : sv.learn.courseProgress(course);
    final started = sv.learn.lastLesson(info.id) != null;
    return Opacity(
      opacity: info.available ? 1 : 0.6,
      child: AppCard(
        onTap: info.available ? () => context.go('/learn/${info.id}') : null,
        padding: const EdgeInsets.all(Gap.l),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Row(children: [
            LangBadge(lang: info.language, color: info.color),
            const SizedBox(width: Gap.m),
            Expanded(
              child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Text(info.title, style: AppText.ui(20, weight: FontWeight.w700, color: p.text)),
                const SizedBox(height: 2),
                Text(
                  info.available ? s.f('learn.stats', {'m': info.modules, 'l': info.lessons, 't': info.tasks}) : s.t('learn.soon'),
                  style: AppText.ui(13, color: info.available ? p.text2 : p.warning, weight: FontWeight.w500),
                ),
              ]),
            ),
          ]),
          const SizedBox(height: Gap.m),
          Text(info.tagline, maxLines: 3, overflow: TextOverflow.ellipsis, style: AppText.ui(14.5, color: p.text2, height: 1.45)),
          const SizedBox(height: Gap.l),
          if (info.available)
            Row(children: [
              Expanded(
                child: ClipRRect(
                  borderRadius: BorderRadius.circular(4),
                  child: SizedBox(
                    height: 7,
                    child: Stack(children: [
                      Container(color: p.surface3),
                      FractionallySizedBox(widthFactor: progress.clamp(0, 1), child: Container(color: info.color)),
                    ]),
                  ),
                ),
              ),
              const SizedBox(width: Gap.m),
              Text(started ? '${(progress * 100).round()}%' : s.t('learn.start'),
                  style: AppText.ui(13.5, weight: FontWeight.w700, color: info.color)),
            ])
          else
            Row(children: [
              Icon(CupertinoIcons.hourglass, size: 15, color: p.text3),
              const SizedBox(width: 6),
              Text(s.t('learn.roadmapSoon'), style: AppText.ui(13, color: p.text3)),
            ]),
        ]),
      ),
    );
  }
}

/// Icons for module cards on the roadmap.
IconData moduleIcon(String name) => switch (name) {
      'rocket' => CupertinoIcons.rocket_fill,
      'split' => CupertinoIcons.arrow_branch,
      'repeat' => CupertinoIcons.repeat,
      'function' => CupertinoIcons.function,
      'shield' => CupertinoIcons.shield_lefthalf_fill,
      'list' => CupertinoIcons.list_bullet,
      'text' => CupertinoIcons.textformat,
      'lambda' => CupertinoIcons.wand_stars,
      'cube' => CupertinoIcons.cube_fill,
      'layers' => CupertinoIcons.square_stack_3d_up_fill,
      'tree' => CupertinoIcons.tree,
      'puzzle' => CupertinoIcons.square_grid_2x2_fill,
      'generic' => CupertinoIcons.square_on_square,
      'warning' => CupertinoIcons.exclamationmark_shield_fill,
      'bolt' => CupertinoIcons.bolt_fill,
      'flag' => CupertinoIcons.flag_fill,
      _ => CupertinoIcons.book_fill,
    };
