import 'package:flutter/cupertino.dart';
import 'package:flutter/material.dart' show DefaultMaterialLocalizations;
import 'package:go_router/go_router.dart';

import 'core/l10n.dart';
import 'core/services.dart';
import 'core/theme.dart';
import 'screens/learn/course_screen.dart';
import 'screens/learn/learn_screen.dart';
import 'screens/learn/lesson_screen.dart';
import 'screens/learn/task_screen.dart';
import 'screens/problem/problem_screen.dart';
import 'screens/problems_screen.dart';
import 'screens/progress_screen.dart';
import 'screens/settings_screen.dart';
import 'screens/shell.dart';

GoRouter buildRouter() => GoRouter(
      initialLocation: '/problems',
      routes: [
        StatefulShellRoute.indexedStack(
          builder: (context, state, shell) => AppShell(shell: shell),
          branches: [
            StatefulShellBranch(routes: [
              GoRoute(path: '/problems', pageBuilder: (c, s) => const NoTransitionPage(child: ProblemsScreen())),
            ]),
            StatefulShellBranch(routes: [
              GoRoute(
                path: '/learn',
                pageBuilder: (c, s) => const NoTransitionPage(child: LearnScreen()),
                routes: [
                  GoRoute(
                    path: ':course',
                    pageBuilder: (c, s) => CupertinoPage(
                      key: ValueKey('course-${s.pathParameters['course']}'),
                      child: CourseScreen(id: s.pathParameters['course']!),
                    ),
                  ),
                ],
              ),
            ]),
            StatefulShellBranch(routes: [
              GoRoute(path: '/progress', pageBuilder: (c, s) => const NoTransitionPage(child: ProgressScreen())),
            ]),
            StatefulShellBranch(routes: [
              GoRoute(path: '/settings', pageBuilder: (c, s) => const NoTransitionPage(child: SettingsScreen())),
            ]),
          ],
        ),
        GoRoute(
          path: '/c/:course/:lesson',
          pageBuilder: (c, s) => CupertinoPage(
            key: ValueKey('lesson-${s.pathParameters['lesson']}'),
            child: LessonScreen(course: s.pathParameters['course']!, id: s.pathParameters['lesson']!),
          ),
          routes: [
            GoRoute(
              path: 't/:task',
              pageBuilder: (c, s) => CupertinoPage(
                key: ValueKey('task-${s.pathParameters['task']}'),
                child: TaskScreen(
                  course: s.pathParameters['course']!,
                  lesson: s.pathParameters['lesson']!,
                  task: s.pathParameters['task']!,
                ),
              ),
            ),
          ],
        ),
        GoRoute(
          path: '/p/:slug',
          pageBuilder: (c, s) => CupertinoPage(
            key: ValueKey(s.pathParameters['slug']),
            child: ProblemScreen(slug: s.pathParameters['slug']!),
          ),
        ),
      ],
    );

class LogiCodeApp extends StatefulWidget {
  final AppServices services;
  const LogiCodeApp({super.key, required this.services});

  @override
  State<LogiCodeApp> createState() => _LogiCodeAppState();
}

class _LogiCodeAppState extends State<LogiCodeApp> {
  late final GoRouter _router = buildRouter();

  @override
  Widget build(BuildContext context) {
    final settings = widget.services.settings;
    return AppScope(
      services: widget.services,
      child: ListenableBuilder(
        listenable: settings,
        builder: (context, _) {
          final platformDark = MediaQuery.platformBrightnessOf(context) == Brightness.dark;
          final dark = switch (settings.theme) {
            ThemePref.dark => true,
            ThemePref.light => false,
            ThemePref.system => platformDark,
          };
          final p = dark ? Palette.dark : Palette.light;
          final strings = settings.locale == 'en' ? S.en : S.uz;
          return PaletteScope(
            palette: p,
            child: LocaleScope(
              strings: strings,
              child: CupertinoApp.router(
                title: 'LogiCode',
                debugShowCheckedModeBanner: false,
                routerConfig: _router,
                localizationsDelegates: const [
                  DefaultCupertinoLocalizations.delegate,
                  DefaultMaterialLocalizations.delegate,
                  DefaultWidgetsLocalizations.delegate,
                ],
                theme: CupertinoThemeData(
                  brightness: p.brightness,
                  primaryColor: p.accent,
                  scaffoldBackgroundColor: p.bg,
                  barBackgroundColor: p.surface.withValues(alpha: 0.86),
                  textTheme: CupertinoTextThemeData(
                    primaryColor: p.accent,
                    textStyle: AppText.ui(16, color: p.text),
                    navTitleTextStyle: AppText.ui(17, weight: FontWeight.w600, color: p.text),
                    navLargeTitleTextStyle: AppText.ui(32, weight: FontWeight.w700, color: p.text, spacing: -0.8),
                    navActionTextStyle: AppText.ui(17, color: p.accent),
                    tabLabelTextStyle: AppText.ui(10.5, weight: FontWeight.w500, color: p.text2),
                    actionTextStyle: AppText.ui(17, color: p.accent),
                  ),
                ),
                builder: (context, child) => PaletteScope(
                  palette: p,
                  child: LocaleScope(
                    strings: strings,
                    child: DefaultTextStyle(style: AppText.ui(16, color: p.text), child: child!),
                  ),
                ),
              ),
            ),
          );
        },
      ),
    );
  }
}
