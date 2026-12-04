"""Builds public/index.html from src/inkboard.html by embedding the libraries in vendor/.
Run scripts/fetch-vendor.sh once first, then: python3 build.py"""
import base64, pathlib
root = pathlib.Path(__file__).parent
src = (root / 'src/inkboard.html').read_text()

def raw(p):
    t = (root / p).read_text()
    # an inline <script> must not contain these, or the browser would end the script early
    assert '</script' not in t.lower() and '<script' not in t.lower(), p
    return t

font = base64.b64encode((root / 'vendor/font/package/files/patrick-hand-latin-400-normal.woff2').read_bytes()).decode()
out = (src
       .replace('/*__HANDFONT__*/', font)
       .replace('/*__MATHJAX_RAW__*/', raw('vendor/mj/package/es5/tex-svg-full.js'))
       .replace('/*__PDFJS_RAW__*/', raw('vendor/pdfjs/package/build/pdf.min.mjs'))
       .replace('/*__PDFJS_WORKER_RAW__*/', raw('vendor/pdfjs/package/build/pdf.worker.min.mjs')))
assert '/*__' not in out.replace('/*__webpack', ''), 'a placeholder was not filled'
(root / 'public/index.html').write_text(out)
print('public/index.html written:', len(out.encode()) // 1024, 'KB')
