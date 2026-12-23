import 'dart:async';
import 'dart:math' as math;

import 'package:flutter/cupertino.dart';
import 'package:flutter/material.dart' show SelectableText;

import '../../core/l10n.dart';
import '../../core/services.dart';
import '../../core/theme.dart';
import '../../widgets/common.dart';
import '../../widgets/rich_text.dart';
import 'playground.dart';
import 'questions.dart';

/// Where a lesson's pictures live.
class LessonContext {
  final String course;
  final String lang;
  final String lessonId;
  const LessonContext(this.course, this.lang, this.lessonId);
}

/// One block of a lesson.
class LessonBlock extends StatelessWidget {
  final Map<String, dynamic> b;
  final LessonContext ctx;
  final int index;
  const LessonBlock({super.key, required this.b, required this.ctx, required this.index});

  @override
  Widget build(BuildContext context) {
    return switch (b['type']) {
      'md' => AppMarkdown(b['md'] as String, fontSize: 16),
      'img' => _CourseImage(ctx: ctx, file: b['file'] as String, dark: b['dark'] as String?, caption: b['caption'] as String? ?? ''),
      'callout' => Callout(kind: b['kind'] as String, title: b['title'] as String? ?? '', md: b['md'] as String),
      'code' => RunnableCode(
          code: b['code'] as String,
          lang: ctx.lang,
          title: b['title'] as String? ?? '',
          stdin: b['stdin'] as String? ?? '',
          runnable: b['runnable'] as bool? ?? false,
          output: b['output'] as String?,
          error: b['error'] as String?,
        ),
      'compare' => _Compare(b: b, lang: ctx.lang),
      'trace' => TracePlayer(b: b, lang: ctx.lang),
      'flow' => FlowSteps(b: b),
      'scenarios' => Scenarios(b: b, lang: ctx.lang),
      'range' => const RangeExplorer(),
      'check' => InlineCheck(q: questionFrom(b['q'] as Map<String, dynamic>), lang: ctx.lang, keyId: '${ctx.lessonId}#$index'),
      _ => const SizedBox.shrink(),
    };
  }
}

// ------------------------------------------------------------------ picture

class _CourseImage extends StatelessWidget {
  final LessonContext ctx;
  final String file;
  final String? dark;
  final String caption;
  const _CourseImage({required this.ctx, required this.file, required this.dark, required this.caption});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final name = p.isDark && dark != null ? dark! : file;
    final asset = 'assets/courses/${ctx.course}/img/$name';
    return Center(
      child: ConstrainedBox(
        constraints: const BoxConstraints(maxWidth: 620),
        child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
          ClipRRect(
            borderRadius: BorderRadius.circular(Radii.l),
            child: Image.asset(asset, fit: BoxFit.contain, errorBuilder: (_, _, _) => const SizedBox.shrink()),
          ),
          if (caption.isNotEmpty)
            Padding(
              padding: const EdgeInsets.only(top: 8),
              child: Text(caption, textAlign: TextAlign.center, style: AppText.ui(13.5, color: p.text2, height: 1.4)),
            ),
        ]),
      ),
    );
  }
}

// ------------------------------------------------------------------ callout

class Callout extends StatelessWidget {
  final String kind;
  final String title;
  final String md;
  const Callout({super.key, required this.kind, required this.title, required this.md});

  static (IconData, Color, String) style(String kind, Palette p) => switch (kind) {
        'life' => (CupertinoIcons.globe, p.teal, 'callout.life'),
        'tip' => (CupertinoIcons.lightbulb_fill, p.warning, 'callout.tip'),
        'warn' => (CupertinoIcons.exclamationmark_triangle_fill, p.danger, 'callout.warn'),
        'mistake' => (CupertinoIcons.xmark_octagon_fill, p.danger, 'callout.mistake'),
        'remember' => (CupertinoIcons.bookmark_fill, p.accent, 'callout.remember'),
        'java' => (CupertinoIcons.arrow_right_arrow_left, const Color(0xFFE76F00), 'callout.java'),
        _ => (CupertinoIcons.layers_alt_fill, const Color(0xFF8E8E93), 'callout.deep'),
      };

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final (icon, color, label) = style(kind, p);
    return Container(
      padding: const EdgeInsets.fromLTRB(16, 14, 16, 14),
      decoration: BoxDecoration(
        color: color.withValues(alpha: p.isDark ? 0.13 : 0.08),
        borderRadius: BorderRadius.circular(Radii.m),
        border: Border(left: BorderSide(color: color, width: 4)),
      ),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Row(children: [
          Icon(icon, size: 18, color: color),
          const SizedBox(width: 8),
          Expanded(
            child: Text(title.isEmpty ? s.t(label) : title,
                style: AppText.ui(15, weight: FontWeight.w700, color: p.isDark ? color : Color.lerp(color, p.text, 0.25))),
          ),
        ]),
        const SizedBox(height: 8),
        AppMarkdown(md, fontSize: 15.5),
      ]),
    );
  }
}

// ---------------------------------------------------------------- code + run

/// A highlighted code panel with a header bar.
class CodePanel extends StatelessWidget {
  final String code;
  final String lang;
  final String title;
  final Widget? actions;
  final Set<int> highlight;
  final Color? headerTint;
  final double fontSize;
  const CodePanel({
    super.key,
    required this.code,
    required this.lang,
    this.title = '',
    this.actions,
    this.highlight = const {},
    this.headerTint,
    this.fontSize = 14,
  });

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final base = AppText.mono(fontSize, color: p.isDark ? const Color(0xFFDCE1F2) : const Color(0xFF24292F), height: 1.6);
    final lines = code.split('\n');
    final lineH = fontSize * 1.6;
    return Container(
      decoration: BoxDecoration(
        color: p.editorBg,
        borderRadius: BorderRadius.circular(Radii.m),
        border: Border.all(color: p.separator, width: 0.5),
      ),
      clipBehavior: Clip.antiAlias,
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        Container(
          height: 38,
          padding: const EdgeInsets.only(left: 12, right: 4),
          color: headerTint ?? (p.isDark ? const Color(0xFF1E1E24) : const Color(0xFFF3F3F7)),
          child: Row(children: [
            for (final c in const [Color(0xFFFF5F57), Color(0xFFFEBC2E), Color(0xFF28C840)])
              Container(
                width: 10,
                height: 10,
                margin: const EdgeInsets.only(right: 6),
                decoration: BoxDecoration(color: c.withValues(alpha: 0.85), shape: BoxShape.circle),
              ),
            const SizedBox(width: 6),
            Expanded(
              child: Text(title.isEmpty ? 'Main.kt' : title,
                  maxLines: 1, overflow: TextOverflow.ellipsis, style: AppText.ui(12.5, weight: FontWeight.w600, color: p.text2)),
            ),
            ?actions,
          ]),
        ),
        SingleChildScrollView(
          scrollDirection: Axis.horizontal,
          child: Stack(children: [
            for (final h in highlight)
              if (h >= 1 && h <= lines.length)
                Positioned(
                  left: 0,
                  right: 0,
                  top: 12 + (h - 1) * lineH,
                  height: lineH,
                  child: Container(color: p.accent.withValues(alpha: p.isDark ? 0.22 : 0.12)),
                ),
            Padding(
              padding: const EdgeInsets.fromLTRB(0, 12, 20, 12),
              child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
                Container(
                  width: 38,
                  padding: const EdgeInsets.only(right: 10),
                  child: Text(
                    [for (var i = 1; i <= lines.length; i++) '$i'].join('\n'),
                    textAlign: TextAlign.right,
                    style: base.copyWith(color: p.text3),
                  ),
                ),
                SelectableText.rich(highlightCode(code, lang, base, p)),
              ]),
            ),
          ]),
        ),
      ]),
    );
  }
}

/// Program output in a terminal-like box.
class OutputBox extends StatelessWidget {
  final String text;
  final String? label;
  final bool error;
  final String? stdin;
  const OutputBox({super.key, required this.text, this.label, this.error = false, this.stdin});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final color = error ? p.danger : p.success;
    return Container(
      width: double.infinity,
      padding: const EdgeInsets.fromLTRB(14, 10, 14, 12),
      decoration: BoxDecoration(
        color: p.isDark ? const Color(0xFF0E0E11) : const Color(0xFF1F2430),
        borderRadius: BorderRadius.circular(Radii.m),
      ),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Row(children: [
          Icon(error ? CupertinoIcons.exclamationmark_circle_fill : CupertinoIcons.chevron_right_square_fill, size: 14, color: color),
          const SizedBox(width: 6),
          Text(label ?? s.t('learn.output'), style: AppText.ui(12, weight: FontWeight.w600, color: const Color(0xB3FFFFFF))),
        ]),
        if (stdin != null && stdin!.isNotEmpty) ...[
          const SizedBox(height: 6),
          Text('${s.t('learn.input')}: ${stdin!.trimRight().replaceAll('\n', ' ⏎ ')}',
              style: AppText.mono(12.5, color: const Color(0x99FFFFFF))),
        ],
        const SizedBox(height: 6),
        SelectableText(
          text.isEmpty ? s.t('learn.noOutput') : text.trimRight(),
          style: AppText.mono(13.5,
              color: text.isEmpty ? const Color(0x80FFFFFF) : (error ? const Color(0xFFFF8A80) : const Color(0xFFE8EAF0)),
              height: 1.5),
        ),
      ]),
    );
  }
}

/// A code example. Runnable ones get a run button (the judge runs the real
/// code; offline, the output computed when the course was built is shown)
/// and an "edit" button that opens the playground with this code.
class RunnableCode extends StatefulWidget {
  final String code;
  final String lang;
  final String title;
  final String stdin;
  final bool runnable;
  final String? output;
  final String? error;
  const RunnableCode({
    super.key,
    required this.code,
    required this.lang,
    this.title = '',
    this.stdin = '',
    this.runnable = false,
    this.output,
    this.error,
  });

  @override
  State<RunnableCode> createState() => _RunnableCodeState();
}

class _RunnableCodeState extends State<RunnableCode> {
  bool _running = false;
  String? _out;
  bool _outIsError = false;
  bool _offline = false;

  Future<void> _run() async {
    setState(() => _running = true);
    final sv = AppScope.of(context);
    try {
      final r = await sv.judge.runProgram(widget.lang, widget.code, stdin: widget.stdin);
      _offline = false;
      if (r.compileError) {
        _out = r.compileOutput;
        _outIsError = true;
      } else {
        _out = r.stdout + (r.stderr.isNotEmpty ? '\n${r.stderr}' : '');
        _outIsError = r.status != 'ok';
      }
    } on JudgeException {
      _out = widget.output ?? '';
      _outIsError = false;
      _offline = true;
    } finally {
      if (mounted) setState(() => _running = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final isError = widget.error != null;
    final actions = Row(mainAxisSize: MainAxisSize.min, children: [
      IconTap(CupertinoIcons.doc_on_doc, size: 16, color: p.text2, tooltip: s.t('learn.copy'), onTap: () => copyText(context, widget.code)),
      if (!isError)
        IconTap(CupertinoIcons.pencil, size: 17, color: p.text2, tooltip: s.t('learn.tryEdit'),
            onTap: () => openPlayground(context, lang: widget.lang, code: widget.code, stdin: widget.stdin)),
      if (widget.runnable)
        Padding(
          padding: const EdgeInsets.only(left: 2, right: 4),
          child: AppButton(
            label: s.t('learn.run'),
            icon: CupertinoIcons.play_fill,
            dense: true,
            kind: ButtonKind.success,
            loading: _running,
            onPressed: _run,
          ),
        ),
    ]);
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      CodePanel(
        code: widget.code,
        lang: widget.lang,
        title: isError ? s.t('learn.errorExample') : widget.title,
        headerTint: isError ? p.danger.withValues(alpha: 0.14) : null,
        actions: actions,
      ),
      if (isError) ...[
        const SizedBox(height: 8),
        OutputBox(text: widget.error!, error: true, label: s.t('learn.compilerSays')),
      ],
      AnimatedSize(
        duration: const Duration(milliseconds: 220),
        curve: Curves.easeOutCubic,
        alignment: Alignment.topCenter,
        child: _out == null
            ? const SizedBox(width: double.infinity)
            : Padding(
                padding: const EdgeInsets.only(top: 8),
                child: OutputBox(
                  text: _out!,
                  error: _outIsError,
                  stdin: widget.stdin,
                  label: _offline ? s.t('learn.outputOffline') : null,
                ),
              ),
      ),
    ]);
  }
}

class _Compare extends StatelessWidget {
  final Map<String, dynamic> b;
  final String lang;
  const _Compare({required this.b, required this.lang});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final items = (b['items'] as List).cast<Map<String, dynamic>>();
    final note = b['note'] as String? ?? '';
    Widget one(Map<String, dynamic> it) {
      final good = it['good'] as bool? ?? true;
      final c = good ? p.success : p.danger;
      return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        Row(children: [
          Icon(good ? CupertinoIcons.checkmark_circle_fill : CupertinoIcons.xmark_circle_fill, size: 17, color: c),
          const SizedBox(width: 6),
          Expanded(child: Text(it['label'] as String, style: AppText.ui(14, weight: FontWeight.w600, color: c))),
        ]),
        const SizedBox(height: 6),
        CodePanel(code: it['code'] as String, lang: lang, title: ' ', headerTint: c.withValues(alpha: 0.12), fontSize: 13.5),
      ]);
    }

    return LayoutBuilder(builder: (context, box) {
      final wide = box.maxWidth > 640 && items.length == 2;
      return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        if (wide)
          IntrinsicHeight(
            child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Expanded(child: one(items[0])),
              const SizedBox(width: 12),
              Expanded(child: one(items[1])),
            ]),
          )
        else
          for (final it in items) Padding(padding: const EdgeInsets.only(bottom: 10), child: one(it)),
        if (note.isNotEmpty) Padding(padding: const EdgeInsets.only(top: 8), child: AppMarkdown(note, fontSize: 15)),
      ]);
    });
  }
}

// -------------------------------------------------------------------- trace

/// Steps through a program line by line: the current line, the variables as
/// labelled boxes (a lock on `val`s) and what has been printed so far.
class TracePlayer extends StatefulWidget {
  final Map<String, dynamic> b;
  final String lang;
  const TracePlayer({super.key, required this.b, required this.lang});

  @override
  State<TracePlayer> createState() => _TracePlayerState();
}

class _TracePlayerState extends State<TracePlayer> {
  int _i = -1; // -1: before the program starts
  Timer? _play;

  List<Map<String, dynamic>> get _steps => (widget.b['steps'] as List).cast<Map<String, dynamic>>();

  @override
  void dispose() {
    _play?.cancel();
    super.dispose();
  }

  void _go(int i) => setState(() => _i = i.clamp(-1, _steps.length - 1));

  void _toggle() {
    if (_play != null) {
      _play!.cancel();
      setState(() => _play = null);
      return;
    }
    if (_i >= _steps.length - 1) _i = -1;
    _play = Timer.periodic(const Duration(milliseconds: 1400), (t) {
      if (_i >= _steps.length - 1) {
        t.cancel();
        setState(() => _play = null);
      } else {
        _go(_i + 1);
      }
    });
    _go(_i + 1);
  }

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final steps = _steps;
    final kinds = (widget.b['kinds'] as Map).cast<String, String>();
    final step = _i >= 0 ? steps[_i] : null;
    final vars = <String, String>{};
    final printed = StringBuffer();
    final changed = <String, String>{}; // name -> value before this step
    for (var k = 0; k <= _i; k++) {
      final st = steps[k];
      final v = (st['vars'] as Map).cast<String, String>();
      for (final e in v.entries) {
        if (k == _i && vars[e.key] != e.value) changed[e.key] = vars[e.key] ?? '';
        vars[e.key] = e.value;
      }
      if (st['out'] != null) printed.write(st['out']);
    }
    final title = widget.b['title'] as String? ?? '';
    return Container(
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: p.surface,
        borderRadius: BorderRadius.circular(Radii.l),
        border: Border.all(color: p.accent.withValues(alpha: 0.35)),
      ),
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        Row(children: [
          Icon(CupertinoIcons.film, size: 18, color: p.accent),
          const SizedBox(width: 8),
          Expanded(
            child: Text(title.isEmpty ? s.t('learn.trace') : title, style: AppText.ui(15, weight: FontWeight.w700, color: p.text)),
          ),
          Text('${_i + 1} / ${steps.length}', style: AppText.mono(12.5, color: p.text2)),
        ]),
        const SizedBox(height: 10),
        CodePanel(code: widget.b['code'] as String, lang: widget.lang, highlight: {if (step != null) step['line'] as int}),
        const SizedBox(height: 10),
        AnimatedSwitcher(
          duration: const Duration(milliseconds: 250),
          child: Container(
            key: ValueKey(_i),
            width: double.infinity,
            padding: const EdgeInsets.all(12),
            decoration: BoxDecoration(color: p.accentSoft, borderRadius: BorderRadius.circular(Radii.m)),
            child: AppMarkdown(
              step == null
                  ? s.t('learn.traceStart')
                  : ((step['note'] as String?)?.isNotEmpty ?? false)
                      ? step['note'] as String
                      : s.t('learn.traceLine').replaceAll('{n}', '${step['line']}'),
              fontSize: 14.5,
            ),
          ),
        ),
        const SizedBox(height: 10),
        LayoutBuilder(builder: (context, box) {
          final memory = _Memory(vars: vars, kinds: kinds, changed: changed);
          final out = OutputBox(text: printed.toString());
          if (box.maxWidth > 560) {
            return Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
              Expanded(child: memory),
              const SizedBox(width: 10),
              Expanded(child: out),
            ]);
          }
          return Column(children: [memory, const SizedBox(height: 10), out]);
        }),
        const SizedBox(height: 12),
        Row(mainAxisAlignment: MainAxisAlignment.center, children: [
          IconTap(CupertinoIcons.backward_end_fill, size: 18, filled: true, onTap: _i < 0 ? null : () => _go(-1)),
          const SizedBox(width: 8),
          IconTap(CupertinoIcons.backward_fill, size: 18, filled: true, onTap: _i < 0 ? null : () => _go(_i - 1)),
          const SizedBox(width: 8),
          AppButton(
            label: _play != null ? s.t('learn.pause') : s.t('learn.play'),
            icon: _play != null ? CupertinoIcons.pause_fill : CupertinoIcons.play_fill,
            dense: true,
            onPressed: _toggle,
          ),
          const SizedBox(width: 8),
          IconTap(CupertinoIcons.forward_fill, size: 18, filled: true, onTap: _i >= steps.length - 1 ? null : () => _go(_i + 1)),
        ]),
      ]),
    );
  }
}

/// Variables drawn as labelled boxes.
class _Memory extends StatelessWidget {
  final Map<String, String> vars;
  final Map<String, String> kinds;
  final Map<String, String> changed;
  const _Memory({required this.vars, required this.kinds, required this.changed});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    return Container(
      width: double.infinity,
      constraints: const BoxConstraints(minHeight: 76),
      padding: const EdgeInsets.all(10),
      decoration: BoxDecoration(color: p.surface2, borderRadius: BorderRadius.circular(Radii.m)),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Row(children: [
          Icon(CupertinoIcons.cube_box, size: 14, color: p.text2),
          const SizedBox(width: 6),
          Text(s.t('learn.memory'), style: AppText.ui(12, weight: FontWeight.w600, color: p.text2)),
        ]),
        const SizedBox(height: 8),
        if (vars.isEmpty)
          Text(s.t('learn.memoryEmpty'), style: AppText.ui(13, color: p.text3))
        else
          Wrap(spacing: 10, runSpacing: 10, children: [
            for (final e in vars.entries) _VarBox(name: e.key, value: e.value, kind: kinds[e.key], before: changed[e.key]),
          ]),
      ]),
    );
  }
}

class _VarBox extends StatelessWidget {
  final String name;
  final String value;
  final String? kind;

  /// The value before this step; null when the step did not change it.
  final String? before;
  const _VarBox({required this.name, required this.value, required this.kind, required this.before});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final isVal = kind == 'val';
    final c = isVal ? p.teal : p.accent;
    final fresh = before != null;
    final cells = _Cells.parse(value);
    if (cells != null) {
      return Column(mainAxisSize: MainAxisSize.min, crossAxisAlignment: CrossAxisAlignment.start, children: [
        Text(name, style: AppText.mono(12.5, color: p.text, weight: FontWeight.w600)),
        const SizedBox(height: 4),
        _CellsView(cells: cells, before: before == null ? null : _Cells.parse(before!)),
      ]);
    }
    return TweenAnimationBuilder<double>(
      key: ValueKey('$name=$value'),
      tween: Tween(begin: fresh ? 0 : 1, end: 1),
      duration: const Duration(milliseconds: 450),
      curve: Curves.easeOutBack,
      builder: (context, t, child) => Transform.scale(scale: 0.85 + 0.15 * t, child: child),
      child: Column(mainAxisSize: MainAxisSize.min, children: [
        Row(mainAxisSize: MainAxisSize.min, children: [
          if (kind != null) ...[
            Icon(isVal ? CupertinoIcons.lock_fill : CupertinoIcons.pencil, size: 11, color: c),
            const SizedBox(width: 3),
            Text(kind!, style: AppText.mono(11, color: c, weight: FontWeight.w600)),
            const SizedBox(width: 5),
          ],
          Text(name, style: AppText.mono(12.5, color: p.text, weight: FontWeight.w600)),
        ]),
        const SizedBox(height: 4),
        AnimatedContainer(
          duration: const Duration(milliseconds: 400),
          constraints: const BoxConstraints(minWidth: 56),
          padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
          decoration: BoxDecoration(
            color: fresh ? c.withValues(alpha: 0.25) : p.surface,
            borderRadius: BorderRadius.circular(8),
            border: Border.all(color: c.withValues(alpha: fresh ? 1 : 0.5), width: fresh ? 2 : 1),
          ),
          child: Text(value, textAlign: TextAlign.center, style: AppText.mono(14, color: p.text, weight: FontWeight.w600)),
        ),
      ]),
    );
  }
}

/// A collection written in a trace step:
///   `[3, 8, 5]` list or array (indices under the cells), `[1, 2 / 3, 4]` grid,
///   `{a, b}` set, `{olma=3, nok=1}` map (keys above the cells).
/// `>` in front of an item marks the one the program is looking at.
class _Cells {
  final List<List<String>> rows;
  final List<String>? keys;
  final bool indexed;
  final Set<(int, int)> active;
  const _Cells(this.rows, this.keys, this.indexed, this.active);

  static _Cells? parse(String v) {
    final list = v.startsWith('[') && v.endsWith(']');
    if (!list && !(v.startsWith('{') && v.endsWith('}'))) return null;
    final body = v.substring(1, v.length - 1);
    final rows = <List<String>>[];
    final active = <(int, int)>{};
    for (final line in body.isEmpty ? const <String>[] : body.split(' / ')) {
      final row = <String>[];
      for (var item in line.split(', ')) {
        if (item.startsWith('>')) {
          active.add((rows.length, row.length));
          item = item.substring(1);
        }
        row.add(item);
      }
      rows.add(row);
    }
    if (!list && rows.isNotEmpty && rows.first.every((e) => e.contains('='))) {
      final items = rows.first;
      return _Cells([
        [for (final e in items) e.substring(e.indexOf('=') + 1)]
      ], [
        for (final e in items) e.substring(0, e.indexOf('='))
      ], false, active);
    }
    return _Cells(rows, null, list, active);
  }

  /// Whether the cell differs from the same place (or key) in [old].
  bool changedFrom(_Cells? old, int r, int c) {
    if (old == null) return true;
    if (keys != null) {
      final k = old.keys?.indexOf(keys![c]) ?? -1;
      return k < 0 || old.rows[0][k] != rows[r][c];
    }
    if (!indexed) return old.rows.isEmpty || !old.rows.first.contains(rows[r][c]);
    return r >= old.rows.length || c >= old.rows[r].length || old.rows[r][c] != rows[r][c];
  }
}

class _CellsView extends StatelessWidget {
  final _Cells cells;

  /// The collection before this step; null when nothing changed.
  final _Cells? before;
  const _CellsView({required this.cells, required this.before});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    if (cells.rows.isEmpty) {
      return Container(
        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 8),
        decoration: BoxDecoration(borderRadius: BorderRadius.circular(8), border: Border.all(color: p.separator)),
        child: Text(S.of(context).t('learn.cellsEmpty'), style: AppText.ui(12.5, color: p.text3)),
      );
    }
    final grid = cells.rows.length > 1;
    Widget cell(int r, int c) {
      final active = cells.active.contains((r, c));
      final fresh = before != null && cells.changedFrom(before, r, c);
      final under = cells.indexed && !grid ? '$c' : null;
      return Column(mainAxisSize: MainAxisSize.min, children: [
        if (cells.keys != null)
          Padding(
            padding: const EdgeInsets.only(bottom: 3),
            child: Text(cells.keys![c], style: AppText.mono(12, color: active ? p.accent : p.text2, weight: FontWeight.w600)),
          ),
        TweenAnimationBuilder<double>(
          key: ValueKey('$r.$c=${cells.rows[r][c]}'),
          tween: Tween(begin: fresh ? 0 : 1, end: 1),
          duration: const Duration(milliseconds: 450),
          curve: Curves.easeOutBack,
          builder: (context, t, child) => Transform.scale(scale: 0.7 + 0.3 * t, child: child),
          child: AnimatedContainer(
            duration: const Duration(milliseconds: 300),
            constraints: const BoxConstraints(minWidth: 34),
            padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 7),
            decoration: BoxDecoration(
              color: fresh ? p.accent.withValues(alpha: 0.28) : (active ? p.accentSoft : p.surface),
              borderRadius: BorderRadius.circular(6),
              border: Border.all(color: active || fresh ? p.accent : p.separator, width: active || fresh ? 2 : 1),
            ),
            child: Text(cells.rows[r][c], textAlign: TextAlign.center, style: AppText.mono(14, color: p.text, weight: FontWeight.w600)),
          ),
        ),
        if (under != null)
          Padding(
            padding: const EdgeInsets.only(top: 2),
            child: Text(under, style: AppText.mono(11, color: active ? p.accent : p.text3, weight: active ? FontWeight.w700 : FontWeight.w400)),
          ),
      ]);
    }

    return Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
      for (var r = 0; r < cells.rows.length; r++)
        Padding(
          padding: EdgeInsets.only(bottom: grid ? 3 : 0),
          child: Wrap(spacing: 3, runSpacing: 6, children: [for (var c = 0; c < cells.rows[r].length; c++) cell(r, c)]),
        ),
    ]);
  }
}

// --------------------------------------------------------------------- flow

IconData flowIcon(String name) => switch (name) {
      'code' => CupertinoIcons.chevron_left_slash_chevron_right,
      'doc' => CupertinoIcons.doc_text,
      'gear' => CupertinoIcons.gear_alt_fill,
      'cube' => CupertinoIcons.cube_box_fill,
      'play' => CupertinoIcons.play_circle_fill,
      'screen' => CupertinoIcons.desktopcomputer,
      'keyboard' => CupertinoIcons.keyboard,
      'person' => CupertinoIcons.person_fill,
      'check' => CupertinoIcons.checkmark_seal_fill,
      'x' => CupertinoIcons.xmark_octagon_fill,
      'arrow' => CupertinoIcons.arrow_right_circle_fill,
      'question' => CupertinoIcons.question_circle_fill,
      'repeat' => CupertinoIcons.repeat,
      'box' => CupertinoIcons.archivebox_fill,
      'chat' => CupertinoIcons.chat_bubble_text_fill,
      'cpu' => CupertinoIcons.memories,
      'bolt' => CupertinoIcons.bolt_fill,
      'flag' => CupertinoIcons.flag_fill,
      'book' => CupertinoIcons.book_fill,
      'split' => CupertinoIcons.arrow_branch,
      _ => CupertinoIcons.circle_fill,
    };

/// A process shown as stages; a highlight travels along them on its own and
/// a tap on a stage explains it.
class FlowSteps extends StatefulWidget {
  final Map<String, dynamic> b;
  const FlowSteps({super.key, required this.b});

  @override
  State<FlowSteps> createState() => _FlowStepsState();
}

class _FlowStepsState extends State<FlowSteps> {
  int _active = 0;
  Timer? _t;
  bool _auto = true;

  List<Map<String, dynamic>> get _steps => (widget.b['steps'] as List).cast<Map<String, dynamic>>();

  @override
  void initState() {
    super.initState();
    _t = Timer.periodic(const Duration(milliseconds: 2200), (_) {
      if (_auto && mounted) setState(() => _active = (_active + 1) % _steps.length);
    });
  }

  @override
  void dispose() {
    _t?.cancel();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final steps = _steps;
    final title = widget.b['title'] as String? ?? '';
    Widget node(int i) {
      final on = i == _active;
      final passed = i < _active;
      final st = steps[i];
      return Tappable(
        onTap: () => setState(() {
          _active = i;
          _auto = false;
        }),
        child: AnimatedContainer(
          duration: const Duration(milliseconds: 350),
          curve: Curves.easeOutCubic,
          width: 108,
          padding: const EdgeInsets.symmetric(vertical: 12, horizontal: 8),
          decoration: BoxDecoration(
            color: on ? p.accent : (passed ? p.accentSoft : p.surface2),
            borderRadius: BorderRadius.circular(Radii.m),
            boxShadow: on ? [BoxShadow(color: p.accent.withValues(alpha: 0.35), blurRadius: 14, offset: const Offset(0, 4))] : null,
          ),
          child: Column(mainAxisSize: MainAxisSize.min, children: [
            AnimatedScale(
              scale: on ? 1.15 : 1,
              duration: const Duration(milliseconds: 350),
              child: Icon(flowIcon(st['icon'] as String), size: 26, color: on ? p.onAccent : p.accent),
            ),
            const SizedBox(height: 6),
            Text(st['title'] as String,
                textAlign: TextAlign.center,
                maxLines: 2,
                style: AppText.ui(12.5, weight: FontWeight.w600, color: on ? p.onAccent : p.text, height: 1.25)),
          ]),
        ),
      );
    }

    Widget arrow(int i) => AnimatedContainer(
          duration: const Duration(milliseconds: 350),
          padding: const EdgeInsets.symmetric(horizontal: 2),
          child: Icon(CupertinoIcons.chevron_right, size: 16, color: i < _active ? p.accent : p.text3),
        );

    return Container(
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: p.surface,
        borderRadius: BorderRadius.circular(Radii.l),
        border: Border.all(color: p.separator, width: 0.5),
      ),
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        if (title.isNotEmpty) ...[
          Text(title, style: AppText.ui(15, weight: FontWeight.w700, color: p.text)),
          const SizedBox(height: 12),
        ],
        SingleChildScrollView(
          scrollDirection: Axis.horizontal,
          child: Row(crossAxisAlignment: CrossAxisAlignment.center, children: [
            for (var i = 0; i < steps.length; i++) ...[node(i), if (i < steps.length - 1) arrow(i)],
          ]),
        ),
        const SizedBox(height: 12),
        AnimatedSwitcher(
          duration: const Duration(milliseconds: 250),
          child: Container(
            key: ValueKey(_active),
            width: double.infinity,
            padding: const EdgeInsets.all(12),
            decoration: BoxDecoration(color: p.accentSoft, borderRadius: BorderRadius.circular(Radii.m)),
            child: AppMarkdown('**${_active + 1}. ${steps[_active]['title']}** — ${steps[_active]['md']}', fontSize: 14.5),
          ),
        ),
      ]),
    );
  }
}

// ---------------------------------------------------------------- scenarios

/// The same program with different inputs: which lines run and what it prints.
class Scenarios extends StatefulWidget {
  final Map<String, dynamic> b;
  final String lang;
  const Scenarios({super.key, required this.b, required this.lang});

  @override
  State<Scenarios> createState() => _ScenariosState();
}

class _ScenariosState extends State<Scenarios> {
  int _i = 0;

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final cases = (widget.b['cases'] as List).cast<Map<String, dynamic>>();
    final c = cases[_i];
    final title = widget.b['title'] as String? ?? '';
    return Container(
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: p.surface,
        borderRadius: BorderRadius.circular(Radii.l),
        border: Border.all(color: p.teal.withValues(alpha: 0.4)),
      ),
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        Row(children: [
          Icon(CupertinoIcons.slider_horizontal_3, size: 18, color: p.teal),
          const SizedBox(width: 8),
          Expanded(child: Text(title.isEmpty ? s.t('learn.scenarios') : title, style: AppText.ui(15, weight: FontWeight.w700, color: p.text))),
        ]),
        const SizedBox(height: 10),
        Wrap(spacing: 8, runSpacing: 8, children: [
          for (var k = 0; k < cases.length; k++)
            TagChip(cases[k]['label'] as String, selected: k == _i, onTap: () => setState(() => _i = k)),
        ]),
        const SizedBox(height: 10),
        CodePanel(
          code: widget.b['code'] as String,
          lang: widget.lang,
          highlight: {for (final l in (c['lines'] as List)) l as int},
        ),
        const SizedBox(height: 8),
        OutputBox(text: c['output'] as String, stdin: c['stdin'] as String?),
        if ((c['note'] as String? ?? '').isNotEmpty) ...[
          const SizedBox(height: 8),
          AppMarkdown(c['note'] as String, fontSize: 14.5),
        ],
      ]),
    );
  }
}

// -------------------------------------------------------------------- range

/// Builds a Kotlin range from controls and shows the numbers it contains.
class RangeExplorer extends StatefulWidget {
  const RangeExplorer({super.key});

  @override
  State<RangeExplorer> createState() => _RangeExplorerState();
}

class _RangeExplorerState extends State<RangeExplorer> {
  int _a = 1, _b = 10, _step = 1;
  String _op = '..';

  List<int> get _values {
    final out = <int>[];
    switch (_op) {
      case '..':
        for (var i = _a; i <= _b; i += _step) {
          out.add(i);
        }
      case '..<':
        for (var i = _a; i < _b; i += _step) {
          out.add(i);
        }
      case 'downTo':
        for (var i = _a; i >= _b; i -= _step) {
          out.add(i);
        }
    }
    return out;
  }

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final values = _values.toSet();
    final expr = switch (_op) {
      'downTo' => '$_a downTo $_b',
      '..<' => '$_a..<$_b',
      _ => '$_a..$_b',
    } + (_step > 1 ? ' step $_step' : '');
    final lo = math.min(_a, _b), hi = math.max(_a, _b);
    Widget stepper(String label, int v, ValueChanged<int> set) => Row(mainAxisSize: MainAxisSize.min, children: [
          Text(label, style: AppText.ui(13, color: p.text2)),
          const SizedBox(width: 4),
          IconTap(CupertinoIcons.minus, size: 14, filled: true, onTap: () => setState(() => set(v - 1))),
          SizedBox(width: 30, child: Text('$v', textAlign: TextAlign.center, style: AppText.mono(15, color: p.text, weight: FontWeight.w600))),
          IconTap(CupertinoIcons.plus, size: 14, filled: true, onTap: () => setState(() => set(v + 1))),
        ]);
    return Container(
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: p.surface,
        borderRadius: BorderRadius.circular(Radii.l),
        border: Border.all(color: p.accent.withValues(alpha: 0.35)),
      ),
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        Row(children: [
          Icon(CupertinoIcons.slider_horizontal_below_rectangle, size: 18, color: p.accent),
          const SizedBox(width: 8),
          Text(s.t('learn.rangeTitle'), style: AppText.ui(15, weight: FontWeight.w700, color: p.text)),
        ]),
        const SizedBox(height: 12),
        CupertinoSlidingSegmentedControl<String>(
          groupValue: _op,
          children: {
            for (final o in const ['..', '..<', 'downTo']) o: Padding(padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6), child: Text(o, style: AppText.mono(14, color: p.text))),
          },
          onValueChanged: (v) => setState(() {
            _op = v ?? '..';
            if ((_op == 'downTo') == (_a < _b)) {
              final t = _a;
              _a = _b;
              _b = t;
            }
          }),
        ),
        const SizedBox(height: 10),
        Wrap(spacing: 16, runSpacing: 8, children: [
          stepper(s.t('learn.rangeFrom'), _a, (v) => _a = v.clamp(0, 20)),
          stepper(s.t('learn.rangeTo'), _b, (v) => _b = v.clamp(0, 20)),
          stepper('step', _step, (v) => _step = v.clamp(1, 5)),
        ]),
        const SizedBox(height: 14),
        CodePanel(code: 'for (i in $expr) {\n    print("\$i ")\n}', lang: 'kotlin', title: 'Main.kt'),
        const SizedBox(height: 12),
        Wrap(spacing: 5, runSpacing: 5, children: [
          for (var i = lo; i <= hi; i++)
            AnimatedContainer(
              duration: const Duration(milliseconds: 250),
              width: 34,
              height: 34,
              alignment: Alignment.center,
              decoration: BoxDecoration(
                color: values.contains(i) ? p.accent : p.surface2,
                borderRadius: BorderRadius.circular(8),
              ),
              child: Text('$i', style: AppText.mono(13.5, weight: FontWeight.w600, color: values.contains(i) ? p.onAccent : p.text3)),
            ),
        ]),
        const SizedBox(height: 10),
        OutputBox(text: _values.isEmpty ? '' : '${_values.join(' ')} '),
        if (_values.isEmpty)
          Padding(
            padding: const EdgeInsets.only(top: 8),
            child: Text(s.t('learn.rangeEmpty'), style: AppText.ui(13.5, color: p.warning)),
          ),
      ]),
    );
  }
}
