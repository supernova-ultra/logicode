import 'package:flutter_test/flutter_test.dart';
import 'package:logicode/core/languages.dart';
import 'package:re_highlight/re_highlight.dart';

/// Collects (scope, text) pairs the grammar produces.
class _Collect implements HighlightRenderer {
  final out = <String>[];
  final _stack = <String?>[];
  @override
  void addText(String text) {
    final s = _stack.isEmpty ? null : _stack.last;
    if (s != null && text.trim().isNotEmpty) out.add('$s:${text.trim()}');
  }

  @override
  void openNode(DataNode node) => _stack.add(node.scope);
  @override
  void closeNode(DataNode node) => _stack.removeLast();
}

List<String> scopes(String lang, String code) {
  final h = Highlight()..registerLanguages({for (final l in CodeLang.all) l.id: l.mode});
  final r = h.highlight(code: code, language: lang);
  final c = _Collect();
  r.render(c);
  return c.out;
}

void main() {
  test('kotlin: calls, types, properties, templates', () {
    final s = scopes('kotlin', '''
fun main() {
    val name: String = readln()
    if (name.length > 3) println("Salom, \${name.uppercase()}!")
    val list = listOf(1, 2)
    println(list.size ?: MAX_SIZE)
}''');
    expect(s, contains('title.function.invoke:readln'));
    expect(s, contains('title.function.invoke:println'));
    expect(s, contains('title.function.invoke:listOf'));
    expect(s, contains('property:length'));
    expect(s, contains('property:size'));
    expect(s, contains('variable.constant:MAX_SIZE'));
    expect(s, contains('title.function.invoke:uppercase'));
    expect(s.where((x) => x.startsWith('title.function.invoke:if')), isEmpty);
    expect(s, contains('keyword:if'));
  });

  test('python keeps True/None as literals and print as built-in', () {
    final s = scopes('python', 'x = None\nif x is True:\n    print(len(x))\nfoo(Bar.baz)');
    expect(s, contains('literal:None'));
    expect(s, contains('literal:True'));
    expect(s, contains('built_in:print'));
    expect(s, contains('title.function.invoke:foo'));
    expect(s, contains('title.class:Bar'));
    expect(s, contains('property:baz'));
  });

  test('java and cpp', () {
    final j = scopes('java', 'class A { void f() { String s = String.valueOf(1); System.out.println(s.length()); } }');
    expect(j, contains('title.function.invoke:valueOf'));
    expect(j, contains('property:out'));
    final c = scopes('cpp', 'int main() { vector<int> v; v.push_back(1); return max(1, 2); }');
    expect(c, contains('title.function.invoke:push_back'));
    expect(c.where((x) => x.contains('invoke:return')), isEmpty);
  });
}
