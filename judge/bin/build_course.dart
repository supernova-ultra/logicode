// Builds the language courses in courses/<id>/ into app assets and judge data.
//
//   dart run bin/build_course.dart [course-id ...]
//
// Every piece of code in a course is run before it ships:
//   * code blocks: compiled and run; their output is stored and shown in the app
//     (or, with `error: true`, the compiler message the block is meant to show);
//   * "output" questions: the code is run and exactly one option must match;
//   * "order" questions: the lines in the given order must compile and run;
//   * traces: the printed output of the steps must equal the program's output;
//   * tasks: the reference solution passes the rules, expected outputs are
//     computed from it, the starter code must not already pass, and every
//     `wrong` solution must fail.
// Results of runs are cached by content hash in .dart_tool/course-cache.json.
//
// Output:
//   app/assets/courses/index.json
//   app/assets/courses/<course>/course.json, <lesson>.json, img/*
//   judge/data/lessons/<task-id>.json
import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'package:crypto/crypto.dart';
import 'package:logicode_judge/logicode_judge.dart';
import 'package:path/path.dart' as p;
import 'package:yaml/yaml.dart';

final root = p.normalize(p.join(p.dirname(Platform.script.toFilePath()), '..', '..'));
final coursesDir = p.join(root, 'courses');
final appOut = p.join(root, 'app', 'assets', 'courses');
final judgeOut = p.join(root, 'judge', 'data', 'lessons');
final cacheFile = p.join(root, 'judge', '.dart_tool', 'course-cache.json');

class BuildError implements Exception {
  final String where;
  final String message;
  BuildError(this.where, this.message);
  @override
  String toString() => '$where: $message';
}

/// Plain Dart values from YAML.
Object? plain(Object? v) {
  if (v is YamlMap) return {for (final e in v.entries) '${e.key}': plain(e.value)};
  if (v is YamlList) return [for (final x in v) plain(x)];
  return v;
}

// ------------------------------------------------------------------ running

class Cache {
  final Map<String, dynamic> _m;
  Cache(this._m);
  static Cache load() {
    final f = File(cacheFile);
    if (!f.existsSync()) return Cache({});
    try {
      return Cache(jsonDecode(f.readAsStringSync()) as Map<String, dynamic>);
    } catch (_) {
      return Cache({});
    }
  }

  final used = <String>{};
  Map<String, dynamic>? get(String k) {
    used.add(k);
    return _m[k] as Map<String, dynamic>?;
  }

  void put(String k, Map<String, dynamic> v) {
    used.add(k);
    _m[k] = v;
  }

  void save() {
    _m.removeWhere((k, _) => !used.contains(k));
    File(cacheFile)
      ..createSync(recursive: true)
      ..writeAsStringSync(jsonEncode(_m));
  }
}

late Runner runner;
late Cache cache;
var runs = 0;
var cached = 0;

/// Compiles and runs [code] on each input. Result:
///   {compileError: bool, compileOutput, runs: [{status, stdout, stderr}]}
Future<Map<String, dynamic>> execute(String lang, String code, List<String> stdins) async {
  final key = sha256.convert(utf8.encode(jsonEncode([lang, code, stdins]))).toString();
  final hit = cache.get(key);
  if (hit != null) {
    cached++;
    return hit;
  }
  runs++;
  final r = await runner.runProgram(lang: ProgramLang.byId(lang)!, code: code, stdins: stdins, timeLimitMs: 4000);
  final res = {
    'compileError': r.compileError,
    'compileOutput': r.compileOutput,
    'runs': [
      for (final x in r.runs) {'status': x.status, 'stdout': x.stdout, 'stderr': x.stderr},
    ],
  };
  cache.put(key, res);
  return res;
}

/// Runs [code] once; fails the build unless it compiles and exits cleanly.
Future<String> outputOf(String where, String lang, String code, {String stdin = ''}) async {
  final r = await execute(lang, code, [stdin]);
  if (r['compileError'] as bool) throw BuildError(where, 'does not compile:\n${r['compileOutput']}');
  final run = (r['runs'] as List).first as Map;
  if (run['status'] != 'ok') throw BuildError(where, '${run['status']}: ${run['stderr']}');
  return run['stdout'] as String;
}

// --------------------------------------------------------------- validation

String str(Map m, String k, String where) {
  final v = m[k];
  if (v is! String || v.trim().isEmpty) throw BuildError(where, 'missing "$k"');
  return v;
}

List<String> strList(Object? v) => v == null ? const [] : [for (final x in v as List) '$x'];

const blockKinds = {'md', 'img', 'code', 'callout', 'trace', 'flow', 'scenarios', 'range', 'check', 'compare'};
const calloutKinds = {'life', 'tip', 'warn', 'remember', 'java', 'deep', 'mistake'};

class LessonBuilder {
  final String course;
  final String lang;
  final String id;
  final Map<String, dynamic> y;
  final Set<String> images;
  LessonBuilder(this.course, this.lang, this.id, this.y, this.images);

  final tasksOut = <Map<String, dynamic>>[];

  String get where => '$course/$id';

  Future<Map<String, dynamic>> build() async {
    final blocks = <Map<String, dynamic>>[];
    final raw = (y['blocks'] as List?) ?? const [];
    for (var i = 0; i < raw.length; i++) {
      blocks.add(await _block(raw[i] as Map<String, dynamic>, '$where block ${i + 1}'));
    }
    final quiz = <Map<String, dynamic>>[];
    final rq = (y['quiz'] as List?) ?? const [];
    for (var i = 0; i < rq.length; i++) {
      quiz.add(await _question(rq[i] as Map<String, dynamic>, '$where quiz ${i + 1}'));
    }
    final tasks = <Map<String, dynamic>>[];
    final rt = (y['tasks'] as List?) ?? const [];
    final taskIds = <String>{};
    for (var i = 0; i < rt.length; i++) {
      final t = rt[i] as Map<String, dynamic>;
      final tid = str(t, 'id', '$where task ${i + 1}');
      if (!taskIds.add(tid)) throw BuildError(where, 'duplicate task id $tid');
      tasks.add(await _task(t, '$where task $tid'));
    }
    final kind = y['kind'] as String? ?? 'lesson';
    if (kind == 'exam' && quiz.length < 8) throw BuildError(where, 'an exam needs at least 8 questions');
    if (kind == 'lesson' && quiz.length < 4) throw BuildError(where, 'a lesson needs at least 4 quiz questions');
    if (tasks.isEmpty) throw BuildError(where, 'a lesson needs practice tasks');
    return {
      'id': id,
      'kind': kind,
      'title': str(y, 'title', where),
      'minutes': y['minutes'] ?? 10,
      'goals': strList(y['goals']),
      'blocks': blocks,
      'quiz': quiz,
      'tasks': tasks,
    };
  }

  Future<Map<String, dynamic>> _block(Map<String, dynamic> b, String w) async {
    final kinds = b.keys.where(blockKinds.contains).toList();
    if (kinds.length != 1) throw BuildError(w, 'a block needs exactly one of $blockKinds, got ${b.keys}');
    final kind = kinds.first;
    // Titles are drawn as plain text, so markdown in them would show its backticks.
    for (final t in [b['title'], if (b['flow'] is List) for (final f in b['flow'] as List) (f as Map)['title']]) {
      if ('${t ?? ''}'.contains('`')) throw BuildError(w, 'backticks in the title "$t"');
    }
    switch (kind) {
      case 'md':
        return {'type': 'md', 'md': b['md'] as String};
      case 'img':
        final file = b['img'] as String;
        if (!File(p.join(coursesDir, course, 'img', file)).existsSync()) throw BuildError(w, 'no image $file');
        images.add(file);
        final dark = file.replaceFirst(RegExp(r'\.(\w+)$'), '.dark.\$1');
        final hasDark = File(p.join(coursesDir, course, 'img', dark)).existsSync();
        if (hasDark) images.add(dark);
        return {'type': 'img', 'file': file, 'dark': hasDark ? dark : null, 'caption': b['caption'] ?? ''};
      case 'callout':
        final k = b['callout'] as String;
        if (!calloutKinds.contains(k)) throw BuildError(w, 'unknown callout kind $k');
        return {'type': 'callout', 'kind': k, 'title': b['title'] ?? '', 'md': str(b, 'text', w)};
      case 'code':
        return _codeBlock(b, w);
      case 'compare':
        // Two code snippets side by side (e.g. "wrong" and "right").
        final items = <Map<String, dynamic>>[];
        for (final it in (b['compare'] as List).cast<Map<String, dynamic>>()) {
          items.add({'label': str(it, 'label', w), 'good': it['good'] ?? true, 'code': str(it, 'code', w)});
        }
        return {'type': 'compare', 'items': items, 'note': b['note'] ?? ''};
      case 'trace':
        return _trace(b, w);
      case 'flow':
        final steps = [
          for (final s in (b['flow'] as List).cast<Map<String, dynamic>>())
            {'icon': s['icon'] ?? 'circle', 'title': str(s, 'title', w), 'md': s['text'] ?? ''},
        ];
        return {'type': 'flow', 'title': b['title'] ?? '', 'steps': steps};
      case 'scenarios':
        return _scenarios(b, w);
      case 'range':
        return {'type': 'range', 'title': b['title'] ?? ''};
      case 'check':
        return {'type': 'check', 'q': await _question(b['check'] as Map<String, dynamic>, w)};
    }
    throw BuildError(w, 'unreachable');
  }

  bool _isProgram(String code) => RegExp(r'\bfun\s+main\s*\(').hasMatch(code);

  Future<Map<String, dynamic>> _codeBlock(Map<String, dynamic> b, String w) async {
    final code = (b['code'] as String).trimRight();
    final stdin = b['stdin'] as String? ?? '';
    final out = <String, dynamic>{'type': 'code', 'code': code, 'stdin': stdin, 'title': b['title'] ?? ''};
    if (b['error'] == true) {
      final r = await execute(lang, code, [stdin]);
      if (r['compileError'] as bool) {
        out['error'] = r['compileOutput'];
      } else {
        final run = (r['runs'] as List).first as Map;
        if (run['status'] == 'ok') throw BuildError(w, 'block marked error: true runs fine');
        out['error'] = run['stderr'];
        out['output'] = run['stdout'];
      }
      out['runnable'] = false;
      return out;
    }
    final runnable = b['run'] as bool? ?? _isProgram(code);
    out['runnable'] = runnable;
    if (runnable) {
      final o = await outputOf(w, lang, code, stdin: stdin);
      if (b['expect'] != null && o.trimRight() != (b['expect'] as String).trimRight()) {
        throw BuildError(w, 'output differs from expect:\n$o');
      }
      out['output'] = o;
    }
    return out;
  }

  Future<Map<String, dynamic>> _trace(Map<String, dynamic> b, String w) async {
    final t = b['trace'] as Map<String, dynamic>;
    final code = (t['code'] as String).trimRight();
    final lines = code.split('\n').length;
    final steps = <Map<String, dynamic>>[];
    final printed = StringBuffer();
    for (final s in (t['steps'] as List).cast<Map<String, dynamic>>()) {
      final line = s['line'] as int;
      if (line < 1 || line > lines) throw BuildError(w, 'trace line $line out of range');
      final o = s['out'] as String?;
      if (o != null) printed.write(o);
      steps.add({
        'line': line,
        'vars': {for (final e in ((s['vars'] as Map?) ?? const {}).entries) '${e.key}': '${e.value}'},
        'out': o,
        'note': s['note'] ?? '',
      });
    }
    final real = await outputOf(w, lang, code, stdin: t['stdin'] as String? ?? '');
    if (normalizeOutput(real) != normalizeOutput(printed.toString())) {
      throw BuildError(w, 'trace output differs from the program\'s:\nprogram: ${jsonEncode(real)}\ntrace:   ${jsonEncode(printed.toString())}');
    }
    return {
      'type': 'trace',
      'title': b['title'] ?? '',
      'code': code,
      'kinds': {for (final e in ((t['kinds'] as Map?) ?? const {}).entries) '${e.key}': '${e.value}'},
      'steps': steps,
    };
  }

  Future<Map<String, dynamic>> _scenarios(Map<String, dynamic> b, String w) async {
    final s = b['scenarios'] as Map<String, dynamic>;
    final code = (s['code'] as String).trimRight();
    final cases = <Map<String, dynamic>>[];
    for (final c in (s['cases'] as List).cast<Map<String, dynamic>>()) {
      final stdin = '${c['stdin'] ?? ''}';
      final o = await outputOf(w, lang, code, stdin: stdin);
      cases.add({'label': str(c, 'label', w), 'stdin': stdin, 'lines': c['lines'] ?? const [], 'output': o, 'note': c['note'] ?? ''});
    }
    return {'type': 'scenarios', 'title': b['title'] ?? '', 'code': code, 'cases': cases};
  }

  Future<Map<String, dynamic>> _question(Map<String, dynamic> q, String w) async {
    final why = q['why'] as String? ?? '';
    if (why.isEmpty) throw BuildError(w, 'every question needs "why" (the explanation shown after answering)');
    if (q.containsKey('choice')) {
      final options = strList(q['options']);
      final answer = q['answer'] as int;
      if (options.length < 2 || answer < 0 || answer >= options.length) throw BuildError(w, 'bad options/answer');
      if (options.toSet().length != options.length) throw BuildError(w, 'duplicate options');
      return {'type': 'choice', 'q': q['choice'], 'code': q['code'], 'options': options, 'answer': answer, 'why': why};
    }
    if (q.containsKey('output')) {
      final code = (q['code'] as String).trimRight();
      final real = normalizeOutput(await outputOf(w, lang, code, stdin: q['stdin'] as String? ?? ''));
      final options = strList(q['options']);
      final hits = [for (var i = 0; i < options.length; i++) if (normalizeOutput(options[i]) == real) i];
      if (hits.length != 1) {
        throw BuildError(w, 'exactly one option must equal the real output ${jsonEncode(real)}; matches: $hits');
      }
      if (q['answer'] != null && q['answer'] != hits.first) throw BuildError(w, 'answer ${q['answer']} is wrong, real is ${hits.first}');
      return {'type': 'output', 'q': q['output'], 'code': code, 'options': options, 'answer': hits.first, 'why': why};
    }
    if (q.containsKey('fill')) {
      final code = q['code'] as String;
      final blanks = '___'.allMatches(code).length;
      if (blanks != 1) throw BuildError(w, 'fill needs exactly one ___');
      final answers = strList(q['answer']);
      if (answers.isEmpty) throw BuildError(w, 'fill needs answers');
      if (q['check'] != false && _isProgram(code)) {
        // The first accepted answer must make a working program.
        await outputOf(w, lang, code.replaceFirst('___', answers.first));
      }
      return {'type': 'fill', 'q': q['fill'], 'code': code.trimRight(), 'answer': answers, 'why': why};
    }
    if (q.containsKey('order')) {
      final lines = strList(q['lines']);
      if (lines.length < 3) throw BuildError(w, 'order needs at least 3 lines');
      final code = lines.join('\n');
      String? output;
      if (_isProgram(code)) output = await outputOf(w, lang, code, stdin: q['stdin'] as String? ?? '');
      return {'type': 'order', 'q': q['order'], 'lines': lines, 'output': output, 'why': why};
    }
    throw BuildError(w, 'unknown question type: ${q.keys}');
  }

  Future<Map<String, dynamic>> _task(Map<String, dynamic> t, String w) async {
    final tid = '$id.${t['id']}';
    final solution = str(t, 'solution', w);
    final starter = t['starter'] as String? ?? 'fun main() {\n    \n}\n';
    final rules = [
      for (final r in (t['rules'] as List? ?? const []).cast<Map<String, dynamic>>())
        CodeRule(RegExp(str(r, 're', w), multiLine: true), r['must'] as bool? ?? true, {'uz': str(r, 'msg', w)}),
    ];
    final rawTests = (t['tests'] as List? ?? const [{'in': ''}]).cast<Map<String, dynamic>>();
    if (rawTests.isEmpty) throw BuildError(w, 'no tests');
    final inputs = [for (final x in rawTests) '${x['in'] ?? ''}'];
    final ref = await execute(lang, solution, inputs);
    if (ref['compileError'] as bool) throw BuildError(w, 'solution does not compile:\n${ref['compileOutput']}');
    final tests = <TaskTest>[];
    for (var i = 0; i < inputs.length; i++) {
      final run = (ref['runs'] as List)[i] as Map;
      if (run['status'] != 'ok') throw BuildError(w, 'solution fails test ${i + 1}: ${run['status']} ${run['stderr']}');
      final out = run['stdout'] as String;
      final expect = rawTests[i]['out'];
      if (expect != null && normalizeOutput('$expect') != normalizeOutput(out)) {
        throw BuildError(w, 'solution output on test ${i + 1} differs from "out":\n$out');
      }
      tests.add(TaskTest(inputs[i], normalizeOutput(out)));
    }
    final seen = <String>{};
    for (final x in tests) {
      if (!seen.add(x.input) && inputs.length > 1) throw BuildError(w, 'duplicate test input ${jsonEncode(x.input)}');
    }
    final shown = (t['shown'] as int? ?? 2).clamp(1, tests.length);
    final task = CourseTask(id: tid, language: lang, tests: tests, shown: shown, timeLimitMs: t['timeLimitMs'] as int? ?? 2000, rules: rules);

    Future<String> verdict(String code) async {
      final bare = stripCommentsAndStrings(code);
      for (final r in rules) {
        if (r.re.hasMatch(bare) != r.must) return 'rule';
      }
      final res = await execute(lang, code, inputs);
      if (res['compileError'] as bool) return 'compile_error';
      final rs = res['runs'] as List;
      for (var i = 0; i < tests.length; i++) {
        final run = rs[i] as Map;
        if (run['status'] != 'ok') return run['status'] as String;
        if (normalizeOutput(run['stdout'] as String) != tests[i].output) return 'wrong_answer';
      }
      return 'accepted';
    }

    final sv = await verdict(solution);
    if (sv != 'accepted') throw BuildError(w, 'the solution breaks its own rules ($sv)');
    if (await verdict(starter) == 'accepted') throw BuildError(w, 'the starter code already passes');
    final wrong = strList(t['wrong']);
    for (var i = 0; i < wrong.length; i++) {
      final v = await verdict(wrong[i]);
      if (v == 'accepted') throw BuildError(w, 'wrong solution ${i + 1} is accepted — the tests are too weak');
    }
    tasksOut.add(task.toJson());
    final level = t['level'] as int? ?? 1;
    if (level < 1 || level > 3) throw BuildError(w, 'level must be 1..3');
    return {
      'id': tid,
      'title': str(t, 'title', w),
      'level': level,
      'bonus': t['bonus'] ?? false,
      'md': str(t, 'text', w),
      'starter': starter,
      'solution': solution,
      'explain': t['explain'] ?? '',
      'hints': strList(t['hints']),
      'examples': [
        for (var i = 0; i < shown; i++) {'in': tests[i].input, 'out': tests[i].output},
      ],
      'total': tests.length,
      'rules': [for (final r in rules) r.message['uz']],
    };
  }
}

// --------------------------------------------------------------------- main

Future<void> main(List<String> args) async {
  final cfg = JudgeConfig.fromEnv();
  runner = Runner(cfg);
  await runner.warmUp();
  cache = Cache.load();
  final sw = Stopwatch()..start();
  final ids = args.isNotEmpty
      ? args
      : [
          for (final d in Directory(coursesDir).listSync().whereType<Directory>())
            if (File(p.join(d.path, 'course.yaml')).existsSync()) p.basename(d.path),
        ]..sort();

  final index = <Map<String, dynamic>>[];
  final indexFile = File(p.join(appOut, 'index.json'));
  final previous = indexFile.existsSync()
      ? {for (final c in (jsonDecode(indexFile.readAsStringSync()) as List).cast<Map<String, dynamic>>()) c['id']: c}
      : <dynamic, Map<String, dynamic>>{};
  var failed = 0;
  for (final id in ids) {
    try {
      index.add(await buildCourse(id));
    } on BuildError catch (e) {
      failed++;
      stderr.writeln('✗ $e');
    }
  }
  cache.save();
  // Courses not rebuilt this time (or that failed) keep their old entry.
  final built = {for (final c in index) c['id']};
  for (final e in previous.entries) {
    if (!built.contains(e.key) && Directory(p.join(coursesDir, '${e.key}')).existsSync()) index.add(e.value);
  }
  index.sort((a, b) => (a['order'] as int).compareTo(b['order'] as int));
  indexFile
    ..createSync(recursive: true)
    ..writeAsStringSync(const JsonEncoder.withIndent(' ').convert(index));
  stdout.writeln('Courses: ${index.length}, failed $failed — $runs runs, $cached cached (${sw.elapsed.inSeconds}s)');
  exit(failed == 0 ? 0 : 1);
}

Future<Map<String, dynamic>> buildCourse(String id) async {
  final dir = p.join(coursesDir, id);
  final c = plain(loadYaml(File(p.join(dir, 'course.yaml')).readAsStringSync())) as Map<String, dynamic>;
  final lang = str(c, 'language', id);
  final available = c['available'] as bool? ?? true;
  final out = Directory(p.join(appOut, id));
  final modules = <Map<String, dynamic>>[];
  final lessons = <String, Map<String, dynamic>>{};
  final images = <String>{};
  final tasks = <Map<String, dynamic>>[];
  var lessonCount = 0;

  // LC_DRAFT=1 builds a course whose lessons are still being written.
  final draft = Platform.environment['LC_DRAFT'] == '1';
  bool exists(String lid) => File(p.join(dir, 'lessons', '$lid.yaml')).existsSync();

  Future<Map<String, dynamic>> lesson(String lid) async {
    final f = File(p.join(dir, 'lessons', '$lid.yaml'));
    if (!f.existsSync()) throw BuildError('$id', 'no lesson file lessons/$lid.yaml');
    final y = plain(loadYaml(f.readAsStringSync())) as Map<String, dynamic>;
    if (y['id'] != lid) throw BuildError('$id/$lid', 'id in the file is ${y['id']}');
    final b = LessonBuilder(id, lang, lid, y, images);
    final l = await b.build();
    tasks.addAll(b.tasksOut);
    lessons[lid] = l;
    stdout.writeln('  ✓ $lid  ${(l['quiz'] as List).length} questions, ${(l['tasks'] as List).length} tasks');
    return l;
  }

  Map<String, dynamic> summary(Map<String, dynamic> l) => {
        'id': l['id'],
        'kind': l['kind'],
        'title': l['title'],
        'minutes': l['minutes'],
        'questions': (l['quiz'] as List).length,
        'tasks': (l['tasks'] as List).length,
        'requiredTasks': [for (final t in (l['tasks'] as List).cast<Map>()) if (t['bonus'] != true) t['id']],
      };

  for (final m in (c['modules'] as List? ?? const []).cast<Map<String, dynamic>>()) {
    final mid = str(m, 'id', id);
    final ls = <Map<String, dynamic>>[];
    for (final lid in strList(m['lessons'])) {
      if (draft && !exists(lid)) continue;
      ls.add(summary(await lesson(lid)));
      lessonCount++;
    }
    Map<String, dynamic>? exam;
    if (m['exam'] != null && !(draft && !exists(m['exam'] as String))) {
      final e = await lesson(m['exam'] as String);
      if (e['kind'] != 'exam') throw BuildError('$id/${m['exam']}', 'an exam file needs kind: exam');
      exam = summary(e);
    }
    modules.add({
      'id': mid,
      'title': str(m, 'title', '$id/$mid'),
      'goal': m['goal'] ?? '',
      'icon': m['icon'] ?? 'book',
      'topics': strList(m['topics']),
      'lessons': ls,
      'exam': exam,
    });
  }

  if (out.existsSync()) out.deleteSync(recursive: true);
  out.createSync(recursive: true);
  for (final l in lessons.values) {
    File(p.join(out.path, '${l['id']}.json')).writeAsStringSync(jsonEncode(l));
  }
  if (images.isNotEmpty) {
    Directory(p.join(out.path, 'img')).createSync();
    for (final f in images) {
      File(p.join(dir, 'img', f)).copySync(p.join(out.path, 'img', f));
    }
  }
  final course = {
    'id': id,
    'title': str(c, 'title', id),
    'language': lang,
    'color': c['color'] ?? '#7F52FF',
    'tagline': c['tagline'] ?? '',
    'intro': c['intro'] ?? '',
    'modules': modules,
  };
  File(p.join(out.path, 'course.json')).writeAsStringSync(jsonEncode(course));

  // Judge data: replace this course's tasks.
  final jd = Directory(judgeOut)..createSync(recursive: true);
  final prefix = '${id}__';
  for (final f in jd.listSync().whereType<File>()) {
    if (p.basename(f.path).startsWith(prefix)) f.deleteSync();
  }
  for (final t in tasks) {
    File(p.join(jd.path, '$prefix${t['id']}.json')).writeAsStringSync(jsonEncode(t));
  }
  stdout.writeln('✓ $id: ${modules.length} modules, $lessonCount lessons, ${tasks.length} tasks');
  return {
    'id': id,
    'order': c['order'] ?? 99,
    'title': course['title'],
    'language': lang,
    'color': course['color'],
    'tagline': course['tagline'],
    'available': available,
    'modules': modules.length,
    'lessons': lessonCount,
    'tasks': tasks.length,
  };
}
