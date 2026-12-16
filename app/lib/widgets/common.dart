import 'dart:async';
import 'dart:math' as math;

import 'package:flutter/cupertino.dart';
import 'package:flutter/services.dart';

import '../core/l10n.dart';
import '../core/theme.dart';

/// Press feedback (dim on press) and a pointer cursor on desktop/web.
class Tappable extends StatefulWidget {
  final Widget child;
  final VoidCallback? onTap;
  final VoidCallback? onLongPress;
  final double pressedOpacity;
  final HitTestBehavior behavior;
  final String? tooltip;

  const Tappable({
    super.key,
    required this.child,
    this.onTap,
    this.onLongPress,
    this.pressedOpacity = 0.55,
    this.behavior = HitTestBehavior.opaque,
    this.tooltip,
  });

  @override
  State<Tappable> createState() => _TappableState();
}

class _TappableState extends State<Tappable> {
  bool _down = false;

  @override
  Widget build(BuildContext context) {
    final enabled = widget.onTap != null || widget.onLongPress != null;
    Widget child = AnimatedOpacity(
      duration: Duration(milliseconds: _down ? 60 : 180),
      opacity: _down ? widget.pressedOpacity : (enabled ? 1 : 0.4),
      child: widget.child,
    );
    child = GestureDetector(
      behavior: widget.behavior,
      onTapDown: enabled ? (_) => setState(() => _down = true) : null,
      onTapUp: enabled ? (_) => setState(() => _down = false) : null,
      onTapCancel: enabled ? () => setState(() => _down = false) : null,
      onTap: widget.onTap,
      onLongPress: widget.onLongPress,
      child: child,
    );
    child = MouseRegion(cursor: enabled ? SystemMouseCursors.click : MouseCursor.defer, child: child);
    if (widget.tooltip != null) child = Semantics(label: widget.tooltip, button: true, child: child);
    return child;
  }
}

/// A rounded surface.
class AppCard extends StatelessWidget {
  final Widget child;
  final EdgeInsetsGeometry padding;
  final Color? color;
  final double radius;
  final VoidCallback? onTap;
  final Border? border;

  const AppCard({
    super.key,
    required this.child,
    this.padding = const EdgeInsets.all(Gap.l),
    this.color,
    this.radius = Radii.l,
    this.onTap,
    this.border,
  });

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final box = Container(
      padding: padding,
      decoration: BoxDecoration(
        color: color ?? p.surface,
        borderRadius: BorderRadius.circular(radius),
        border: border,
        boxShadow: p.isDark ? null : [BoxShadow(color: p.shadow, blurRadius: 12, offset: const Offset(0, 2))],
      ),
      child: child,
    );
    return onTap == null ? box : Tappable(onTap: onTap, pressedOpacity: 0.7, child: box);
  }
}

class DifficultyBadge extends StatelessWidget {
  final String difficulty;
  final bool compact;
  const DifficultyBadge(this.difficulty, {super.key, this.compact = false});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final c = p.difficulty(difficulty);
    return Container(
      padding: EdgeInsets.symmetric(horizontal: compact ? 7 : 9, vertical: compact ? 2 : 3),
      decoration: BoxDecoration(color: c.withValues(alpha: 0.14), borderRadius: BorderRadius.circular(Radii.pill)),
      child: Text(
        S.of(context).t('diff.$difficulty'),
        style: AppText.ui(compact ? 11.5 : 12.5, weight: FontWeight.w600, color: c),
      ),
    );
  }
}

class TagChip extends StatelessWidget {
  final String label;
  final bool selected;
  final VoidCallback? onTap;
  final Widget? leading;
  const TagChip(this.label, {super.key, this.selected = false, this.onTap, this.leading});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    return Tappable(
      onTap: onTap,
      child: AnimatedContainer(
        duration: const Duration(milliseconds: 180),
        padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
        decoration: BoxDecoration(
          color: selected ? p.accent : p.surface2,
          borderRadius: BorderRadius.circular(Radii.pill),
        ),
        child: Row(mainAxisSize: MainAxisSize.min, children: [
          if (leading != null) ...[leading!, const SizedBox(width: 5)],
          Text(
            label,
            style: AppText.ui(13, weight: FontWeight.w500, color: selected ? p.onAccent : p.text),
          ),
        ]),
      ),
    );
  }
}

/// Small grey caption above a group, iOS style.
class SectionLabel extends StatelessWidget {
  final String text;
  final Widget? trailing;
  final EdgeInsetsGeometry padding;
  const SectionLabel(this.text, {super.key, this.trailing, this.padding = const EdgeInsets.fromLTRB(4, 0, 4, 8)});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    return Padding(
      padding: padding,
      child: Row(children: [
        Expanded(
          child: Text(text.toUpperCase(), style: AppText.ui(12.5, weight: FontWeight.w600, color: p.text2, spacing: 0.4)),
        ),
        ?trailing,
      ]),
    );
  }
}

enum ButtonKind { filled, tinted, plain, success }

class AppButton extends StatelessWidget {
  final String label;
  final IconData? icon;
  final VoidCallback? onPressed;
  final ButtonKind kind;
  final bool loading;
  final bool dense;
  final bool expand;

  const AppButton({
    super.key,
    required this.label,
    this.icon,
    this.onPressed,
    this.kind = ButtonKind.filled,
    this.loading = false,
    this.dense = false,
    this.expand = false,
  });

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final (bg, fg) = switch (kind) {
      ButtonKind.filled => (p.accent, p.onAccent),
      ButtonKind.success => (p.success, const Color(0xFFFFFFFF)),
      ButtonKind.tinted => (p.accentSoft, p.accent),
      ButtonKind.plain => (const Color(0x00000000), p.accent),
    };
    final h = dense ? 34.0 : 44.0;
    final content = Row(
      mainAxisSize: expand ? MainAxisSize.max : MainAxisSize.min,
      mainAxisAlignment: MainAxisAlignment.center,
      children: [
        if (loading)
          SizedBox(width: 16, height: 16, child: CupertinoActivityIndicator(color: fg, radius: 7))
        else if (icon != null)
          Icon(icon, size: dense ? 16 : 18, color: fg),
        if ((loading || icon != null) && label.isNotEmpty) const SizedBox(width: 7),
        if (label.isNotEmpty)
          Flexible(
            child: Text(label,
                overflow: TextOverflow.ellipsis,
                style: AppText.ui(dense ? 14 : 15.5, weight: FontWeight.w600, color: fg)),
          ),
      ],
    );
    return Tappable(
      onTap: loading ? null : onPressed,
      child: Container(
        height: h,
        padding: EdgeInsets.symmetric(horizontal: dense ? 12 : 18),
        decoration: BoxDecoration(color: bg, borderRadius: BorderRadius.circular(dense ? 9 : 12)),
        child: content,
      ),
    );
  }
}

/// A square icon button for toolbars.
class IconTap extends StatelessWidget {
  final IconData icon;
  final VoidCallback? onTap;
  final String? tooltip;
  final double size;
  final Color? color;
  final bool filled;
  const IconTap(this.icon, {super.key, this.onTap, this.tooltip, this.size = 20, this.color, this.filled = false});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    return Tappable(
      onTap: onTap,
      tooltip: tooltip,
      child: Container(
        width: 36,
        height: 36,
        decoration: filled ? BoxDecoration(color: p.surface2, borderRadius: BorderRadius.circular(10)) : null,
        alignment: Alignment.center,
        child: Icon(icon, size: size, color: color ?? p.accent),
      ),
    );
  }
}

class ProgressRing extends StatelessWidget {
  final double value;
  final double size;
  final double stroke;
  final Color color;
  final Color track;
  final Widget? child;
  const ProgressRing({
    super.key,
    required this.value,
    required this.color,
    required this.track,
    this.size = 64,
    this.stroke = 7,
    this.child,
  });

  @override
  Widget build(BuildContext context) {
    return SizedBox(
      width: size,
      height: size,
      child: TweenAnimationBuilder<double>(
        tween: Tween(begin: 0, end: value.clamp(0, 1)),
        duration: const Duration(milliseconds: 700),
        curve: Curves.easeOutCubic,
        builder: (_, v, c) => CustomPaint(painter: _RingPainter(v, color, track, stroke), child: c),
        child: Center(child: child),
      ),
    );
  }
}

class _RingPainter extends CustomPainter {
  final double v;
  final Color color, track;
  final double stroke;
  _RingPainter(this.v, this.color, this.track, this.stroke);

  @override
  void paint(Canvas canvas, Size size) {
    final r = (math.min(size.width, size.height) - stroke) / 2;
    final c = size.center(Offset.zero);
    final base = Paint()
      ..color = track
      ..style = PaintingStyle.stroke
      ..strokeWidth = stroke;
    canvas.drawCircle(c, r, base);
    if (v <= 0) return;
    final arc = Paint()
      ..color = color
      ..style = PaintingStyle.stroke
      ..strokeCap = StrokeCap.round
      ..strokeWidth = stroke;
    canvas.drawArc(Rect.fromCircle(center: c, radius: r), -math.pi / 2, 2 * math.pi * v, false, arc);
  }

  @override
  bool shouldRepaint(_RingPainter o) => o.v != v || o.color != color || o.track != track;
}

class EmptyState extends StatelessWidget {
  final IconData icon;
  final String title;
  final String? body;
  final Widget? action;
  const EmptyState({super.key, required this.icon, required this.title, this.body, this.action});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    return Center(
      child: Padding(
        padding: const EdgeInsets.all(Gap.xxl),
        child: Column(mainAxisSize: MainAxisSize.min, children: [
          Container(
            width: 64,
            height: 64,
            decoration: BoxDecoration(color: p.surface2, shape: BoxShape.circle),
            child: Icon(icon, size: 30, color: p.text2),
          ),
          const SizedBox(height: Gap.l),
          Text(title, textAlign: TextAlign.center, style: AppText.ui(17, weight: FontWeight.w600, color: p.text)),
          if (body != null) ...[
            const SizedBox(height: 6),
            Text(body!, textAlign: TextAlign.center, style: AppText.ui(14.5, color: p.text2, height: 1.4)),
          ],
          if (action != null) ...[const SizedBox(height: Gap.l), action!],
        ]),
      ),
    );
  }
}

/// A thin separator line.
class Hairline extends StatelessWidget {
  final double indent;
  final bool vertical;
  const Hairline({super.key, this.indent = 0, this.vertical = false});

  @override
  Widget build(BuildContext context) {
    final c = Palette.of(context).separator;
    return vertical
        ? Container(width: 0.5, color: c)
        : Container(height: 0.5, margin: EdgeInsets.only(left: indent), color: c);
  }
}

// ------------------------------------------------------------------ toast

OverlayEntry? _toast;
Timer? _toastTimer;

/// Shows a short message at the bottom of the screen.
void showToast(BuildContext context, String message, {IconData icon = CupertinoIcons.checkmark_alt_circle_fill}) {
  final overlay = Overlay.maybeOf(context, rootOverlay: true);
  if (overlay == null) return;
  _toast?.remove();
  _toastTimer?.cancel();
  final p = Palette.of(context);
  final entry = OverlayEntry(
    builder: (ctx) => Positioned(
      left: 0,
      right: 0,
      bottom: MediaQuery.paddingOf(ctx).bottom + 32,
      child: IgnorePointer(
        child: Center(
          child: TweenAnimationBuilder<double>(
            tween: Tween(begin: 0, end: 1),
            duration: const Duration(milliseconds: 220),
            curve: Curves.easeOutCubic,
            builder: (_, v, c) => Opacity(opacity: v, child: Transform.translate(offset: Offset(0, 12 * (1 - v)), child: c)),
            child: Container(
              padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 11),
              decoration: BoxDecoration(
                color: p.isDark ? const Color(0xF23A3A3C) : const Color(0xF21C1C1E),
                borderRadius: BorderRadius.circular(Radii.pill),
              ),
              child: Row(mainAxisSize: MainAxisSize.min, children: [
                Icon(icon, size: 18, color: const Color(0xFFFFFFFF)),
                const SizedBox(width: 8),
                Text(message, style: AppText.ui(14.5, weight: FontWeight.w500, color: const Color(0xFFFFFFFF))),
              ]),
            ),
          ),
        ),
      ),
    ),
  );
  overlay.insert(entry);
  _toast = entry;
  _toastTimer = Timer(const Duration(milliseconds: 1800), () {
    entry.remove();
    if (_toast == entry) _toast = null;
  });
}

Future<void> copyText(BuildContext context, String text) async {
  await Clipboard.setData(ClipboardData(text: text));
  if (context.mounted) showToast(context, S.of(context).t('solution.copied'));
}

/// iOS style confirmation alert. Returns true when confirmed.
Future<bool> confirm(
  BuildContext context, {
  required String title,
  required String body,
  required String ok,
  bool destructive = false,
}) async {
  final s = S.of(context);
  final r = await showCupertinoDialog<bool>(
    context: context,
    barrierDismissible: true,
    builder: (ctx) => CupertinoAlertDialog(
      title: Text(title),
      content: Padding(padding: const EdgeInsets.only(top: 6), child: Text(body)),
      actions: [
        CupertinoDialogAction(onPressed: () => Navigator.pop(ctx, false), child: Text(s.t('common.cancel'))),
        CupertinoDialogAction(
          isDefaultAction: !destructive,
          isDestructiveAction: destructive,
          onPressed: () => Navigator.pop(ctx, true),
          child: Text(ok),
        ),
      ],
    ),
  );
  return r ?? false;
}

String relativeTime(DateTime t, S s) {
  final d = DateTime.now().difference(t);
  if (d.inMinutes < 1) return s.t('time.justNow');
  if (d.inHours < 1) return s.f('time.minutes', {'n': d.inMinutes});
  if (d.inDays < 1) return s.f('time.hours', {'n': d.inHours});
  return s.f('time.days', {'n': d.inDays});
}
