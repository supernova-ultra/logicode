import 'dart:async';
import 'dart:convert';
import 'dart:io';
import 'dart:typed_data';

import 'config.dart';

class SandboxResult {
  final int exitCode;
  final String stdout;
  final String stderr;
  final bool timedOut;
  final bool outputLimitExceeded;
  final Duration wall;

  SandboxResult({
    required this.exitCode,
    required this.stdout,
    required this.stderr,
    required this.timedOut,
    required this.outputLimitExceeded,
    required this.wall,
  });
}

class Limits {
  /// Wall clock limit; the whole process tree is killed when it is exceeded.
  final Duration wall;

  /// RLIMIT_AS in bytes, or null for none.
  final int? addressSpace;

  /// RLIMIT_STACK in bytes.
  final int stack;

  /// RLIMIT_FSIZE: largest file the program may write.
  final int fileSize;

  /// Captured stdout/stderr bytes; beyond this the process is killed.
  final int maxOutput;

  const Limits({
    required this.wall,
    this.addressSpace,
    this.stack = 256 * 1024 * 1024,
    this.fileSize = 64 * 1024 * 1024,
    this.maxOutput = 16 * 1024 * 1024,
  });
}

/// Runs untrusted commands. With bubblewrap the process sees a read-only
/// /usr, the toolchain directories, an empty /tmp and the box directory as
/// /box; it has no network, no access to the host's files and its own PID
/// namespace, so killing the sandbox kills every process it started.
class Sandbox {
  final JudgeConfig cfg;
  Sandbox(this.cfg);

  bool get isolated => cfg.sandbox == 'bwrap';

  /// Absolute paths that must be visible (read-only) inside the sandbox.
  List<String> _readOnlyMounts() {
    final paths = <String>{'/usr', cfg.javaHome, cfg.kotlinHome, cfg.cacheDir};
    for (final etc in ['/etc/alternatives', '/etc/ld.so.cache', '/etc/java-21-openjdk']) {
      paths.add(etc);
    }
    return [
      for (final p in paths)
        if (FileSystemEntity.typeSync(p) != FileSystemEntityType.notFound && !p.startsWith('/usr/')) p,
    ];
  }

  Future<SandboxResult> run(
    List<String> cmd, {
    required String boxDir,
    required Limits limits,
    Map<String, String> env = const {},
    String? stdin,
  }) async {
    final prlimit = [
      '/usr/bin/prlimit',
      '--nproc=${cfg.nprocLimit}',
      '--fsize=${limits.fileSize}',
      '--nofile=256',
      '--stack=${limits.stack}',
      '--core=0',
      if (limits.addressSpace != null) '--as=${limits.addressSpace}',
      // CPU seconds: a backstop against busy loops if the wall timer fails.
      '--cpu=${limits.wall.inSeconds + 2}',
      '--',
    ];
    final baseEnv = {
      'PATH': '/usr/bin:/bin',
      'HOME': '/tmp',
      'LANG': 'C.UTF-8',
      'LC_ALL': 'C.UTF-8',
      'JAVA_HOME': cfg.javaHome,
      ...env,
    };

    final String exe;
    final List<String> args;
    if (isolated) {
      exe = '/usr/bin/bwrap';
      args = [
        '--unshare-all',
        '--die-with-parent',
        '--new-session',
        '--ro-bind', '/usr', '/usr',
        '--symlink', 'usr/lib', '/lib',
        '--symlink', 'usr/lib64', '/lib64',
        '--symlink', 'usr/bin', '/bin',
        for (final p in _readOnlyMounts()) ...['--ro-bind', p, p],
        '--proc', '/proc',
        '--dev', '/dev',
        '--tmpfs', '/tmp',
        '--bind', boxDir, '/box',
        '--chdir', '/box',
        '--clearenv',
        for (final e in baseEnv.entries) ...['--setenv', e.key, e.value],
        '--',
        ...prlimit,
        ...cmd,
      ];
    } else {
      exe = prlimit.first;
      args = [...prlimit.skip(1), ...cmd];
    }

    final sw = Stopwatch()..start();
    final proc = await Process.start(
      exe,
      args,
      workingDirectory: boxDir,
      environment: isolated ? const {} : baseEnv,
      includeParentEnvironment: false,
    );
    if (stdin != null && stdin.isNotEmpty) {
      // A program that never reads its input closes the pipe early; that is fine.
      proc.stdin.add(utf8.encode(stdin));
      unawaited(proc.stdin.flush().then((_) => proc.stdin.close()).catchError((_) {}));
    } else {
      unawaited(proc.stdin.close().catchError((_) {}));
    }

    var timedOut = false;
    var outputLimit = false;
    var captured = 0;
    final out = BytesBuilder(copy: false);
    final err = BytesBuilder(copy: false);

    void onData(BytesBuilder sink, List<int> data) {
      if (outputLimit) return;
      captured += data.length;
      if (captured > limits.maxOutput) {
        outputLimit = true;
        proc.kill(ProcessSignal.sigkill);
        return;
      }
      sink.add(data);
    }

    final outDone = proc.stdout.listen((d) => onData(out, d)).asFuture<void>();
    final errDone = proc.stderr.listen((d) => onData(err, d)).asFuture<void>();
    final timer = Timer(limits.wall, () {
      timedOut = true;
      proc.kill(ProcessSignal.sigkill);
    });
    final code = await proc.exitCode;
    timer.cancel();
    await Future.wait([outDone, errDone]).timeout(const Duration(seconds: 2), onTimeout: () => []);
    sw.stop();
    return SandboxResult(
      exitCode: code,
      stdout: utf8.decode(out.takeBytes(), allowMalformed: true),
      stderr: utf8.decode(err.takeBytes(), allowMalformed: true),
      timedOut: timedOut,
      outputLimitExceeded: outputLimit,
      wall: sw.elapsed,
    );
  }
}
