// LogiCode judge HTTP server.
//
//   dart run bin/server.dart            (port from LC_PORT, default 8080; address from LC_HOST)
//
// GET  /api/health   → toolchains and problem count
// POST /api/run      → {slug, language, code, inputs?}  run examples or custom input
// POST /api/submit   → {slug, language, code}           run every hidden test
// POST /api/program/run  → {language, code, stdin?}      run a whole program once
// POST /api/lesson/check → {task, code}                  check a course task
//
// When LC_WEB_DIR points at a Flutter web build, it is served at "/" too.
import 'dart:async';
import 'dart:convert';
import 'dart:io';

import 'package:logicode_judge/logicode_judge.dart';
import 'package:logicode_judge/src/problem.dart';
import 'package:path/path.dart' as p;
import 'package:shelf/shelf.dart';
import 'package:shelf/shelf_io.dart' as io;
import 'package:shelf_router/shelf_router.dart';
import 'package:shelf_static/shelf_static.dart';

const maxCodeBytes = 64 * 1024;
const maxCustomCases = 10;
const maxCustomInputBytes = 256 * 1024;

Future<void> main() async {
  final env = Platform.environment;
  final cfg = JudgeConfig.fromEnv();
  final runner = Runner(cfg);
  await runner.warmUp();
  final judge = Judge(runner);

  final dataDir = env['LC_DATA_DIR'] ?? p.join(p.dirname(Platform.script.toFilePath()), '..', 'data', 'problems');
  final problems = <String, JudgeProblem>{};
  for (final f in Directory(dataDir).listSync().whereType<File>()) {
    if (f.path.endsWith('.json')) {
      final prob = JudgeProblem.load(f.path);
      problems[prob.slug] = prob;
    }
  }
  final lessonDir = env['LC_LESSON_DIR'] ?? p.join(dataDir, '..', 'lessons');
  final tasks = <String, CourseTask>{};
  if (Directory(lessonDir).existsSync()) {
    for (final f in Directory(lessonDir).listSync().whereType<File>()) {
      if (f.path.endsWith('.json')) {
        final t = CourseTask.load(f.path);
        tasks[t.id] = t;
      }
    }
  }
  final versions = await _toolVersions(cfg);
  final limiter = _RateLimiter(int.parse(env['LC_RATE_PER_MIN'] ?? '40'));
  final trustProxy = env['LC_TRUST_PROXY'] == '1';

  final api = Router()
    ..get('/api/health', (Request r) {
      return _json({
        'ok': true,
        'problems': problems.length,
        'courseTasks': tasks.length,
        'sandbox': cfg.sandbox,
        'languages': [
          for (final l in allLanguages) {'id': l.id, 'name': l.displayName, 'version': versions[l.id]},
        ],
      });
    })
    ..post('/api/run', (Request r) => _handle(r, problems, judge, limiter, trustProxy, submit: false))
    ..post('/api/submit', (Request r) => _handle(r, problems, judge, limiter, trustProxy, submit: true))
    ..post('/api/program/run', (Request r) => _guard(r, limiter, trustProxy, (body) => _runProgram(runner, body)))
    ..post('/api/lesson/check', (Request r) => _guard(r, limiter, trustProxy, (body) => _checkTask(runner, tasks, body)));

  Handler handler = api.call;
  final webDir = env['LC_WEB_DIR'];
  if (webDir != null && Directory(webDir).existsSync()) {
    final static = createStaticHandler(webDir, defaultDocument: 'index.html');
    handler = Cascade().add(api.call).add(static).handler;
  }

  final pipeline = const Pipeline().addMiddleware(_cors(env['LC_CORS_ORIGIN'] ?? '*')).addMiddleware(_log()).addHandler(handler);
  final port = int.parse(env['LC_PORT'] ?? '8080');
  // LC_HOST=127.0.0.1 keeps a personal install reachable only from this computer.
  final host = env['LC_HOST'] ?? InternetAddress.anyIPv4.address;
  final server = await io.serve(pipeline, host, port);
  server.autoCompress = true;
  stdout.writeln('LogiCode judge on :${server.port} — ${problems.length} problems, ${tasks.length} course tasks, '
      'sandbox=${cfg.sandbox}, '
      'parallel=${cfg.maxParallel}');
}

Future<Response> _handle(
  Request req,
  Map<String, JudgeProblem> problems,
  Judge judge,
  _RateLimiter limiter,
  bool trustProxy, {
  required bool submit,
}) async {
  final ip = _clientIp(req, trustProxy);
  if (!limiter.allow(ip)) {
    return _error(429, 'rate_limited', 'Too many requests, please wait a minute.');
  }
  final Map<String, dynamic> body;
  try {
    final text = await _readBody(req, maxCodeBytes + maxCustomInputBytes + 4096);
    body = jsonDecode(text) as Map<String, dynamic>;
  } catch (e) {
    return _error(400, 'bad_request', 'Invalid JSON body.');
  }
  final prob = problems[body['slug']];
  if (prob == null) return _error(404, 'unknown_problem', 'Unknown problem.');
  final lang = languageById('${body['language']}');
  if (lang == null) return _error(400, 'unknown_language', 'Unknown language.');
  final code = body['code'];
  if (code is! String || code.trim().isEmpty) return _error(400, 'empty_code', 'Code is empty.');
  if (utf8.encode(code).length > maxCodeBytes) return _error(413, 'code_too_large', 'Code is larger than 64 KB.');

  final sig = prob.signature;
  try {
    if (submit) {
      final tests = prob.loadTests();
      final report = await judge.judge(
        lang: lang,
        sig: sig,
        code: code,
        tests: tests,
        comparator: prob.comparator,
        timeLimitMs: prob.timeLimitMs,
        memoryMb: prob.memoryMb,
        stopAtFirstFailure: true,
      );
      return _json(report.toJson(sig.params, truncate: 2000));
    }

    // ---- run: examples, or custom input checked against the reference
    var tests = prob.examples;
    final inputs = body['inputs'];
    if (inputs != null) {
      if (inputs is! List || inputs.isEmpty || inputs.length > maxCustomCases) {
        return _error(400, 'bad_input', 'Provide between 1 and $maxCustomCases test cases.');
      }
      final custom = <List<String>>[];
      var bytes = 0;
      for (var i = 0; i < inputs.length; i++) {
        final c = inputs[i];
        if (c is! Map) return _error(400, 'bad_input', 'Case ${i + 1}: expected an object.');
        final lines = <String>[];
        for (final prm in sig.params) {
          final raw = c[prm.name];
          if (raw is! String) return _error(400, 'bad_input', 'Case ${i + 1}: missing ${prm.name}.');
          bytes += raw.length;
          final Object? v;
          try {
            v = jsonDecode(raw);
          } catch (_) {
            return _error(400, 'bad_input', 'Case ${i + 1}: ${prm.name} is not valid JSON.',
                details: {'case': i, 'param': prm.name});
          }
          final err = validateValue(v, prm.type, path: prm.name);
          if (err != null) {
            return _error(400, 'bad_input', 'Case ${i + 1}: $err', details: {'case': i, 'param': prm.name});
          }
          lines.add(jsonEncode(v));
        }
        custom.add(lines);
      }
      if (bytes > maxCustomInputBytes) return _error(413, 'input_too_large', 'Custom input is too large.');
      tests = await _withReferenceAnswers(judge, prob, custom);
    }
    final report = await judge.judge(
      lang: lang,
      sig: sig,
      code: code,
      tests: tests,
      comparator: prob.comparator,
      timeLimitMs: prob.timeLimitMs,
      memoryMb: prob.memoryMb,
    );
    return _json(report.toJson(sig.params));
  } catch (e, st) {
    stderr.writeln('internal error: $e\n$st');
    return _error(500, 'internal_error', 'The judge failed unexpectedly. Please try again.');
  }
}

/// Rate limit, JSON body and error handling shared by the course endpoints.
Future<Response> _guard(Request req, _RateLimiter limiter, bool trustProxy,
    Future<Response> Function(Map<String, dynamic> body) handle) async {
  if (!limiter.allow(_clientIp(req, trustProxy))) {
    return _error(429, 'rate_limited', 'Too many requests, please wait a minute.');
  }
  final Map<String, dynamic> body;
  try {
    body = jsonDecode(await _readBody(req, maxCodeBytes + maxCustomInputBytes + 4096)) as Map<String, dynamic>;
  } catch (_) {
    return _error(400, 'bad_request', 'Invalid JSON body.');
  }
  final code = body['code'];
  if (code is! String || code.trim().isEmpty) return _error(400, 'empty_code', 'Code is empty.');
  if (utf8.encode(code).length > maxCodeBytes) return _error(413, 'code_too_large', 'Code is larger than 64 KB.');
  try {
    return await handle(body);
  } catch (e, st) {
    stderr.writeln('internal error: $e\n$st');
    return _error(500, 'internal_error', 'The judge failed unexpectedly. Please try again.');
  }
}

Future<Response> _runProgram(Runner runner, Map<String, dynamic> body) async {
  final lang = ProgramLang.byId('${body['language']}');
  if (lang == null) return _error(400, 'unknown_language', 'Unknown language.');
  final stdin = body['stdin'] is String ? body['stdin'] as String : '';
  if (stdin.length > maxCustomInputBytes) return _error(413, 'input_too_large', 'Input is too large.');
  final r = await runner.runProgram(lang: lang, code: body['code'] as String, stdins: [stdin], timeLimitMs: 3000);
  return _json({
    'compileError': r.compileError,
    'compileOutput': r.compileOutput,
    if (r.runs.isNotEmpty) 'run': r.runs.first.toJson(),
  });
}

Future<Response> _checkTask(Runner runner, Map<String, CourseTask> tasks, Map<String, dynamic> body) async {
  final task = tasks['${body['task']}'];
  if (task == null) return _error(404, 'unknown_task', 'Unknown task.');
  final report = await checkCourseTask(runner, task, body['code'] as String);
  return _json(report);
}

/// Runs the reference Python solution on custom inputs to get expected answers.
Future<List<TestCase>> _withReferenceAnswers(Judge judge, JudgeProblem prob, List<List<String>> inputs) async {
  final ref = await judge.judge(
    lang: languageById('python')!,
    sig: prob.signature,
    code: prob.referencePython,
    tests: [for (final t in inputs) TestCase(t, null)],
    comparator: prob.comparator,
    timeLimitMs: prob.timeLimitMs * 3,
    memoryMb: prob.memoryMb,
  );
  return [
    for (var i = 0; i < inputs.length; i++)
      TestCase(
        inputs[i],
        (i < ref.cases.length && ref.cases[i].verdict == Verdict.accepted) ? ref.cases[i].actual : null,
      ),
  ];
}

Future<String> _readBody(Request req, int max) async {
  final chunks = <int>[];
  await for (final c in req.read()) {
    chunks.addAll(c);
    if (chunks.length > max) throw const FormatException('body too large');
  }
  return utf8.decode(chunks);
}

String _clientIp(Request req, bool trustProxy) {
  if (trustProxy) {
    final fwd = req.headers['x-forwarded-for'];
    if (fwd != null && fwd.isNotEmpty) return fwd.split(',').first.trim();
  }
  final info = req.context['shelf.io.connection_info'] as HttpConnectionInfo?;
  return info?.remoteAddress.address ?? 'unknown';
}

Response _json(Object body, {int status = 200}) => Response(
      status,
      body: jsonEncode(body),
      headers: {'content-type': 'application/json; charset=utf-8', 'cache-control': 'no-store'},
    );

Response _error(int status, String code, String message, {Map<String, dynamic>? details}) =>
    _json({'error': code, 'message': message, ...?details}, status: status);

Middleware _cors(String origin) => (inner) => (req) async {
      final headers = {
        'access-control-allow-origin': origin,
        'access-control-allow-methods': 'GET, POST, OPTIONS',
        'access-control-allow-headers': 'content-type',
        'access-control-max-age': '86400',
      };
      if (req.method == 'OPTIONS') return Response.ok(null, headers: headers);
      final res = await inner(req);
      return res.change(headers: headers);
    };

Middleware _log() => (inner) => (req) async {
      final sw = Stopwatch()..start();
      final res = await inner(req);
      if (req.url.path.startsWith('api/')) {
        stdout.writeln('${DateTime.now().toIso8601String()} ${req.method} /${req.url.path} '
            '${res.statusCode} ${sw.elapsedMilliseconds}ms');
      }
      return res;
    };

class _RateLimiter {
  final int perMinute;
  final _hits = <String, List<DateTime>>{};
  _RateLimiter(this.perMinute);

  bool allow(String key) {
    final now = DateTime.now();
    final list = _hits.putIfAbsent(key, () => []);
    list.removeWhere((t) => now.difference(t).inSeconds >= 60);
    if (list.length >= perMinute) return false;
    list.add(now);
    if (_hits.length > 10000) _hits.removeWhere((_, v) => v.isEmpty);
    return true;
  }
}

Future<Map<String, String>> _toolVersions(JudgeConfig cfg) async {
  Future<String> first(String exe, List<String> args, {RegExp? pick}) async {
    try {
      final r = await Process.run(exe, args);
      final text = '${r.stdout}\n${r.stderr}';
      if (pick != null) return pick.firstMatch(text)?.group(1) ?? '?';
      return text.trim().split('\n').first.trim();
    } catch (_) {
      return 'unavailable';
    }
  }

  final java = await first(cfg.java, ['-version'], pick: RegExp(r'version "([^"]+)"'));
  return {
    'python': await first(cfg.python, ['--version'], pick: RegExp(r'Python (\S+)')),
    'java': 'OpenJDK $java',
    'cpp': 'g++ ${await first(cfg.gxx, ['-dumpfullversion'])}, C++20',
    'kotlin': await first(cfg.kotlinc, ['-Djava.home=${cfg.javaHome}', '-version'], pick: RegExp(r'kotlinc-jvm (\S+)'))
        .then((v) => 'Kotlin $v (JVM $java)'),
    'javascript': 'Node.js ${await first(cfg.node, ['--version'])}',
  };
}
