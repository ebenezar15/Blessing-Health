"""Builds the app: injects corpus stats, writes app/artifact.html (body-only, for claude.ai Artifacts) and index.html (standalone)."""
import json, pathlib
root = pathlib.Path(__file__).resolve().parent.parent
src = (root/'app/src.html').read_text()
stats = json.loads((root/'data/corpus-stats.json').read_text())
body = src.replace('__STATS__', json.dumps(stats, separators=(',', ':')))
(root/'app/artifact.html').write_text(body)
(root/'index.html').write_text('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n<style>:root{padding-top:env(safe-area-inset-top,0px);padding-bottom:env(safe-area-inset-bottom,0px)}body{margin:0}[hidden]{display:none!important}</style>\n</head>\n<body>\n' + body + '\n</body>\n</html>\n')
print('built', len(body), 'bytes')
