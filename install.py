"""Offline installation. Preserve existing skill directories and links."""
from pathlib import Path
import hashlib, json, shutil, sys

MAC_ONLY = {'rongyao-keyring', 'rongyao-http-readonly'}

def install(root, dest, windows, check=False):
    manifest=json.loads((root/'manifest.json').read_text(encoding='utf-8'))
    names=[s for s in manifest['skills'] if not (windows and s in MAC_ONLY)]
    selected=[]
    for item in manifest['files']:
        rel=Path(item['path'])
        path=root/rel
        if not path.resolve().is_relative_to(root) or path.is_symlink() or hashlib.sha256(path.read_bytes()).hexdigest()!=item['sha256']:
            sys.exit('Checksum mismatch: '+str(rel)+' (use GitHub ZIP or clone with core.autocrlf=false)')
        if rel.parts[0]=='skills' and rel.parts[1] in names:
            selected.append(rel.relative_to('skills'))
    print('Verified',len(manifest['files']),'files. Selected:',', '.join(names))
    if check:
        return
    conflicts=[str(dest/n) for n in names if (dest/n).exists() or (dest/n).is_symlink()]
    if conflicts:
        sys.exit('Existing skills, compare before updating: '+', '.join(conflicts))
    for name in names:
        (dest/name).mkdir(parents=True)
    for rel in selected:
        target=dest/rel
        target.parent.mkdir(parents=True,exist_ok=True)
        shutil.copy2(root/'skills'/rel,target)
    print('Installed',len(names),'skills in',dest)

if __name__=='__main__':
    if sys.version_info < (3,10):
        sys.exit('Python 3.10+ required')
    if sys.argv[1:] not in ([],['--check']):
        sys.exit('Usage: python install.py [--check]')
    install(Path(__file__).resolve().parent,Path.home()/'.codex/skills',sys.platform=='win32',bool(sys.argv[1:]))
