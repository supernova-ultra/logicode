import '../config.dart';
import '../types.dart';
import 'language.dart';

const _prim = {
  Base.int_: 'int',
  Base.long_: 'long',
  Base.double_: 'double',
  Base.bool_: 'boolean',
  Base.char_: 'char',
  Base.string: 'String',
  Base.listNode: 'ListNode',
  Base.treeNode: 'TreeNode',
};

const _boxed = {
  Base.int_: 'Integer',
  Base.long_: 'Long',
  Base.double_: 'Double',
  Base.bool_: 'Boolean',
  Base.char_: 'Character',
  Base.string: 'String',
};

String javaType(TypeRef t) {
  if (t.isVoid) return 'void';
  if (t.isList) {
    var s = _boxed[t.base]!;
    for (var i = 0; i < t.dims; i++) {
      s = 'List<$s>';
    }
    return s;
  }
  return _prim[t.base]! + '[]' * t.dims;
}

String _parseExpr(TypeRef t, String e) {
  final k = baseKey[t.base]!;
  if (t.dims == 0) return 'J.p_$k($e)';
  if (t.isList) return t.dims == 1 ? 'J.pL1($e, J::p_$k)' : 'J.pL2($e, J::p_$k)';
  return 'J.p_$k${t.dims}($e)';
}

const _nodeDoc = {
  Base.listNode: '''/**
 * Definition for singly-linked list.
 * public class ListNode {
 *     int val;
 *     ListNode next;
 *     ListNode() {}
 *     ListNode(int val) { this.val = val; }
 *     ListNode(int val, ListNode next) { this.val = val; this.next = next; }
 * }
 */
''',
  Base.treeNode: '''/**
 * Definition for a binary tree node.
 * public class TreeNode {
 *     int val;
 *     TreeNode left;
 *     TreeNode right;
 *     TreeNode() {}
 *     TreeNode(int val) { this.val = val; }
 *     TreeNode(int val, TreeNode left, TreeNode right) {
 *         this.val = val;
 *         this.left = left;
 *         this.right = right;
 *     }
 * }
 */
''',
};

Set<Base> usedNodes(Signature sig) => {
      for (final t in [...sig.params.map((p) => p.type), if (!sig.returns.isVoid) sig.returns])
        if (isNode(t.base)) t.base,
    };

class JavaLanguage extends Language {
  const JavaLanguage();

  @override
  String get id => 'java';
  @override
  String get displayName => 'Java';
  @override
  String get userFile => 'Solution.java';
  @override
  double get timeFactor => 2;
  @override
  int get startupMs => 700;

  /// Auto-imports prepended to the first line, so user line numbers stay exact.
  static const prelude = 'import java.util.*; import java.util.function.*; import java.util.stream.*; ';

  @override
  Map<String, String> sources(Signature sig, String userCode) => {
        'Solution.java': prelude + userCode,
        'Nodes.java': _nodes,
        'J.java': _runtime,
        'Main.java': _main(sig),
      };

  @override
  List<String> compileCmd(JudgeConfig cfg) => [
        cfg.javac,
        '-J-Xmx512m',
        '-J-XX:+UseSerialGC',
        '-J-XX:TieredStopAtLevel=1',
        '-J-Xshare:auto',
        '-encoding',
        'UTF-8',
        '-nowarn',
        '-Xmaxerrs',
        '30',
        '-d',
        'out',
        'Solution.java',
        'Nodes.java',
        'J.java',
        'Main.java',
      ];

  @override
  List<String> runCmd(JudgeConfig cfg, {required int memoryMb}) => [
        cfg.java,
        '-Xmx${memoryMb}m',
        '-Xms32m',
        '-XX:+UseSerialGC',
        '-XX:ActiveProcessorCount=1',
        '-XX:-UsePerfData',
        '-Xshare:auto',
        '-cp',
        'out',
        'Main',
      ];

  @override
  int? addressSpaceLimit(int memoryMb) => null;

  @override
  String starter(Signature sig) {
    final b = StringBuffer();
    for (final n in usedNodes(sig)) {
      b.write(_nodeDoc[n]);
    }
    final params = sig.params.map((p) => '${javaType(p.type)} ${p.name}').join(', ');
    b.writeln('class Solution {');
    b.writeln('    public ${javaType(sig.returns)} ${sig.name}($params) {');
    b.writeln('        ');
    b.writeln('    }');
    b.writeln('}');
    return b.toString();
  }

  String _main(Signature sig) {
    final b = StringBuffer();
    final n = sig.params.length;
    for (var i = 0; i < n; i++) {
      b.writeln('      String __l$i = in.readLine();');
    }
    for (var i = 0; i < n; i++) {
      final t = sig.params[i].type;
      b.writeln('      ${javaType(t)} __a$i = ${_parseExpr(t, 'J.parse(__l$i)')};');
    }
    final args = List.generate(n, (i) => '__a$i').join(', ');
    final call = 'new Solution().${sig.name}($args)';
    final rt = sig.resultType;
    final nullAsEmpty = isNode(rt.base) && rt.dims == 0;
    final String invoke;
    final String result;
    if (sig.returns.isVoid) {
      invoke = '$call;';
      result = '__a${sig.outputParam}';
    } else {
      invoke = '${javaType(sig.returns)} __r = $call;';
      result = '__r';
    }
    return '''
import java.io.*;
import java.util.*;
import java.nio.charset.StandardCharsets;

public class Main {
  public static void main(String[] args) throws Exception {
    Thread t = new Thread(null, Main::guard, "lc", 1L << 29);
    t.start();
    t.join();
    System.out.flush();
    System.exit(0);
  }

  static void guard() {
    try { run(); } catch (Throwable e) { System.err.println("harness: " + e); System.exit(3); }
  }

  static void run() throws Exception {
    BufferedReader in = new BufferedReader(new InputStreamReader(new FileInputStream("input.txt"), StandardCharsets.UTF_8), 1 << 16);
    PrintStream res = new PrintStream(new FileOutputStream("result.txt"), false, "UTF-8");
    String mk = "\\n@@" + System.getenv("LC_NONCE") + " B ";
    int T = Integer.parseInt(in.readLine().trim());
    for (int __i = 0; __i < T; __i++) {
${b.toString().trimRight()}
      System.out.print(mk + __i + "\\n");
      long __st = System.nanoTime();
      try {
        $invoke
        long __us = (System.nanoTime() - __st) / 1000;
        System.out.flush();
        res.print(__i + " ok " + __us + " " + J.ser($result, $nullAsEmpty) + "\\n");
      } catch (OutOfMemoryError __e) {
        System.out.flush();
        res.print(__i + " mle 0 \\"\\"\\n");
      } catch (StackOverflowError __e) {
        long __us = (System.nanoTime() - __st) / 1000;
        System.out.flush();
        res.print(__i + " err " + __us + " " + J.q(J.desc(__e)) + "\\n");
      } catch (Throwable __e) {
        long __us = (System.nanoTime() - __st) / 1000;
        System.out.flush();
        res.print(__i + " err " + __us + " " + J.q(J.desc(__e)) + "\\n");
      }
      res.flush();
    }
    System.out.flush();
    res.print("mem " + J.peakKb() + "\\n");
    res.flush();
  }
}
''';
  }
}

const _nodes = r'''
class ListNode {
    int val;
    ListNode next;
    ListNode() {}
    ListNode(int val) { this.val = val; }
    ListNode(int val, ListNode next) { this.val = val; this.next = next; }
}

class TreeNode {
    int val;
    TreeNode left;
    TreeNode right;
    TreeNode() {}
    TreeNode(int val) { this.val = val; }
    TreeNode(int val, TreeNode left, TreeNode right) { this.val = val; this.left = left; this.right = right; }
}
''';

const _runtime = r'''
import java.util.*;
import java.util.function.Function;

final class J {
  // ------------------------------------------------------------------ parse
  static Object parse(String s) { return new P(s).val(); }

  static final class P {
    final String s; int i;
    P(String s) { this.s = s; }
    void ws() { while (i < s.length() && s.charAt(i) <= ' ') i++; }
    Object val() {
      ws();
      char c = s.charAt(i);
      if (c == '[') {
        i++;
        ArrayList<Object> a = new ArrayList<>();
        ws();
        if (s.charAt(i) == ']') { i++; return a; }
        while (true) {
          a.add(val());
          ws();
          char d = s.charAt(i++);
          if (d == ']') return a;
        }
      }
      if (c == '"') return str();
      if (c == 't') { i += 4; return Boolean.TRUE; }
      if (c == 'f') { i += 5; return Boolean.FALSE; }
      if (c == 'n') { i += 4; return null; }
      int st = i; boolean fl = false;
      while (i < s.length()) {
        char d = s.charAt(i);
        if ((d >= '0' && d <= '9') || d == '-' || d == '+') i++;
        else if (d == '.' || d == 'e' || d == 'E') { fl = true; i++; }
        else break;
      }
      String num = s.substring(st, i);
      if (fl) return Double.parseDouble(num);
      return Long.parseLong(num);
    }
    String str() {
      i++;
      StringBuilder b = new StringBuilder();
      while (true) {
        char c = s.charAt(i++);
        if (c == '"') return b.toString();
        if (c == '\\') {
          char e = s.charAt(i++);
          switch (e) {
            case 'n': b.append('\n'); break;
            case 't': b.append('\t'); break;
            case 'r': b.append('\r'); break;
            case 'b': b.append('\b'); break;
            case 'f': b.append('\f'); break;
            case 'u': b.append((char) Integer.parseInt(s.substring(i, i + 4), 16)); i += 4; break;
            default: b.append(e);
          }
        } else b.append(c);
      }
    }
  }

  @SuppressWarnings("unchecked")
  static List<Object> L(Object v) { return (List<Object>) v; }

  static int p_int(Object v) { return ((Number) v).intValue(); }
  static long p_long(Object v) { return ((Number) v).longValue(); }
  static double p_dbl(Object v) { return ((Number) v).doubleValue(); }
  static boolean p_bool(Object v) { return (Boolean) v; }
  static char p_chr(Object v) { return ((String) v).charAt(0); }
  static String p_str(Object v) { return (String) v; }

  static int[] p_int1(Object v) { List<Object> l = L(v); int[] a = new int[l.size()]; for (int k = 0; k < a.length; k++) a[k] = p_int(l.get(k)); return a; }
  static long[] p_long1(Object v) { List<Object> l = L(v); long[] a = new long[l.size()]; for (int k = 0; k < a.length; k++) a[k] = p_long(l.get(k)); return a; }
  static double[] p_dbl1(Object v) { List<Object> l = L(v); double[] a = new double[l.size()]; for (int k = 0; k < a.length; k++) a[k] = p_dbl(l.get(k)); return a; }
  static boolean[] p_bool1(Object v) { List<Object> l = L(v); boolean[] a = new boolean[l.size()]; for (int k = 0; k < a.length; k++) a[k] = p_bool(l.get(k)); return a; }
  static char[] p_chr1(Object v) { List<Object> l = L(v); char[] a = new char[l.size()]; for (int k = 0; k < a.length; k++) a[k] = p_chr(l.get(k)); return a; }
  static String[] p_str1(Object v) { List<Object> l = L(v); String[] a = new String[l.size()]; for (int k = 0; k < a.length; k++) a[k] = p_str(l.get(k)); return a; }
  static ListNode[] p_ln1(Object v) { List<Object> l = L(v); ListNode[] a = new ListNode[l.size()]; for (int k = 0; k < a.length; k++) a[k] = p_ln(l.get(k)); return a; }
  static TreeNode[] p_tn1(Object v) { List<Object> l = L(v); TreeNode[] a = new TreeNode[l.size()]; for (int k = 0; k < a.length; k++) a[k] = p_tn(l.get(k)); return a; }

  static int[][] p_int2(Object v) { List<Object> l = L(v); int[][] a = new int[l.size()][]; for (int k = 0; k < a.length; k++) a[k] = p_int1(l.get(k)); return a; }
  static long[][] p_long2(Object v) { List<Object> l = L(v); long[][] a = new long[l.size()][]; for (int k = 0; k < a.length; k++) a[k] = p_long1(l.get(k)); return a; }
  static double[][] p_dbl2(Object v) { List<Object> l = L(v); double[][] a = new double[l.size()][]; for (int k = 0; k < a.length; k++) a[k] = p_dbl1(l.get(k)); return a; }
  static boolean[][] p_bool2(Object v) { List<Object> l = L(v); boolean[][] a = new boolean[l.size()][]; for (int k = 0; k < a.length; k++) a[k] = p_bool1(l.get(k)); return a; }
  static char[][] p_chr2(Object v) { List<Object> l = L(v); char[][] a = new char[l.size()][]; for (int k = 0; k < a.length; k++) a[k] = p_chr1(l.get(k)); return a; }
  static String[][] p_str2(Object v) { List<Object> l = L(v); String[][] a = new String[l.size()][]; for (int k = 0; k < a.length; k++) a[k] = p_str1(l.get(k)); return a; }

  static <T> List<T> pL1(Object v, Function<Object, T> f) { List<Object> l = L(v); ArrayList<T> r = new ArrayList<>(l.size()); for (Object o : l) r.add(f.apply(o)); return r; }
  static <T> List<List<T>> pL2(Object v, Function<Object, T> f) { List<Object> l = L(v); ArrayList<List<T>> r = new ArrayList<>(l.size()); for (Object o : l) r.add(pL1(o, f)); return r; }

  static ListNode p_ln(Object v) {
    ListNode d = new ListNode(0), t = d;
    for (Object o : L(v)) { t.next = new ListNode(p_int(o)); t = t.next; }
    return d.next;
  }

  static TreeNode p_tn(Object v) {
    List<Object> l = L(v);
    if (l.isEmpty() || l.get(0) == null) return null;
    TreeNode root = new TreeNode(p_int(l.get(0)));
    ArrayDeque<TreeNode> q = new ArrayDeque<>();
    q.add(root);
    int k = 1;
    while (k < l.size() && !q.isEmpty()) {
      TreeNode n = q.poll();
      Object a = l.get(k++);
      if (a != null) { n.left = new TreeNode(p_int(a)); q.add(n.left); }
      if (k < l.size()) {
        Object b = l.get(k++);
        if (b != null) { n.right = new TreeNode(p_int(b)); q.add(n.right); }
      }
    }
    return root;
  }

  // -------------------------------------------------------------- serialize
  static final int NODE_CAP = 2_000_000;

  static String ser(Object o, boolean nullAsEmpty) {
    if (o == null && nullAsEmpty) return "[]";
    StringBuilder b = new StringBuilder();
    w(b, o);
    return b.toString();
  }

  static void w(StringBuilder b, Object o) {
    if (o == null) { b.append("null"); return; }
    if (o instanceof Integer || o instanceof Long || o instanceof Short || o instanceof Byte) { b.append(o); return; }
    if (o instanceof Double || o instanceof Float) { wd(b, ((Number) o).doubleValue()); return; }
    if (o instanceof Boolean) { b.append(o); return; }
    if (o instanceof Character) { ws(b, String.valueOf(o)); return; }
    if (o instanceof String) { ws(b, (String) o); return; }
    if (o instanceof ListNode) { wln(b, (ListNode) o); return; }
    if (o instanceof TreeNode) { wtn(b, (TreeNode) o); return; }
    if (o instanceof int[]) { int[] a = (int[]) o; b.append('['); for (int k = 0; k < a.length; k++) { if (k > 0) b.append(','); b.append(a[k]); } b.append(']'); return; }
    if (o instanceof long[]) { long[] a = (long[]) o; b.append('['); for (int k = 0; k < a.length; k++) { if (k > 0) b.append(','); b.append(a[k]); } b.append(']'); return; }
    if (o instanceof double[]) { double[] a = (double[]) o; b.append('['); for (int k = 0; k < a.length; k++) { if (k > 0) b.append(','); wd(b, a[k]); } b.append(']'); return; }
    if (o instanceof boolean[]) { boolean[] a = (boolean[]) o; b.append('['); for (int k = 0; k < a.length; k++) { if (k > 0) b.append(','); b.append(a[k]); } b.append(']'); return; }
    if (o instanceof char[]) { char[] a = (char[]) o; b.append('['); for (int k = 0; k < a.length; k++) { if (k > 0) b.append(','); ws(b, String.valueOf(a[k])); } b.append(']'); return; }
    if (o instanceof Object[]) {
      Object[] a = (Object[]) o;
      boolean node = a instanceof ListNode[] || a instanceof TreeNode[];
      b.append('[');
      for (int k = 0; k < a.length; k++) { if (k > 0) b.append(','); if (a[k] == null && node) b.append("[]"); else w(b, a[k]); }
      b.append(']');
      return;
    }
    if (o instanceof Iterable) {
      b.append('[');
      boolean first = true;
      for (Object x : (Iterable<?>) o) { if (!first) b.append(','); first = false; w(b, x); }
      b.append(']');
      return;
    }
    ws(b, o.toString());
  }

  static void wd(StringBuilder b, double d) {
    if (Double.isNaN(d) || Double.isInfinite(d)) b.append("null"); else b.append(Double.toString(d));
  }

  static void wln(StringBuilder b, ListNode h) {
    b.append('[');
    int n = 0;
    for (ListNode p = h; p != null; p = p.next) {
      if (n > 0) b.append(',');
      if (++n > NODE_CAP) { b.append("\"<cycle?>\""); break; }
      b.append(p.val);
    }
    b.append(']');
  }

  static void wtn(StringBuilder b, TreeNode r) {
    if (r == null) { b.append("[]"); return; }
    ArrayList<String> out = new ArrayList<>();
    ArrayDeque<TreeNode> q = new ArrayDeque<>();
    ArrayList<TreeNode> order = new ArrayList<>();
    order.add(r);
    for (int k = 0; k < order.size(); k++) {
      TreeNode n = order.get(k);
      if (n == null) { out.add("null"); continue; }
      out.add(Integer.toString(n.val));
      if (order.size() > NODE_CAP) { out.add("\"<cycle?>\""); break; }
      order.add(n.left);
      order.add(n.right);
    }
    int end = out.size();
    while (end > 0 && out.get(end - 1).equals("null")) end--;
    b.append('[');
    for (int k = 0; k < end; k++) { if (k > 0) b.append(','); b.append(out.get(k)); }
    b.append(']');
  }

  static void ws(StringBuilder b, String s) {
    b.append('"');
    for (int k = 0; k < s.length(); k++) {
      char c = s.charAt(k);
      switch (c) {
        case '"': b.append("\\\""); break;
        case '\\': b.append("\\\\"); break;
        case '\n': b.append("\\n"); break;
        case '\r': b.append("\\r"); break;
        case '\t': b.append("\\t"); break;
        default:
          if (c < 0x20) b.append(String.format("\\u%04x", (int) c)); else b.append(c);
      }
    }
    b.append('"');
  }

  static String q(String s) { StringBuilder b = new StringBuilder(); ws(b, s); return b.toString(); }

  static String desc(Throwable e) {
    StringBuilder b = new StringBuilder(e.toString());
    int n = 0;
    for (StackTraceElement s : e.getStackTrace()) {
      if ("Solution.java".equals(s.getFileName())) {
        b.append("\n    at ").append(s.getClassName()).append('.').append(s.getMethodName())
         .append(" (Solution.java:").append(s.getLineNumber()).append(')');
        if (++n >= 8) break;
      }
    }
    return b.toString();
  }

  static long peakKb() {
    try {
      for (String line : java.nio.file.Files.readAllLines(java.nio.file.Paths.get("/proc/self/status"))) {
        if (line.startsWith("VmHWM:")) return Long.parseLong(line.replaceAll("[^0-9]", ""));
      }
    } catch (Exception e) { }
    return -1;
  }
}
''';
