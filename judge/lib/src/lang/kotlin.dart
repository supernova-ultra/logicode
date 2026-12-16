import '../config.dart';
import '../types.dart';
import 'java.dart' show usedNodes;
import 'language.dart';

const _scalar = {
  Base.int_: 'Int',
  Base.long_: 'Long',
  Base.double_: 'Double',
  Base.bool_: 'Boolean',
  Base.char_: 'Char',
  Base.string: 'String',
  Base.listNode: 'ListNode?',
  Base.treeNode: 'TreeNode?',
};

const _primArray = {
  Base.int_: 'IntArray',
  Base.long_: 'LongArray',
  Base.double_: 'DoubleArray',
  Base.bool_: 'BooleanArray',
  Base.char_: 'CharArray',
};

String kotlinType(TypeRef t) {
  if (t.isVoid) return 'Unit';
  if (t.isList) {
    var s = _scalar[t.base]!;
    for (var i = 0; i < t.dims; i++) {
      s = 'List<$s>';
    }
    return s;
  }
  if (t.dims == 0) return _scalar[t.base]!;
  final one = _primArray[t.base] ?? 'Array<${_scalar[t.base]}>';
  return t.dims == 1 ? one : 'Array<$one>';
}

String _parseExpr(TypeRef t, String e) {
  final k = baseKey[t.base]!;
  if (t.dims == 0) return 'J.p_$k($e)';
  if (t.isList) return t.dims == 1 ? 'J.pL1($e, J::p_$k)' : 'J.pL2($e, J::p_$k)';
  return 'J.p_$k${t.dims}($e)';
}

const _nodeDoc = {
  Base.listNode: '''/**
 * Example:
 * var li = ListNode(5)
 * var v = li.`val`
 * Definition for singly-linked list.
 * class ListNode(var `val`: Int) {
 *     var next: ListNode? = null
 * }
 */
''',
  Base.treeNode: '''/**
 * Example:
 * var ti = TreeNode(5)
 * var v = ti.`val`
 * Definition for a binary tree node.
 * class TreeNode(var `val`: Int) {
 *     var left: TreeNode? = null
 *     var right: TreeNode? = null
 * }
 */
''',
};

class KotlinLanguage extends Language {
  const KotlinLanguage();

  @override
  String get id => 'kotlin';
  @override
  String get displayName => 'Kotlin';
  @override
  String get userFile => 'Solution.kt';
  @override
  double get timeFactor => 2;
  @override
  int get startupMs => 800;

  /// Same-line auto-imports (as in Java), so line numbers in errors stay right.
  static const prelude = 'import java.util.*; import kotlin.math.*; import kotlin.collections.ArrayDeque; ';

  @override
  Map<String, String> sources(Signature sig, String userCode) => {
        'Solution.kt': prelude + userCode,
        'Nodes.kt': _nodes,
        'J.kt': _runtime,
        'Main.kt': _main(sig),
      };

  @override
  List<String> compileCmd(JudgeConfig cfg) => [
        cfg.kotlinc,
        '-Djava.home=${cfg.javaHome}',
        '-Dkotlin.home=${cfg.kotlinHome}',
        '-nowarn',
        '-jvm-target',
        '21',
        '-d',
        'out',
        'Solution.kt',
        'Nodes.kt',
        'J.kt',
        'Main.kt',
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
        'out:${cfg.kotlinStdlib}',
        'MainKt',
      ];

  @override
  int? addressSpaceLimit(int memoryMb) => null;

  @override
  String starter(Signature sig) {
    final b = StringBuffer();
    for (final n in usedNodes(sig)) {
      b.write(_nodeDoc[n]);
    }
    final params = sig.params.map((p) => '${p.name}: ${kotlinType(p.type)}').join(', ');
    final ret = sig.returns.isVoid ? '' : ': ${kotlinType(sig.returns)}';
    b.writeln('class Solution {');
    b.writeln('    fun ${sig.name}($params)$ret {');
    b.writeln('        ');
    b.writeln('    }');
    b.writeln('}');
    return b.toString();
  }

  String _main(Signature sig) {
    final b = StringBuffer();
    final n = sig.params.length;
    for (var i = 0; i < n; i++) {
      b.writeln('        val __l$i = inp.readLine()');
    }
    for (var i = 0; i < n; i++) {
      final t = sig.params[i].type;
      b.writeln('        val __a$i: ${kotlinType(t)} = ${_parseExpr(t, 'J.parse(__l$i)')}');
    }
    final args = List.generate(n, (i) => '__a$i').join(', ');
    final call = 'Solution().${sig.name}($args)';
    final rt = sig.resultType;
    final nullAsEmpty = isNode(rt.base) && rt.dims == 0;
    final String invoke;
    final String result;
    if (sig.returns.isVoid) {
      invoke = call;
      result = '__a${sig.outputParam}';
    } else {
      invoke = 'val __r = $call';
      result = '__r';
    }
    return '''
import java.io.*

fun main() {
    val t = Thread(null, { lcGuard() }, "lc", 1L shl 29)
    t.start()
    t.join()
    System.out.flush()
    kotlin.system.exitProcess(0)
}

fun lcGuard() {
    try {
        lcRun()
    } catch (e: Throwable) {
        System.err.println("harness: " + e)
        kotlin.system.exitProcess(3)
    }
}

fun lcRun() {
    val inp = BufferedReader(InputStreamReader(FileInputStream("input.txt"), Charsets.UTF_8), 1 shl 16)
    val res = PrintStream(FileOutputStream("result.txt"), false, "UTF-8")
    val mk = "\\n@@" + System.getenv("LC_NONCE") + " B "
    val total = inp.readLine().trim().toInt()
    for (__i in 0 until total) {
${b.toString().trimRight()}
        System.out.print(mk + __i + "\\n")
        val __st = System.nanoTime()
        try {
            $invoke
            val __us = (System.nanoTime() - __st) / 1000
            System.out.flush()
            res.print(__i.toString() + " ok " + __us + " " + J.ser($result, $nullAsEmpty) + "\\n")
        } catch (__e: OutOfMemoryError) {
            System.out.flush()
            res.print(__i.toString() + " mle 0 \\"\\"\\n")
        } catch (__e: Throwable) {
            val __us = (System.nanoTime() - __st) / 1000
            System.out.flush()
            res.print(__i.toString() + " err " + __us + " " + J.q(J.desc(__e)) + "\\n")
        }
        res.flush()
    }
    System.out.flush()
    res.print("mem " + J.peakKb() + "\\n")
    res.flush()
}
''';
  }
}

const _nodes = r'''
class ListNode(var `val`: Int) {
    var next: ListNode? = null
}

class TreeNode(var `val`: Int) {
    var left: TreeNode? = null
    var right: TreeNode? = null
}

// `ArrayDeque` in solutions is Kotlin's own class (its last() is O(1); java.util's
// is not, which made idiomatic stacks O(n²)). These give it the java.util.ArrayDeque
// method names too, with the same meaning, so Java-style code keeps working.
// poll/peek return T like Java's platform type: usable directly, null when empty.
@Suppress("UNCHECKED_CAST") fun <T> ArrayDeque<T>.poll(): T = removeFirstOrNull() as T
@Suppress("UNCHECKED_CAST") fun <T> ArrayDeque<T>.pollFirst(): T = removeFirstOrNull() as T
@Suppress("UNCHECKED_CAST") fun <T> ArrayDeque<T>.pollLast(): T = removeLastOrNull() as T
@Suppress("UNCHECKED_CAST") fun <T> ArrayDeque<T>.peek(): T = firstOrNull() as T
@Suppress("UNCHECKED_CAST") fun <T> ArrayDeque<T>.peekFirst(): T = firstOrNull() as T
@Suppress("UNCHECKED_CAST") fun <T> ArrayDeque<T>.peekLast(): T = lastOrNull() as T
fun <T> ArrayDeque<T>.element(): T = first()
fun <T> ArrayDeque<T>.getFirst(): T = first()
fun <T> ArrayDeque<T>.getLast(): T = last()
fun <T> ArrayDeque<T>.push(e: T) = addFirst(e)
fun <T> ArrayDeque<T>.pop(): T = removeFirst()
fun <T> ArrayDeque<T>.offer(e: T): Boolean { addLast(e); return true }
fun <T> ArrayDeque<T>.offerFirst(e: T): Boolean { addFirst(e); return true }
fun <T> ArrayDeque<T>.offerLast(e: T): Boolean { addLast(e); return true }
''';

const _runtime = r'''
object J {
    // ---------------------------------------------------------------- parse
    fun parse(s: String): Any? = P(s).value()

    class P(val s: String) {
        var i = 0
        fun ws() { while (i < s.length && s[i] <= ' ') i++ }
        fun value(): Any? {
            ws()
            val c = s[i]
            if (c == '[') {
                i++
                val a = ArrayList<Any?>()
                ws()
                if (s[i] == ']') { i++; return a }
                while (true) {
                    a.add(value())
                    ws()
                    val d = s[i++]
                    if (d == ']') return a
                }
            }
            if (c == '"') return str()
            if (c == 't') { i += 4; return true }
            if (c == 'f') { i += 5; return false }
            if (c == 'n') { i += 4; return null }
            val st = i
            var fl = false
            while (i < s.length) {
                val d = s[i]
                if ((d in '0'..'9') || d == '-' || d == '+') i++
                else if (d == '.' || d == 'e' || d == 'E') { fl = true; i++ }
                else break
            }
            val num = s.substring(st, i)
            return if (fl) num.toDouble() else num.toLong()
        }
        fun str(): String {
            i++
            val b = StringBuilder()
            while (true) {
                val c = s[i++]
                if (c == '"') return b.toString()
                if (c == '\\') {
                    val e = s[i++]
                    when (e) {
                        'n' -> b.append('\n')
                        't' -> b.append('\t')
                        'r' -> b.append('\r')
                        'b' -> b.append('\b')
                        'f' -> b.append('\u000C')
                        'u' -> { b.append(s.substring(i, i + 4).toInt(16).toChar()); i += 4 }
                        else -> b.append(e)
                    }
                } else b.append(c)
            }
        }
    }

    @Suppress("UNCHECKED_CAST")
    fun L(v: Any?): List<Any?> = v as List<Any?>

    fun p_int(v: Any?): Int = (v as Number).toInt()
    fun p_long(v: Any?): Long = (v as Number).toLong()
    fun p_dbl(v: Any?): Double = (v as Number).toDouble()
    fun p_bool(v: Any?): Boolean = v as Boolean
    fun p_chr(v: Any?): Char = (v as String)[0]
    fun p_str(v: Any?): String = v as String

    fun p_int1(v: Any?): IntArray { val l = L(v); return IntArray(l.size) { p_int(l[it]) } }
    fun p_long1(v: Any?): LongArray { val l = L(v); return LongArray(l.size) { p_long(l[it]) } }
    fun p_dbl1(v: Any?): DoubleArray { val l = L(v); return DoubleArray(l.size) { p_dbl(l[it]) } }
    fun p_bool1(v: Any?): BooleanArray { val l = L(v); return BooleanArray(l.size) { p_bool(l[it]) } }
    fun p_chr1(v: Any?): CharArray { val l = L(v); return CharArray(l.size) { p_chr(l[it]) } }
    fun p_str1(v: Any?): Array<String> { val l = L(v); return Array(l.size) { p_str(l[it]) } }
    fun p_ln1(v: Any?): Array<ListNode?> { val l = L(v); return Array(l.size) { p_ln(l[it]) } }
    fun p_tn1(v: Any?): Array<TreeNode?> { val l = L(v); return Array(l.size) { p_tn(l[it]) } }

    fun p_int2(v: Any?): Array<IntArray> { val l = L(v); return Array(l.size) { p_int1(l[it]) } }
    fun p_long2(v: Any?): Array<LongArray> { val l = L(v); return Array(l.size) { p_long1(l[it]) } }
    fun p_dbl2(v: Any?): Array<DoubleArray> { val l = L(v); return Array(l.size) { p_dbl1(l[it]) } }
    fun p_bool2(v: Any?): Array<BooleanArray> { val l = L(v); return Array(l.size) { p_bool1(l[it]) } }
    fun p_chr2(v: Any?): Array<CharArray> { val l = L(v); return Array(l.size) { p_chr1(l[it]) } }
    fun p_str2(v: Any?): Array<Array<String>> { val l = L(v); return Array(l.size) { p_str1(l[it]) } }

    fun <T> pL1(v: Any?, f: (Any?) -> T): List<T> = L(v).map(f)
    fun <T> pL2(v: Any?, f: (Any?) -> T): List<List<T>> = L(v).map { pL1(it, f) }

    fun p_ln(v: Any?): ListNode? {
        val d = ListNode(0)
        var t = d
        for (o in L(v)) { val n = ListNode(p_int(o)); t.next = n; t = n }
        return d.next
    }

    fun p_tn(v: Any?): TreeNode? {
        val l = L(v)
        if (l.isEmpty() || l[0] == null) return null
        val root = TreeNode(p_int(l[0]))
        val q = ArrayDeque<TreeNode>()
        q.addLast(root)
        var k = 1
        while (k < l.size && q.isNotEmpty()) {
            val n = q.removeFirst()
            val a = l[k++]
            if (a != null) { val c = TreeNode(p_int(a)); n.left = c; q.addLast(c) }
            if (k < l.size) {
                val b = l[k++]
                if (b != null) { val c = TreeNode(p_int(b)); n.right = c; q.addLast(c) }
            }
        }
        return root
    }

    // ------------------------------------------------------------ serialize
    const val NODE_CAP = 2_000_000

    fun ser(o: Any?, nullAsEmpty: Boolean): String {
        if (o == null && nullAsEmpty) return "[]"
        val b = StringBuilder()
        w(b, o)
        return b.toString()
    }

    fun w(b: StringBuilder, o: Any?) {
        when (o) {
            null -> b.append("null")
            is Int, is Long, is Short, is Byte -> b.append(o)
            is Double -> wd(b, o)
            is Float -> wd(b, o.toDouble())
            is Boolean -> b.append(o)
            is Char -> ws(b, o.toString())
            is String -> ws(b, o)
            is ListNode -> wln(b, o)
            is TreeNode -> wtn(b, o)
            is IntArray -> { b.append('['); o.forEachIndexed { k, x -> if (k > 0) b.append(','); b.append(x) }; b.append(']') }
            is LongArray -> { b.append('['); o.forEachIndexed { k, x -> if (k > 0) b.append(','); b.append(x) }; b.append(']') }
            is DoubleArray -> { b.append('['); o.forEachIndexed { k, x -> if (k > 0) b.append(','); wd(b, x) }; b.append(']') }
            is BooleanArray -> { b.append('['); o.forEachIndexed { k, x -> if (k > 0) b.append(','); b.append(x) }; b.append(']') }
            is CharArray -> { b.append('['); o.forEachIndexed { k, x -> if (k > 0) b.append(','); ws(b, x.toString()) }; b.append(']') }
            is Array<*> -> {
                val node = o.isArrayOf<ListNode>() || o.isArrayOf<TreeNode>()
                b.append('[')
                o.forEachIndexed { k, x -> if (k > 0) b.append(','); if (x == null && node) b.append("[]") else w(b, x) }
                b.append(']')
            }
            is Iterable<*> -> {
                b.append('[')
                var first = true
                for (x in o) { if (!first) b.append(','); first = false; w(b, x) }
                b.append(']')
            }
            else -> ws(b, o.toString())
        }
    }

    fun wd(b: StringBuilder, d: Double) {
        if (d.isNaN() || d.isInfinite()) b.append("null") else b.append(d.toString())
    }

    fun wln(b: StringBuilder, h: ListNode?) {
        b.append('[')
        var n = 0
        var p = h
        while (p != null) {
            if (n > 0) b.append(',')
            if (++n > NODE_CAP) { b.append("\"<cycle?>\""); break }
            b.append(p.`val`)
            p = p.next
        }
        b.append(']')
    }

    fun wtn(b: StringBuilder, r: TreeNode?) {
        if (r == null) { b.append("[]"); return }
        val out = ArrayList<String>()
        val order = ArrayList<TreeNode?>()
        order.add(r)
        var k = 0
        while (k < order.size) {
            val n = order[k++]
            if (n == null) { out.add("null"); continue }
            out.add(n.`val`.toString())
            if (order.size > NODE_CAP) { out.add("\"<cycle?>\""); break }
            order.add(n.left)
            order.add(n.right)
        }
        var end = out.size
        while (end > 0 && out[end - 1] == "null") end--
        b.append('[')
        for (j in 0 until end) { if (j > 0) b.append(','); b.append(out[j]) }
        b.append(']')
    }

    fun ws(b: StringBuilder, s: String) {
        b.append('"')
        for (c in s) {
            when (c) {
                '"' -> b.append("\\\"")
                '\\' -> b.append("\\\\")
                '\n' -> b.append("\\n")
                '\r' -> b.append("\\r")
                '\t' -> b.append("\\t")
                else -> if (c.code < 0x20) b.append(String.format("\\u%04x", c.code)) else b.append(c)
            }
        }
        b.append('"')
    }

    fun q(s: String): String { val b = StringBuilder(); ws(b, s); return b.toString() }

    fun desc(e: Throwable): String {
        val b = StringBuilder(e.toString())
        var n = 0
        for (s in e.stackTrace) {
            if (s.fileName == "Solution.kt") {
                b.append("\n    at ").append(s.className).append('.').append(s.methodName)
                    .append(" (Solution.kt:").append(s.lineNumber).append(')')
                if (++n >= 8) break
            }
        }
        return b.toString()
    }

    fun peakKb(): Long {
        try {
            for (line in java.io.File("/proc/self/status").readLines()) {
                if (line.startsWith("VmHWM:")) return line.filter { it.isDigit() }.toLong()
            }
        } catch (e: Exception) { }
        return -1
    }
}
''';
