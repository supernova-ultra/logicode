import 'dart:convert';

import 'types.dart';

/// How a returned value is compared with the expected one.
enum CompareMode {
  /// Structural equality.
  exact,

  /// The top-level array may be in any order (e.g. "return all pairs").
  anyOrder,

  /// Every array at every level may be in any order (e.g. groups of anagrams,
  /// lists of subsets).
  anyOrderDeep,
}

CompareMode parseCompareMode(String? s) => switch (s) {
      null || 'exact' => CompareMode.exact,
      'anyOrder' => CompareMode.anyOrder,
      'anyOrderDeep' => CompareMode.anyOrderDeep,
      _ => throw FormatException('Unknown compare mode "$s"'),
    };

class Comparator {
  final CompareMode mode;
  final TypeRef type;

  /// Absolute/relative tolerance for doubles.
  final double eps;

  const Comparator(this.mode, this.type, {this.eps = 1e-5});

  /// Returns true when [actualJson] is an acceptable answer.
  bool matches(String expectedJson, String actualJson) {
    final Object? expected;
    final Object? actual;
    try {
      expected = jsonDecode(expectedJson);
      actual = jsonDecode(actualJson);
    } catch (_) {
      return false;
    }
    return _eq(_normalize(expected, 0), _normalize(actual, 0));
  }

  Object? _normalize(Object? v, int depth) {
    if (v is! List) return v;
    final items = [for (final x in v) _normalize(x, depth + 1)];
    final sort = mode == CompareMode.anyOrderDeep || (mode == CompareMode.anyOrder && depth == 0);
    if (sort) items.sort((a, b) => _key(a).compareTo(_key(b)));
    return items;
  }

  /// Sort key; doubles are rounded so tolerance-equal values sort together.
  String _key(Object? v) {
    if (v is double && type.base == Base.double_) return v.toStringAsFixed(4);
    if (v is double && v == v.roundToDouble()) return v.toInt().toString();
    if (v is List) return '[${v.map(_key).join(',')}]';
    return jsonEncode(v);
  }

  bool _eq(Object? a, Object? b) {
    if (a is List && b is List) {
      if (a.length != b.length) return false;
      for (var i = 0; i < a.length; i++) {
        if (!_eq(a[i], b[i])) return false;
      }
      return true;
    }
    if (a is num && b is num) {
      if (type.base == Base.double_) {
        final diff = (a - b).abs();
        return diff <= eps || diff <= eps * a.abs();
      }
      return a == b; // 2 == 2.0 is accepted
    }
    return a == b;
  }
}
