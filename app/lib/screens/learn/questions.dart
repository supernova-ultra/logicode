import 'dart:math' as math;

import 'package:flutter/cupertino.dart';

import '../../core/course.dart';
import '../../core/l10n.dart';
import '../../core/services.dart';
import '../../core/theme.dart';
import '../../widgets/common.dart';
import '../../widgets/rich_text.dart';
import 'blocks.dart';

Question questionFrom(Map<String, dynamic> j) => Question.fromJson(j);

String _norm(String s) => s.replaceAll(RegExp(r'\s+'), '');

/// One question. Calls [onAnswered] once, with whether the first answer was
/// right; then shows the explanation. [seed] reshuffles order questions.
class QuestionView extends StatefulWidget {
  final Question q;
  final String lang;
  final ValueChanged<bool>? onAnswered;
  final bool showFeedback;
  final int seed;
  const QuestionView({super.key, required this.q, required this.lang, this.onAnswered, this.showFeedback = true, this.seed = 0});

  @override
  State<QuestionView> createState() => _QuestionViewState();
}

class _QuestionViewState extends State<QuestionView> {
  int? _picked;
  bool? _correct;
  final _fill = TextEditingController();
  late List<int> _pool;
  final _placed = <int>[];

  @override
  void initState() {
    super.initState();
    _pool = List.generate(widget.q.lines.length, (i) => i)..shuffle(math.Random(widget.seed + widget.q.q.hashCode));
    // Never start already solved.
    if (_pool.length > 1 && _isOrdered(_pool)) _pool = [..._pool.skip(1), _pool.first];
  }

  @override
  void dispose() {
    _fill.dispose();
    super.dispose();
  }

  bool _isOrdered(List<int> idx) {
    final lines = widget.q.lines;
    for (var i = 0; i < idx.length; i++) {
      if (lines[idx[i]] != lines[i]) return false;
    }
    return true;
  }

  void _answer(bool ok) {
    if (_correct != null) return;
    setState(() => _correct = ok);
    widget.onAnswered?.call(ok);
  }

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final q = widget.q;
    final body = switch (q.type) {
      'fill' => _fillView(p, s),
      'order' => _orderView(p, s),
      _ => _choiceView(p, s),
    };
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      AppMarkdown(q.q, fontSize: 16.5),
      if (q.code != null && q.type != 'fill') ...[
        const SizedBox(height: 10),
        CodePanel(code: q.code!, lang: widget.lang),
      ],
      const SizedBox(height: 12),
      body,
      if (_correct != null && widget.showFeedback) ...[
        const SizedBox(height: 12),
        _Feedback(correct: _correct!, why: q.why, answer: _answerText()),
      ],
    ]);
  }

  String? _answerText() {
    final q = widget.q;
    if (_correct == true) return null;
    return switch (q.type) {
      'fill' => q.accepted.first,
      'order' => null,
      _ => q.options[q.answer],
    };
  }

  // ---- choice and output
  Widget _choiceView(Palette p, S s) {
    final q = widget.q;
    final mono = q.type == 'output';
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      for (var i = 0; i < q.options.length; i++)
        Padding(
          padding: const EdgeInsets.only(bottom: 8),
          child: _Option(
            letter: String.fromCharCode(65 + i),
            text: q.options[i],
            mono: mono,
            state: _correct == null
                ? _OptState.idle
                : i == q.answer
                    ? _OptState.right
                    : i == _picked
                        ? _OptState.wrong
                        : _OptState.dim,
            onTap: _correct != null
                ? null
                : () {
                    _picked = i;
                    _answer(i == q.answer);
                  },
          ),
        ),
    ]);
  }

  // ---- fill the blank
  Widget _fillView(Palette p, S s) {
    final q = widget.q;
    final code = q.code ?? '___';
    final lines = code.split('\n');
    final li = lines.indexWhere((l) => l.contains('___'));
    final base = AppText.mono(14.5, color: p.isDark ? const Color(0xFFDCE1F2) : const Color(0xFF24292F), height: 1.6);
    final before = lines.take(li).join('\n');
    final after = lines.skip(li + 1).join('\n');
    final parts = lines[li].split('___');
    final border = _correct == null ? p.accent : (_correct! ? p.success : p.danger);
    void check() {
      final v = _norm(_fill.text);
      if (v.isEmpty) return;
      _answer(q.accepted.any((a) => _norm(a) == v));
    }

    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Container(
        padding: const EdgeInsets.all(14),
        decoration: BoxDecoration(
          color: p.editorBg,
          borderRadius: BorderRadius.circular(Radii.m),
          border: Border.all(color: p.separator, width: 0.5),
        ),
        child: SingleChildScrollView(
          scrollDirection: Axis.horizontal,
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            if (before.isNotEmpty) Text.rich(highlightCode(before, widget.lang, base, p)),
            Row(mainAxisSize: MainAxisSize.min, children: [
              Text.rich(highlightCode(parts[0], widget.lang, base, p)),
              Container(
                width: 120,
                height: 30,
                margin: const EdgeInsets.symmetric(horizontal: 2, vertical: 2),
                child: CupertinoTextField(
                  controller: _fill,
                  enabled: _correct == null,
                  autocorrect: false,
                  enableSuggestions: false,
                  placeholder: '?',
                  textAlign: TextAlign.center,
                  padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 4),
                  style: base.copyWith(fontWeight: FontWeight.w700, color: border),
                  decoration: BoxDecoration(
                    color: border.withValues(alpha: 0.1),
                    borderRadius: BorderRadius.circular(6),
                    border: Border.all(color: border, width: 1.5),
                  ),
                  onSubmitted: (_) => check(),
                ),
              ),
              if (parts.length > 1) Text.rich(highlightCode(parts.sublist(1).join('___'), widget.lang, base, p)),
            ]),
            if (after.isNotEmpty) Text.rich(highlightCode(after, widget.lang, base, p)),
          ]),
        ),
      ),
      if (_correct == null) ...[
        const SizedBox(height: 10),
        Align(alignment: Alignment.centerLeft, child: AppButton(label: s.t('learn.check'), icon: CupertinoIcons.checkmark_alt, dense: true, onPressed: check)),
      ],
    ]);
  }

  // ---- put lines in order
  Widget _orderView(Palette p, S s) {
    final q = widget.q;
    final done = _placed.length == q.lines.length;
    Widget line(int idx, {required VoidCallback? onTap, Color? color}) => Padding(
          padding: const EdgeInsets.only(bottom: 6),
          child: Tappable(
            onTap: onTap,
            child: Container(
              width: double.infinity,
              padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 9),
              decoration: BoxDecoration(
                color: color?.withValues(alpha: 0.12) ?? p.surface,
                borderRadius: BorderRadius.circular(8),
                border: Border.all(color: color ?? p.separator),
              ),
              child: Text.rich(
                highlightCode(q.lines[idx], widget.lang, AppText.mono(14, color: p.text), p),
                softWrap: false,
                overflow: TextOverflow.fade,
              ),
            ),
          ),
        );
    final pool = [for (final i in _pool) if (!_placed.contains(i)) i];
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Text(s.t('learn.orderHint'), style: AppText.ui(13, color: p.text2)),
      const SizedBox(height: 8),
      Container(
        constraints: const BoxConstraints(minHeight: 60),
        padding: const EdgeInsets.all(8),
        decoration: BoxDecoration(
          color: p.surface2,
          borderRadius: BorderRadius.circular(Radii.m),
          border: Border.all(color: p.accent.withValues(alpha: 0.4)),
        ),
        child: Column(children: [
          for (var k = 0; k < _placed.length; k++)
            line(
              _placed[k],
              color: _correct == null ? p.accent : (q.lines[_placed[k]] == q.lines[k] ? p.success : p.danger),
              onTap: _correct != null ? null : () => setState(() => _placed.removeAt(k)),
            ),
          if (_placed.isEmpty)
            Padding(
              padding: const EdgeInsets.all(12),
              child: Text(s.t('learn.orderEmpty'), style: AppText.ui(13.5, color: p.text3)),
            ),
        ]),
      ),
      const SizedBox(height: 10),
      for (final i in pool) line(i, onTap: _correct != null ? null : () => setState(() => _placed.add(i))),
      if (done && _correct == null) ...[
        const SizedBox(height: 6),
        Align(
          alignment: Alignment.centerLeft,
          child: AppButton(label: s.t('learn.check'), icon: CupertinoIcons.checkmark_alt, dense: true, onPressed: () => _answer(_isOrdered(_placed))),
        ),
      ],
      if (_correct == false) ...[
        const SizedBox(height: 10),
        Text(s.t('learn.orderRight'), style: AppText.ui(13.5, weight: FontWeight.w600, color: p.text2)),
        const SizedBox(height: 6),
        CodePanel(code: q.lines.join('\n'), lang: widget.lang),
      ],
      if (_correct != null && q.output != null) ...[
        const SizedBox(height: 8),
        OutputBox(text: q.output!),
      ],
    ]);
  }
}

enum _OptState { idle, right, wrong, dim }

class _Option extends StatelessWidget {
  final String letter;
  final String text;
  final bool mono;
  final _OptState state;
  final VoidCallback? onTap;
  const _Option({required this.letter, required this.text, required this.mono, required this.state, this.onTap});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final (border, fill, badge) = switch (state) {
      _OptState.right => (p.success, p.success.withValues(alpha: 0.12), p.success),
      _OptState.wrong => (p.danger, p.danger.withValues(alpha: 0.12), p.danger),
      _OptState.dim => (p.separator, p.surface, p.text3),
      _OptState.idle => (p.separator, p.surface, p.accent),
    };
    return Tappable(
      onTap: onTap,
      pressedOpacity: 0.7,
      child: AnimatedContainer(
        duration: const Duration(milliseconds: 200),
        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 11),
        decoration: BoxDecoration(
          color: fill,
          borderRadius: BorderRadius.circular(Radii.m),
          border: Border.all(color: border, width: state == _OptState.idle || state == _OptState.dim ? 1 : 2),
        ),
        child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Container(
            width: 26,
            height: 26,
            alignment: Alignment.center,
            decoration: BoxDecoration(color: badge.withValues(alpha: 0.15), borderRadius: BorderRadius.circular(7)),
            child: state == _OptState.right
                ? Icon(CupertinoIcons.checkmark_alt, size: 16, color: badge)
                : state == _OptState.wrong
                    ? Icon(CupertinoIcons.xmark, size: 15, color: badge)
                    : Text(letter, style: AppText.ui(13.5, weight: FontWeight.w700, color: badge)),
          ),
          const SizedBox(width: 12),
          Expanded(
            child: Padding(
              padding: const EdgeInsets.only(top: 3),
              child: mono
                  ? Text(text.isEmpty ? '(bo\'sh)' : text, style: AppText.mono(14, color: p.text, height: 1.45))
                  : AppMarkdown(text, fontSize: 15),
            ),
          ),
        ]),
      ),
    );
  }
}

class _Feedback extends StatelessWidget {
  final bool correct;
  final String why;
  final String? answer;
  const _Feedback({required this.correct, required this.why, this.answer});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final c = correct ? p.success : p.danger;
    return TweenAnimationBuilder<double>(
      tween: Tween(begin: 0, end: 1),
      duration: const Duration(milliseconds: 300),
      curve: Curves.easeOutCubic,
      builder: (_, t, child) => Opacity(opacity: t, child: Transform.translate(offset: Offset(0, 8 * (1 - t)), child: child)),
      child: Container(
        padding: const EdgeInsets.all(14),
        decoration: BoxDecoration(color: c.withValues(alpha: 0.1), borderRadius: BorderRadius.circular(Radii.m)),
        child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
          Row(children: [
            Icon(correct ? CupertinoIcons.checkmark_seal_fill : CupertinoIcons.info_circle_fill, size: 19, color: c),
            const SizedBox(width: 8),
            Text(correct ? s.t('learn.correct') : s.t('learn.wrong'), style: AppText.ui(15.5, weight: FontWeight.w700, color: c)),
          ]),
          if (answer != null) ...[
            const SizedBox(height: 6),
            Text.rich(TextSpan(children: [
              TextSpan(text: '${s.t('learn.rightAnswer')}: ', style: AppText.ui(14.5, color: p.text2)),
              TextSpan(text: answer, style: AppText.mono(14, color: p.text, weight: FontWeight.w600)),
            ])),
          ],
          const SizedBox(height: 6),
          AppMarkdown(why, fontSize: 15),
        ]),
      ),
    );
  }
}

/// A question in the middle of the text: "check yourself" before reading on.
class InlineCheck extends StatelessWidget {
  final Question q;
  final String lang;
  final String keyId;
  const InlineCheck({super.key, required this.q, required this.lang, required this.keyId});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final sv = AppScope.of(context);
    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: p.surface,
        borderRadius: BorderRadius.circular(Radii.l),
        border: Border.all(color: p.warning.withValues(alpha: 0.5), width: 1.5),
      ),
      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        Row(children: [
          Icon(CupertinoIcons.question_diamond_fill, size: 19, color: p.warning),
          const SizedBox(width: 8),
          Text(s.t('learn.checkYourself'), style: AppText.ui(15, weight: FontWeight.w700, color: p.text)),
        ]),
        const SizedBox(height: 10),
        QuestionView(q: q, lang: lang, onAnswered: (_) => sv.learn.markCheck(keyId)),
      ]),
    );
  }
}
