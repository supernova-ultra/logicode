import 'package:flutter/cupertino.dart';
import 'package:go_router/go_router.dart';

import '../core/l10n.dart';
import '../core/services.dart';
import '../core/theme.dart';
import '../widgets/common.dart';

class _NavItem {
  final IconData icon;
  final IconData activeIcon;
  final String label;
  const _NavItem(this.icon, this.activeIcon, this.label);
}

/// Sidebar on wide screens, tab bar on phones.
class AppShell extends StatelessWidget {
  final StatefulNavigationShell shell;
  const AppShell({super.key, required this.shell});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final items = [
      _NavItem(CupertinoIcons.square_list, CupertinoIcons.square_list_fill, s.t('nav.problems')),
      _NavItem(CupertinoIcons.book, CupertinoIcons.book_fill, s.t('nav.learn')),
      _NavItem(CupertinoIcons.chart_bar, CupertinoIcons.chart_bar_fill, s.t('nav.progress')),
      _NavItem(CupertinoIcons.gear, CupertinoIcons.gear_solid, s.t('nav.settings')),
    ];
    void go(int i) => shell.goBranch(i, initialLocation: i == shell.currentIndex);

    if (isWide(context)) {
      return ColoredBox(
        color: p.bg,
        child: Row(children: [
          _Sidebar(items: items, current: shell.currentIndex, onSelect: go),
          const Hairline(vertical: true),
          Expanded(child: shell),
        ]),
      );
    }
    return CupertinoPageScaffold(
      backgroundColor: p.bg,
      child: Column(children: [
        Expanded(child: shell),
        CupertinoTabBar(
          currentIndex: shell.currentIndex,
          onTap: go,
          activeColor: p.accent,
          inactiveColor: p.text2,
          backgroundColor: p.surface.withValues(alpha: 0.92),
          border: Border(top: BorderSide(color: p.separator, width: 0.5)),
          items: [
            for (final it in items)
              BottomNavigationBarItem(icon: Icon(it.icon), activeIcon: Icon(it.activeIcon), label: it.label),
          ],
        ),
      ]),
    );
  }
}

class LogoMark extends StatelessWidget {
  final double size;
  const LogoMark({super.key, this.size = 34});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    return Container(
      width: size,
      height: size,
      decoration: BoxDecoration(
        borderRadius: BorderRadius.circular(size * 0.27),
        gradient: LinearGradient(
          begin: Alignment.topLeft,
          end: Alignment.bottomRight,
          colors: [p.accent, const Color(0xFF00C7BE)],
        ),
      ),
      child: const CustomPaint(painter: _LogoPainter()),
    );
  }
}

/// The white mark of the app icon: code chevrons around a small binary tree.
/// Same unit-square geometry as tools/logo.py, which draws the platform icons.
class _LogoPainter extends CustomPainter {
  const _LogoPainter();

  @override
  void paint(Canvas canvas, Size size) {
    final s = size.width;
    Offset at(double x, double y) => Offset(x * s, y * s);
    final stroke = Paint()
      ..color = const Color(0xFFFFFFFF)
      ..style = PaintingStyle.stroke
      ..strokeCap = StrokeCap.round
      ..strokeJoin = StrokeJoin.round
      ..strokeWidth = 0.055 * s;
    canvas.drawPath(
        Path()
          ..moveTo(0.295 * s, 0.335 * s)
          ..lineTo(0.17 * s, 0.5 * s)
          ..lineTo(0.295 * s, 0.665 * s),
        stroke);
    canvas.drawPath(
        Path()
          ..moveTo(0.705 * s, 0.335 * s)
          ..lineTo(0.83 * s, 0.5 * s)
          ..lineTo(0.705 * s, 0.665 * s),
        stroke);
    final root = at(0.5, 0.375), left = at(0.385, 0.625), right = at(0.615, 0.625);
    stroke.strokeWidth = 0.04 * s;
    canvas.drawLine(root, left, stroke);
    canvas.drawLine(root, right, stroke);
    final fill = Paint()..color = const Color(0xFFFFFFFF);
    canvas.drawCircle(root, 0.058 * s, fill);
    canvas.drawCircle(left, 0.052 * s, fill);
    canvas.drawCircle(right, 0.052 * s, fill);
  }

  @override
  bool shouldRepaint(_LogoPainter oldDelegate) => false;
}

class _Sidebar extends StatelessWidget {
  final List<_NavItem> items;
  final int current;
  final ValueChanged<int> onSelect;
  const _Sidebar({required this.items, required this.current, required this.onSelect});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final s = S.of(context);
    final services = AppScope.of(context);
    return Container(
      width: 232,
      color: p.surface,
      child: SafeArea(
        right: false,
        child: Padding(
          padding: const EdgeInsets.fromLTRB(Gap.m, Gap.l, Gap.m, Gap.l),
          child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
            Padding(
              padding: const EdgeInsets.fromLTRB(6, 4, 6, Gap.xl),
              child: Row(children: [
                const LogoMark(),
                const SizedBox(width: 10),
                Text('LogiCode', style: AppText.ui(19, weight: FontWeight.w700, color: p.text)),
              ]),
            ),
            for (var i = 0; i < items.length; i++)
              Padding(
                padding: const EdgeInsets.only(bottom: 2),
                child: Tappable(
                  onTap: () => onSelect(i),
                  pressedOpacity: 0.7,
                  child: AnimatedContainer(
                    duration: const Duration(milliseconds: 160),
                    padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 9),
                    decoration: BoxDecoration(
                      color: i == current ? p.accentSoft : const Color(0x00000000),
                      borderRadius: BorderRadius.circular(10),
                    ),
                    child: Row(children: [
                      Icon(i == current ? items[i].activeIcon : items[i].icon,
                          size: 20, color: i == current ? p.accent : p.text2),
                      const SizedBox(width: 12),
                      Text(items[i].label,
                          style: AppText.ui(15,
                              weight: i == current ? FontWeight.w600 : FontWeight.w500,
                              color: i == current ? p.accent : p.text)),
                    ]),
                  ),
                ),
              ),
            const Spacer(),
            ListenableBuilder(
              listenable: services.progress,
              builder: (context, _) {
                final total = services.repo.index.problems.length;
                final solved = services.repo.index.problems.where((x) => services.progress.isSolved(x.slug)).length;
                return Container(
                  padding: const EdgeInsets.all(Gap.m),
                  decoration: BoxDecoration(color: p.surface2, borderRadius: BorderRadius.circular(Radii.m)),
                  child: Row(children: [
                    ProgressRing(
                      value: total == 0 ? 0 : solved / total,
                      size: 38,
                      stroke: 5,
                      color: p.accent,
                      track: p.surface3,
                    ),
                    const SizedBox(width: 10),
                    Expanded(
                      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
                        Text('$solved / $total', style: AppText.ui(15, weight: FontWeight.w700, color: p.text)),
                        Text(s.t('list.status.solved'), style: AppText.ui(12.5, color: p.text2)),
                      ]),
                    ),
                  ]),
                );
              },
            ),
          ]),
        ),
      ),
    );
  }
}
