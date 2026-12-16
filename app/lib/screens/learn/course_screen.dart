import 'package:flutter/cupertino.dart';
import 'package:go_router/go_router.dart';

import '../../core/course.dart';
import '../../core/l10n.dart';
import '../../core/services.dart';
import '../../core/theme.dart';
import '../../widgets/common.dart';
import '../../widgets/rich_text.dart';
import 'learn_screen.dart';

/// A course's roadmap: modules in order, each with its lessons and exam.
class CourseScreen extends StatefulWidget {
  final String id;
  const CourseScreen({super.key, required this.id});

  @override
  State<CourseScreen> createState() => _CourseScreenState();
}

class _CourseScreenState extends State<CourseScreen> {
  Course? _course;
  bool _failed = false;

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    if (_course == null && !_failed) {
      AppScope.of(context).courses.course(widget.id).then((c) {
        if (mounted) setState(() => _course = c);
      }, onError: (_) {
        if (mounted) setState(() => _failed = true);
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final sv = AppScope.of(context);
    final c = _course;
    if (_failed) return CupertinoPageScaffold(child: EmptyState(icon: CupertinoIcons.book, title: s.t('learn.notFound')));
    if (c == null) return CupertinoPageScaffold(backgroundColor: p.bg, child: const Center(child: CupertinoActivityIndicator()));
    final wide = isWide(context);
    return CupertinoPageScaffold(
      backgroundColor: p.bg,
      child: ListenableBuilder(
        listenable: sv.learn,
        builder: (context, _) {
          final next = sv.learn.next(c);
          return CustomScrollView(slivers: [
            CupertinoSliverNavigationBar(
              largeTitle: Text(c.title),
              backgroundColor: p.bg.withValues(alpha: 0.9),
              border: null,
              leading: IconTap(CupertinoIcons.chevron_left, size: 22, onTap: () => context.go('/learn')),
            ),
            SliverToBoxAdapter(
              child: Center(
                child: ConstrainedBox(
                  constraints: const BoxConstraints(maxWidth: 860),
                  child: Padding(
                    padding: EdgeInsets.fromLTRB(wide ? Gap.xxl : Gap.l, Gap.s, wide ? Gap.xxl : Gap.l, 80),
                    child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                      _Header(course: c, next: next),
                      const SizedBox(height: Gap.xl),
                      SectionLabel(s.t('learn.roadmap')),
                      for (var i = 0; i < c.modules.length; i++)
                        _ModuleCard(course: c, module: c.modules[i], number: i + 1, last: i == c.modules.length - 1, next: next),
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
}

class _Header extends StatelessWidget {
  final Course course;
  final LessonSummary? next;
  const _Header({required this.course, required this.next});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final sv = AppScope.of(context);
    final progress = sv.learn.courseProgress(course);
    final done = course.steps.where((l) => sv.learn.lessonDone(l)).length;
    return AppCard(
      padding: const EdgeInsets.all(Gap.l),
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        Row(children: [
          LangBadge(lang: course.language, color: course.color, size: 58),
          const SizedBox(width: Gap.l),
          Expanded(
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(course.tagline, style: AppText.ui(15, color: p.text2, height: 1.45)),
            ]),
          ),
          const SizedBox(width: Gap.m),
          ProgressRing(
            value: progress,
            size: 62,
            stroke: 6,
            color: course.color,
            track: p.surface3,
            child: Text('${(progress * 100).round()}%', style: AppText.ui(14, weight: FontWeight.w700, color: p.text)),
          ),
        ]),
        if (course.intro.isNotEmpty) ...[
          const SizedBox(height: Gap.l),
          AppMarkdown(course.intro, fontSize: 15),
        ],
        const SizedBox(height: Gap.l),
        Row(children: [
          Expanded(
            child: Text(s.f('learn.doneOf', {'d': done, 'n': course.steps.length}),
                style: AppText.ui(13.5, color: p.text2, weight: FontWeight.w500)),
          ),
          if (next != null)
            AppButton(
              label: done == 0 ? s.t('learn.startCourse') : s.t('learn.continue'),
              icon: CupertinoIcons.play_fill,
              onPressed: () => context.push('/c/${course.id}/${next!.id}'),
            ),
        ]),
        if (next != null) ...[
          const SizedBox(height: 6),
          Align(
            alignment: Alignment.centerRight,
            child: Text(next!.title, style: AppText.ui(13, color: p.text3)),
          ),
        ],
      ]),
    );
  }
}

class _ModuleCard extends StatelessWidget {
  final Course course;
  final CourseModule module;
  final int number;
  final bool last;
  final LessonSummary? next;
  const _ModuleCard({required this.course, required this.module, required this.number, required this.last, required this.next});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final sv = AppScope.of(context);
    final m = module;
    final done = sv.learn.moduleDone(m);
    final color = m.planned ? p.text3 : (done ? p.success : course.color);
    final lessonsDone = m.lessons.where(sv.learn.lessonDone).length;
    return IntrinsicHeight(
      child: Row(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        // The road: a node per module joined by a line.
        SizedBox(
          width: 44,
          child: Column(children: [
            Container(
              width: 40,
              height: 40,
              margin: const EdgeInsets.only(top: 14),
              alignment: Alignment.center,
              decoration: BoxDecoration(
                color: m.planned ? p.surface2 : color,
                shape: BoxShape.circle,
                border: Border.all(color: p.bg, width: 3),
              ),
              child: done
                  ? const Icon(CupertinoIcons.checkmark_alt, size: 20, color: Color(0xFFFFFFFF))
                  : Text('$number', style: AppText.ui(15, weight: FontWeight.w700, color: m.planned ? p.text2 : const Color(0xFFFFFFFF))),
            ),
            if (!last)
              Expanded(
                child: Container(
                  width: 3,
                  decoration: BoxDecoration(color: done ? p.success.withValues(alpha: 0.6) : p.surface3, borderRadius: BorderRadius.circular(2)),
                ),
              ),
          ]),
        ),
        const SizedBox(width: Gap.m),
        Expanded(
          child: Padding(
            padding: const EdgeInsets.only(bottom: Gap.l),
            child: Opacity(
              opacity: m.planned ? 0.75 : 1,
              child: AppCard(
                padding: const EdgeInsets.all(Gap.l),
                child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                  Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                    Icon(moduleIcon(m.icon), size: 22, color: color),
                    const SizedBox(width: 10),
                    Expanded(
                      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                        Text(s.f('learn.module', {'n': number}),
                            style: AppText.ui(12, weight: FontWeight.w600, color: p.text2, spacing: 0.3)),
                        const SizedBox(height: 2),
                        Text(m.title, style: AppText.ui(18, weight: FontWeight.w700, color: p.text)),
                      ]),
                    ),
                    if (m.planned)
                      Container(
                        padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 3),
                        decoration: BoxDecoration(color: p.warning.withValues(alpha: 0.15), borderRadius: BorderRadius.circular(6)),
                        child: Text(s.t('learn.soon'), style: AppText.ui(12, weight: FontWeight.w600, color: p.warning)),
                      )
                    else
                      Text('$lessonsDone/${m.lessons.length}', style: AppText.ui(13, weight: FontWeight.w600, color: p.text2)),
                  ]),
                  if (m.goal.isNotEmpty) ...[
                    const SizedBox(height: 8),
                    Text(m.goal, style: AppText.ui(14.5, color: p.text2, height: 1.45)),
                  ],
                  if (m.planned && m.topics.isNotEmpty) ...[
                    const SizedBox(height: 12),
                    Wrap(spacing: 6, runSpacing: 6, children: [for (final t in m.topics) TagChip(t)]),
                  ],
                  if (!m.planned) ...[
                    const SizedBox(height: 12),
                    for (final l in m.lessons) _LessonRow(course: course, l: l, isNext: next?.id == l.id),
                    if (m.exam != null) _LessonRow(course: course, l: m.exam!, isNext: next?.id == m.exam!.id),
                  ],
                ]),
              ),
            ),
          ),
        ),
      ]),
    );
  }
}

class _LessonRow extends StatelessWidget {
  final Course course;
  final LessonSummary l;
  final bool isNext;
  const _LessonRow({required this.course, required this.l, required this.isNext});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final sv = AppScope.of(context);
    final done = sv.learn.lessonDone(l);
    final open = sv.learn.isOpen(course, l);
    final progress = sv.learn.lessonProgress(l);
    final color = done ? p.success : (open ? course.color : p.text3);
    final icon = done
        ? CupertinoIcons.checkmark_circle_fill
        : !open
            ? CupertinoIcons.lock_fill
            : l.isExam
                ? CupertinoIcons.rosette
                : (isNext ? CupertinoIcons.play_circle_fill : CupertinoIcons.circle);
    return Tappable(
      onTap: open ? () => context.push('/c/${course.id}/${l.id}') : () => showToast(context, s.t('learn.locked'), icon: CupertinoIcons.lock_fill),
      child: Container(
        margin: const EdgeInsets.only(bottom: 4),
        padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 10),
        decoration: BoxDecoration(
          color: isNext ? course.color.withValues(alpha: 0.1) : (l.isExam ? p.surface2 : null),
          borderRadius: BorderRadius.circular(Radii.s),
          border: isNext ? Border.all(color: course.color.withValues(alpha: 0.5)) : null,
        ),
        child: Row(children: [
          Icon(icon, size: 22, color: color),
          const SizedBox(width: 12),
          Expanded(
            child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Text(l.isExam ? '${s.t('learn.exam')}: ${l.title}' : l.title,
                  style: AppText.ui(15, weight: l.isExam || isNext ? FontWeight.w600 : FontWeight.w500, color: open ? p.text : p.text3)),
              const SizedBox(height: 2),
              Text(
                s.f(l.isExam ? 'learn.examMeta' : 'learn.lessonMeta', {'m': l.minutes, 'q': l.questions, 't': l.tasks}),
                style: AppText.ui(12.5, color: p.text2),
              ),
            ]),
          ),
          if (open && !done && progress > 0)
            ProgressRing(value: progress, size: 24, stroke: 3, color: course.color, track: p.surface3)
          else if (open)
            Icon(CupertinoIcons.chevron_right, size: 15, color: p.text3),
        ]),
      ),
    );
  }
}
