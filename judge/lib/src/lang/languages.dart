import 'cpp.dart';
import 'java.dart';
import 'javascript.dart';
import 'kotlin.dart';
import 'language.dart';
import 'python.dart';

export 'language.dart';

const List<Language> allLanguages = [
  PythonLanguage(),
  JavaLanguage(),
  CppLanguage(),
  KotlinLanguage(),
  JavaScriptLanguage(),
];

Language? languageById(String id) {
  for (final l in allLanguages) {
    if (l.id == id) return l;
  }
  return null;
}
