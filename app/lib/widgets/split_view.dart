import 'package:flutter/cupertino.dart';

import '../core/theme.dart';

/// Two panes with a draggable divider. [initial] is the first pane's share.
class SplitView extends StatefulWidget {
  final Widget first;
  final Widget second;
  final Axis axis;
  final double initial;
  final double minFirst;
  final double minSecond;
  final double gap;

  const SplitView({
    super.key,
    required this.first,
    required this.second,
    this.axis = Axis.horizontal,
    this.initial = 0.5,
    this.minFirst = 240,
    this.minSecond = 240,
    this.gap = 8,
  });

  @override
  State<SplitView> createState() => _SplitViewState();
}

class _SplitViewState extends State<SplitView> {
  late double _ratio = widget.initial;
  bool _hover = false;
  bool _drag = false;

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final horizontal = widget.axis == Axis.horizontal;
    return LayoutBuilder(builder: (context, box) {
      final total = (horizontal ? box.maxWidth : box.maxHeight) - widget.gap;
      final minR = (widget.minFirst / total).clamp(0.05, 0.95);
      final maxR = (1 - widget.minSecond / total).clamp(minR, 0.95);
      final ratio = _ratio.clamp(minR, maxR);
      final firstSize = total * ratio;
      final active = _hover || _drag;

      final handle = MouseRegion(
        cursor: horizontal ? SystemMouseCursors.resizeColumn : SystemMouseCursors.resizeRow,
        onEnter: (_) => setState(() => _hover = true),
        onExit: (_) => setState(() => _hover = false),
        child: GestureDetector(
          behavior: HitTestBehavior.opaque,
          onPanStart: (_) => setState(() => _drag = true),
          onPanEnd: (_) => setState(() => _drag = false),
          onPanCancel: () => setState(() => _drag = false),
          onPanUpdate: (d) => setState(() {
            _ratio = (ratio + (horizontal ? d.delta.dx : d.delta.dy) / total).clamp(minR, maxR);
          }),
          onDoubleTap: () => setState(() => _ratio = widget.initial),
          child: SizedBox(
            width: horizontal ? widget.gap : double.infinity,
            height: horizontal ? double.infinity : widget.gap,
            child: Center(
              child: AnimatedContainer(
                duration: const Duration(milliseconds: 150),
                width: horizontal ? (active ? 3 : 0) : 36,
                height: horizontal ? 36 : (active ? 3 : 0),
                decoration: BoxDecoration(
                  color: active ? p.accent : const Color(0x00000000),
                  borderRadius: BorderRadius.circular(2),
                ),
              ),
            ),
          ),
        ),
      );

      final children = [
        SizedBox(
          width: horizontal ? firstSize : null,
          height: horizontal ? null : firstSize,
          child: widget.first,
        ),
        handle,
        Expanded(child: widget.second),
      ];
      return horizontal ? Row(children: children) : Column(children: children);
    });
  }
}
