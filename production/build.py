"""工作台统一入口。默认验证已有成品，媒体重制需显式指定。"""
import argparse
import importlib.metadata
import os
import subprocess
import sys
from catalog import root, projects, files_for

here=root/'production'


def run(script,*args):
    print('运行',script,*args,flush=True)
    subprocess.run([sys.executable,'-X','utf8','-B',str(here/(script+'.py')),*args],
                   cwd=root,check=True,env=dict(os.environ,PYTHONUTF8='1',PYTHONDONTWRITEBYTECODE='1'))


def doctor(media):
    if sys.version_info<(3,12) or not __debug__:
        raise RuntimeError('需要 Python 3.12+ 并开启断言')
    for line in (here/'requirements.txt').read_text().splitlines():
        name,version=line.split('==')
        installed=importlib.metadata.version(name)
        print(name,installed,'版本一致' if installed==version else '参考版本 '+version)
    from playwright.sync_api import sync_playwright
    with sync_playwright() as pw:
        browser=pw.chromium.launch(channel='chrome')
        print('Chrome',browser.version)
        browser.close()
    if media:
        import tkinter
        subprocess.run(['powershell','-NoProfile','-Command',
                        "$ErrorActionPreference='Stop'; Add-Type -AssemblyName System.Speech; "
                        "$s=New-Object System.Speech.Synthesis.SpeechSynthesizer; "
                        "$s.SelectVoice('Microsoft Huihui Desktop'); $s.Dispose()"],check=True)
    for x in projects:
        files_for(root/'delivery'/x['n'],x)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('action',choices=['doctor','build','all','verify','release'])
    parser.add_argument('--id',type=int,choices=range(1,len(projects)+1))
    parser.add_argument('--media',action='store_true',help='重制全部素材，会覆盖交付目录')
    args=parser.parse_args()
    if args.id and args.action!='build':
        parser.error('--id 仅用于 build')
    if args.media and args.action not in ('doctor','all'):
        parser.error('--media 仅用于 doctor 或 all')
    doctor(args.media)
    single=['--id',str(args.id)] if args.id else []
    if args.action in ('build','all'):
        run('publish',*single)
        if args.media:
            for script in ['art','media','editorial','finish','tools','addons','upgrade']:
                run(script)
        run('verify','--write',*single)
        run('package',*single)
    if args.action in ('verify','all','release'):
        run('publish','--check')
        if args.action!='all':
            run('verify')
        for script in ['test_home','check_packages','test_client','test_business']:
            run(script)
    if args.action=='release':
        run('release')
        run('test_release')


if __name__=='__main__':
    main()
