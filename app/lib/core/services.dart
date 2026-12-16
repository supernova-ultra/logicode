import 'dart:async';
import 'dart:convert';

import 'package:flutter/foundation.dart';
import 'package:flutter/services.dart';
import 'package:flutter/widgets.dart';
import 'package:http/http.dart' as http;
import 'package:shared_preferences/shared_preferences.dart';

import 'course.dart';
import 'models.dart';

// ------------------------------------------------------------- problems

/// Problem statements, examples and editorials are bundled with the app, so
/// reading works offline; only running code needs the judge server.
class ProblemRepository {
  ProblemIndex? _index;
  final _details = <String, ProblemDetail>{};

  ProblemIndex get index => _index!;

  Future<void> load() async {
    final text = await rootBundle.loadString('assets/problems/index.json');
    _index = ProblemIndex.fromJson(jsonDecode(text) as Map<String, dynamic>);
  }

  ProblemSummary? summary(String slug) {
    for (final p in index.problems) {
      if (p.slug == slug) return p;
    }
    return null;
  }

  Future<ProblemDetail> detail(String slug) async {
    final cached = _details[slug];
    if (cached != null) return cached;
    final text = await rootBundle.loadString('assets/problems/$slug.json');
    final d = ProblemDetail.fromJson(jsonDecode(text) as Map<String, dynamic>);
    _details[slug] = d;
    return d;
  }

  /// Neighbours in id order, for previous/next navigation.
  (ProblemSummary?, ProblemSummary?) neighbours(String slug) {
    final list = index.problems;
    final i = list.indexWhere((p) => p.slug == slug);
    if (i < 0) return (null, null);
    return (i > 0 ? list[i - 1] : null, i + 1 < list.length ? list[i + 1] : null);
  }
}

// ---------------------------------------------------------------- judge

class JudgeException implements Exception {
  /// network | bad_input | rate_limited | server
  final String kind;
  final String message;
  const JudgeException(this.kind, this.message);
  @override
  String toString() => message;
}

class JudgeClient {
  final Settings settings;
  JudgeClient(this.settings);

  Uri _uri(String path) {
    final base = settings.serverUrl.trim().replaceAll(RegExp(r'/+$'), '');
    return Uri.parse('$base$path');
  }

  Future<Map<String, dynamic>> _post(String path, Map<String, dynamic> body) async {
    final http.Response res;
    try {
      res = await http
          .post(_uri(path), headers: {'content-type': 'application/json'}, body: jsonEncode(body))
          .timeout(const Duration(seconds: 90));
    } catch (e) {
      throw const JudgeException('network', 'network');
    }
    Map<String, dynamic> j;
    try {
      j = jsonDecode(utf8.decode(res.bodyBytes)) as Map<String, dynamic>;
    } catch (_) {
      throw JudgeException('server', 'HTTP ${res.statusCode}');
    }
    if (res.statusCode != 200) {
      final code = j['error'] as String? ?? 'server';
      throw JudgeException(code == 'bad_input' ? 'bad_input' : (code == 'rate_limited' ? 'rate_limited' : 'server'),
          j['message'] as String? ?? 'HTTP ${res.statusCode}');
    }
    return j;
  }

  Future<JudgeResult> run(String slug, String lang, String code, {List<Map<String, String>>? inputs}) async {
    final j = await _post('/api/run', {
      'slug': slug,
      'language': lang,
      'code': code,
      'inputs': ?inputs,
    });
    return JudgeResult.fromJson(j);
  }

  Future<JudgeResult> submit(String slug, String lang, String code) async {
    final j = await _post('/api/submit', {'slug': slug, 'language': lang, 'code': code});
    return JudgeResult.fromJson(j);
  }

  /// Runs a whole program once (course code blocks and the playground).
  Future<ProgramOutcome> runProgram(String lang, String code, {String stdin = ''}) async {
    final j = await _post('/api/program/run', {'language': lang, 'code': code, 'stdin': stdin});
    return ProgramOutcome.fromJson(j);
  }

  /// Checks a course task against its hidden tests.
  Future<TaskReport> checkTask(String taskId, String code) async {
    final j = await _post('/api/lesson/check', {'task': taskId, 'code': code});
    return TaskReport.fromJson(j);
  }

  Future<Map<String, dynamic>> health() async {
    final res = await http.get(_uri('/api/health')).timeout(const Duration(seconds: 8));
    return jsonDecode(res.body) as Map<String, dynamic>;
  }
}

// -------------------------------------------------------------- settings

enum ThemePref { system, light, dark }

class Settings extends ChangeNotifier {
  final SharedPreferences _p;
  Settings(this._p);

  /// The judge server. A web build served by the judge itself talks to its own
  /// origin; other builds use JUDGE_URL given at build time.
  static String get defaultServer {
    const fromEnv = String.fromEnvironment('JUDGE_URL');
    if (fromEnv.isNotEmpty) return fromEnv;
    if (kIsWeb) return Uri.base.origin;
    if (defaultTargetPlatform == TargetPlatform.android) return 'http://10.0.2.2:8080';
    return 'http://localhost:8080';
  }

  String get locale => _p.getString('locale') ?? 'uz';
  set locale(String v) => _set('locale', v);

  ThemePref get theme => ThemePref.values.byName(_p.getString('theme') ?? 'system');
  set theme(ThemePref v) => _set('theme', v.name);

  String get serverUrl => _p.getString('server') ?? defaultServer;
  set serverUrl(String v) => _set('server', v.trim().isEmpty ? defaultServer : v.trim());

  double get fontSize => _p.getDouble('fontSize') ?? 14;
  set fontSize(double v) {
    _p.setDouble('fontSize', v.clamp(10, 24));
    notifyListeners();
  }

  String get defaultLang => _p.getString('defaultLang') ?? 'python';
  set defaultLang(String v) => _set('defaultLang', v);

  void _set(String k, String v) {
    _p.setString(k, v);
    notifyListeners();
  }
}

// -------------------------------------------------------------- progress

/// Solved/attempted state, submissions history and drafts, stored locally.
class ProgressStore extends ChangeNotifier {
  final SharedPreferences _p;
  ProgressStore(this._p) {
    _solved = (_p.getStringList('solved') ?? const []).toSet();
    _attempted = (_p.getStringList('attempted') ?? const []).toSet();
    _days = (_p.getStringList('activeDays') ?? const []).toSet();
    _subs = [
      for (final s in _p.getStringList('submissions') ?? const <String>[])
        Submission.fromJson(jsonDecode(s) as Map<String, dynamic>),
    ];
  }

  late Set<String> _solved;
  late Set<String> _attempted;
  late Set<String> _days;
  late List<Submission> _subs;

  static const _maxSubmissions = 300;

  bool isSolved(String slug) => _solved.contains(slug);

  /// Marks today as active (course work counts on the activity map too).
  void markActive() {
    final d = DateTime.now();
    if (_days.add('${d.year}-${d.month}-${d.day}')) {
      _p.setStringList('activeDays', _days.toList());
      notifyListeners();
    }
  }
  bool isAttempted(String slug) => !_solved.contains(slug) && _attempted.contains(slug);
  Set<String> get solved => _solved;
  List<Submission> get submissions => _subs;
  List<Submission> submissionsFor(String slug) => _subs.where((s) => s.slug == slug).toList();
  Set<String> get activeDays => _days;

  String? lastSlug() => _p.getString('lastSlug');
  void setLast(String slug) => _p.setString('lastSlug', slug);

  /// Days in a row (ending today or yesterday) with at least one submission.
  int get streak {
    var day = DateTime.now();
    String key(DateTime d) => '${d.year}-${d.month}-${d.day}';
    if (!_days.contains(key(day))) day = day.subtract(const Duration(days: 1));
    var n = 0;
    while (_days.contains(key(day))) {
      n++;
      day = day.subtract(const Duration(days: 1));
    }
    return n;
  }

  void record(Submission s) {
    _subs.insert(0, s);
    if (_subs.length > _maxSubmissions) _subs = _subs.sublist(0, _maxSubmissions);
    _attempted.add(s.slug);
    if (s.result.accepted) _solved.add(s.slug);
    final d = s.at;
    _days.add('${d.year}-${d.month}-${d.day}');
    _p.setStringList('submissions', [for (final x in _subs) x.encode()]);
    _p.setStringList('solved', _solved.toList());
    _p.setStringList('attempted', _attempted.toList());
    _p.setStringList('activeDays', _days.toList());
    notifyListeners();
  }

  // ---- drafts: code per problem and language
  String? draft(String slug, String lang) => _p.getString('code:$slug:$lang');
  void saveDraft(String slug, String lang, String code) => _p.setString('code:$slug:$lang', code);
  void clearDraft(String slug, String lang) => _p.remove('code:$slug:$lang');

  String? lastLang(String slug) => _p.getString('lang:$slug');
  void setLastLang(String slug, String lang) => _p.setString('lang:$slug', lang);

  bool solutionUnlocked(String slug) => _p.getBool('unlock:$slug') ?? false;
  void unlockSolution(String slug) {
    _p.setBool('unlock:$slug', true);
    notifyListeners();
  }

  int hintsShown(String slug) => _p.getInt('hints:$slug') ?? 0;
  void showHint(String slug, int n) {
    _p.setInt('hints:$slug', n);
    notifyListeners();
  }

  Future<void> reset() async {
    final keep = {'locale', 'theme', 'server', 'fontSize', 'defaultLang'};
    for (final k in _p.getKeys().toList()) {
      if (!keep.contains(k)) await _p.remove(k);
    }
    _solved = {};
    _attempted = {};
    _days = {};
    _subs = [];
    notifyListeners();
  }
}

// ------------------------------------------------------------------ scope

class AppServices {
  final Settings settings;
  final ProgressStore progress;
  final ProblemRepository repo;
  final CourseRepository courses;
  final CourseProgress learn;
  final JudgeClient judge;
  AppServices(this.settings, this.progress, this.repo, this.courses, this.learn) : judge = JudgeClient(settings);
}

class AppScope extends InheritedWidget {
  final AppServices services;
  const AppScope({super.key, required this.services, required super.child});

  static AppServices of(BuildContext context) => context.getInheritedWidgetOfExactType<AppScope>()!.services;

  @override
  bool updateShouldNotify(AppScope old) => false;
}
