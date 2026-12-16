import 'dart:convert';

import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'services.dart' show ProgressStore;

// ------------------------------------------------------------------ models

Color parseHex(String hex) => Color(int.parse('FF${hex.replaceFirst('#', '')}', radix: 16));

class CourseInfo {
  final String id;
  final String title;
  final String language;
  final Color color;
  final String tagline;
  final bool available;
  final int modules;
  final int lessons;
  final int tasks;
  const CourseInfo(this.id, this.title, this.language, this.color, this.tagline, this.available, this.modules,
      this.lessons, this.tasks);

  factory CourseInfo.fromJson(Map<String, dynamic> j) => CourseInfo(
        j['id'] as String,
        j['title'] as String,
        j['language'] as String,
        parseHex(j['color'] as String),
        j['tagline'] as String? ?? '',
        j['available'] as bool? ?? false,
        j['modules'] as int? ?? 0,
        j['lessons'] as int? ?? 0,
        j['tasks'] as int? ?? 0,
      );
}

class LessonSummary {
  final String id;
  final String kind; // lesson | exam
  final String title;
  final int minutes;
  final int questions;
  final int tasks;
  final List<String> requiredTasks;
  const LessonSummary(this.id, this.kind, this.title, this.minutes, this.questions, this.tasks, this.requiredTasks);

  bool get isExam => kind == 'exam';

  factory LessonSummary.fromJson(Map<String, dynamic> j) => LessonSummary(
        j['id'] as String,
        j['kind'] as String,
        j['title'] as String,
        j['minutes'] as int,
        j['questions'] as int,
        j['tasks'] as int,
        (j['requiredTasks'] as List).cast<String>(),
      );
}

class CourseModule {
  final String id;
  final String title;
  final String goal;
  final String icon;
  final List<String> topics;
  final List<LessonSummary> lessons;
  final LessonSummary? exam;
  const CourseModule(this.id, this.title, this.goal, this.icon, this.topics, this.lessons, this.exam);

  /// A module on the roadmap whose lessons are not written yet.
  bool get planned => lessons.isEmpty && exam == null;

  factory CourseModule.fromJson(Map<String, dynamic> j) => CourseModule(
        j['id'] as String,
        j['title'] as String,
        j['goal'] as String? ?? '',
        j['icon'] as String? ?? 'book',
        (j['topics'] as List? ?? const []).cast<String>(),
        [for (final l in (j['lessons'] as List).cast<Map<String, dynamic>>()) LessonSummary.fromJson(l)],
        j['exam'] == null ? null : LessonSummary.fromJson(j['exam'] as Map<String, dynamic>),
      );
}

class Course {
  final String id;
  final String title;
  final String language;
  final Color color;
  final String tagline;
  final String intro;
  final List<CourseModule> modules;
  const Course(this.id, this.title, this.language, this.color, this.tagline, this.intro, this.modules);

  factory Course.fromJson(Map<String, dynamic> j) => Course(
        j['id'] as String,
        j['title'] as String,
        j['language'] as String,
        parseHex(j['color'] as String),
        j['tagline'] as String? ?? '',
        j['intro'] as String? ?? '',
        [for (final m in (j['modules'] as List).cast<Map<String, dynamic>>()) CourseModule.fromJson(m)],
      );

  /// Lessons and exams in study order.
  List<LessonSummary> get steps => [
        for (final m in modules) ...[...m.lessons, ?m.exam],
      ];

  CourseModule? moduleOf(String lessonId) {
    for (final m in modules) {
      if (m.lessons.any((l) => l.id == lessonId) || m.exam?.id == lessonId) return m;
    }
    return null;
  }
}

/// A question: choice | output | fill | order.
class Question {
  final String type;
  final String q;
  final String? code;
  final List<String> options;
  final int answer;
  final List<String> accepted;
  final List<String> lines;
  final String? output;
  final String why;
  const Question({
    required this.type,
    required this.q,
    this.code,
    this.options = const [],
    this.answer = 0,
    this.accepted = const [],
    this.lines = const [],
    this.output,
    required this.why,
  });

  factory Question.fromJson(Map<String, dynamic> j) => Question(
        type: j['type'] as String,
        q: j['q'] as String,
        code: j['code'] as String?,
        options: (j['options'] as List? ?? const []).cast<String>(),
        answer: j['answer'] is int ? j['answer'] as int : 0,
        accepted: j['type'] == 'fill' ? (j['answer'] as List).cast<String>() : const [],
        lines: (j['lines'] as List? ?? const []).cast<String>(),
        output: j['output'] as String?,
        why: j['why'] as String,
      );
}

class CourseTask {
  final String id;
  final String title;
  final int level;
  final bool bonus;
  final String md;
  final String starter;
  final String solution;
  final String explain;
  final List<String> hints;
  final List<(String, String)> examples;
  final int total;
  final List<String> rules;
  const CourseTask(this.id, this.title, this.level, this.bonus, this.md, this.starter, this.solution, this.explain,
      this.hints, this.examples, this.total, this.rules);

  factory CourseTask.fromJson(Map<String, dynamic> j) => CourseTask(
        j['id'] as String,
        j['title'] as String,
        j['level'] as int,
        j['bonus'] as bool? ?? false,
        j['md'] as String,
        j['starter'] as String,
        j['solution'] as String,
        j['explain'] as String? ?? '',
        (j['hints'] as List).cast<String>(),
        [for (final e in (j['examples'] as List).cast<Map>()) ('${e['in']}', '${e['out']}')],
        j['total'] as int,
        (j['rules'] as List? ?? const []).cast<String>(),
      );
}

class Lesson {
  final String id;
  final String kind;
  final String title;
  final int minutes;
  final List<String> goals;
  final List<Map<String, dynamic>> blocks;
  final List<Question> quiz;
  final List<CourseTask> tasks;
  const Lesson(this.id, this.kind, this.title, this.minutes, this.goals, this.blocks, this.quiz, this.tasks);

  bool get isExam => kind == 'exam';

  factory Lesson.fromJson(Map<String, dynamic> j) => Lesson(
        j['id'] as String,
        j['kind'] as String,
        j['title'] as String,
        j['minutes'] as int,
        (j['goals'] as List).cast<String>(),
        (j['blocks'] as List).cast<Map<String, dynamic>>(),
        [for (final q in (j['quiz'] as List).cast<Map<String, dynamic>>()) Question.fromJson(q)],
        [for (final t in (j['tasks'] as List).cast<Map<String, dynamic>>()) CourseTask.fromJson(t)],
      );
}

// -------------------------------------------------------------- repository

/// Courses are bundled with the app like problems; only running code needs
/// the judge.
class CourseRepository {
  List<CourseInfo> _index = const [];
  final _courses = <String, Course>{};
  final _lessons = <String, Lesson>{};

  List<CourseInfo> get index => _index;

  Future<void> load() async {
    try {
      final text = await rootBundle.loadString('assets/courses/index.json');
      _index = [for (final c in (jsonDecode(text) as List).cast<Map<String, dynamic>>()) CourseInfo.fromJson(c)];
    } catch (_) {
      _index = const [];
    }
    // Course outlines are small; having them makes progress shown everywhere.
    await Future.wait([
      for (final c in _index)
        if (c.available) course(c.id).then((_) {}, onError: (_) {}),
    ]);
  }

  CourseInfo? info(String id) {
    for (final c in _index) {
      if (c.id == id) return c;
    }
    return null;
  }

  Future<Course> course(String id) async {
    final c = _courses[id];
    if (c != null) return c;
    final text = await rootBundle.loadString('assets/courses/$id/course.json');
    return _courses[id] = Course.fromJson(jsonDecode(text) as Map<String, dynamic>);
  }

  Course? loaded(String id) => _courses[id];

  /// The loaded course a lesson belongs to (lesson ids are unique across courses).
  String? courseOfLesson(String lessonId) {
    for (final e in _courses.entries) {
      if (e.value.steps.any((l) => l.id == lessonId)) return e.key;
    }
    return null;
  }

  Future<Lesson> lesson(String course, String id) async {
    final key = '$course/$id';
    final l = _lessons[key];
    if (l != null) return l;
    final text = await rootBundle.loadString('assets/courses/$course/$id.json');
    return _lessons[key] = Lesson.fromJson(jsonDecode(text) as Map<String, dynamic>);
  }
}

// ---------------------------------------------------------------- progress

/// What the learner has done in the courses, stored locally.
///
/// A lesson is done when its quiz is passed (80% or more) and every required
/// practice task is solved. Passing a module's exam completes the whole module,
/// so someone who already knows the basics can test out of it.
class CourseProgress extends ChangeNotifier {
  final SharedPreferences _p;
  final ProgressStore _store;
  final CourseRepository _repo;
  CourseProgress(this._p, this._store, this._repo);

  static const passPercent = 80;

  int quizBest(String lessonId) => _p.getInt('cq:$lessonId') ?? -1;
  void saveQuiz(String lessonId, int percent) {
    if (percent > quizBest(lessonId)) _p.setInt('cq:$lessonId', percent);
    _touch(lessonId);
    notifyListeners();
  }

  bool quizPassed(String lessonId) => quizBest(lessonId) >= passPercent;

  bool taskSolved(String taskId) => _p.getBool('ct:$taskId') ?? false;
  void solveTask(String taskId, String lessonId) {
    _p.setBool('ct:$taskId', true);
    _touch(lessonId);
    notifyListeners();
  }

  bool readDone(String lessonId) => _p.getBool('cr:$lessonId') ?? false;
  void markRead(String lessonId) {
    if (readDone(lessonId)) return;
    _p.setBool('cr:$lessonId', true);
    _touch(lessonId);
    notifyListeners();
  }

  /// Answer given to an inline check question, so a revisited lesson shows it.
  bool checkDone(String key) => _p.getBool('cc:$key') ?? false;
  void markCheck(String key) => _p.setBool('cc:$key', true);

  String? draft(String taskId) => _p.getString('cd:$taskId');
  void saveDraft(String taskId, String code) => _p.setString('cd:$taskId', code);
  void clearDraft(String taskId) => _p.remove('cd:$taskId');

  int hintsShown(String taskId) => _p.getInt('ch:$taskId') ?? 0;
  void showHint(String taskId, int n) {
    _p.setInt('ch:$taskId', n);
    notifyListeners();
  }

  int attempts(String taskId) => _p.getInt('ca:$taskId') ?? 0;
  void addAttempt(String taskId) => _p.setInt('ca:$taskId', attempts(taskId) + 1);

  String? lastLesson(String course) => _p.getString('cl:$course');

  void _touch(String lessonId) {
    final course = _repo.courseOfLesson(lessonId);
    if (course != null) _p.setString('cl:$course', lessonId);
    _store.markActive();
  }

  bool lessonDone(LessonSummary l) => quizPassed(l.id) && l.requiredTasks.every(taskSolved);

  /// 0..1 — quiz counts as one part, each required task as one part.
  double lessonProgress(LessonSummary l) {
    final parts = 1 + l.requiredTasks.length;
    var done = quizPassed(l.id) ? 1 : 0;
    done += l.requiredTasks.where(taskSolved).length;
    return done / parts;
  }

  bool moduleDone(CourseModule m) {
    if (m.planned) return false;
    if (m.exam != null && lessonDone(m.exam!)) return true;
    return m.lessons.every(lessonDone) && (m.exam == null || lessonDone(m.exam!));
  }

  /// A lesson is open when everything before it in its module is done, or
  /// its module is reached and it is the exam (which can always be tried).
  bool isOpen(Course c, LessonSummary l) {
    for (var mi = 0; mi < c.modules.length; mi++) {
      final m = c.modules[mi];
      final idx = m.lessons.indexWhere((x) => x.id == l.id);
      final isExam = m.exam?.id == l.id;
      if (idx < 0 && !isExam) continue;
      final reached = mi == 0 || moduleDone(c.modules[mi - 1]) || _anyStarted(m);
      if (!reached) return false;
      if (isExam || idx == 0 || moduleDone(m)) return true;
      return lessonDone(m.lessons[idx - 1]);
    }
    return false;
  }

  bool _anyStarted(CourseModule m) => m.lessons.any((l) => lessonDone(l));

  /// The first lesson that is open and not done.
  LessonSummary? next(Course c) {
    for (final m in c.modules) {
      if (moduleDone(m)) continue;
      for (final l in m.lessons) {
        if (!lessonDone(l) && isOpen(c, l)) return l;
      }
      if (m.exam != null && !lessonDone(m.exam!) && isOpen(c, m.exam!)) return m.exam;
    }
    return null;
  }

  double courseProgress(Course c) {
    final steps = c.steps;
    if (steps.isEmpty) return 0;
    var done = 0;
    for (final m in c.modules) {
      if (moduleDone(m)) {
        done += m.lessons.length + (m.exam == null ? 0 : 1);
      } else {
        done += m.lessons.where(lessonDone).length;
      }
    }
    return done / steps.length;
  }
}
