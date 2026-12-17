"""Local checks only. No login and no backend request."""
from pathlib import Path
import os, shutil, subprocess, sys
sys.path.insert(0,str(Path(__file__).resolve().parent/'skills/rongyao-data-stack/scripts'))
import active_session_cli as session

def main():
    try:
        node=session.node_bin()
        major=int(subprocess.check_output([str(node),'-p','process.versions.node.split(".")[0]'],timeout=10))
        if major<22:
            raise ValueError('Node.js 22+ recommended')
        print('Node:',node)
        session.run_node('self-test',timeout=15)
    except (SystemExit,OSError,ValueError,RuntimeError,subprocess.SubprocessError) as error:
        print('Node check failed:',error)
    try:
        print('Chrome:',session.chrome_bin())
    except SystemExit as error:
        print('Chrome unavailable:',error)
    for name in ('ffmpeg','ffprobe'):
        print(name,shutil.which(name) or 'missing (optional for video frames)')
    if os.environ.get('RONGYAO_WEEKLY_REPORT_CLI'):
        print('Custom RONGYAO_WEEKLY_REPORT_CLI overrides the Chrome default. Check this setting.')
    print('Offline checks only. Live login was not tested.')

if __name__=='__main__':
    main()
