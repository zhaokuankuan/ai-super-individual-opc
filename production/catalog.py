"""项目主数据与发布清单。仅使用标准库，离线可生成。"""
import json
from pathlib import Path

root = Path(__file__).resolve().parents[1]
projects = json.loads((root / 'data/projects.json').read_text(encoding='utf8'))


def files_for(folder, project):
    expected = set(project['files'])
    if len(expected) != len(project['files']) or project['primary'] not in expected:
        raise ValueError(f'{folder} 清单重复或缺少主文件')
    actual = set()
    for p in folder.rglob('*'):
        if p.is_symlink() or p.is_junction() or not p.resolve().is_relative_to(folder.resolve()):
            raise ValueError(f'拒绝链接 {p}')
        if p.is_file() and p != folder / 'README.md':
            actual.add(p.relative_to(folder).as_posix())
    if actual != expected or folder.is_symlink() or folder.is_junction():
        raise ValueError(f'{folder} 清单不一致 {sorted(actual ^ expected)}')
    return [folder / name for name in sorted(expected)]


def prompt(x):
    return """请完成「{name}」试单。我的需求是【{brief}】。
制作要求：{task}。
操作方式：{method}
验收要求：{check}。
只使用我提供的事实。缺必要素材时先列出缺什么，能先做的部分给具体样稿。
区分已经产出的文件、尚未执行的步骤和需要我确认的事项。""".format(**x)


def review(x):
    return '复查刚才的{name}。逐项核对「{check}」。每项标出证据位置和通过、需修改或无法判断。仅修改有问题的部分，其余保持不变。没有看到实物或文件时请给手工检查办法。'.format(**x)


def generate():
    items = []
    for i, x in enumerate(projects, 1):
        if x['n'] != f'{i:03}' or not all(x[k] for k in 'name brief task method check need output qa tool level'.split()):
            raise ValueError(f'编号或字段错误 {i}')
        files_for(root / 'delivery' / x['n'], x)
        formats = sorted({Path(f).suffix[1:].upper() for f in x['files']})
        items.append(dict(x, formats=formats, prompt=prompt(x), review=review(x)))
    return 'const projects = '+json.dumps(items,ensure_ascii=False,indent=1)+'\n'
