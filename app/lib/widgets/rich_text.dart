import 'package:flutter/cupertino.dart';
import 'package:flutter/material.dart' show SelectableText;
import 'package:flutter/services.dart';
import 'package:flutter_markdown_plus/flutter_markdown_plus.dart';
import 'package:re_highlight/re_highlight.dart';

import '../core/languages.dart';
import '../core/syntax.dart';
import '../core/theme.dart';
import 'common.dart';

export '../core/syntax.dart' show codeTheme;

final _highlight = Highlight()
  ..registerLanguages({for (final l in CodeLang.all) l.id: l.mode});

/// Syntax highlighted spans for [code].
TextSpan highlightCode(String code, String langId, TextStyle base, Palette p) {
  try {
    final result = _highlight.highlight(code: code, language: langId);
    final renderer = TextSpanRenderer(base, codeTheme(p));
    result.render(renderer);
    return renderer.span ?? TextSpan(text: code, style: base);
  } catch (_) {
    return TextSpan(text: code, style: base);
  }
}

/// Read-only code block with highlighting, horizontal scroll and a copy button.
class CodeBlock extends StatelessWidget {
  final String code;
  final String langId;
  final double fontSize;
  final bool showCopy;
  const CodeBlock({super.key, required this.code, required this.langId, this.fontSize = 13, this.showCopy = true});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final base = AppText.mono(fontSize, color: p.text);
    return Container(
      width: double.infinity,
      decoration: BoxDecoration(
        color: p.isDark ? const Color(0xFF16161A) : const Color(0xFFF7F7FA),
        borderRadius: BorderRadius.circular(Radii.m),
        border: Border.all(color: p.separator, width: 0.5),
      ),
      child: Stack(children: [
        SingleChildScrollView(
          scrollDirection: Axis.horizontal,
          padding: const EdgeInsets.fromLTRB(14, 12, 44, 12),
          child: SelectableText.rich(highlightCode(code.trimRight(), langId, base, p)),
        ),
        if (showCopy)
          Positioned(
            top: 4,
            right: 4,
            child: IconTap(CupertinoIcons.doc_on_doc, size: 17, color: p.text2, onTap: () => copyText(context, code)),
          ),
      ]),
    );
  }
}

/// Markdown in the app's typography. Fenced code blocks are highlighted.
class AppMarkdown extends StatelessWidget {
  final String data;
  final double fontSize;
  const AppMarkdown(this.data, {super.key, this.fontSize = 15.5});

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final body = AppText.ui(fontSize, color: p.text, height: 1.55);
    final sheet = MarkdownStyleSheet(
      p: body,
      a: body.copyWith(color: p.accent),
      strong: body.copyWith(fontWeight: FontWeight.w700),
      em: body.copyWith(fontStyle: FontStyle.italic),
      code: AppText.mono(fontSize - 2, color: p.isDark ? const Color(0xFFFF9F8A) : const Color(0xFFC41A16))
          .copyWith(backgroundColor: p.surface2),
      h1: AppText.ui(fontSize + 8, weight: FontWeight.w700, color: p.text),
      h2: AppText.ui(fontSize + 4, weight: FontWeight.w700, color: p.text),
      h3: AppText.ui(fontSize + 2, weight: FontWeight.w700, color: p.text, height: 1.3),
      h3Padding: const EdgeInsets.only(top: 10),
      h4: AppText.ui(fontSize + 0.5, weight: FontWeight.w600, color: p.text),
      listBullet: body.copyWith(color: p.text2),
      listIndent: 22,
      blockSpacing: 12,
      blockquote: body.copyWith(color: p.text2),
      blockquoteDecoration: BoxDecoration(
        color: p.accentSoft,
        borderRadius: BorderRadius.circular(Radii.s),
        border: Border(left: BorderSide(color: p.accent, width: 3)),
      ),
      blockquotePadding: const EdgeInsets.fromLTRB(14, 10, 12, 10),
      codeblockDecoration: BoxDecoration(
        color: p.isDark ? const Color(0xFF16161A) : const Color(0xFFF7F7FA),
        borderRadius: BorderRadius.circular(Radii.m),
        border: Border.all(color: p.separator, width: 0.5),
      ),
      codeblockPadding: const EdgeInsets.all(12),
      tableBody: body,
      tableHead: body.copyWith(fontWeight: FontWeight.w600),
      tableBorder: TableBorder.all(color: p.separator, width: 0.5),
      tableCellsPadding: const EdgeInsets.symmetric(horizontal: 10, vertical: 6),
      // Columns size to their content; a wide table scrolls sideways on a phone
      // instead of breaking words letter by letter.
      tableColumnWidth: const IntrinsicColumnWidth(),
      horizontalRuleDecoration: BoxDecoration(border: Border(top: BorderSide(color: p.separator, width: 0.5))),
    );
    return MarkdownBody(
      data: data,
      styleSheet: sheet,
      selectable: true,
      syntaxHighlighter: _MdHighlighter(p, fontSize - 2),
      // ignore: deprecated_member_use
      imageBuilder: (uri, title, alt) => ProblemImage(uri: uri, caption: alt),
    );
  }
}

/// A picture from a problem: `<slug>--<name>.webp` in assets/problems/img,
/// with `?dark` when a `<name>.dark.webp` exists for dark mode. Shown with its
/// caption below; a tap opens it full screen for zooming.
class ProblemImage extends StatelessWidget {
  final Uri uri;
  final String? caption;
  const ProblemImage({super.key, required this.uri, this.caption});

  static const _dir = 'assets/problems/img/';

  String _asset(bool dark) {
    final name = uri.path;
    if (!dark || uri.query != 'dark') return '$_dir$name';
    final dot = name.lastIndexOf('.');
    return '$_dir${name.substring(0, dot)}.dark${name.substring(dot)}';
  }

  @override
  Widget build(BuildContext context) {
    final p = Palette.of(context);
    final asset = _asset(p.isDark);
    final text = caption?.trim() ?? '';
    return Padding(
      padding: const EdgeInsets.symmetric(vertical: 4),
      child: Column(crossAxisAlignment: CrossAxisAlignment.start, children: [
        ConstrainedBox(
          constraints: const BoxConstraints(maxWidth: 640),
          child: Semantics(
            image: true,
            label: text,
            child: GestureDetector(
              onTap: () => _openFull(context, asset, text),
              child: MouseRegion(
                cursor: SystemMouseCursors.zoomIn,
                child: ClipRRect(
                  borderRadius: BorderRadius.circular(Radii.m),
                  child: DecoratedBox(
                    position: DecorationPosition.foreground,
                    decoration: BoxDecoration(
                      borderRadius: BorderRadius.circular(Radii.m),
                      border: Border.all(color: p.separator, width: 0.5),
                    ),
                    child: Image.asset(
                      asset,
                      fit: BoxFit.contain,
                      filterQuality: FilterQuality.medium,
                      errorBuilder: (_, _, _) => const SizedBox.shrink(),
                    ),
                  ),
                ),
              ),
            ),
          ),
        ),
        if (text.isNotEmpty)
          Padding(
            padding: const EdgeInsets.only(top: 6, left: 2),
            child: Text(text, style: AppText.ui(13, color: p.text2, height: 1.35)),
          ),
      ]),
    );
  }

  static void _openFull(BuildContext context, String asset, String caption) {
    Navigator.of(context, rootNavigator: true).push(PageRouteBuilder<void>(
      opaque: false,
      barrierColor: const Color(0xE6000000),
      barrierDismissible: true,
      pageBuilder: (context, _, _) => _FullImage(asset: asset, caption: caption),
      transitionsBuilder: (_, a, _, child) => FadeTransition(opacity: a, child: child),
    ));
  }
}

class _FullImage extends StatelessWidget {
  final String asset;
  final String caption;
  const _FullImage({required this.asset, required this.caption});

  @override
  Widget build(BuildContext context) {
    void close() => Navigator.of(context).pop();
    return CallbackShortcuts(
      bindings: {const SingleActivator(LogicalKeyboardKey.escape): close},
      child: Focus(
        autofocus: true,
        child: SafeArea(
          child: Stack(children: [
            Positioned.fill(
              child: GestureDetector(
                onTap: close,
                child: InteractiveViewer(
                  maxScale: 5,
                  child: Center(
                    child: Padding(
                      padding: const EdgeInsets.fromLTRB(16, 56, 16, 72),
                      child: Image.asset(asset, fit: BoxFit.contain),
                    ),
                  ),
                ),
              ),
            ),
            Positioned(
              top: 8,
              right: 8,
              child: CupertinoButton(
                padding: const EdgeInsets.all(10),
                onPressed: close,
                child: const Icon(CupertinoIcons.xmark_circle_fill, color: Color(0xCCFFFFFF), size: 30),
              ),
            ),
            if (caption.isNotEmpty)
              Positioned(
                left: 24,
                right: 24,
                bottom: 20,
                child: Text(caption,
                    textAlign: TextAlign.center, style: AppText.ui(14, color: const Color(0xE6FFFFFF), height: 1.4)),
              ),
          ]),
        ),
      ),
    );
  }
}

class _MdHighlighter extends SyntaxHighlighter {
  final Palette p;
  final double size;
  _MdHighlighter(this.p, this.size);

  @override
  TextSpan format(String source) {
    // Markdown does not tell us the language; Python's grammar reads fine for
    // the pseudo-code and snippets used in editorials.
    return highlightCode(source, 'python', AppText.mono(size, color: p.text), p);
  }
}
