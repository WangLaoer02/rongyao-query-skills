"""Offline install. Never overwrite an existing skill."""
from pathlib import Path
import hashlib,json,sys,shutil
root=Path(__file__).resolve().parent
manifest=json.loads((root/'manifest.json').read_text())
files={item['path']:item['sha256'] for item in manifest['files']}
for name,digest in files.items():
    path=root/name
    if path.is_symlink() or hashlib.sha256(path.read_bytes()).hexdigest()!=digest:
        sys.exit('Checksum mismatch: '+name)
print('Verified',len(files),'files')
if sys.argv[1:]==['--check']: sys.exit(0)
if sys.argv[1:]: sys.exit('Usage: python3 install.py [--check]')
dest=Path.home()/'.codex/skills'
for skill in manifest['skills']:
    target=dest/skill
    if target.exists() or target.is_symlink():
        sys.exit('Existing skill, compare before updating: '+str(target))
for skill in manifest['skills']:
    (dest/skill).mkdir(parents=True)
for name in files:
    if name.startswith('skills/'):
        target=dest/Path(name).relative_to('skills')
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(root/name,target)
print('Installed',len(manifest['skills']),'skills')
