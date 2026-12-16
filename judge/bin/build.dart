// Builds and validates the problem set.
//
//   dart run bin/build.dart [--only <slug>[,<slug>]] [--force] [--jobs N]
//
// For every problems/<dir>/problem.yaml it:
//   1. checks the YAML (both languages present, known tags, valid signature);
//   2. generates tests with gen.py and checks every value against its type;
//   3. runs the reference Python solution to get the expected answers;
//   4. runs the Java, C++, Kotlin and JavaScript reference solutions and
//      requires identical answers well inside the time limit;
//   5. writes judge data (judge/data/problems) and app assets
//      (app/assets/problems).
// A problem whose files did not change since the last successful build is
// skipped (see .build-cache.json) unless --force is given.
import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'package:crypto/crypto.dart';
import 'package:logicode_judge/logicode_judge.dart';
import 'package:logicode_judge/src/problem.dart';
import 'package:path/path.dart' as p;
import 'package:yaml/yaml.dart';

final root = p.normalize(p.join(p.dirname(Platform.script.toFilePath()), '..', '..'));
final problemsDir = p.join(root, 'problems');
final judgeOut = p.join(root, 'judge', 'data', 'problems');
final appOut = p.join(root, 'app', 'assets', 'problems');
final cachePath = p.join(root, 'judge', 'data', '.build-cache.json');

const referenceFiles = {
  'python': 'solution.py',
  'java': 'Solution.java',
  'cpp': 'solution.cpp',
  'kotlin': 'solution.kt',
  'javascript': 'solution.js',
};

class BuildError implements Exception {
  final String message;
  BuildError(this.message);
  @override
  String toString() => message;
}

Future<void> main(List<String> args) async {
  final only = <String>{};
  var force = false;
  var jobs = (Platform.numberOfProcessors / 3).ceil().clamp(1, 6);
  for (var i = 0; i < args.length; i++) {
    switch (args[i]) {
      case '--only':
        only.addAll(args[++i].split(','));
      case '--force':
        force = true;
      case '--jobs':
        jobs = int.parse(args[++i]);
      default:
        stderr.writeln('Unknown argument ${args[i]}');
        exit(64);
    }
  }

  final cfg = JudgeConfig.fromEnv();
  final runner = Runner(cfg);
  await runner.warmUp();
  final judge = Judge(runner);

  Directory(judgeOut).createSync(recursive: true);
  Directory(appOut).createSync(recursive: true);

  final tags = _loadTags();
  final harnessHash = _harnessHash();
  final cache = File(cachePath).existsSync()
      ? (jsonDecode(File(cachePath).readAsStringSync()) as Map<String, dynamic>)
      : <String, dynamic>{};

  final dirs = Directory(problemsDir)
      .listSync()
      .whereType<Directory>()
      .where((d) => File(p.join(d.path, 'problem.yaml')).existsSync())
      .toList()
    ..sort((a, b) => a.path.compareTo(b.path));

  final indexEntries = <Map<String, dynamic>>[];
  final failures = <String, String>{};
  final seenIds = <int, String>{};
  final seenSlugs = <String>{};
  var built = 0, skipped = 0;

  // Parse everything first (cheap) so index.json is always complete.
  final parsed = <_Source>[];
  final imgOut = Directory(p.join(appOut, 'img'))..createSync(recursive: true);
  final usedImages = <String>{};
  for (final d in dirs) {
    try {
      final src = _Source.load(d.path, tags);
      final prev = seenIds[src.id];
      if (prev != null) throw BuildError('duplicate id ${src.id} (also used by $prev)');
      seenIds[src.id] = src.slug;
      if (!seenSlugs.add(src.slug)) throw BuildError('duplicate slug ${src.slug}');
      parsed.add(src);
      indexEntries.add(src.indexEntry());
      usedImages.addAll(src.copyImages());
    } catch (e) {
      failures[p.basename(d.path)] = '$e';
    }
  }

  final queue = parsed.where((s) => only.isEmpty || only.contains(s.slug)).toList();
  var next = 0;
  Future<void> worker() async {
    while (next < queue.length) {
      final src = queue[next++];
      final hash = src.hash(harnessHash);
      final upToDate = !force &&
          cache[src.slug] == hash &&
          File(p.join(judgeOut, '${src.slug}.json')).existsSync() &&
          File(p.join(appOut, '${src.slug}.json')).existsSync();
      if (upToDate) {
        skipped++;
        continue;
      }
      final sw = Stopwatch()..start();
      try {
        final report = await _build(src, judge);
        cache[src.slug] = hash;
        built++;
        stdout.writeln('✓ ${src.slug.padRight(40)} $report  (${(sw.elapsedMilliseconds / 1000).toStringAsFixed(1)}s)');
      } catch (e) {
        cache.remove(src.slug);
        failures[src.slug] = '$e';
        stdout.writeln('✗ ${src.slug}');
      }
    }
  }

  await Future.wait(List.generate(jobs, (_) => worker()));

  // Pictures of problems that were removed or renamed.
  for (final f in imgOut.listSync().whereType<File>()) {
    if (!usedImages.contains(p.basename(f.path))) f.deleteSync();
  }

  indexEntries.sort((a, b) => (a['id'] as int).compareTo(b['id'] as int));
  File(p.join(appOut, 'index.json')).writeAsStringSync(jsonEncode({
    'version': 1,
    'count': indexEntries.length,
    'tags': tags,
    'problems': indexEntries,
  }));
  File(cachePath).writeAsStringSync(const JsonEncoder.withIndent(' ').convert(cache));

  stdout.writeln('\nBuilt $built, up to date $skipped, failed ${failures.length}, total ${parsed.length}.');
  if (failures.isNotEmpty) {
    for (final f in failures.entries) {
      stdout.writeln('\n── ${f.key}\n${f.value}');
    }
    exit(1);
  }
}

Map<String, dynamic> _loadTags() {
  final y = loadYaml(File(p.join(problemsDir, 'tags.yaml')).readAsStringSync()) as YamlMap;
  final out = <String, dynamic>{};
  for (final e in y.entries) {
    final v = e.value as YamlMap;
    out[e.key as String] = {'uz': v['uz'] as String, 'en': v['en'] as String};
  }
  return out;
}

/// Changes to any harness, or to this builder, invalidate every cached problem.
String _harnessHash() {
  final dir = Directory(p.join(root, 'judge', 'lib', 'src'));
  final files = dir.listSync(recursive: true).whereType<File>().where((f) => f.path.endsWith('.dart')).toList()
    ..sort((a, b) => a.path.compareTo(b.path))
    // The builder itself decides what the outputs look like.
    ..add(File(Platform.script.toFilePath()));
  final b = BytesBuilder();
  for (final f in files) {
    b.add(f.readAsBytesSync());
  }
  return sha1.convert(b.takeBytes()).toString();
}

// ---------------------------------------------------------------------------

class _Source {
  final String dir;
  final YamlMap y;
  final int id;
  final String slug;
  final Signature sig;
  final CompareMode compare;
  final int timeLimitMs;
  final int memoryMb;
  final Map<String, String> references;

  _Source(this.dir, this.y, this.id, this.slug, this.sig, this.compare, this.timeLimitMs, this.memoryMb,
      this.references);

  static Map<String, String> _loc(Object? v, String what) {
    if (v is! YamlMap) throw BuildError('$what: expected {uz: ..., en: ...}');
    final uz = v['uz'], en = v['en'];
    if (uz is! String || uz.trim().isEmpty) throw BuildError('$what: missing uz');
    if (en is! String || en.trim().isEmpty) throw BuildError('$what: missing en');
    return {'uz': uz.trimRight(), 'en': en.trimRight()};
  }

  static _Source load(String dir, Map<String, dynamic> tags) {
    final y = loadYaml(File(p.join(dir, 'problem.yaml')).readAsStringSync()) as YamlMap;
    final id = y['id'];
    if (id is! int || id <= 0) throw BuildError('id must be a positive integer');
    final slug = y['slug'];
    if (slug is! String || !RegExp(r'^[a-z0-9]+(-[a-z0-9]+)*$').hasMatch(slug)) throw BuildError('bad slug');
    final expectedDir = '${id.toString().padLeft(4, '0')}-$slug';
    if (p.basename(dir) != expectedDir) throw BuildError('directory must be named $expectedDir');
    _loc(y['title'], 'title');
    _loc(y['statement'], 'statement');
    _loc(y['editorial'], 'editorial');
    final diff = y['difficulty'];
    if (!difficulties.contains(diff)) throw BuildError('difficulty must be one of $difficulties');
    final tg = y['tags'];
    if (tg is! YamlList || tg.isEmpty) throw BuildError('tags: at least one tag required');
    for (final t in tg) {
      if (!tags.containsKey(t)) throw BuildError('unknown tag "$t" (add it to problems/tags.yaml)');
    }
    final hints = y['hints'];
    if (hints != null) {
      if (hints is! YamlList) throw BuildError('hints must be a list');
      for (var i = 0; i < hints.length; i++) {
        _loc(hints[i], 'hints[$i]');
      }
    }
    final cons = y['constraints'];
    if (cons is! YamlList || cons.isEmpty) throw BuildError('constraints: at least one line required');

    final fn = y['function'];
    if (fn is! YamlMap) throw BuildError('function: missing');
    final Signature sig;
    try {
      sig = Signature.fromJson(jsonDecode(jsonEncode(fn)) as Map<String, dynamic>);
    } on FormatException catch (e) {
      throw BuildError('function: ${e.message}');
    }
    final compare = parseCompareMode(y['compare'] as String?);
    final tl = (y['timeLimitMs'] as int?) ?? 1000;
    final mem = (y['memoryMb'] as int?) ?? 256;

    final examples = y['examples'];
    if (examples is! YamlList || examples.isEmpty) throw BuildError('examples: at least one required');
    for (var i = 0; i < examples.length; i++) {
      final e = examples[i] as YamlMap;
      _checkInput(sig, e['input'], 'examples[$i]');
      if (e['explanation'] != null) _loc(e['explanation'], 'examples[$i].explanation');
    }

    final refs = <String, String>{};
    for (final e in referenceFiles.entries) {
      final f = File(p.join(dir, e.value));
      if (!f.existsSync()) throw BuildError('missing reference solution ${e.value}');
      refs[e.key] = f.readAsStringSync();
    }
    if (!File(p.join(dir, 'gen.py')).existsSync()) throw BuildError('missing gen.py');
    final src = _Source(dir, y, id, slug, sig, compare, tl, mem, refs);
    src.images(); // validates every picture reference
    return src;
  }

  static List<String> _checkInput(Signature sig, Object? input, String where) {
    if (input is! Map) throw BuildError('$where: input must be a map of parameter values');
    final plain = jsonDecode(jsonEncode(input)) as Map<String, dynamic>;
    final extra = plain.keys.toSet().difference(sig.params.map((p) => p.name).toSet());
    if (extra.isNotEmpty) throw BuildError('$where: unknown parameters $extra');
    final out = <String>[];
    for (final prm in sig.params) {
      if (!plain.containsKey(prm.name)) throw BuildError('$where: missing parameter ${prm.name}');
      final v = plain[prm.name];
      final err = validateValue(v, prm.type, path: prm.name);
      if (err != null) throw BuildError('$where: $err');
      out.add(jsonEncode(v));
    }
    return out;
  }

  String hash(String harnessHash) {
    final b = BytesBuilder()..add(utf8.encode(harnessHash));
    final files = Directory(dir).listSync(recursive: true).whereType<File>().toList()
      ..sort((a, b) => a.path.compareTo(b.path));
    for (final f in files) {
      b.add(utf8.encode(p.relative(f.path, from: dir)));
      b.add(f.readAsBytesSync());
    }
    return sha1.convert(b.takeBytes()).toString();
  }

  /// `![alt](img/name.webp)` in a statement, an editorial or a hint.
  /// The caption may hold one level of brackets, as in `![nums = [2, 7]](img/a.webp)`.
  static final _imageRef = RegExp(r'!\[((?:[^\[\]]|\[[^\[\]]*\])*)\]\(([^)\s]*)\)');
  static final _imagePath = RegExp(r'^img/([a-z0-9]+(?:-[a-z0-9]+)*)\.(webp|png|jpg)$');
  static const _maxImageBytes = 300 * 1024;

  Iterable<String> _markdownTexts() sync* {
    for (final key in ['statement', 'editorial']) {
      yield* _loc(y[key], key).values;
    }
    final hints = y['hints'];
    if (hints is YamlList) {
      for (final h in hints) {
        yield* _loc(h, 'hint').values;
      }
    }
  }

  /// Picture files referenced from the texts (light variant first, then an
  /// optional `name.dark.ext` used in dark mode), checked and de-duplicated.
  List<String> images() {
    final out = <String>{};
    for (final text in _markdownTexts()) {
      // A picture link the pattern does not recognise would silently vanish.
      final links = '](img/'.allMatches(text).length;
      final found = _imageRef.allMatches(text).length;
      if (links != found) throw BuildError('a picture link was not understood: use ![caption](img/name.webp)');
      for (final m in _imageRef.allMatches(text)) {
        final alt = m[1]!.trim(), url = m[2]!;
        final pm = _imagePath.firstMatch(url);
        if (pm == null) throw BuildError('picture "$url": use img/<lowercase-name>.webp|png|jpg');
        if (alt.isEmpty) throw BuildError('picture "$url": the caption ![...] must not be empty');
        for (final rel in [url, 'img/${pm[1]}.dark.${pm[2]}']) {
          final f = File(p.join(dir, rel));
          if (!f.existsSync()) {
            if (rel == url) throw BuildError('picture "$url" not found');
            continue;
          }
          if (f.lengthSync() > _maxImageBytes) {
            throw BuildError('picture "$rel" is ${f.lengthSync() ~/ 1024} KB, the limit is ${_maxImageBytes ~/ 1024} KB');
          }
          out.add(rel);
        }
      }
    }
    return out.toList();
  }

  /// App asset name of a picture: `assets/problems/img/<slug>--<file>`.
  String assetName(String rel) => '$slug--${p.basename(rel)}';

  /// Copies the pictures into the app's assets; returns their asset names.
  List<String> copyImages() => [
        for (final rel in images())
          () {
            final name = assetName(rel);
            final target = File(p.join(appOut, 'img', name));
            final bytes = File(p.join(dir, rel)).readAsBytesSync();
            if (!target.existsSync() || target.lengthSync() != bytes.length) target.writeAsBytesSync(bytes);
            return name;
          }(),
      ];

  /// Rewrites `img/x.webp` to the asset name, so the app can find it.
  Map<String, String> localizedMarkdown(Object? v, String what) => {
        for (final e in _loc(v, what).entries)
          e.key: e.value.replaceAllMapped(_imageRef, (m) {
            // "?dark" tells the app that a dark-mode variant exists (flutter_markdown keeps
            // the query but takes a "#" fragment for image dimensions).
            final pm = _imagePath.firstMatch(m[2]!)!;
            final dark = File(p.join(dir, 'img', '${pm[1]}.dark.${pm[2]}')).existsSync();
            return '![${m[1]}](${assetName(m[2]!)}${dark ? '?dark' : ''})';
          }),
      };

  Map<String, dynamic> indexEntry() => {
        'id': id,
        'slug': slug,
        'title': _loc(y['title'], 'title'),
        'difficulty': y['difficulty'],
        'tags': List<String>.from(y['tags'] as YamlList),
      };

  List<List<String>> exampleInputs() => [
        for (var i = 0; i < (y['examples'] as YamlList).length; i++)
          _checkInput(sig, ((y['examples'] as YamlList)[i] as YamlMap)['input'], 'examples[$i]'),
      ];

  Future<List<List<String>>> generatedInputs() async {
    final r = await Process.run(Platform.environment['LC_PYTHON'] ?? 'python3', ['-I', 'gen.py'],
        workingDirectory: dir, stdoutEncoding: utf8);
    if (r.exitCode != 0) throw BuildError('gen.py failed:\n${r.stderr}');
    final out = <List<String>>[];
    var n = 0;
    for (final line in const LineSplitter().convert(r.stdout as String)) {
      if (line.trim().isEmpty) continue;
      n++;
      final Object? obj;
      try {
        obj = jsonDecode(line);
      } catch (e) {
        throw BuildError('gen.py line $n is not JSON: $e');
      }
      out.add(_checkInput(sig, obj, 'gen.py test $n'));
    }
    return out;
  }
}

Future<String> _build(_Source src, Judge judge) async {
  final sig = src.sig;

  // ---- tests: examples first, then generated, without duplicates
  final seen = <String>{};
  final inputs = <List<String>>[];
  final examples = src.exampleInputs();
  for (final t in [...examples, ...await src.generatedInputs()]) {
    if (seen.add(t.join('\n'))) inputs.add(t);
  }
  if (inputs.length < examples.length + 5) {
    throw BuildError('only ${inputs.length} distinct tests; gen.py should produce at least 5 more than the examples');
  }
  final inputBytes = inputs.fold<int>(0, (s, t) => s + t.fold<int>(0, (a, l) => a + l.length));
  if (inputBytes > 24 * 1024 * 1024) throw BuildError('tests are too large (${inputBytes ~/ 1024} KB)');

  // ---- expected answers from the Python reference
  final comparator = Comparator(src.compare, sig.resultType);
  final py = await judge.judge(
    lang: languageById('python')!,
    sig: sig,
    code: src.references['python']!,
    tests: [for (final t in inputs) TestCase(t, null)],
    comparator: comparator,
    timeLimitMs: src.timeLimitMs,
    memoryMb: src.memoryMb,
  );
  if (py.verdict != Verdict.accepted) {
    throw BuildError('python reference: ${_describe(py)}');
  }
  final expected = [for (final c in py.cases) c.actual!];
  for (var i = 0; i < expected.length; i++) {
    final err = validateValue(jsonDecode(expected[i]), sig.resultType, path: 'expected output of test ${i + 1}');
    if (err != null) throw BuildError('python reference returned an invalid value: $err');
  }
  final tests = [for (var i = 0; i < inputs.length; i++) TestCase(inputs[i], expected[i])];

  // ---- every other language must agree, comfortably inside the time limit
  final timings = <String, double>{'python': _maxMs(py)};
  final warnings = <String>[];
  await Future.wait([
    for (final lang in ['java', 'cpp', 'kotlin', 'javascript'])
      () async {
        final l = languageById(lang)!;
        final r = await judge.judge(
          lang: l,
          sig: sig,
          code: src.references[lang]!,
          tests: tests,
          comparator: comparator,
          timeLimitMs: src.timeLimitMs,
          memoryMb: src.memoryMb,
        );
        if (r.verdict != Verdict.accepted) throw BuildError('$lang reference: ${_describe(r)}');
        timings[lang] = _maxMs(r);
      }(),
  ]);
  for (final e in timings.entries) {
    final limit = src.timeLimitMs * languageById(e.key)!.timeFactor;
    if (e.value > limit * 0.5) {
      warnings.add('${e.key} needs ${e.value.toStringAsFixed(0)} ms of ${limit.toStringAsFixed(0)} ms');
    }
  }
  if (warnings.isNotEmpty) throw BuildError('reference solutions too close to the time limit:\n  ${warnings.join('\n  ')}');

  // ---- judge data
  final meta = JudgeProblem(
    id: src.id,
    slug: src.slug,
    signature: sig,
    compare: src.compare,
    timeLimitMs: src.timeLimitMs,
    memoryMb: src.memoryMb,
    examples: [for (var i = 0; i < examples.length; i++) tests[i]],
    referencePython: src.references['python']!,
    testsPath: '',
  );
  File(p.join(judgeOut, '${src.slug}.json')).writeAsStringSync(jsonEncode(meta.toJson()));
  final tl = StringBuffer();
  for (final t in tests) {
    tl.writeln(jsonEncode({'in': t.input, 'out': t.expected}));
  }
  File(p.join(judgeOut, '${src.slug}.tests.jsonl')).writeAsStringSync(tl.toString());

  // ---- app asset
  final y = src.y;
  final exYaml = y['examples'] as YamlList;
  final app = {
    'id': src.id,
    'slug': src.slug,
    'title': _Source._loc(y['title'], 'title'),
    'difficulty': y['difficulty'],
    'tags': List<String>.from(y['tags'] as YamlList),
    'statement': src.localizedMarkdown(y['statement'], 'statement'),
    'constraints': [for (final c in y['constraints'] as YamlList) '$c'],
    'signature': sig.toJson(),
    'compare': src.compare.name,
    'timeLimitMs': src.timeLimitMs,
    'examples': [
      for (var i = 0; i < examples.length; i++)
        {
          'input': {for (var k = 0; k < sig.params.length; k++) sig.params[k].name: examples[i][k]},
          'output': expected[i],
          if ((exYaml[i] as YamlMap)['explanation'] != null)
            'explanation': _Source._loc((exYaml[i] as YamlMap)['explanation'], 'explanation'),
        },
    ],
    'hints': [
      if (y['hints'] != null)
        for (var i = 0; i < (y['hints'] as YamlList).length; i++) src.localizedMarkdown((y['hints'] as YamlList)[i], 'hint'),
    ],
    'editorial': src.localizedMarkdown(y['editorial'], 'editorial'),
    if (y['complexity'] != null) 'complexity': {'time': '${(y['complexity'] as YamlMap)['time']}', 'space': '${(y['complexity'] as YamlMap)['space']}'},
    'starter': {for (final l in allLanguages) l.id: l.starter(sig)},
    'solutions': src.references,
  };
  File(p.join(appOut, '${src.slug}.json')).writeAsStringSync(jsonEncode(app));

  final t = timings.entries.map((e) => '${_short[e.key]}=${e.value.toStringAsFixed(0)}').join(' ');
  return '${tests.length} tests, max ms: $t';
}

double _maxMs(JudgeReport r) => r.cases.fold<double>(0, (m, c) => (c.timeMs ?? 0) > m ? c.timeMs! : m);

String _describe(JudgeReport r) {
  if (r.verdict == Verdict.compileError) return 'compile error\n${r.compileOutput}';
  final bad = r.cases.where((c) => c.verdict != Verdict.accepted).toList();
  if (bad.isEmpty) return r.verdict;
  final c = bad.first;
  String cut(String? s) => s == null ? '-' : (s.length > 300 ? '${s.substring(0, 300)}…' : s);
  return '${c.verdict} on test ${c.index + 1}\n  input: ${cut(c.input.join(' | '))}\n  expected: ${cut(c.expected)}\n'
      '  actual: ${cut(c.actual)}\n  error: ${cut(c.error)}';
}

const _short = {'python': 'py', 'java': 'java', 'cpp': 'c++', 'kotlin': 'kt', 'javascript': 'js'};
