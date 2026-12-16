import 'dart:io';

/// Paths to toolchains and sandbox settings. Everything can be overridden with
/// environment variables so the same binary works on a dev machine and in the
/// Docker image.
class JudgeConfig {
  final String javaHome;
  final String kotlinHome;
  final String gxx;
  final String python;
  final String node;

  /// Directory for per-run temporary boxes.
  final String workRoot;

  /// Directory for long-lived caches (C++ precompiled header).
  final String cacheDir;

  /// `bwrap` (default) or `none`. `none` is only for development machines
  /// without bubblewrap: it still applies rlimits but no isolation.
  final String sandbox;

  final int maxParallel;

  /// RLIMIT_NPROC for sandboxed processes. It counts every process/thread of
  /// the user that runs the judge, so run the judge as a dedicated user.
  final int nprocLimit;

  const JudgeConfig({
    required this.javaHome,
    required this.kotlinHome,
    required this.gxx,
    required this.python,
    required this.node,
    required this.workRoot,
    required this.cacheDir,
    required this.sandbox,
    required this.maxParallel,
    required this.nprocLimit,
  });

  factory JudgeConfig.fromEnv() {
    final env = Platform.environment;
    String pick(String key, String fallback) {
      final v = env[key];
      return (v == null || v.isEmpty) ? fallback : v;
    }

    final home = env['HOME'] ?? '/root';
    final cpus = Platform.numberOfProcessors;
    return JudgeConfig(
      javaHome: pick('LC_JAVA_HOME', _firstExisting([
        '/usr/lib/jvm/java-21-openjdk-amd64',
        '/usr/lib/jvm/java-21-openjdk',
        '/opt/java/openjdk',
      ])),
      kotlinHome: pick('LC_KOTLIN_HOME', _firstExisting(['$home/development/kotlinc', '/opt/kotlinc'])),
      gxx: pick('LC_GXX', '/usr/bin/g++'),
      python: pick('LC_PYTHON', '/usr/bin/python3'),
      node: pick('LC_NODE', '/usr/bin/node'),
      workRoot: pick('LC_WORK_DIR', '${Directory.systemTemp.path}/logicode-judge'),
      cacheDir: pick('LC_CACHE_DIR', '$home/.cache/logicode-judge'),
      sandbox: pick('LC_SANDBOX', 'bwrap'),
      maxParallel: int.parse(pick('LC_PARALLEL', '${(cpus / 2).ceil().clamp(1, 16)}')),
      nprocLimit: int.parse(pick('LC_NPROC', '4096')),
    );
  }

  String get java => '$javaHome/bin/java';
  String get javac => '$javaHome/bin/javac';
  String get kotlinc => '$kotlinHome/bin/kotlinc-native-image';
  String get kotlinStdlib => '$kotlinHome/lib/kotlin-stdlib.jar';

  /// C++ precompiled header directory (contains bits/stdc++.h.gch).
  String get pchDir => '$cacheDir/pch';

  static String _firstExisting(List<String> candidates) {
    for (final c in candidates) {
      if (Directory(c).existsSync()) return c;
    }
    return candidates.first;
  }
}
