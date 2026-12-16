import '../config.dart';
import '../types.dart';
import 'language.dart';

const _scalar = {
  Base.int_: 'int',
  Base.long_: 'int',
  Base.double_: 'float',
  Base.bool_: 'bool',
  Base.char_: 'str',
  Base.string: 'str',
  Base.listNode: 'Optional[ListNode]',
  Base.treeNode: 'Optional[TreeNode]',
};

String pythonType(TypeRef t) {
  if (t.isVoid) return 'None';
  var s = _scalar[t.base]!;
  for (var i = 0; i < t.dims; i++) {
    s = 'List[$s]';
  }
  return s;
}

/// Conversion kind understood by the harness: nodes need building/flattening,
/// everything else is plain JSON.
String _kind(TypeRef t) {
  if (!isNode(t.base)) return 'json';
  final k = t.base == Base.listNode ? 'ln' : 'tn';
  return t.dims == 0 ? k : '${k}1';
}

const _nodeDoc = {
  Base.listNode: '''# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
''',
  Base.treeNode: '''# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
''',
};

class PythonLanguage extends Language {
  const PythonLanguage();

  @override
  String get id => 'python';
  @override
  String get displayName => 'Python';
  @override
  String get userFile => 'solution.py';
  @override
  double get timeFactor => 5;
  @override
  int get startupMs => 150;

  @override
  Map<String, String> sources(Signature sig, String userCode) => {
        'solution.py': userCode,
        'main.py': _main(sig),
        'check.py': _check,
      };

  /// Python has no compile step; this only reports syntax errors early so they
  /// show up as "compile error" like in the compiled languages.
  @override
  List<String> compileCmd(JudgeConfig cfg) => [cfg.python, '-I', '-B', 'check.py'];

  @override
  List<String> runCmd(JudgeConfig cfg, {required int memoryMb}) => [cfg.python, '-I', '-B', 'main.py'];

  @override
  int? addressSpaceLimit(int memoryMb) => (memoryMb + 320) * 1024 * 1024;

  @override
  String starter(Signature sig) {
    final b = StringBuffer();
    for (final n in {
      for (final t in [...sig.params.map((p) => p.type), if (!sig.returns.isVoid) sig.returns])
        if (isNode(t.base)) t.base,
    }) {
      b.write(_nodeDoc[n]);
    }
    final params = ['self', ...sig.params.map((p) => '${p.name}: ${pythonType(p.type)}')].join(', ');
    b.writeln('class Solution:');
    b.writeln('    def ${sig.name}($params) -> ${pythonType(sig.returns)}:');
    if (sig.returns.isVoid) {
      b.writeln('        """');
      b.writeln('        Do not return anything, modify ${sig.params[sig.outputParam!].name} in-place instead.');
      b.writeln('        """');
    }
    b.writeln('        pass');
    return b.toString();
  }

  String _main(Signature sig) {
    final n = sig.params.length;
    final kinds = sig.params.map((p) => "'${_kind(p.type)}'").join(', ');
    final result = sig.returns.isVoid ? 'args[${sig.outputParam}]' : 'r';
    return '''
$_runtime
PARAM_KINDS = [$kinds]
RESULT_KIND = '${_kind(sig.resultType)}'
NPARAMS = $n
FN_NAME = '${sig.name}'

def _run():
    ns = _load()
    if ns is None:
        return
    cls = ns.get('Solution')
    with open('result.txt', 'w', encoding='utf-8') as res:
        if cls is None:
            res.write('fatal ' + json.dumps('Solution class not found') + '\\n')
            return
        with open('input.txt', encoding='utf-8') as f:
            total = int(f.readline())
            for i in range(total):
                lines = [f.readline() for _ in range(NPARAMS)]
                args = [_conv(json.loads(l), k) for l, k in zip(lines, PARAM_KINDS)]
                sys.stdout.write(MARK + str(i) + '\\n')
                st = time.perf_counter_ns()
                try:
                    fn = getattr(cls(), FN_NAME)
                    r = fn(*args)
                    us = (time.perf_counter_ns() - st) // 1000
                    sys.stdout.flush()
                    res.write(f'{i} ok {us} {_dump(_ser($result, RESULT_KIND))}\\n')
                except MemoryError:
                    sys.stdout.flush()
                    res.write(f'{i} mle 0 ""\\n')
                except BaseException as e:
                    us = (time.perf_counter_ns() - st) // 1000
                    sys.stdout.flush()
                    res.write(f'{i} err {us} {json.dumps(_desc(e))}\\n')
                res.flush()
                # Free this test's data before the next one, outside the timing. Recursive helpers
                # that close over a memo form reference cycles, which only the cycle collector
                # frees; without this, memory from earlier tests piles up into a false MLE.
                args = fn = r = None
                gc.collect()
        sys.stdout.flush()
        res.write(f'mem {resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}\\n')

threading.stack_size(256 * 1024 * 1024)
_t = threading.Thread(target=_run)
_t.start()
_t.join()
sys.stdout.flush()
os._exit(0)
''';
  }
}

const _check = r'''
import sys
try:
    with open('solution.py', encoding='utf-8') as f:
        src = f.read()
    compile(src, 'solution.py', 'exec')
except SyntaxError as e:
    line = (e.text or '').rstrip('\n')
    msg = f'  File "solution.py", line {e.lineno}\n'
    if line:
        msg += '    ' + line.strip() + '\n'
        if e.offset:
            indent = len(line) - len(line.lstrip())
            msg += '    ' + ' ' * max(0, e.offset - 1 - indent) + '^\n'
    msg += f'{type(e).__name__}: {e.msg}'
    print(msg, file=sys.stderr)
    sys.exit(1)
''';

const _runtime = r'''
import sys, os, json, time, threading, traceback, resource, gc
sys.setrecursionlimit(1 << 20)
try:
    sys.set_int_max_str_digits(0)
except AttributeError:
    pass

MARK = '\n@@' + os.environ.get('LC_NONCE', '') + ' B '

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

PRELUDE = """
from typing import *
import collections, heapq, math, bisect, itertools, functools, string, re, operator, random, sys
from collections import *
from heapq import *
from bisect import *
from functools import *
from itertools import *
from math import inf, gcd, comb, perm, isqrt, sqrt, ceil, floor, log, log2, log10, factorial, lcm
"""

def _load():
    ns = {'__name__': 'solution', 'ListNode': ListNode, 'TreeNode': TreeNode}
    exec(PRELUDE, ns)
    try:
        with open('solution.py', encoding='utf-8') as f:
            src = f.read()
        exec(compile(src, 'solution.py', 'exec'), ns)
    except BaseException as e:
        with open('result.txt', 'w', encoding='utf-8') as res:
            res.write('fatal ' + json.dumps(_desc(e)) + '\n')
        return None
    return ns

def _p_ln(v):
    d = ListNode(0)
    t = d
    for x in v:
        t.next = ListNode(x)
        t = t.next
    return d.next

def _p_tn(v):
    if not v or v[0] is None:
        return None
    root = TreeNode(v[0])
    q = collections.deque([root])
    k = 1
    while k < len(v) and q:
        n = q.popleft()
        a = v[k]; k += 1
        if a is not None:
            n.left = TreeNode(a); q.append(n.left)
        if k < len(v):
            b = v[k]; k += 1
            if b is not None:
                n.right = TreeNode(b); q.append(n.right)
    return root

import collections

def _conv(v, kind):
    if kind == 'json':
        return v
    if kind == 'ln':
        return _p_ln(v)
    if kind == 'tn':
        return _p_tn(v)
    if kind == 'ln1':
        return [_p_ln(x) for x in v]
    if kind == 'tn1':
        return [_p_tn(x) for x in v]
    return v

NODE_CAP = 2000000

def _s_ln(h):
    out = []
    while h is not None:
        out.append(h.val)
        if len(out) > NODE_CAP:
            out.append('<cycle?>')
            break
        h = h.next
    return out

def _s_tn(r):
    if r is None:
        return []
    out = []
    order = [r]
    k = 0
    while k < len(order):
        n = order[k]; k += 1
        if n is None:
            out.append(None)
            continue
        out.append(n.val)
        if len(order) > NODE_CAP:
            out.append('<cycle?>')
            break
        order.append(n.left)
        order.append(n.right)
    while out and out[-1] is None:
        out.pop()
    return out

def _plain(o):
    if o is None or isinstance(o, (bool, int, str)):
        return o
    if isinstance(o, float):
        return o if o == o and o not in (float('inf'), float('-inf')) else None
    if isinstance(o, ListNode):
        return _s_ln(o)
    if isinstance(o, TreeNode):
        return _s_tn(o)
    if isinstance(o, dict):
        return {str(k): _plain(v) for k, v in o.items()}
    if isinstance(o, (list, tuple, set, frozenset, collections.deque)) or hasattr(o, '__iter__'):
        return [_plain(x) for x in o]
    try:
        import numbers
        if isinstance(o, numbers.Integral):
            return int(o)
        if isinstance(o, numbers.Real):
            return float(o)
    except Exception:
        pass
    return str(o)

def _ser(o, kind):
    if kind in ('ln', 'tn') and o is None:
        return []
    if kind in ('ln1', 'tn1') and o is not None:
        return [[] if x is None else _plain(x) for x in o]
    return _plain(o)

def _dump(v):
    return json.dumps(v, ensure_ascii=False, separators=(',', ':'))

def _desc(e):
    if isinstance(e, SyntaxError):
        return f'{type(e).__name__}: {e.msg} (solution.py, line {e.lineno})'
    frames = [f for f in traceback.extract_tb(e.__traceback__) if f.filename == 'solution.py']
    lines = [f'{type(e).__name__}: {e}']
    if isinstance(e, RecursionError):
        frames = frames[-3:]
    for f in frames[-8:]:
        lines.append(f'    line {f.lineno}, in {f.name}' + (f'\n      {f.line.strip()}' if f.line else ''))
    return '\n'.join(lines)
''';
