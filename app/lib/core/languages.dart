import 'package:flutter/widgets.dart';
import 'package:re_highlight/languages/cpp.dart';
import 'package:re_highlight/languages/java.dart';
import 'package:re_highlight/languages/javascript.dart';
import 'package:re_highlight/languages/kotlin.dart';
import 'package:re_highlight/languages/python.dart';
import 'package:re_highlight/re_highlight.dart';

import 'syntax.dart';

/// Programming languages supported by the judge.
class CodeLang {
  final String id;
  final String name;
  final String short;
  final Mode mode;
  final Color color;

  /// Line comment prefix, used by the "toggle comment" shortcut.
  final String comment;

  const CodeLang(this.id, this.name, this.short, this.mode, this.color, this.comment);

  static final all = _enhanced([
    CodeLang('python', 'Python', 'PY', langPython, const Color(0xFF3776AB), '# '),
    CodeLang('java', 'Java', 'JV', langJava, const Color(0xFFE76F00), '// '),
    CodeLang('cpp', 'C++', 'C++', langCpp, const Color(0xFF00599C), '// '),
    CodeLang('kotlin', 'Kotlin', 'KT', langKotlin, const Color(0xFF7F52FF), '// '),
    CodeLang('javascript', 'JavaScript', 'JS', langJavascript, const Color(0xFFD4A800), '// '),
  ]);

  static List<CodeLang> _enhanced(List<CodeLang> list) {
    for (final l in list) {
      enhanceGrammar(l.mode);
    }
    return list;
  }

  static CodeLang byId(String id) => all.firstWhere((l) => l.id == id, orElse: () => all.first);
}
