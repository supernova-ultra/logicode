/// Browser clipboard and select-all for the code editor.
///
/// On the web the editor talks to the browser through a hidden one-line
/// `<input>` that only holds the current line. Left to the browser, Ctrl+A
/// selects just that line and a pasted multi-line snippet loses its line
/// breaks. This bridge handles those keys and the native `copy`, `cut` and
/// `paste` events itself, using the event's own clipboard data, so it needs no
/// clipboard permission. On other platforms it does nothing.
library;

export 'editor_bridge_stub.dart' if (dart.library.js_interop) 'editor_bridge_web.dart';
