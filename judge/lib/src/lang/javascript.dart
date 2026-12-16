import '../config.dart';
import '../types.dart';
import 'language.dart';

const _scalar = {
  Base.int_: 'number',
  Base.long_: 'number',
  Base.double_: 'number',
  Base.bool_: 'boolean',
  Base.char_: 'character',
  Base.string: 'string',
  Base.listNode: 'ListNode',
  Base.treeNode: 'TreeNode',
};

String jsType(TypeRef t) {
  if (t.isVoid) return 'void';
  return _scalar[t.base]! + '[]' * t.dims;
}

String _kind(TypeRef t) {
  if (!isNode(t.base)) return 'json';
  final k = t.base == Base.listNode ? 'ln' : 'tn';
  return t.dims == 0 ? k : '${k}1';
}

const _nodeDoc = {
  Base.listNode: '''/**
 * Definition for singly-linked list.
 * function ListNode(val, next) {
 *     this.val = (val===undefined ? 0 : val)
 *     this.next = (next===undefined ? null : next)
 * }
 */
''',
  Base.treeNode: '''/**
 * Definition for a binary tree node.
 * function TreeNode(val, left, right) {
 *     this.val = (val===undefined ? 0 : val)
 *     this.left = (left===undefined ? null : left)
 *     this.right = (right===undefined ? null : right)
 * }
 */
''',
};

class JavaScriptLanguage extends Language {
  const JavaScriptLanguage();

  @override
  String get id => 'javascript';
  @override
  String get displayName => 'JavaScript';
  @override
  String get userFile => 'solution.js';
  @override
  double get timeFactor => 2;
  @override
  int get startupMs => 150;

  @override
  Map<String, String> sources(Signature sig, String userCode) => {
        'solution.js': userCode,
        'main.js': _main(sig),
      };

  @override
  List<String> compileCmd(JudgeConfig cfg) => [cfg.node, '--check', 'solution.js'];

  @override
  List<String> runCmd(JudgeConfig cfg, {required int memoryMb}) => [
        cfg.node,
        '--stack-size=262144',
        '--max-old-space-size=$memoryMb',
        '--max-semi-space-size=16',
        'main.js',
      ];

  @override
  int? addressSpaceLimit(int memoryMb) => null;

  @override
  String starter(Signature sig) {
    final b = StringBuffer();
    for (final n in {
      for (final t in [...sig.params.map((p) => p.type), if (!sig.returns.isVoid) sig.returns])
        if (isNode(t.base)) t.base,
    }) {
      b.write(_nodeDoc[n]);
    }
    b.writeln('/**');
    for (final p in sig.params) {
      b.writeln(' * @param {${jsType(p.type)}} ${p.name}');
    }
    if (sig.returns.isVoid) {
      b.writeln(' * @return {void} Do not return anything, modify ${sig.params[sig.outputParam!].name} in-place instead.');
    } else {
      b.writeln(' * @return {${jsType(sig.returns)}}');
    }
    b.writeln(' */');
    b.writeln('var ${sig.name} = function(${sig.params.map((p) => p.name).join(', ')}) {');
    b.writeln('    ');
    b.writeln('};');
    return b.toString();
  }

  String _main(Signature sig) {
    final kinds = sig.params.map((p) => "'${_kind(p.type)}'").join(', ');
    final result = sig.returns.isVoid ? 'args[${sig.outputParam}]' : 'r';
    return '''
$_runtime
const PARAM_KINDS = [$kinds];
const RESULT_KIND = '${_kind(sig.resultType)}';
const FN_NAME = '${sig.name}';

(function run() {
  const res = fs.openSync('result.txt', 'w');
  let entry;
  try {
    const src = fs.readFileSync('solution.js', 'utf8');
    vm.runInThisContext(src + '\\n;globalThis.__lc_entry = (typeof ' + FN_NAME + ' !== "undefined") ? ' + FN_NAME + ' : undefined;', { filename: 'solution.js' });
    entry = globalThis.__lc_entry;
  } catch (e) {
    fs.writeSync(res, 'fatal ' + JSON.stringify(desc(e)) + '\\n');
    return;
  }
  if (typeof entry !== 'function') {
    fs.writeSync(res, 'fatal ' + JSON.stringify('Function ' + FN_NAME + ' is not defined') + '\\n');
    return;
  }
  const lines = fs.readFileSync('input.txt', 'utf8').split('\\n');
  const total = parseInt(lines[0], 10);
  let li = 1;
  for (let i = 0; i < total; i++) {
    const args = PARAM_KINDS.map((k) => conv(JSON.parse(lines[li++]), k));
    process.stdout.write(MARK + i + '\\n');
    const st = process.hrtime.bigint();
    try {
      const r = entry(...args);
      const us = Number((process.hrtime.bigint() - st) / 1000n);
      fs.writeSync(res, i + ' ok ' + us + ' ' + ser($result, RESULT_KIND) + '\\n');
    } catch (e) {
      const us = Number((process.hrtime.bigint() - st) / 1000n);
      fs.writeSync(res, i + ' err ' + us + ' ' + JSON.stringify(desc(e)) + '\\n');
    }
  }
  fs.writeSync(res, 'mem ' + process.resourceUsage().maxRSS + '\\n');
  fs.closeSync(res);
})();
''';
  }
}

const _runtime = r'''
'use strict';
const fs = require('fs');
const vm = require('vm');

const MARK = '\n@@' + (process.env.LC_NONCE || '') + ' B ';

function ListNode(val, next) {
  this.val = (val === undefined ? 0 : val);
  this.next = (next === undefined ? null : next);
}
function TreeNode(val, left, right) {
  this.val = (val === undefined ? 0 : val);
  this.left = (left === undefined ? null : left);
  this.right = (right === undefined ? null : right);
}

/** Binary heap. new PriorityQueue((a, b) => a - b) gives a min-heap. */
class PriorityQueue {
  constructor(compare) { this._c = compare || ((a, b) => (a < b ? -1 : a > b ? 1 : 0)); this._h = []; }
  size() { return this._h.length; }
  isEmpty() { return this._h.length === 0; }
  front() { return this._h.length ? this._h[0] : null; }
  peek() { return this.front(); }
  enqueue(x) { return this.push(x); }
  dequeue() { return this.pop(); }
  push(x) {
    const h = this._h; h.push(x);
    let i = h.length - 1;
    while (i > 0) { const p = (i - 1) >> 1; if (this._c(h[i], h[p]) >= 0) break; [h[i], h[p]] = [h[p], h[i]]; i = p; }
    return this;
  }
  pop() {
    const h = this._h;
    if (!h.length) return null;
    const top = h[0], last = h.pop();
    if (h.length) {
      h[0] = last;
      let i = 0;
      for (;;) {
        const l = 2 * i + 1, r = l + 1;
        let m = i;
        if (l < h.length && this._c(h[l], h[m]) < 0) m = l;
        if (r < h.length && this._c(h[r], h[m]) < 0) m = r;
        if (m === i) break;
        [h[i], h[m]] = [h[m], h[i]]; i = m;
      }
    }
    return top;
  }
  toArray() { return [...this._h].sort(this._c); }
}
class MinPriorityQueue extends PriorityQueue {
  constructor(getPriority) { const g = getPriority || ((x) => x); super((a, b) => g(a) - g(b)); }
}
class MaxPriorityQueue extends PriorityQueue {
  constructor(getPriority) { const g = getPriority || ((x) => x); super((a, b) => g(b) - g(a)); }
}

globalThis.ListNode = ListNode;
globalThis.TreeNode = TreeNode;
globalThis.PriorityQueue = PriorityQueue;
globalThis.MinPriorityQueue = MinPriorityQueue;
globalThis.MaxPriorityQueue = MaxPriorityQueue;

function pLn(v) { const d = new ListNode(0); let t = d; for (const x of v) { t.next = new ListNode(x); t = t.next; } return d.next; }
function pTn(v) {
  if (!v.length || v[0] === null) return null;
  const root = new TreeNode(v[0]);
  const q = [root]; let qi = 0, k = 1;
  while (k < v.length && qi < q.length) {
    const n = q[qi++];
    const a = v[k++];
    if (a !== null) { n.left = new TreeNode(a); q.push(n.left); }
    if (k < v.length) { const b = v[k++]; if (b !== null) { n.right = new TreeNode(b); q.push(n.right); } }
  }
  return root;
}
function conv(v, kind) {
  switch (kind) {
    case 'ln': return pLn(v);
    case 'tn': return pTn(v);
    case 'ln1': return v.map(pLn);
    case 'tn1': return v.map(pTn);
    default: return v;
  }
}

const NODE_CAP = 2000000;
function sLn(h) { const out = []; while (h) { out.push(h.val); if (out.length > NODE_CAP) { out.push('<cycle?>'); break; } h = h.next; } return out; }
function sTn(r) {
  if (!r) return [];
  const out = [], order = [r];
  for (let k = 0; k < order.length; k++) {
    const n = order[k];
    if (!n) { out.push(null); continue; }
    out.push(n.val);
    if (order.length > NODE_CAP) { out.push('<cycle?>'); break; }
    order.push(n.left, n.right);
  }
  while (out.length && out[out.length - 1] === null) out.pop();
  return out;
}

function w(o) {
  if (o === null || o === undefined) return 'null';
  switch (typeof o) {
    case 'number': return Number.isFinite(o) ? String(o) : 'null';
    case 'bigint': return o.toString();
    case 'boolean': return o ? 'true' : 'false';
    case 'string': return JSON.stringify(o);
  }
  if (o instanceof ListNode) return w(sLn(o));
  if (o instanceof TreeNode) return w(sTn(o));
  if (ArrayBuffer.isView(o)) return '[' + Array.from(o, w).join(',') + ']';
  if (o instanceof Set) return w([...o]);
  if (Array.isArray(o)) return '[' + o.map(w).join(',') + ']';
  if (typeof o[Symbol.iterator] === 'function') return w([...o]);
  return JSON.stringify(String(o));
}

function ser(o, kind) {
  if ((kind === 'ln' || kind === 'tn') && (o === null || o === undefined)) return '[]';
  if ((kind === 'ln1' || kind === 'tn1') && Array.isArray(o)) return '[' + o.map((x) => (x ? w(x) : '[]')).join(',') + ']';
  return w(o);
}

function desc(e) {
  if (!(e instanceof Error)) return 'Uncaught ' + w(e);
  const out = [e.name + ': ' + e.message];
  const frames = String(e.stack || '').split('\n').filter((l) => l.includes('solution.js'));
  for (const f of frames.slice(0, 8)) out.push('    ' + f.trim().replace(/\(?\/box\//, '(').replace(/^at /, 'at '));
  return out.join('\n');
}
''';
