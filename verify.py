from pathlib import Path
import sys,hashlib,json
if sys.version_info<(3,10):raise SystemExit("Requires Python 3.10+")
base=Path(__file__).resolve().parent
manifest=json.loads((base/'manifest.json').read_text('utf8'))
for name,digest in manifest['sha256'].items():
    path=(base/name).resolve()
    if not path.is_relative_to(base) or not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest()!=digest:
        raise SystemExit('Missing or changed: '+name)
print('MA2 Product Filter',manifest['version'],'OK:',len(manifest['sha256']),'files')
