import '../config.dart';
import '../types.dart';

/// Everything the runner needs to know to build and execute one language.
///
/// Harness protocol (identical for every language):
///   * `input.txt`: first line T (number of tests), then for every test one
///     line per parameter, each a single-line JSON value.
///   * Before calling the user's function for test i the harness prints
///     `\n@@<nonce> B <i>\n` to stdout, so user output can be split per test.
///   * Results go to `result.txt`, one line per test:
///       `<i> ok <micros> <json>` | `<i> err <micros> <json-string>` | `<i> mle 0 ""`
///     and finally `mem <peak-kB>`. A line `fatal <json-string>` means the
///     solution could not even be loaded.
///   * The nonce comes from the LC_NONCE environment variable.
abstract class Language {
  const Language();

  String get id;
  String get displayName;

  /// File the user's code goes into (compile errors refer to it).
  String get userFile;

  /// Source files to write into the box, keyed by file name.
  Map<String, String> sources(Signature sig, String userCode);

  /// Compile command run inside the box, or null for interpreted languages
  /// that only get a syntax check (see [checkCmd]).
  List<String>? compileCmd(JudgeConfig cfg);

  List<String> runCmd(JudgeConfig cfg, {required int memoryMb});

  /// Starter code shown in the editor.
  String starter(Signature sig);

  /// Per-test time limit multiplier relative to the problem's base limit (C++ = 1).
  double get timeFactor;

  /// Fixed process start-up allowance in milliseconds (JVM boot etc).
  int get startupMs;

  /// Address-space limit for the run step in bytes, or null when the runtime
  /// enforces memory itself (JVM -Xmx, V8 --max-old-space-size).
  int? addressSpaceLimit(int memoryMb);

  /// Address-space limit for the compile step.
  int? get compileAddressSpace => null;

  /// Stack limit for the run step.
  int get stackBytes => 1024 * 1024 * 1024;
}

/// Escapes text for inclusion inside a double-quoted string literal in
/// C-family languages (Java, Kotlin, C++, JS, Python all accept these).
String cString(String s) {
  final b = StringBuffer('"');
  for (final r in s.runes) {
    switch (r) {
      case 0x22:
        b.write(r'\"');
      case 0x5c:
        b.write(r'\\');
      case 0x0a:
        b.write(r'\n');
      case 0x24: // $ — Kotlin string templates
        b.write(r'$');
      default:
        if (r < 0x20 || r > 0x7e) {
          b.write('\\u${r.toRadixString(16).padLeft(4, '0')}');
        } else {
          b.writeCharCode(r);
        }
    }
  }
  b.write('"');
  return b.toString();
}
