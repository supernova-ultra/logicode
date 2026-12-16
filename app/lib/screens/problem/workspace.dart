import 'dart:async';

import 'package:flutter/foundation.dart';
import 'package:re_editor/re_editor.dart';

import '../../core/models.dart';
import '../../core/services.dart';

/// State of one problem's workspace: code, test cases and judge results.
class Workspace extends ChangeNotifier {
  final ProblemDetail problem;
  final AppServices sv;

  late String lang;
  late final CodeLineEditingController editor;

  /// Editable test cases (parameter name → JSON text). Starts as the examples.
  late List<Map<String, String>> cases;
  int selectedCase = 0;

  bool running = false;
  bool submitting = false;
  JudgeResult? result;

  /// True when [result] came from a submit (all hidden tests).
  bool resultIsSubmit = false;
  String? error;
  int selectedResultCase = 0;

  /// Console tab: 0 = test cases, 1 = result.
  int consoleTab = 0;

  Timer? _saveTimer;
  bool _loading = false;

  Workspace(this.problem, this.sv) {
    lang = sv.progress.lastLang(problem.slug) ?? sv.settings.defaultLang;
    editor = CodeLineEditingController.fromText(_codeFor(lang), const CodeLineOptions(indentSize: 4));
    editor.addListener(_onEdit);
    cases = _exampleCases();
    sv.progress.setLast(problem.slug);
  }

  String get slug => problem.slug;
  bool get busy => running || submitting;

  List<Map<String, String>> _exampleCases() => [for (final e in problem.examples) Map.of(e.input)];

  bool get casesAreExamples {
    final ex = _exampleCases();
    if (ex.length != cases.length) return false;
    for (var i = 0; i < ex.length; i++) {
      for (final k in ex[i].keys) {
        if (ex[i][k]!.trim() != (cases[i][k] ?? '').trim()) return false;
      }
    }
    return true;
  }

  String _codeFor(String l) => sv.progress.draft(slug, l) ?? problem.starter[l] ?? '';

  void _onEdit() {
    if (_loading) return;
    _saveTimer?.cancel();
    _saveTimer = Timer(const Duration(milliseconds: 400), _save);
  }

  void _save() {
    final text = editor.text;
    if (text == problem.starter[lang]) {
      sv.progress.clearDraft(slug, lang);
    } else {
      sv.progress.saveDraft(slug, lang, text);
    }
  }

  void _setText(String text) {
    _loading = true;
    editor.text = text;
    _loading = false;
  }

  void switchLang(String id) {
    if (id == lang) return;
    _saveTimer?.cancel();
    _save();
    lang = id;
    sv.progress.setLastLang(slug, id);
    _setText(_codeFor(id));
    notifyListeners();
  }

  void resetCode() {
    sv.progress.clearDraft(slug, lang);
    _setText(problem.starter[lang] ?? '');
    notifyListeners();
  }

  void loadCode(String l, String code) {
    switchLang(l);
    editor.text = code;
    notifyListeners();
  }

  // ---- test cases
  void selectCase(int i) {
    selectedCase = i;
    notifyListeners();
  }

  void addCase() {
    if (cases.length >= 8) return;
    cases.add(Map.of(cases.isEmpty ? {for (final p in problem.params) p.name: ''} : cases[selectedCase]));
    selectedCase = cases.length - 1;
    notifyListeners();
  }

  void removeCase(int i) {
    if (cases.length <= 1) return;
    cases.removeAt(i);
    selectedCase = selectedCase.clamp(0, cases.length - 1);
    notifyListeners();
  }

  void editCase(int i, String param, String value) {
    cases[i][param] = value;
  }

  void resetCases() {
    cases = _exampleCases();
    selectedCase = 0;
    notifyListeners();
  }

  void setConsoleTab(int t) {
    consoleTab = t;
    notifyListeners();
  }

  void selectResultCase(int i) {
    selectedResultCase = i;
    notifyListeners();
  }

  // ---- judging
  Future<void> run() async {
    if (busy) return;
    _save();
    running = true;
    error = null;
    consoleTab = 1;
    notifyListeners();
    try {
      final custom = casesAreExamples ? null : [for (final c in cases) Map.of(c)];
      result = await sv.judge.run(slug, lang, editor.text, inputs: custom);
      resultIsSubmit = false;
      final firstBad = result!.cases.indexWhere((c) => c.verdict != 'accepted');
      selectedResultCase = firstBad < 0 ? 0 : firstBad;
    } on JudgeException catch (e) {
      result = null;
      error = e.kind == 'network' ? 'network' : e.message;
    } finally {
      running = false;
      notifyListeners();
    }
  }

  Future<void> submit() async {
    if (busy) return;
    _save();
    submitting = true;
    error = null;
    consoleTab = 1;
    notifyListeners();
    final code = editor.text;
    try {
      final r = await sv.judge.submit(slug, lang, code);
      result = r;
      resultIsSubmit = true;
      selectedResultCase = 0;
      sv.progress.record(Submission(slug: slug, lang: lang, code: code, at: DateTime.now(), result: r));
    } on JudgeException catch (e) {
      result = null;
      error = e.kind == 'network' ? 'network' : e.message;
    } finally {
      submitting = false;
      notifyListeners();
    }
  }

  @override
  void dispose() {
    _saveTimer?.cancel();
    _save();
    editor.removeListener(_onEdit);
    editor.dispose();
    super.dispose();
  }
}
