import 'package:flutter/widgets.dart';
import 'package:google_fonts/google_fonts.dart';
import 'package:shared_preferences/shared_preferences.dart';

import 'app.dart';
import 'core/course.dart';
import 'core/services.dart';

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  final prefs = await SharedPreferences.getInstance();
  final repo = ProblemRepository();
  final courses = CourseRepository();
  await Future.wait([repo.load(), courses.load(), _loadFonts()]);
  final progress = ProgressStore(prefs);
  final services = AppServices(Settings(prefs), progress, repo, courses, CourseProgress(prefs, progress, courses));
  runApp(LogiCodeApp(services: services));
}

/// The code editor caches laid-out lines, so a font that arrives after the
/// first frame would leave some lines in the fallback font. Wait for the fonts
/// first, but never block startup for long (offline, slow network).
Future<void> _loadFonts() async {
  try {
    await GoogleFonts.pendingFonts([
      for (final w in [FontWeight.w400, FontWeight.w500, FontWeight.w600, FontWeight.w700]) GoogleFonts.inter(fontWeight: w),
      GoogleFonts.ibmPlexMono(),
      GoogleFonts.ibmPlexMono(fontWeight: FontWeight.w600),
    ]).timeout(const Duration(seconds: 4));
  } catch (_) {
    // Fall back to whatever is available.
  }
}
