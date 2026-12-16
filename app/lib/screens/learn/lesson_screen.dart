import 'dart:math' as math;

import 'package:flutter/cupertino.dart';
import 'package:go_router/go_router.dart';

import '../../core/course.dart';
import '../../core/l10n.dart';
import '../../core/services.dart';
import '../../core/theme.dart';
import '../../widgets/common.dart';
import '../../widgets/rich_text.dart';
import 'blocks.dart';
import 'questions.dart';

/// A lesson in three parts: the explanation, the quiz and the practice tasks.
class LessonScreen extends StatefulWidget {
  final String course;
  final String id;
  final int initialTab;
  const LessonScreen({super.key, required this.course, required this.id, this.initialTab = 0});

  @override
  State<LessonScreen> createState() => _LessonScreenState();
}

class _LessonScreenState extends State<LessonScreen> {
  Course? _course;
  Lesson? _lesson;
  bool _failed = false;
  late int _tab = widget.initialTab;
  final _scroll = ScrollController();

  @override
  void didChangeDependencies() {
    super.didChangeDependencies();
    if (_lesson == null && !_failed) _load();
  }

  Future<void> _load() async {
    final sv = AppScope.of(context);
    try {
      final c = await sv.courses.course(widget.course);
      final l = await sv.courses.lesson(widget.course, widget.id);
      if (!mounted) return;
      setState(() {
        _course = c;
        _lesson = l;
        // An exam starts with its questions.
        if (l.isExam && widget.initialTab == 0 && l.blocks.isEmpty) _tab = 1;
      });
    } catch (_) {
      if (mounted) setState(() => _failed = true);
    }
  }

  @override
  void dispose() {
    _scroll.dispose();
    super.dispose();
  }

  void _setTab(int t) {
    setState(() => _tab = t);
    if (_scroll.hasClients) _scroll.jumpTo(0);
  }

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final sv = AppScope.of(context);
    final l = _lesson;
    final c = _course;
    if (_failed) {
      return CupertinoPageScaffold(
        navigationBar: CupertinoNavigationBar(backgroundColor: p.bg),
        child: EmptyState(icon: CupertinoIcons.book, title: s.t('learn.notFound')),
      );
    }
    if (l == null || c == null) {
      return CupertinoPageScaffold(backgroundColor: p.bg, child: const Center(child: CupertinoActivityIndicator()));
    }
    final ctx = LessonContext(c.id, c.language, l.id);
    final module = c.moduleOf(l.id);
    final tabs = [l.isExam ? s.t('learn.tab.intro') : s.t('learn.tab.lesson'), s.t('learn.tab.quiz'), s.t('learn.tab.practice')];
    return CupertinoPageScaffold(
      backgroundColor: p.bg,
      navigationBar: CupertinoNavigationBar(
        backgroundColor: p.surface.withValues(alpha: 0.92),
        border: Border(bottom: BorderSide(color: p.separator, width: 0.5)),
        leading: IconTap(CupertinoIcons.chevron_left, size: 22, tooltip: s.t('common.back'),
            onTap: () => context.canPop() ? context.pop() : context.go('/learn/${c.id}')),
        middle: Text(l.title, maxLines: 1, overflow: TextOverflow.ellipsis),
      ),
      child: SafeArea(
        child: ListenableBuilder(
          listenable: sv.learn,
          builder: (context, _) {
            final solved = l.tasks.where((t) => sv.learn.taskSolved(t.id)).length;
            final best = sv.learn.quizBest(l.id);
            return Column(children: [
              Container(
                color: p.surface.withValues(alpha: 0.92),
                padding: const EdgeInsets.fromLTRB(Gap.l, Gap.s, Gap.l, Gap.s),
                child: Center(
                  child: ConstrainedBox(
                    constraints: const BoxConstraints(maxWidth: 520),
                    child: CupertinoSlidingSegmentedControl<int>(
                      groupValue: _tab,
                      children: {
                        0: _TabLabel(tabs[0], done: sv.learn.readDone(l.id)),
                        1: _TabLabel(tabs[1], done: best >= CourseProgress.passPercent, extra: best >= 0 ? '$best%' : null),
                        2: _TabLabel(tabs[2], done: solved == l.tasks.length, extra: '$solved/${l.tasks.length}'),
                      },
                      onValueChanged: (v) => _setTab(v ?? 0),
                    ),
                  ),
                ),
              ),
              Expanded(
                child: SingleChildScrollView(
                  controller: _scroll,
                  padding: EdgeInsets.fromLTRB(Gap.l, Gap.l, Gap.l, MediaQuery.paddingOf(context).bottom + 60),
                  child: Center(
                    child: ConstrainedBox(
                      constraints: const BoxConstraints(maxWidth: 760),
                      child: switch (_tab) {
                        0 => _Content(lesson: l, ctx: ctx, module: module, onDone: () {
                            sv.learn.markRead(l.id);
                            _setTab(1);
                          }),
                        1 => QuizRunner(lesson: l, lang: c.language, onPractice: () => _setTab(2)),
                        _ => _Tasks(lesson: l, course: c),
                      },
                    ),
                  ),
                ),
              ),
            ]);
          },
        ),
      ),
    );
  }
}

class _TabLabel extends StatelessWidget {
  final String text;
  final bool done;
  final String? extra;
  const _TabLabel(this.text, {required this.done, this.extra});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 7, horizontal: 6),
      child: Row(mainAxisSize: MainAxisSize.min, children: [
        if (done) ...[Icon(CupertinoIcons.checkmark_circle_fill, size: 14, color: p.success), const SizedBox(width: 4)],
        Flexible(child: Text(text, overflow: TextOverflow.ellipsis, style: AppText.ui(14, weight: FontWeight.w600, color: p.text))),
        if (extra != null) ...[const SizedBox(width: 4), Text(extra!, style: AppText.ui(12, color: p.text2))],
      ]),
    );
  }
}

class _Content extends StatelessWidget {
  final Lesson lesson;
  final LessonContext ctx;
  final CourseModule? module;
  final VoidCallback onDone;
  const _Content({required this.lesson, required this.ctx, required this.module, required this.onDone});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final l = lesson;
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      if (module != null)
        Text(module!.title.toUpperCase(), style: AppText.ui(12.5, weight: FontWeight.w700, color: p.accent, spacing: 0.6)),
      const SizedBox(height: 6),
      Text(l.isExam ? '${s.t('learn.exam')}: ${l.title}' : l.title,
          style: AppText.ui(30, weight: FontWeight.w800, color: p.text, spacing: -0.8, height: 1.15)),
      const SizedBox(height: 10),
      Row(children: [
        Icon(CupertinoIcons.time, size: 15, color: p.text2),
        const SizedBox(width: 5),
        Text(s.f('learn.minutes', {'n': l.minutes}), style: AppText.ui(13.5, color: p.text2)),
        const SizedBox(width: 14),
        Icon(CupertinoIcons.question_circle, size: 15, color: p.text2),
        const SizedBox(width: 5),
        Text(s.f('learn.nQuestions', {'n': l.quiz.length}), style: AppText.ui(13.5, color: p.text2)),
        const SizedBox(width: 14),
        Icon(CupertinoIcons.hammer, size: 15, color: p.text2),
        const SizedBox(width: 5),
        Text(s.f('learn.nTasks', {'n': l.tasks.length}), style: AppText.ui(13.5, color: p.text2)),
      ]),
      if (l.goals.isNotEmpty) ...[
        const SizedBox(height: Gap.l),
        Container(
          padding: const EdgeInsets.all(14),
          decoration: BoxDecoration(color: p.surface, borderRadius: BorderRadius.circular(Radii.m)),
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(s.t('learn.goals'), style: AppText.ui(14, weight: FontWeight.w700, color: p.text)),
            const SizedBox(height: 8),
            for (final g in l.goals)
              Padding(
                padding: const EdgeInsets.only(bottom: 5),
                child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                  Padding(padding: const EdgeInsets.only(top: 3), child: Icon(CupertinoIcons.checkmark_alt, size: 15, color: p.success)),
                  const SizedBox(width: 8),
                  Expanded(child: AppMarkdown(g, fontSize: 14.5)),
                ]),
              ),
          ]),
        ),
      ],
      const SizedBox(height: Gap.xl),
      for (var i = 0; i < l.blocks.length; i++)
        Padding(
          padding: const EdgeInsets.only(bottom: Gap.l),
          child: LessonBlock(b: l.blocks[i], ctx: ctx, index: i),
        ),
      const SizedBox(height: Gap.m),
      AppButton(
        label: l.isExam ? s.t('learn.startExam') : s.t('learn.toQuiz'),
        icon: CupertinoIcons.arrow_right,
        expand: true,
        onPressed: onDone,
      ),
    ]);
  }
}

// --------------------------------------------------------------------- quiz

/// Runs a lesson's quiz one question at a time and scores the first answers.
class QuizRunner extends StatefulWidget {
  final Lesson lesson;
  final String lang;
  final VoidCallback onPractice;
  const QuizRunner({super.key, required this.lesson, required this.lang, required this.onPractice});

  @override
  State<QuizRunner> createState() => _QuizRunnerState();
}

class _QuizRunnerState extends State<QuizRunner> {
  late List<int> _order;
  int _i = 0;
  final _results = <int, bool>{};
  bool _finished = false;
  int _round = 0;
  bool _started = false;

  @override
  void initState() {
    super.initState();
    _shuffle();
  }

  void _shuffle() {
    _order = List.generate(widget.lesson.quiz.length, (i) => i);
    // Retakes ask in a new order; the first round keeps the author's order,
    // which goes from easy to hard.
    if (_round > 0) _order.shuffle(math.Random());
  }

  void _restart() => setState(() {
        _round++;
        _shuffle();
        _i = 0;
        _results.clear();
        _finished = false;
        _started = true;
      });

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final sv = AppScope.of(context);
    final quiz = widget.lesson.quiz;
    final best = sv.learn.quizBest(widget.lesson.id);

    if (!_started && !_finished) {
      return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        const SizedBox(height: Gap.xl),
        Icon(widget.lesson.isExam ? CupertinoIcons.rosette : CupertinoIcons.question_diamond_fill, size: 56, color: p.accent),
        const SizedBox(height: Gap.l),
        Text(widget.lesson.isExam ? s.t('learn.examTitle') : s.t('learn.quizTitle'),
            textAlign: TextAlign.center, style: AppText.ui(24, weight: FontWeight.w800, color: p.text)),
        const SizedBox(height: Gap.s),
        Text(s.f('learn.quizIntro', {'n': quiz.length, 'p': CourseProgress.passPercent}),
            textAlign: TextAlign.center, style: AppText.ui(15.5, color: p.text2, height: 1.5)),
        if (best >= 0) ...[
          const SizedBox(height: Gap.m),
          Text(s.f('learn.bestScore', {'n': best}), textAlign: TextAlign.center,
              style: AppText.ui(15, weight: FontWeight.w600, color: best >= CourseProgress.passPercent ? p.success : p.warning)),
        ],
        const SizedBox(height: Gap.xl),
        Center(child: AppButton(label: s.t('learn.startQuiz'), icon: CupertinoIcons.play_fill, onPressed: () => setState(() => _started = true))),
      ]);
    }

    if (_finished) {
      final right = _results.values.where((x) => x).length;
      final percent = (right * 100 / quiz.length).round();
      final passed = percent >= CourseProgress.passPercent;
      final wrong = [for (final e in _results.entries) if (!e.value) e.key];
      return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        const SizedBox(height: Gap.l),
        Center(
          child: ProgressRing(
            value: percent / 100,
            size: 120,
            stroke: 11,
            color: passed ? p.success : p.warning,
            track: p.surface3,
            child: Text('$percent%', style: AppText.ui(28, weight: FontWeight.w800, color: p.text)),
          ),
        ),
        const SizedBox(height: Gap.l),
        Text(passed ? s.t('learn.passed') : s.t('learn.notPassed'),
            textAlign: TextAlign.center, style: AppText.ui(22, weight: FontWeight.w800, color: p.text)),
        const SizedBox(height: 6),
        Text(
          passed ? s.f('learn.passedSub', {'r': right, 'n': quiz.length}) : s.f('learn.notPassedSub', {'r': right, 'n': quiz.length, 'p': CourseProgress.passPercent}),
          textAlign: TextAlign.center,
          style: AppText.ui(15, color: p.text2, height: 1.5),
        ),
        const SizedBox(height: Gap.xl),
        Wrap(alignment: WrapAlignment.center, spacing: Gap.m, runSpacing: Gap.m, children: [
          AppButton(label: s.t('learn.retry'), icon: CupertinoIcons.arrow_counterclockwise, kind: passed ? ButtonKind.tinted : ButtonKind.filled, onPressed: _restart),
          if (passed) AppButton(label: s.t('learn.toPractice'), icon: CupertinoIcons.hammer_fill, kind: ButtonKind.success, onPressed: widget.onPractice),
        ]),
        if (wrong.isNotEmpty) ...[
          const SizedBox(height: Gap.xxl),
          SectionLabel(s.t('learn.reviewMistakes')),
          for (final qi in wrong)
            Padding(
              padding: const EdgeInsets.only(bottom: Gap.m),
              child: AppCard(
                padding: const EdgeInsets.all(Gap.l),
                child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                  AppMarkdown(quiz[qi].q, fontSize: 15),
                  const SizedBox(height: 8),
                  AppMarkdown('**${s.t('learn.rightAnswer')}:** ${_answerOf(quiz[qi])}', fontSize: 15),
                  const SizedBox(height: 6),
                  AppMarkdown(quiz[qi].why, fontSize: 14.5),
                ]),
              ),
            ),
        ],
      ]);
    }

    final qi = _order[_i];
    final answered = _results.containsKey(qi);
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Row(children: [
        Text(s.f('learn.questionOf', {'i': _i + 1, 'n': quiz.length}), style: AppText.ui(13.5, weight: FontWeight.w600, color: p.text2)),
        const Spacer(),
        for (var k = 0; k < quiz.length; k++)
          Container(
            width: 8,
            height: 8,
            margin: const EdgeInsets.only(left: 4),
            decoration: BoxDecoration(
              shape: BoxShape.circle,
              color: _results.containsKey(_order[k])
                  ? (_results[_order[k]]! ? p.success : p.danger)
                  : (k == _i ? p.accent : p.surface3),
            ),
          ),
      ]),
      const SizedBox(height: Gap.l),
      AppCard(
        padding: const EdgeInsets.all(Gap.l),
        child: QuestionView(
          key: ValueKey('$_round-$qi'),
          q: quiz[qi],
          lang: widget.lang,
          seed: _round,
          onAnswered: (ok) => setState(() => _results[qi] = ok),
        ),
      ),
      const SizedBox(height: Gap.l),
      if (answered)
        Align(
          alignment: Alignment.centerRight,
          child: AppButton(
            label: _i == quiz.length - 1 ? s.t('learn.finish') : s.t('learn.next'),
            icon: CupertinoIcons.arrow_right,
            onPressed: () {
              if (_i == quiz.length - 1) {
                final right = _results.values.where((x) => x).length;
                sv.learn.saveQuiz(widget.lesson.id, (right * 100 / quiz.length).round());
                setState(() {
                  _finished = true;
                  _started = false;
                });
              } else {
                setState(() => _i++);
              }
            },
          ),
        ),
    ]);
  }

  String _answerOf(Question q) => switch (q.type) {
        'fill' => '`${q.accepted.first}`',
        'order' => '\n```\n${q.lines.join('\n')}\n```',
        'output' => '`${q.options[q.answer].replaceAll('\n', ' ⏎ ')}`',
        _ => q.options[q.answer],
      };
}

// -------------------------------------------------------------------- tasks

class _Tasks extends StatelessWidget {
  final Lesson lesson;
  final Course course;
  const _Tasks({required this.lesson, required this.course});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final sv = AppScope.of(context);
    final l = lesson;
    final allDone = l.tasks.every((t) => t.bonus || sv.learn.taskSolved(t.id));
    final summary = course.steps.firstWhere((x) => x.id == l.id);
    final lessonDone = sv.learn.lessonDone(summary);
    final steps = course.steps;
    final idx = steps.indexWhere((x) => x.id == l.id);
    final next = idx >= 0 && idx + 1 < steps.length ? steps[idx + 1] : null;
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Text(s.t('learn.practiceTitle'), style: AppText.ui(24, weight: FontWeight.w800, color: p.text)),
      const SizedBox(height: 6),
      Text(s.t('learn.practiceSub'), style: AppText.ui(15, color: p.text2, height: 1.5)),
      const SizedBox(height: Gap.l),
      for (var i = 0; i < l.tasks.length; i++)
        Padding(
          padding: const EdgeInsets.only(bottom: Gap.s),
          child: _TaskRow(course: course.id, lesson: l.id, index: i + 1, t: l.tasks[i]),
        ),
      const SizedBox(height: Gap.l),
      if (lessonDone)
        _DoneBanner(next: next, course: course)
      else
        Container(
          padding: const EdgeInsets.all(14),
          decoration: BoxDecoration(color: p.surface, borderRadius: BorderRadius.circular(Radii.m)),
          child: Row(children: [
            Icon(CupertinoIcons.info_circle, size: 18, color: p.text2),
            const SizedBox(width: 10),
            Expanded(
              child: Text(
                !sv.learn.quizPassed(l.id) ? s.t('learn.needQuiz') : (allDone ? '' : s.t('learn.needTasks')),
                style: AppText.ui(14, color: p.text2, height: 1.4),
              ),
            ),
          ]),
        ),
    ]);
  }
}

class _DoneBanner extends StatelessWidget {
  final LessonSummary? next;
  final Course course;
  const _DoneBanner({required this.next, required this.course});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    return Container(
      padding: const EdgeInsets.all(Gap.l),
      decoration: BoxDecoration(
        gradient: LinearGradient(colors: [p.success.withValues(alpha: 0.18), p.accent.withValues(alpha: 0.12)]),
        borderRadius: BorderRadius.circular(Radii.l),
      ),
      child: Column(children: [
        Icon(CupertinoIcons.star_circle_fill, size: 44, color: p.success),
        const SizedBox(height: 8),
        Text(s.t('learn.lessonDone'), textAlign: TextAlign.center, style: AppText.ui(19, weight: FontWeight.w800, color: p.text)),
        const SizedBox(height: Gap.m),
        if (next != null)
          AppButton(
            label: '${s.t('learn.nextLesson')}: ${next!.title}',
            icon: CupertinoIcons.arrow_right,
            onPressed: () => context.pushReplacement('/c/${course.id}/${next!.id}'),
          )
        else
          AppButton(label: s.t('learn.backToRoadmap'), onPressed: () => context.go('/learn/${course.id}')),
      ]),
    );
  }
}

class _TaskRow extends StatelessWidget {
  final String course;
  final String lesson;
  final int index;
  final CourseTask t;
  const _TaskRow({required this.course, required this.lesson, required this.index, required this.t});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final sv = AppScope.of(context);
    final solved = sv.learn.taskSolved(t.id);
    final levelColor = [p.success, p.warning, p.danger][t.level - 1];
    return AppCard(
      onTap: () => context.push('/c/$course/$lesson/t/${t.id}'),
      padding: const EdgeInsets.symmetric(horizontal: Gap.l, vertical: 14),
      child: Row(children: [
        Container(
          width: 34,
          height: 34,
          alignment: Alignment.center,
          decoration: BoxDecoration(
            color: solved ? p.success : p.surface2,
            borderRadius: BorderRadius.circular(10),
          ),
          child: solved
              ? const Icon(CupertinoIcons.checkmark_alt, size: 18, color: Color(0xFFFFFFFF))
              : Text('$index', style: AppText.ui(15, weight: FontWeight.w700, color: p.text)),
        ),
        const SizedBox(width: Gap.m),
        Expanded(
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(t.title, style: AppText.ui(15.5, weight: FontWeight.w600, color: p.text)),
            const SizedBox(height: 3),
            Row(children: [
              for (var k = 0; k < 3; k++)
                Icon(k < t.level ? CupertinoIcons.star_fill : CupertinoIcons.star, size: 12, color: k < t.level ? levelColor : p.text3),
              const SizedBox(width: 6),
              Text(s.t('learn.level${t.level}'), style: AppText.ui(12.5, color: p.text2)),
              if (t.bonus) ...[
                const SizedBox(width: 8),
                Text(s.t('learn.bonus'), style: AppText.ui(12.5, weight: FontWeight.w600, color: p.accent)),
              ],
            ]),
          ]),
        ),
        Icon(CupertinoIcons.chevron_right, size: 16, color: p.text3),
      ]),
    );
  }
}
