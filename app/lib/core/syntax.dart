import 'package:flutter/painting.dart';
import 'package:re_highlight/re_highlight.dart';

import 'theme.dart';

/// Richer highlighting than the stock highlight.js grammars give.
///
/// Those grammars only mark keywords, strings, numbers and comments, so most
/// of a program — function calls, type names, properties, operators — stays
/// one colour. [enhanceGrammar] adds rules for those to a grammar's top level
/// and inside string templates (`"${a + b}"`), and [codeTheme] colours every
/// scope the grammars and these rules produce.
void enhanceGrammar(Mode lang) {
  if (lang.data?['lc-enhanced'] == true) return;
  (lang.data ??= {})['lc-enhanced'] = true;
  final words = _keywordWords(lang.keywords);
  final notKw = words.isEmpty ? '' : '(?!(?:${words.join('|')})\\b)';
  final extras = <Mode>[
    // `Name(` — a call or a constructor; declarations are matched earlier by the grammar.
    Mode(scope: 'title.function.invoke', begin: '\\b$notKw[a-z_][A-Za-z0-9_]*(?=\\s*\\()'),
    // ALL_CAPS constants.
    Mode(scope: 'variable.constant', begin: '\\b$notKw[A-Z][A-Z0-9_]+\\b(?![a-z])'),
    // Capitalised names are types or classes in all five languages.
    Mode(scope: 'title.class', begin: '\\b$notKw[A-Z][A-Za-z0-9_]*\\b'),
    // `.name` — a property or field (a call after the dot is matched above).
    Mode(scope: 'property', begin: '(?<=[A-Za-z0-9_)\\]?]\\.)$notKw[a-z_][A-Za-z0-9_]*\\b(?!\\s*\\()'),
    Mode(scope: 'operator', begin: r'(?:\?\.|\?:|!!|->|=>|::|\.\.<?|&&|\|\||[-+*/%=!<>&|^~?]=?=?)'),
    Mode(scope: 'punctuation', begin: r'[()\[\]{}]'),
  ];
  final top = lang.contains;
  if (top is List<Mode>) {
    lang.contains = [...extras, ...top];
  }
  // Inside `${...}` templates only numbers and strings were coloured.
  final seen = <Mode>{};
  void walk(Object? m) {
    if (m is List) {
      for (final x in m) {
        walk(x);
      }
      return;
    }
    if (m is! Mode || !seen.add(m)) return;
    // ignore: deprecated_member_use
    final scope = m.scope ?? m.className;
    if (scope == 'subst' && m.contains is List<Mode>) {
      // Not the brace rule: it would swallow the `}` that closes the template.
      m.contains = [...(m.contains as List<Mode>), ...extras.where((x) => x.scope != 'punctuation')];
      m.keywords ??= lang.keywords;
    }
    walk(m.contains);
    walk(m.variants);
    walk(m.starts);
    if (m.refs != null) walk(m.refs!.values.toList());
  }

  walk(lang.contains);
  if (lang.refs != null) walk(lang.refs!.values.toList());
}

List<String> _keywordWords(Object? keywords) {
  final out = <String>{};
  void add(Object? v) {
    if (v is String) {
      for (final w in v.split(RegExp(r'\s+'))) {
        final word = w.split('|').first;
        if (RegExp(r'^[A-Za-z_][A-Za-z0-9_]*$').hasMatch(word)) out.add(word);
      }
    } else if (v is List) {
      for (final x in v) {
        add(x);
      }
    } else if (v is Map) {
      for (final e in v.entries) {
        if (e.key != '\$pattern') add(e.value);
      }
    }
  }

  add(keywords);
  return out.toList()..sort((a, b) => b.length.compareTo(a.length));
}

/// One colour per meaning, in light and dark. Built from the app palette's
/// hues so code sits well next to the rest of the UI.
class _Syn {
  final Color keyword, control, fn, type, string, number, literal, comment, property, operator, punct, constant, meta,
      builtin, variable, escape;
  const _Syn({
    required this.keyword,
    required this.control,
    required this.fn,
    required this.type,
    required this.string,
    required this.number,
    required this.literal,
    required this.comment,
    required this.property,
    required this.operator,
    required this.punct,
    required this.constant,
    required this.meta,
    required this.builtin,
    required this.variable,
    required this.escape,
  });
}

const _dark = _Syn(
  keyword: Color(0xFFC792EA),
  control: Color(0xFFC792EA),
  fn: Color(0xFF82AAFF),
  type: Color(0xFFFFCB6B),
  string: Color(0xFFC3E88D),
  number: Color(0xFFF78C6C),
  literal: Color(0xFFFF9CAC),
  comment: Color(0xFF7A819E),
  property: Color(0xFFF07178),
  operator: Color(0xFF89DDFF),
  punct: Color(0xFF9AA2C2),
  constant: Color(0xFFF78C6C),
  meta: Color(0xFFFFB86C),
  builtin: Color(0xFF7FDBCA),
  variable: Color(0xFFF07178),
  escape: Color(0xFF89DDFF),
);

const _light = _Syn(
  keyword: Color(0xFF8E3FCB),
  control: Color(0xFF8E3FCB),
  fn: Color(0xFF2B63D9),
  type: Color(0xFFB5650D),
  string: Color(0xFF2E8B3E),
  number: Color(0xFFC2410C),
  literal: Color(0xFFD1366E),
  comment: Color(0xFF8A8F98),
  property: Color(0xFFC6283B),
  operator: Color(0xFF0E7C9A),
  punct: Color(0xFF6B7180),
  constant: Color(0xFFC2410C),
  meta: Color(0xFFA15C00),
  builtin: Color(0xFF0B8A8A),
  variable: Color(0xFFC6283B),
  escape: Color(0xFF0E7C9A),
);

final _themes = <bool, Map<String, TextStyle>>{};

Map<String, TextStyle> codeTheme(Palette p) => _themes.putIfAbsent(p.isDark, () => _build(p.isDark ? _dark : _light));

Map<String, TextStyle> _build(_Syn c) {
  TextStyle s(Color color, {bool italic = false, FontWeight? weight}) =>
      TextStyle(color: color, fontStyle: italic ? FontStyle.italic : null, fontWeight: weight);
  final kw = s(c.keyword, weight: FontWeight.w500);
  final fn = s(c.fn);
  final type = s(c.type);
  final str = s(c.string);
  final comment = s(c.comment, italic: true);
  return {
    'keyword': kw,
    'built_in': s(c.builtin),
    'type': type,
    'literal': s(c.literal),
    'number': s(c.number),
    'string': str,
    'char.escape': s(c.escape),
    'regexp': str,
    'subst': s(c.operator),
    'template-variable': s(c.variable),
    'variable': s(c.variable),
    'variable.language': s(c.keyword, italic: true),
    'variable.constant': s(c.constant),
    'comment': comment,
    'quote': comment,
    'doctag': s(c.keyword, italic: true),
    'meta': s(c.meta),
    'meta.keyword': s(c.meta),
    'meta.string': str,
    'title': fn,
    'title.function': fn,
    'title.function_': fn,
    'title.function.invoke': fn,
    'function': fn,
    'function.dispatch': fn,
    'title.class': type,
    'title.class_': type,
    'title.class.inherited': type,
    'class': type,
    'params': const TextStyle(),
    'property': s(c.property),
    'attr': s(c.property),
    'attribute': s(c.property),
    'symbol': s(c.constant),
    'operator': s(c.operator),
    'punctuation': s(c.punct),
    'section': kw,
    'name': type,
    'emphasis': const TextStyle(fontStyle: FontStyle.italic),
    'strong': const TextStyle(fontWeight: FontWeight.w700),
  };
}
