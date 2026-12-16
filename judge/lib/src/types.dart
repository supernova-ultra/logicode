/// The value type system shared by every language harness.
///
/// A problem's function signature is described with these types. Each type has
/// a single JSON representation (used in test files, on the wire and in the
/// app), and a native spelling in each of the five supported languages.
library;

enum Base { int_, long_, double_, bool_, char_, string, listNode, treeNode }

const _baseNames = {
  'int': Base.int_,
  'long': Base.long_,
  'double': Base.double_,
  'bool': Base.bool_,
  'char': Base.char_,
  'string': Base.string,
  'ListNode': Base.listNode,
  'TreeNode': Base.treeNode,
};

/// Short key used for runtime helper names (`p_int`, `p_str1` ...).
const baseKey = {
  Base.int_: 'int',
  Base.long_: 'long',
  Base.double_: 'dbl',
  Base.bool_: 'bool',
  Base.char_: 'chr',
  Base.string: 'str',
  Base.listNode: 'ln',
  Base.treeNode: 'tn',
};

bool isNode(Base b) => b == Base.listNode || b == Base.treeNode;

class TypeRef {
  final Base base;

  /// 0 = scalar, 1 = one-dimensional, 2 = two-dimensional.
  final int dims;

  /// `list<...>` instead of an array: Java `List<Integer>`, Kotlin `List<Int>`.
  /// Same JSON and same C++/Python/JS spelling as the array form.
  final bool isList;

  final bool isVoid;

  const TypeRef(this.base, this.dims, {this.isList = false}) : isVoid = false;
  const TypeRef._void()
      : base = Base.int_,
        dims = 0,
        isList = false,
        isVoid = true;

  static const voidType = TypeRef._void();

  TypeRef get element {
    assert(dims > 0);
    return TypeRef(base, dims - 1, isList: isList && dims - 1 > 0);
  }

  static TypeRef parse(String raw, {bool allowVoid = false}) {
    final s = raw.replaceAll(' ', '');
    if (s == 'void') {
      if (!allowVoid) throw FormatException('void is only allowed as a return type');
      return voidType;
    }
    var rest = s;
    var listDepth = 0;
    while (rest.startsWith('list<') && rest.endsWith('>')) {
      rest = rest.substring(5, rest.length - 1);
      listDepth++;
    }
    var arrDepth = 0;
    while (rest.endsWith('[]')) {
      rest = rest.substring(0, rest.length - 2);
      arrDepth++;
    }
    final base = _baseNames[rest];
    if (base == null) throw FormatException('Unknown type "$raw"');
    if (listDepth > 0 && arrDepth > 0) {
      throw FormatException('Mixing list<> and [] is not supported: "$raw"');
    }
    final dims = listDepth + arrDepth;
    if (dims > 2) throw FormatException('At most 2 dimensions: "$raw"');
    if (isNode(base) && dims > 1) throw FormatException('Node types support at most 1 dimension: "$raw"');
    if (isNode(base) && listDepth > 0) throw FormatException('Use ListNode[] instead of list<ListNode>: "$raw"');
    return TypeRef(base, dims, isList: listDepth > 0);
  }

  String get canonical {
    if (isVoid) return 'void';
    final name = _baseNames.entries.firstWhere((e) => e.value == base).key;
    if (isList) {
      var s = name;
      for (var i = 0; i < dims; i++) {
        s = 'list<$s>';
      }
      return s;
    }
    return name + '[]' * dims;
  }

  @override
  String toString() => canonical;

  /// Human friendly name used in the app (language-neutral).
  String get display => canonical;
}

class Param {
  final String name;
  final TypeRef type;
  const Param(this.name, this.type);
}

class Signature {
  final String name;
  final List<Param> params;
  final TypeRef returns;

  /// For `void` functions: index of the parameter whose final state is the answer.
  final int? outputParam;

  const Signature(this.name, this.params, this.returns, {this.outputParam});

  /// The type whose value is compared against the expected answer.
  TypeRef get resultType => returns.isVoid ? params[outputParam!].type : returns;

  Map<String, dynamic> toJson() => {
        'name': name,
        'params': [for (final p in params) {'name': p.name, 'type': p.type.canonical}],
        'returns': returns.canonical,
        if (outputParam != null) 'outputParam': outputParam,
      };

  static Signature fromJson(Map<String, dynamic> j) {
    final params = [
      for (final p in (j['params'] as List).cast<Map>())
        Param(p['name'] as String, TypeRef.parse(p['type'] as String)),
    ];
    final ret = TypeRef.parse(j['returns'] as String, allowVoid: true);
    final out = j['outputParam'] as int?;
    final sig = Signature(j['name'] as String, params, ret, outputParam: out);
    sig.check();
    return sig;
  }

  void check() {
    final ident = RegExp(r'^[a-zA-Z][a-zA-Z0-9]*$');
    if (!ident.hasMatch(name)) throw FormatException('Bad function name "$name"');
    final seen = <String>{};
    for (final p in params) {
      if (!ident.hasMatch(p.name)) throw FormatException('Bad parameter name "${p.name}"');
      if (!seen.add(p.name)) throw FormatException('Duplicate parameter "${p.name}"');
      if (_reserved.contains(p.name)) throw FormatException('Parameter name "${p.name}" is reserved in some language');
    }
    if (returns.isVoid) {
      if (outputParam == null || outputParam! < 0 || outputParam! >= params.length) {
        throw FormatException('void functions need a valid outputParam');
      }
      final t = params[outputParam!].type;
      if (t.dims == 0 && !isNode(t.base)) {
        throw FormatException('outputParam must be an array, list or node (mutable) type');
      }
    }
  }
}

const _reserved = {
  'val', 'var', 'fun', 'in', 'is', 'as', 'object', 'when', 'typeof', 'char', 'int', 'long', 'double',
  'string', 'list', 'map', 'set', 'new', 'class', 'function', 'def', 'lambda', 'from', 'import',
  'self', 'this', 'default', 'case', 'switch', 'delete', 'register', 'auto', 'union', 'struct',
  'template', 'operator', 'not', 'and', 'or', 'pass', 'yield', 'async', 'await', 'let', 'const',
  'static', 'final', 'interface', 'package', 'private', 'protected', 'public', 'with', 'None', 'True',
  'False', 'null', 'true', 'false', 'arguments', 'eval', 'len', 'max', 'min', 'sum', 'abs',
};

// ---------------------------------------------------------------------------
// Validation of JSON values against a type.
// ---------------------------------------------------------------------------

const int32Min = -2147483648;
const int32Max = 2147483647;

/// Largest integer JavaScript represents exactly. `long` values must stay in
/// this range so the JS harness (plain numbers) agrees with the other languages.
const jsSafeMax = 9007199254740991;

/// Returns null when [v] is a valid value of type [t], otherwise a short
/// English description of the problem (the build tool and the server use it).
String? validateValue(Object? v, TypeRef t, {String path = 'value'}) {
  if (t.dims > 0) {
    if (v is! List) return '$path: expected an array';
    if (t.dims == 1 && isNode(t.base)) {
      for (var i = 0; i < v.length; i++) {
        final e = validateValue(v[i], TypeRef(t.base, 0), path: '$path[$i]');
        if (e != null) return e;
      }
      return null;
    }
    final el = t.element;
    for (var i = 0; i < v.length; i++) {
      final e = validateValue(v[i], el, path: '$path[$i]');
      if (e != null) return e;
    }
    return null;
  }
  switch (t.base) {
    case Base.int_:
      if (v is! int) return '$path: expected an integer';
      if (v < int32Min || v > int32Max) return '$path: $v does not fit in 32-bit int';
      return null;
    case Base.long_:
      if (v is! int) return '$path: expected an integer';
      if (v.abs() > jsSafeMax) return '$path: $v is outside ±2^53 (not exact in JavaScript)';
      return null;
    case Base.double_:
      if (v is! num) return '$path: expected a number';
      if (v is double && (v.isNaN || v.isInfinite)) return '$path: must be finite';
      return null;
    case Base.bool_:
      return v is bool ? null : '$path: expected true/false';
    case Base.char_:
      if (v is! String || v.length != 1) return '$path: expected a single character string';
      return null;
    case Base.string:
      return v is String ? null : '$path: expected a string';
    case Base.listNode:
      if (v is! List) return '$path: expected a list of integers (linked list)';
      for (var i = 0; i < v.length; i++) {
        final x = v[i];
        if (x is! int || x < int32Min || x > int32Max) return '$path[$i]: expected a 32-bit integer';
      }
      return null;
    case Base.treeNode:
      return _validateTree(v, path);
  }
}

String? _validateTree(Object? v, String path) {
  if (v is! List) return '$path: expected a level-order list (e.g. [1,null,2])';
  if (v.isEmpty) return null;
  if (v.first == null) return '$path: root must not be null (use [] for an empty tree)';
  // Simulate the level-order build to make sure every value has a parent slot.
  var slots = 1; // positions that can still receive a value
  for (var i = 0; i < v.length; i++) {
    final x = v[i];
    if (slots <= 0) return '$path: too many values for the tree shape';
    slots--;
    if (x == null) continue;
    if (x is! int || x < int32Min || x > int32Max) return '$path[$i]: expected a 32-bit integer or null';
    slots += 2;
  }
  if (v.last == null) return '$path: trailing nulls must be trimmed';
  return null;
}
