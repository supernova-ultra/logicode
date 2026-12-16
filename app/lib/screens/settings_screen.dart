import 'package:flutter/cupertino.dart';

import '../core/l10n.dart';
import '../core/languages.dart';
import '../core/services.dart';
import '../core/theme.dart';
import '../widgets/common.dart';
import 'problem/editor_panel.dart' show pickLanguage;
import 'shell.dart' show LogoMark;

class SettingsScreen extends StatefulWidget {
  const SettingsScreen({super.key});

  @override
  State<SettingsScreen> createState() => _SettingsScreenState();
}

class _SettingsScreenState extends State<SettingsScreen> {
  late final _server = TextEditingController(text: AppScope.of(context).settings.serverUrl);
  bool _checking = false;
  Map<String, dynamic>? _health;
  bool _failed = false;

  @override
  void dispose() {
    _server.dispose();
    super.dispose();
  }

  Future<void> _check() async {
    final sv = AppScope.of(context);
    sv.settings.serverUrl = _server.text;
    setState(() {
      _checking = true;
      _failed = false;
      _health = null;
    });
    try {
      final h = await sv.judge.health();
      setState(() => _health = h);
    } catch (_) {
      setState(() => _failed = true);
    } finally {
      if (mounted) setState(() => _checking = false);
    }
  }

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final sv = AppScope.of(context);
    final st = sv.settings;

    Widget section(String title, List<Widget> children) => CupertinoListSection.insetGrouped(
          header: Text(title.toUpperCase(), style: AppText.ui(12.5, weight: FontWeight.w600, color: p.text2, spacing: 0.4)),
          backgroundColor: p.bg,
          decoration: BoxDecoration(color: p.surface, borderRadius: BorderRadius.circular(Radii.m)),
          separatorColor: p.separator,
          margin: const EdgeInsets.fromLTRB(Gap.l, 0, Gap.l, Gap.s),
          children: children,
        );

    Widget seg<T extends Object>(T value, Map<T, String> items, ValueChanged<T> on) => CupertinoSlidingSegmentedControl<T>(
          groupValue: value,
          backgroundColor: p.surface2,
          thumbColor: p.isDark ? p.surface3 : p.surface,
          onValueChanged: (v) {
            if (v != null) on(v);
          },
          children: {
            for (final e in items.entries)
              e.key: Padding(
                padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 2),
                child: Text(e.value, style: AppText.ui(13, weight: FontWeight.w500, color: p.text)),
              ),
          },
        );

    TextStyle title = AppText.ui(16, color: p.text);

    return CupertinoPageScaffold(
      backgroundColor: p.bg,
      child: ListenableBuilder(
        listenable: st,
        builder: (context, _) => CustomScrollView(slivers: [
          CupertinoSliverNavigationBar(largeTitle: Text(s.t('settings.title')), backgroundColor: p.bg.withValues(alpha: 0.9), border: null),
          SliverToBoxAdapter(
            child: Center(
              child: ConstrainedBox(
                constraints: const BoxConstraints(maxWidth: 720),
                child: Column(children: [
                  section(s.t('settings.appearance'), [
                    CupertinoListTile(
                      title: Text(s.t('settings.theme'), style: title),
                      trailing: seg<ThemePref>(st.theme, {
                        ThemePref.system: s.t('settings.theme.system'),
                        ThemePref.light: s.t('settings.theme.light'),
                        ThemePref.dark: s.t('settings.theme.dark'),
                      }, (v) => st.theme = v),
                    ),
                    CupertinoListTile(
                      title: Text(s.t('settings.language'), style: title),
                      trailing: seg<String>(st.locale, {'uz': 'O\'zbekcha', 'en': 'English'}, (v) => st.locale = v),
                    ),
                  ]),
                  section(s.t('settings.coding'), [
                    CupertinoListTile(
                      title: Text(s.t('settings.defaultLang'), style: title),
                      additionalInfo: Text(CodeLang.byId(st.defaultLang).name, style: AppText.ui(15, color: p.text2)),
                      trailing: const CupertinoListTileChevron(),
                      onTap: () => pickLanguage(context, st.defaultLang, (v) => st.defaultLang = v),
                    ),
                    CupertinoListTile(
                      title: Text(s.t('settings.fontSize'), style: title),
                      trailing: Row(mainAxisSize: MainAxisSize.min, children: [
                        IconTap(CupertinoIcons.minus, size: 16, filled: true, onTap: () => st.fontSize = st.fontSize - 1),
                        SizedBox(
                          width: 40,
                          child: Text('${st.fontSize.round()}', textAlign: TextAlign.center, style: AppText.ui(16, weight: FontWeight.w600, color: p.text)),
                        ),
                        IconTap(CupertinoIcons.plus, size: 16, filled: true, onTap: () => st.fontSize = st.fontSize + 1),
                      ]),
                    ),
                  ]),
                  section(s.t('settings.server'), [
                    Padding(
                      padding: const EdgeInsets.all(Gap.l),
                      child: Column(crossAxisAlignment: CrossAxisAlignment.stretch, children: [
                        Text(s.t('settings.serverUrl'), style: AppText.ui(13, weight: FontWeight.w500, color: p.text2)),
                        const SizedBox(height: 6),
                        CupertinoTextField(
                          controller: _server,
                          keyboardType: TextInputType.url,
                          autocorrect: false,
                          style: AppText.mono(14, color: p.text),
                          padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 11),
                          decoration: BoxDecoration(color: p.surface2, borderRadius: BorderRadius.circular(Radii.s)),
                          onSubmitted: (_) => _check(),
                        ),
                        const SizedBox(height: Gap.m),
                        Row(children: [
                          AppButton(label: s.t('settings.serverCheck'), kind: ButtonKind.tinted, dense: true, loading: _checking, onPressed: _check),
                          const SizedBox(width: Gap.m),
                          if (_health != null)
                            Expanded(
                              child: Text(s.f('settings.serverOk', {'n': _health!['problems'] ?? 0}),
                                  style: AppText.ui(14, weight: FontWeight.w500, color: p.success)),
                            ),
                          if (_failed)
                            Expanded(child: Text(s.t('settings.serverFail'), style: AppText.ui(14, weight: FontWeight.w500, color: p.danger))),
                        ]),
                        if (_health != null) ...[
                          const SizedBox(height: Gap.m),
                          Text(s.t('settings.compilers'), style: AppText.ui(13, weight: FontWeight.w500, color: p.text2)),
                          const SizedBox(height: 4),
                          for (final l in (_health!['languages'] as List? ?? const []).cast<Map<String, dynamic>>())
                            Padding(
                              padding: const EdgeInsets.symmetric(vertical: 2),
                              child: Row(children: [
                                SizedBox(width: 96, child: Text('${l['name']}', style: AppText.ui(14, weight: FontWeight.w500, color: p.text))),
                                Expanded(child: Text('${l['version']}', style: AppText.mono(12.5, color: p.text2))),
                              ]),
                            ),
                        ],
                      ]),
                    ),
                  ]),
                  section(s.t('settings.data'), [
                    CupertinoListTile(
                      title: Text(s.t('settings.resetProgress'), style: AppText.ui(16, color: p.danger)),
                      onTap: () async {
                        final ok = await confirm(
                          context,
                          title: s.t('settings.resetProgress'),
                          body: s.t('settings.resetProgress.body'),
                          ok: s.t('common.delete'),
                          destructive: true,
                        );
                        if (ok) await sv.progress.reset();
                      },
                    ),
                  ]),
                  const SizedBox(height: Gap.xl),
                  const LogoMark(size: 52),
                  const SizedBox(height: Gap.m),
                  Text('LogiCode', style: AppText.ui(18, weight: FontWeight.w700, color: p.text)),
                  const SizedBox(height: 2),
                  Text(s.t('app.tagline'), textAlign: TextAlign.center, style: AppText.ui(14, color: p.text2)),
                  const SizedBox(height: 2),
                  Text('${s.t('settings.version')} 0.1.0', style: AppText.ui(13, color: p.text3)),
                  const SizedBox(height: Gap.xxl * 2),
                ]),
              ),
            ),
          ),
        ]),
      ),
    );
  }
}
