import '../config.dart';
import '../types.dart';
import 'java.dart' show usedNodes;
import 'language.dart';

const _scalar = {
  Base.int_: 'int',
  Base.long_: 'long long',
  Base.double_: 'double',
  Base.bool_: 'bool',
  Base.char_: 'char',
  Base.string: 'string',
  Base.listNode: 'ListNode*',
  Base.treeNode: 'TreeNode*',
};

String cppType(TypeRef t) {
  if (t.isVoid) return 'void';
  var s = _scalar[t.base]!;
  for (var i = 0; i < t.dims; i++) {
    s = 'vector<$s>';
  }
  return s;
}

/// Parameter spelling: containers by reference, like LeetCode.
String cppParamType(TypeRef t) => t.dims > 0 ? '${cppType(t)}&' : cppType(t);

String _parseExpr(TypeRef t, String e) {
  final k = baseKey[t.base]!;
  if (t.dims == 0) return 'lc::p_$k($e)';
  if (t.dims == 1) return 'lc::p_1($e, lc::p_$k)';
  return 'lc::p_1($e, [](const lc::V& __x) { return lc::p_1(__x, lc::p_$k); })';
}

const _nodeDoc = {
  Base.listNode: '''/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     ListNode *next;
 *     ListNode() : val(0), next(nullptr) {}
 *     ListNode(int x) : val(x), next(nullptr) {}
 *     ListNode(int x, ListNode *next) : val(x), next(next) {}
 * };
 */
''',
  Base.treeNode: '''/**
 * Definition for a binary tree node.
 * struct TreeNode {
 *     int val;
 *     TreeNode *left;
 *     TreeNode *right;
 *     TreeNode() : val(0), left(nullptr), right(nullptr) {}
 *     TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
 *     TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
 * };
 */
''',
};

/// Flags shared by the precompiled header and every compile; they must match
/// exactly or GCC silently ignores the .gch file.
const cppFlags = ['-std=gnu++20', '-O2', '-pipe'];

class CppLanguage extends Language {
  const CppLanguage();

  @override
  String get id => 'cpp';
  @override
  String get displayName => 'C++';
  @override
  String get userFile => 'solution.cpp';
  @override
  double get timeFactor => 1;
  @override
  int get startupMs => 100;

  @override
  Map<String, String> sources(Signature sig, String userCode) {
    final code = userCode.endsWith('\n') ? userCode : '$userCode\n';
    return {'main.cpp': '$_head#line 1 "solution.cpp"\n$code#line 1 "harness.cpp"\n${_main(sig)}'};
  }

  @override
  List<String> compileCmd(JudgeConfig cfg) => [
        cfg.gxx,
        ...cppFlags,
        '-fdiagnostics-color=never',
        '-fmax-errors=20',
        '-I',
        cfg.pchDir,
        'main.cpp',
        '-o',
        'prog',
      ];

  @override
  List<String> runCmd(JudgeConfig cfg, {required int memoryMb}) => ['./prog'];

  @override
  int? addressSpaceLimit(int memoryMb) => (memoryMb + 64) * 1024 * 1024;

  @override
  int? get compileAddressSpace => 2048 * 1024 * 1024;

  @override
  String starter(Signature sig) {
    final b = StringBuffer();
    for (final n in usedNodes(sig)) {
      b.write(_nodeDoc[n]);
    }
    final params = sig.params.map((p) => '${cppParamType(p.type)} ${p.name}').join(', ');
    b.writeln('class Solution {');
    b.writeln('public:');
    b.writeln('    ${cppType(sig.returns)} ${sig.name}($params) {');
    b.writeln('        ');
    b.writeln('    }');
    b.writeln('};');
    return b.toString();
  }

  String _main(Signature sig) {
    final b = StringBuffer();
    final n = sig.params.length;
    for (var i = 0; i < n; i++) {
      b.writeln('    string __l$i; getline(__in, __l$i);');
    }
    for (var i = 0; i < n; i++) {
      final t = sig.params[i].type;
      b.writeln('    ${cppType(t)} __a$i = ${_parseExpr(t, 'lc::parse(__l$i)')};');
    }
    final args = List.generate(n, (i) => '__a$i').join(', ');
    final call = '__s->${sig.name}($args)';
    final rt = sig.resultType;
    final nullAsEmpty = isNode(rt.base) && rt.dims == 0;
    final String invoke;
    final String result;
    if (sig.returns.isVoid) {
      invoke = '$call;';
      result = '__a${sig.outputParam}';
    } else {
      invoke = 'auto __r = $call;';
      result = '__r';
    }
    return '''
int main() {
  lc::install_handlers();
  ifstream __in("input.txt");
  FILE* __res = fopen("result.txt", "w");
  lc::res_fd = fileno(__res);
  const char* __nonce = getenv("LC_NONCE");
  string __mk = string("\\n@@") + (__nonce ? __nonce : "") + " B ";
  string __tl; getline(__in, __tl);
  int __T = stoi(__tl);
  for (int __i = 0; __i < __T; __i++) {
${b.toString().trimRight()}
    lc::cur = __i;
    fputs((__mk + to_string(__i) + "\\n").c_str(), stdout);
    fflush(stdout);
    auto __st = chrono::steady_clock::now();
    try {
      Solution* __s = new Solution();
      $invoke
      long long __us = chrono::duration_cast<chrono::microseconds>(chrono::steady_clock::now() - __st).count();
      cout.flush(); fflush(stdout);
      string __o;
      ${nullAsEmpty ? 'if (!$result) __o = "[]"; else ' : ''}lc::w(__o, $result);
      fprintf(__res, "%d ok %lld ", __i, __us);
      fwrite(__o.data(), 1, __o.size(), __res);
      fputc('\\n', __res);
    } catch (const bad_alloc&) {
      cout.flush(); fflush(stdout);
      fprintf(__res, "%d mle 0 \\"\\"\\n", __i);
    } catch (const exception& __e) {
      long long __us = chrono::duration_cast<chrono::microseconds>(chrono::steady_clock::now() - __st).count();
      cout.flush(); fflush(stdout);
      fprintf(__res, "%d err %lld %s\\n", __i, __us, lc::q(string("terminate called after throwing an instance of '") + lc::demangle(typeid(__e).name()) + "'\\n  what():  " + __e.what()).c_str());
    } catch (...) {
      long long __us = chrono::duration_cast<chrono::microseconds>(chrono::steady_clock::now() - __st).count();
      cout.flush(); fflush(stdout);
      fprintf(__res, "%d err %lld %s\\n", __i, __us, lc::q("terminate called after throwing a non-standard exception").c_str());
    }
    fflush(__res);
  }
  cout.flush(); fflush(stdout);
  struct rusage __ru; getrusage(RUSAGE_SELF, &__ru);
  fprintf(__res, "mem %ld\\n", (long)__ru.ru_maxrss);
  fclose(__res);
  _exit(0);
}
''';
  }
}

const _head = r'''#include <bits/stdc++.h>
#include <sys/resource.h>
#include <signal.h>
#include <unistd.h>
#include <cxxabi.h>
using namespace std;

struct ListNode {
    int val;
    ListNode *next;
    ListNode() : val(0), next(nullptr) {}
    ListNode(int x) : val(x), next(nullptr) {}
    ListNode(int x, ListNode *next) : val(x), next(next) {}
};

struct TreeNode {
    int val;
    TreeNode *left;
    TreeNode *right;
    TreeNode() : val(0), left(nullptr), right(nullptr) {}
    TreeNode(int x) : val(x), left(nullptr), right(nullptr) {}
    TreeNode(int x, TreeNode *left, TreeNode *right) : val(x), left(left), right(right) {}
};

namespace lc {
struct V { int t = 0; bool b = false; long long i = 0; double d = 0; string s; vector<V> a; };

struct P {
  const string& s; size_t i = 0;
  explicit P(const string& s) : s(s) {}
  void ws() { while (i < s.size() && (unsigned char)s[i] <= ' ') i++; }
  static void utf8(string& r, unsigned cp) {
    if (cp < 0x80) r += (char)cp;
    else if (cp < 0x800) { r += (char)(0xC0 | (cp >> 6)); r += (char)(0x80 | (cp & 0x3F)); }
    else if (cp < 0x10000) { r += (char)(0xE0 | (cp >> 12)); r += (char)(0x80 | ((cp >> 6) & 0x3F)); r += (char)(0x80 | (cp & 0x3F)); }
    else { r += (char)(0xF0 | (cp >> 18)); r += (char)(0x80 | ((cp >> 12) & 0x3F)); r += (char)(0x80 | ((cp >> 6) & 0x3F)); r += (char)(0x80 | (cp & 0x3F)); }
  }
  string str() {
    i++;
    string r;
    while (true) {
      char c = s[i++];
      if (c == '"') return r;
      if (c == '\\') {
        char e = s[i++];
        switch (e) {
          case 'n': r += '\n'; break;
          case 't': r += '\t'; break;
          case 'r': r += '\r'; break;
          case 'b': r += '\b'; break;
          case 'f': r += '\f'; break;
          case 'u': {
            unsigned cp = stoul(s.substr(i, 4), nullptr, 16); i += 4;
            if (cp >= 0xD800 && cp < 0xDC00 && i + 6 <= s.size() && s[i] == '\\' && s[i + 1] == 'u') {
              unsigned lo = stoul(s.substr(i + 2, 4), nullptr, 16); i += 6;
              cp = 0x10000 + ((cp - 0xD800) << 10) + (lo - 0xDC00);
            }
            utf8(r, cp);
            break;
          }
          default: r += e;
        }
      } else r += c;
    }
  }
  V val() {
    ws();
    V v;
    char c = s[i];
    if (c == '[') {
      i++; v.t = 5; ws();
      if (s[i] == ']') { i++; return v; }
      while (true) { v.a.push_back(val()); ws(); char d = s[i++]; if (d == ']') return v; }
    }
    if (c == '"') { v.t = 4; v.s = str(); return v; }
    if (c == 't') { i += 4; v.t = 1; v.b = true; return v; }
    if (c == 'f') { i += 5; v.t = 1; return v; }
    if (c == 'n') { i += 4; return v; }
    size_t st = i; bool fl = false;
    while (i < s.size()) {
      char d = s[i];
      if ((d >= '0' && d <= '9') || d == '-' || d == '+') i++;
      else if (d == '.' || d == 'e' || d == 'E') { fl = true; i++; }
      else break;
    }
    string num = s.substr(st, i - st);
    if (fl) { v.t = 3; v.d = strtod(num.c_str(), nullptr); v.i = (long long)v.d; }
    else { v.t = 2; v.i = strtoll(num.c_str(), nullptr, 10); v.d = (double)v.i; }
    return v;
  }
};

inline V parse(const string& s) { P p(s); return p.val(); }

inline int p_int(const V& v) { return (int)v.i; }
inline long long p_long(const V& v) { return v.i; }
inline double p_dbl(const V& v) { return v.d; }
inline bool p_bool(const V& v) { return v.b; }
inline char p_chr(const V& v) { return v.s.empty() ? '\0' : v.s[0]; }
inline string p_str(const V& v) { return v.s; }

inline ListNode* p_ln(const V& v) {
  ListNode d(0); ListNode* t = &d;
  for (auto& x : v.a) { t->next = new ListNode((int)x.i); t = t->next; }
  return d.next;
}

inline TreeNode* p_tn(const V& v) {
  if (v.a.empty() || v.a[0].t == 0) return nullptr;
  TreeNode* root = new TreeNode((int)v.a[0].i);
  deque<TreeNode*> q; q.push_back(root);
  size_t k = 1;
  while (k < v.a.size() && !q.empty()) {
    TreeNode* n = q.front(); q.pop_front();
    const V& a = v.a[k++];
    if (a.t != 0) { n->left = new TreeNode((int)a.i); q.push_back(n->left); }
    if (k < v.a.size()) {
      const V& b = v.a[k++];
      if (b.t != 0) { n->right = new TreeNode((int)b.i); q.push_back(n->right); }
    }
  }
  return root;
}

template <class F>
auto p_1(const V& v, F f) {
  vector<decltype(f(v))> r;
  r.reserve(v.a.size());
  for (auto& x : v.a) r.push_back(f(x));
  return r;
}

// ------------------------------------------------------------------ write
inline void ws(string& o, const string& s) {
  o += '"';
  for (unsigned char c : s) {
    switch (c) {
      case '"': o += "\\\""; break;
      case '\\': o += "\\\\"; break;
      case '\n': o += "\\n"; break;
      case '\r': o += "\\r"; break;
      case '\t': o += "\\t"; break;
      default:
        if (c < 0x20) { char buf[8]; snprintf(buf, sizeof buf, "\\u%04x", c); o += buf; }
        else o += (char)c;
    }
  }
  o += '"';
}
inline string q(const string& s) { string o; ws(o, s); return o; }

const size_t NODE_CAP = 2000000;
inline void w(string& o, int x) { o += to_string(x); }
inline void w(string& o, long x) { o += to_string(x); }
inline void w(string& o, long long x) { o += to_string(x); }
inline void w(string& o, unsigned x) { o += to_string(x); }
inline void w(string& o, unsigned long x) { o += to_string(x); }
inline void w(string& o, unsigned long long x) { o += to_string(x); }
inline void w(string& o, double x) {
  if (!isfinite(x)) { o += "null"; return; }
  char buf[64]; snprintf(buf, sizeof buf, "%.17g", x); o += buf;
}
inline void w(string& o, float x) { w(o, (double)x); }
inline void w(string& o, bool x) { o += x ? "true" : "false"; }
inline void w(string& o, char c) { ws(o, string(1, c)); }
inline void w(string& o, const string& s) { ws(o, s); }
inline void w(string& o, const char* s) { ws(o, string(s)); }
inline void w(string& o, ListNode* h) {
  o += '[';
  size_t n = 0;
  for (ListNode* p = h; p; p = p->next) {
    if (n) o += ',';
    if (++n > NODE_CAP) { o += "\"<cycle?>\""; break; }
    o += to_string(p->val);
  }
  o += ']';
}
inline void w(string& o, TreeNode* r) {
  if (!r) { o += "[]"; return; }
  vector<TreeNode*> order{r};
  vector<string> out;
  for (size_t k = 0; k < order.size(); k++) {
    TreeNode* n = order[k];
    if (!n) { out.push_back("null"); continue; }
    out.push_back(to_string(n->val));
    if (order.size() > NODE_CAP) { out.push_back("\"<cycle?>\""); break; }
    order.push_back(n->left);
    order.push_back(n->right);
  }
  size_t end = out.size();
  while (end > 0 && out[end - 1] == "null") end--;
  o += '[';
  for (size_t k = 0; k < end; k++) { if (k) o += ','; o += out[k]; }
  o += ']';
}
template <class T>
void w(string& o, const vector<T>& v) {
  o += '[';
  for (size_t k = 0; k < v.size(); k++) {
    if (k) o += ',';
    if constexpr (is_same_v<T, bool>) w(o, (bool)v[k]);
    else if constexpr (is_same_v<T, ListNode*> || is_same_v<T, TreeNode*>) { if (!v[k]) o += "[]"; else w(o, v[k]); }
    else w(o, v[k]);
  }
  o += ']';
}

inline string demangle(const char* n) {
  int st = 0;
  char* d = abi::__cxa_demangle(n, nullptr, nullptr, &st);
  string r = (st == 0 && d) ? d : n;
  free(d);
  return r;
}

// ----------------------------------------------------------- crash report
int res_fd = -1;
volatile int cur = -1;
static char altstack[1 << 16];

inline void on_signal(int sig) {
  // Only async-signal-safe calls here.
  char buf[160]; int p = 0;
  int i = cur;
  char num[16]; int nn = 0;
  if (i < 0) i = 0;
  do { num[nn++] = (char)('0' + i % 10); i /= 10; } while (i > 0);
  while (nn > 0) buf[p++] = num[--nn];
  const char* mid = " sig 0 ";
  for (const char* c = mid; *c; c++) buf[p++] = *c;
  int s = sig; nn = 0;
  do { num[nn++] = (char)('0' + s % 10); s /= 10; } while (s > 0);
  while (nn > 0) buf[p++] = num[--nn];
  buf[p++] = '\n';
  if (res_fd >= 0) { ssize_t ignored = write(res_fd, buf, p); (void)ignored; }
  _exit(128 + sig);
}

inline void install_handlers() {
  stack_t ss{};
  ss.ss_sp = altstack; ss.ss_size = sizeof altstack; ss.ss_flags = 0;
  sigaltstack(&ss, nullptr);
  struct sigaction sa{};
  sa.sa_handler = on_signal;
  sa.sa_flags = SA_ONSTACK;
  sigemptyset(&sa.sa_mask);
  for (int s : {SIGSEGV, SIGFPE, SIGBUS, SIGILL, SIGABRT}) sigaction(s, &sa, nullptr);
}
}  // namespace lc

''';
