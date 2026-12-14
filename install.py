"""Verify this package. With --project PATH or --user, copy to a new Codex skill directory."""
import argparse,hashlib,json,shutil,sys,tempfile
from pathlib import Path

root=Path(__file__).resolve().parent

def check(folder,manifest):
    skill=manifest['skill_id']
    entries=manifest['files']
    if not skill or not skill.replace('-','').isalnum() or Path(skill).name!=skill:
        raise ValueError('Invalid skill identifier')
    expected={it['path']:it for it in entries}
    paths=list(folder.rglob('*'))
    if folder.is_symlink() or any(f.is_symlink() or not f.resolve().is_relative_to(folder.resolve()) for f in paths):
        raise ValueError('Unsupported link in Skill')
    files={skill+'/'+f.relative_to(folder).as_posix():f for f in paths if f.is_file() and '__pycache__' not in f.parts and f.suffix!='.pyc'}
    if len(entries)!=manifest['file_count'] or len(expected)!=len(entries) or set(expected)!=set(files):
        raise ValueError('Missing or unexpected files: '+str(sorted(set(expected)^set(files))[:5]))
    if not (folder/'SKILL.md').is_file():
        raise ValueError('Missing SKILL.md')
    for key,p in files.items():
        b=p.read_bytes()
        if len(b)!=expected[key]['bytes'] or hashlib.sha256(b).hexdigest()!=expected[key]['sha256']:
            raise ValueError('Wrong bytes: '+key)
    print('OK',skill,manifest['version'],'files',len(files),'mismatches []')

def main():
    if sys.version_info < (3,10):
        raise ValueError('Python 3.10+ required')
    parser=argparse.ArgumentParser(description=__doc__)
    group=parser.add_mutually_exclusive_group()
    group.add_argument('--project',type=Path)
    group.add_argument('--user',action='store_true')
    args=parser.parse_args()
    meta=json.loads((root/'deployment-manifest.json').read_text(encoding='utf-8-sig'))
    k=meta['skill_id']
    src=root/k
    check(src,meta)
    if args.project is None and not args.user:
        return
    project=Path.home() if args.user else args.project.resolve()
    if not project.is_dir():
        raise ValueError('Choose an existing project directory')
    target=project/'.agents'/'skills'/k
    if target.exists() or target.is_symlink():
        raise FileExistsError('Existing installation kept: '+str(target))
    if args.user:
        other=project/'.codex'/'skills'/k
        if other.exists():
            raise FileExistsError('Existing user skill kept: '+str(other))
    if target.resolve().is_relative_to(src.resolve()):
        raise ValueError('Choose a separate target project')
    target.parent.mkdir(exist_ok=True,parents=True)
    with tempfile.TemporaryDirectory(dir=target.parent.parent,prefix='verify-skill-') as tmp:
        staged=Path(tmp)/k
        shutil.copytree(src,staged,ignore=shutil.ignore_patterns('__pycache__','*.pyc'))
        check(staged,meta)
        if target.exists() or target.is_symlink():
            raise FileExistsError('Existing installation kept')
        staged.rename(target)
    check(target,meta)
    print('Installed',target)
if __name__=='__main__':
    try:main()
    except (OSError,ValueError,KeyError) as e:
        sys.exit('STOP: '+str(e))
