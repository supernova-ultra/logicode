import 'package:flutter/cupertino.dart';
import 'package:google_fonts/google_fonts.dart';

/// Colors of the app, modelled on the iOS system palette.
@immutable
class Palette {
  final Brightness brightness;
  final Color bg; // grouped background behind cards
  final Color surface; // cards, panels
  final Color surface2; // fills, inputs, secondary panels
  final Color surface3; // pressed / hovered fills
  final Color separator;
  final Color text;
  final Color text2;
  final Color text3;
  final Color accent;
  final Color accentSoft;
  final Color onAccent;
  final Color success;
  final Color warning;
  final Color danger;
  final Color teal;
  final Color editorBg;
  final Color shadow;

  const Palette({
    required this.brightness,
    required this.bg,
    required this.surface,
    required this.surface2,
    required this.surface3,
    required this.separator,
    required this.text,
    required this.text2,
    required this.text3,
    required this.accent,
    required this.accentSoft,
    required this.onAccent,
    required this.success,
    required this.warning,
    required this.danger,
    required this.teal,
    required this.editorBg,
    required this.shadow,
  });

  bool get isDark => brightness == Brightness.dark;

  static const light = Palette(
    brightness: Brightness.light,
    bg: Color(0xFFF2F2F7),
    surface: Color(0xFFFFFFFF),
    surface2: Color(0xFFF2F2F7),
    surface3: Color(0xFFE5E5EA),
    separator: Color(0x333C3C43),
    text: Color(0xFF1C1C1E),
    text2: Color(0x993C3C43),
    text3: Color(0x4D3C3C43),
    accent: Color(0xFF5856D6),
    accentSoft: Color(0x1F5856D6),
    onAccent: Color(0xFFFFFFFF),
    success: Color(0xFF28A745),
    warning: Color(0xFFF08C00),
    danger: Color(0xFFFF3B30),
    teal: Color(0xFF0FA3B8),
    editorBg: Color(0xFFFFFFFF),
    shadow: Color(0x14000000),
  );

  static const dark = Palette(
    brightness: Brightness.dark,
    bg: Color(0xFF000000),
    surface: Color(0xFF1C1C1E),
    surface2: Color(0xFF2C2C2E),
    surface3: Color(0xFF3A3A3C),
    separator: Color(0x5C545458),
    text: Color(0xFFFFFFFF),
    text2: Color(0x99EBEBF5),
    text3: Color(0x4DEBEBF5),
    accent: Color(0xFF7D7AFF),
    accentSoft: Color(0x2E7D7AFF),
    onAccent: Color(0xFFFFFFFF),
    success: Color(0xFF30D158),
    warning: Color(0xFFFF9F0A),
    danger: Color(0xFFFF453A),
    teal: Color(0xFF40C8E0),
    editorBg: Color(0xFF16161A),
    shadow: Color(0x00000000),
  );

  Color difficulty(String d) => switch (d) {
        'beginner' => teal,
        'easy' => success,
        'medium' => warning,
        _ => danger,
      };

  static Palette of(BuildContext context) =>
      context.dependOnInheritedWidgetOfExactType<PaletteScope>()?.palette ?? light;
}

class PaletteScope extends InheritedWidget {
  final Palette palette;
  const PaletteScope({super.key, required this.palette, required super.child});

  @override
  bool updateShouldNotify(PaletteScope old) => old.palette != palette;
}

/// Typography. Inter is close to the iOS system font and renders the same on
/// Android, Linux and the web. Code uses IBM Plex Mono, which has no
/// ligatures, so `->` or `!=` look exactly as typed.
abstract final class AppText {
  static String? _ui;
  static String? _mono;

  static String? get uiFamily => _ui ??= GoogleFonts.inter().fontFamily;
  static String? get monoFamily => _mono ??= GoogleFonts.ibmPlexMono().fontFamily;

  static TextStyle ui(double size, {FontWeight weight = FontWeight.w400, Color? color, double? height, double? spacing}) =>
      TextStyle(
        fontFamily: uiFamily,
        fontSize: size,
        fontWeight: weight,
        color: color,
        height: height,
        letterSpacing: spacing ?? (size >= 20 ? -0.4 : (size >= 15 ? -0.2 : 0)),
      );

  static TextStyle mono(double size, {Color? color, FontWeight weight = FontWeight.w400, double? height}) =>
      TextStyle(fontFamily: monoFamily, fontSize: size, color: color, fontWeight: weight, height: height ?? 1.45);
}

/// Spacing and radii used everywhere, so the layout keeps one rhythm.
abstract final class Gap {
  static const xs = 4.0;
  static const s = 8.0;
  static const m = 12.0;
  static const l = 16.0;
  static const xl = 24.0;
  static const xxl = 32.0;
}

abstract final class Radii {
  static const s = 8.0;
  static const m = 12.0;
  static const l = 16.0;
  static const pill = 100.0;
}

/// Width at which the layout switches from phone to tablet/desktop.
const wideBreakpoint = 900.0;

bool isWide(BuildContext context) => MediaQuery.sizeOf(context).width >= wideBreakpoint;
