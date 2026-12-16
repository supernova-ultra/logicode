import 'package:flutter/cupertino.dart';

import '../../core/l10n.dart';
import '../../core/models.dart';
import '../../core/theme.dart';
import '../../widgets/common.dart';
import 'workspace.dart';

/// Bottom panel on wide screens: test cases and results in two tabs.
class ConsolePanel extends StatelessWidget {
  final Workspace ws;
  final VoidCallback? onNext;
  const ConsolePanel({super.key, required this.ws, this.onNext});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    return ListenableBuilder(
      listenable: ws,
      builder: (context, _) => Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
        Container(
          height: 42,
          padding: const EdgeInsets.symmetric(horizontal: Gap.s),
          child: Row(children: [
            _TabButton(
              icon: CupertinoIcons.checkmark_square,
              label: s.t('tab.testcases'),
              selected: ws.consoleTab == 0,
              onTap: () => ws.setConsoleTab(0),
            ),
            _TabButton(
              icon: CupertinoIcons.chevron_left_slash_chevron_right,
              label: s.t('tab.result'),
              selected: ws.consoleTab == 1,
              onTap: () => ws.setConsoleTab(1),
              badge: ws.result == null || ws.busy ? null : (ws.result!.accepted ? p.success : p.danger),
            ),
          ]),
        ),
        const Hairline(),
        Expanded(
          child: ws.consoleTab == 0
              ? SingleChildScrollView(padding: const EdgeInsets.all(Gap.l), child: TestCasesEditor(ws: ws))
              : SingleChildScrollView(padding: const EdgeInsets.all(Gap.l), child: ResultView(ws: ws, onNext: onNext)),
        ),
      ]),
    );
  }
}

class _TabButton extends StatelessWidget {
  final IconData icon;
  final String label;
  final bool selected;
  final VoidCallback onTap;
  final Color? badge;
  const _TabButton({required this.icon, required this.label, required this.selected, required this.onTap, this.badge});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    return Tappable(
      onTap: onTap,
      child: Container(
        padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
        margin: const EdgeInsets.only(right: 4),
        decoration: BoxDecoration(
          color: selected ? p.surface2 : const Color(0x00000000),
          borderRadius: BorderRadius.circular(8),
        ),
        child: Row(mainAxisSize: MainAxisSize.min, children: [
          Icon(icon, size: 16, color: selected ? p.text : p.text2),
          const SizedBox(width: 6),
          Text(label, style: AppText.ui(13.5, weight: FontWeight.w600, color: selected ? p.text : p.text2)),
          if (badge != null) ...[
            const SizedBox(width: 6),
            Container(width: 7, height: 7, decoration: BoxDecoration(color: badge, shape: BoxShape.circle)),
          ],
        ]),
      ),
    );
  }
}

/// Case chips plus one text field per parameter.
class TestCasesEditor extends StatelessWidget {
  final Workspace ws;
  const TestCasesEditor({super.key, required this.ws});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final sel = ws.selectedCase.clamp(0, ws.cases.length - 1);
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Wrap(spacing: 8, runSpacing: 8, crossAxisAlignment: WrapCrossAlignment.center, children: [
        for (var i = 0; i < ws.cases.length; i++)
          _CaseChip(
            label: s.f('console.case', {'n': i + 1}),
            selected: i == sel,
            onTap: () => ws.selectCase(i),
            onRemove: ws.cases.length > 1 ? () => ws.removeCase(i) : null,
          ),
        if (ws.cases.length < 8) IconTap(CupertinoIcons.plus, size: 18, filled: true, tooltip: s.t('console.addCase'), onTap: ws.addCase),
        if (!ws.casesAreExamples)
          Tappable(
            onTap: ws.resetCases,
            child: Padding(
              padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 6),
              child: Text(s.t('console.resetCases'), style: AppText.ui(13, weight: FontWeight.w500, color: p.accent)),
            ),
          ),
      ]),
      const SizedBox(height: Gap.m),
      for (final prm in ws.problem.params) ...[
        Text('${prm.name} =', style: AppText.mono(12.5, color: p.text2)),
        const SizedBox(height: 5),
        _ParamField(
          key: ValueKey('${ws.cases.length}-$sel-${prm.name}-${ws.cases[sel][prm.name]?.hashCode}'),
          initial: ws.cases[sel][prm.name] ?? '',
          onChanged: (v) => ws.editCase(sel, prm.name, v),
        ),
        const SizedBox(height: Gap.m),
      ],
    ]);
  }
}

class _ParamField extends StatefulWidget {
  final String initial;
  final ValueChanged<String> onChanged;
  const _ParamField({super.key, required this.initial, required this.onChanged});

  @override
  State<_ParamField> createState() => _ParamFieldState();
}

class _ParamFieldState extends State<_ParamField> {
  late final _c = TextEditingController(text: widget.initial);

  @override
  void dispose() {
    _c.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    return CupertinoTextField(
      controller: _c,
      onChanged: widget.onChanged,
      minLines: 1,
      maxLines: 6,
      autocorrect: false,
      enableSuggestions: false,
      style: AppText.mono(14, color: p.text),
      padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 10),
      decoration: BoxDecoration(color: p.surface2, borderRadius: BorderRadius.circular(Radii.s)),
    );
  }
}

class _CaseChip extends StatelessWidget {
  final String label;
  final bool selected;
  final VoidCallback onTap;
  final VoidCallback? onRemove;
  final Color? dot;
  const _CaseChip({required this.label, required this.selected, required this.onTap, this.onRemove, this.dot});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    return Tappable(
      onTap: onTap,
      child: AnimatedContainer(
        duration: const Duration(milliseconds: 150),
        padding: EdgeInsets.fromLTRB(12, 7, onRemove != null && selected ? 6 : 12, 7),
        decoration: BoxDecoration(
          color: selected ? p.surface3 : p.surface2,
          borderRadius: BorderRadius.circular(9),
        ),
        child: Row(mainAxisSize: MainAxisSize.min, children: [
          if (dot != null) ...[
            Container(width: 7, height: 7, decoration: BoxDecoration(color: dot, shape: BoxShape.circle)),
            const SizedBox(width: 6),
          ],
          Text(label, style: AppText.ui(13.5, weight: FontWeight.w600, color: selected ? p.text : p.text2)),
          if (onRemove != null && selected) ...[
            const SizedBox(width: 4),
            Tappable(onTap: onRemove, child: Icon(CupertinoIcons.xmark_circle_fill, size: 16, color: p.text3)),
          ],
        ]),
      ),
    );
  }
}

/// Verdict, statistics and per-case details.
class ResultView extends StatelessWidget {
  final Workspace ws;
  final VoidCallback? onNext;
  const ResultView({super.key, required this.ws, this.onNext});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    if (ws.busy) {
      return Padding(
        padding: const EdgeInsets.symmetric(vertical: Gap.xxl),
        child: Column(children: [
          const CupertinoActivityIndicator(radius: 13),
          const SizedBox(height: Gap.m),
          Text(ws.submitting ? s.t('console.submitting') : s.t('console.running'),
              style: AppText.ui(14.5, color: p.text2)),
        ]),
      );
    }
    if (ws.error != null) {
      final msg = ws.error == 'network' ? s.t('error.network') : s.f('error.server', {'m': ws.error!});
      return _Banner(icon: CupertinoIcons.wifi_exclamationmark, color: p.danger, text: msg);
    }
    final r = ws.result;
    if (r == null) {
      return Padding(
        padding: const EdgeInsets.symmetric(vertical: Gap.xl),
        child: Text(s.t('console.runHint'), textAlign: TextAlign.center, style: AppText.ui(14.5, color: p.text2)),
      );
    }

    final ok = r.accepted;
    final color = ok ? p.success : p.danger;
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Row(crossAxisAlignment: CrossAxisAlignment.center, children: [
        Icon(ok ? CupertinoIcons.checkmark_seal_fill : CupertinoIcons.xmark_octagon_fill, color: color, size: 26),
        const SizedBox(width: 10),
        Expanded(
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(s.t('verdict.${r.verdict}'), style: AppText.ui(20, weight: FontWeight.w700, color: color)),
            if (r.verdict != 'compile_error')
              Text(s.f('console.passed', {'a': r.passed, 'b': r.total}), style: AppText.ui(13.5, color: p.text2)),
          ]),
        ),
      ]),
      const SizedBox(height: 6),
      Text(s.t('verdict.${r.verdict}.sub'), style: AppText.ui(14, color: p.text2, height: 1.4)),
      if (ok && ws.resultIsSubmit && (r.runtimeMs != null || r.memoryKb != null)) ...[
        const SizedBox(height: Gap.m),
        Row(children: [
          if (r.runtimeMs != null)
            Expanded(child: _Stat(icon: CupertinoIcons.timer, label: s.t('console.runtime'), value: '${r.runtimeMs!.toStringAsFixed(r.runtimeMs! < 10 ? 2 : 0)} ms')),
          if (r.runtimeMs != null && r.memoryKb != null) const SizedBox(width: Gap.s),
          if (r.memoryKb != null)
            Expanded(child: _Stat(icon: CupertinoIcons.memories, label: s.t('console.memory'), value: '${(r.memoryKb! / 1024).toStringAsFixed(1)} MB')),
        ]),
      ],
      if (ok && ws.resultIsSubmit && onNext != null) ...[
        const SizedBox(height: Gap.m),
        AppButton(label: s.t('list.next'), icon: CupertinoIcons.arrow_right, kind: ButtonKind.tinted, onPressed: onNext),
      ],
      if (r.compileOutput != null) ...[
        const SizedBox(height: Gap.m),
        if (r.signatureError) ...[
          _Banner(icon: CupertinoIcons.exclamationmark_triangle_fill, color: p.warning, text: s.t('console.signatureHint')),
          const SizedBox(height: Gap.s),
        ],
        _MonoBox(label: s.t('console.compileOutput'), text: r.compileOutput!, tint: p.danger),
      ],
      if (r.cases.isNotEmpty) ...[
        const SizedBox(height: Gap.l),
        if (ws.resultIsSubmit)
          Text(s.t('console.lastFailed'), style: AppText.ui(13, weight: FontWeight.w600, color: p.text2))
        else
          Wrap(spacing: 8, runSpacing: 8, children: [
            for (var i = 0; i < r.cases.length; i++)
              _CaseChip(
                label: s.f('console.case', {'n': i + 1}),
                selected: i == ws.selectedResultCase.clamp(0, r.cases.length - 1),
                dot: r.cases[i].verdict == 'accepted' ? p.success : (r.cases[i].verdict == 'not_run' ? p.text3 : p.danger),
                onTap: () => ws.selectResultCase(i),
              ),
          ]),
        const SizedBox(height: Gap.m),
        _CaseDetails(c: r.cases[ws.resultIsSubmit ? 0 : ws.selectedResultCase.clamp(0, r.cases.length - 1)], ws: ws),
      ],
    ]);
  }
}

class _CaseDetails extends StatelessWidget {
  final CaseResult c;
  final Workspace ws;
  const _CaseDetails({required this.c, required this.ws});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final wrong = c.verdict == 'wrong_answer';
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      if (c.verdict == 'not_run')
        Text(s.t('console.notRun'), style: AppText.ui(14, color: p.text2))
      else if (c.verdict != 'accepted' && !wrong)
        Padding(
          padding: const EdgeInsets.only(bottom: Gap.s),
          child: Text(s.t('verdict.${c.verdict}'), style: AppText.ui(14.5, weight: FontWeight.w600, color: p.danger)),
        ),
      if (c.error != null) ...[_MonoBox(label: s.t('console.error'), text: c.error!, tint: p.danger), const SizedBox(height: Gap.s)],
      _MonoBox(label: s.t('console.input'), text: c.input.entries.map((e) => '${e.key} =\n${e.value}').join('\n\n')),
      if (c.actual != null) ...[
        const SizedBox(height: Gap.s),
        _MonoBox(label: s.t('console.actual'), text: c.actual!, tint: wrong ? p.danger : null),
      ],
      const SizedBox(height: Gap.s),
      if (c.expected != null)
        _MonoBox(label: s.t('console.expected'), text: c.expected!, tint: wrong ? p.success : null)
      else if (c.verdict != 'not_run')
        _Banner(icon: CupertinoIcons.info_circle_fill, color: p.warning, text: s.t('console.unknownExpected')),
      if (c.stdout.trim().isNotEmpty) ...[
        const SizedBox(height: Gap.s),
        _MonoBox(label: s.t('console.stdout'), text: c.stdout.trimRight()),
      ],
    ]);
  }
}

class _MonoBox extends StatelessWidget {
  final String label;
  final String text;
  final Color? tint;
  const _MonoBox({required this.label, required this.text, this.tint});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    return Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
      Text(label, style: AppText.ui(12.5, weight: FontWeight.w600, color: p.text2)),
      const SizedBox(height: 5),
      Container(
        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 10),
        decoration: BoxDecoration(
          color: tint != null ? tint!.withValues(alpha: 0.09) : p.surface2,
          borderRadius: BorderRadius.circular(Radii.s),
        ),
        child: SingleChildScrollView(
          scrollDirection: Axis.horizontal,
          child: Text(text, style: AppText.mono(13.5, color: tint ?? p.text)),
        ),
      ),
    ]);
  }
}

class _Stat extends StatelessWidget {
  final IconData icon;
  final String label;
  final String value;
  const _Stat({required this.icon, required this.label, required this.value});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    return Container(
      padding: const EdgeInsets.all(Gap.m),
      decoration: BoxDecoration(color: p.surface2, borderRadius: BorderRadius.circular(Radii.m)),
      child: Row(children: [
        Icon(icon, size: 18, color: p.text2),
        const SizedBox(width: 8),
        Expanded(
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Text(label, style: AppText.ui(12, color: p.text2)),
            Text(value, style: AppText.ui(16, weight: FontWeight.w700, color: p.text)),
          ]),
        ),
      ]),
    );
  }
}

class _Banner extends StatelessWidget {
  final IconData icon;
  final Color color;
  final String text;
  const _Banner({required this.icon, required this.color, required this.text});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    return Container(
      padding: const EdgeInsets.all(Gap.m),
      decoration: BoxDecoration(color: color.withValues(alpha: 0.1), borderRadius: BorderRadius.circular(Radii.m)),
      child: Row(crossAxisAlignment: CrossAxisAlignment.start, children: [
        Icon(icon, size: 18, color: color),
        const SizedBox(width: 8),
        Expanded(child: Text(text, style: AppText.ui(14, color: p.text, height: 1.4))),
      ]),
    );
  }
}
