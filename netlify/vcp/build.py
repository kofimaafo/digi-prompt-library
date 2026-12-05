"""Build the vcp-assist bundle with Netlify's own packager.

Run from the repository root: python netlify/vcp/build.py
Writes netlify/vcp/zisi/vcp-assist.zip, the archive to upload with runtime nodejs24.x.
"""
from pathlib import Path
from zipfile import ZipFile
import hashlib, subprocess, sys

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / 'netlify' / 'vcp' / 'zisi'
CLI = Path(sys.executable).parent  # node is resolved from PATH, not this path

NODE = r"""
import {createRequire} from 'node:module';
const require = createRequire(process.env.NETLIFY_CLI);
const z = require('@netlify/zip-it-and-ship-it');
const out = await z.zipFunctions(['netlify/functions'], 'netlify/vcp/zisi', {
  basePath: process.cwd(), config: {}, filter: n => n === 'vcp-assist'
});
console.log(JSON.stringify(out.map(f => [f.name, f.runtime, f.size])));
"""


def build(cli: str):
    import os
    env = dict(os.environ, NETLIFY_CLI=cli)
    print(subprocess.run(['node', '--input-type=module', '-e', NODE], cwd=ROOT, env=env, check=True, capture_output=True, text=True).stdout.strip())
    archive = OUT / 'vcp-assist.zip'
    with ZipFile(archive) as z:
        names = z.namelist()
    for required in ['vcp-assist.mjs', '_vcp-blobs.cjs', '___netlify-entry-point.mjs', '___netlify-metadata.json']:
        assert required in names, required
    raw = archive.read_bytes()
    print(f'{archive.name} {len(raw)} bytes sha256={hashlib.sha256(raw).hexdigest()}')
    return archive


if __name__ == '__main__':
    cli = sys.argv[1] if len(sys.argv) > 1 else str(Path.home() / 'AppData/Local/hermes/node/node_modules/netlify-cli/dist/index.js')
    build(cli)
