"""从主数据同步离线目录、项目页、样稿数据及 Skill。保留人工编写的案例与来源段落。"""
import argparse
import io
import json
import zipfile
from catalog import root, projects, prompt, generate, review


def skill(x):
    return """---
name: opc-{n}
description: 应用户要求制作或验收{n}号「{name}」时使用，重点处理{task}。仅用于此类委托。
---

# {name}

1. 收齐{need}。用客户明示要求替换示例参数。仅在用户说试做时使用模拟单，缺少客户素材不可伪造。
2. 确定制作范围。{task}。示例尺寸、数值和风格只用于模拟单。
3. {method} 只在工作副本中操作，不覆盖原件，不代发、下单、付费或对外上传。
4. {guide}。当前工具缺少对应能力时，提供可粘贴的指令和下一步操作，明确标为待制作。
5. 约定交付{output}。逐项写明文件位置或正文、验收证据、待确认项。客户有新参数时重算预期。不得把未执行的检查标为通过。

## 模拟单

{brief}。

{practice}

## 验收用例

{check}。{qa}。

{repair}
""".format(**x)


def document(x):
    n=x['n']
    p=root/f'projects/{n}.md'
    s=p.read_text(encoding='utf8')
    def block(start, end, body):
        nonlocal s
        left=s.index(start)+len(start)
        right=s.index(end,left)
        s=s[:left]+body+s[right:]
    block('**先做一单练习**','\n','　{brief}。本页示例均为模拟需求。约定交付{output}。'.format(**x))
    block('## 1　收齐材料','## 2　制作第一版',"""

新建「{n}-试单」工作副本，收齐{need}。原件单独保管，确认授权和工具使用范围。

> 请提供一份脱敏样本和使用场景。初稿计划是“{task}”。哪些细节必须保留？请确认格式、截止时间和可否用 AI 处理。

""".format(**x))
    block('```text\n','\n```',prompt(x))
    block('## 3　从初稿到样品\n\n','\n\n',x['guide']+'。')
    block('## 4　核对并返修','## 5　试单与交付',"""

**试做**　{practice}

**检查点**　{check}。{qa}。

**返修**　{repair} 保存首稿为 v1，把有问题的位置和下面这句一起发回原对话。

```text
{review}
```

""".format(**x,review=review(x)))
    return p,s


def publish(check=False, number=None):
    def sync(path,value):
        if isinstance(value,str):
            value=value.encode()
        if not path.exists() or path.read_bytes()!=value:
            if check:
                raise ValueError(f'请重新生成 {path}')
            path.write_bytes(value)
    lab_keys='n name brief task check group scope art before parts'.split()
    lab=[{k:x[k] for k in lab_keys} for x in projects]
    sync(root/'lab/data.js','const works='+json.dumps(lab,ensure_ascii=False,indent=1)+'\n')
    sync(root/'web/projects.js',generate())
    for x in projects:
        if number and number!=int(x['n']):
            continue
        sync(*document(x))
        name='opc-'+x['n']
        md=skill(x)
        sync(root/f'skills/{name}/SKILL.md',md)
        buf=io.BytesIO()
        with zipfile.ZipFile(buf,'w') as z:
            z.writestr(zipfile.ZipInfo(name+'/SKILL.md'),md.encode(),compress_type=zipfile.ZIP_DEFLATED)
        sync(root/f'skills/{name}.zip',buf.getvalue())


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--check',action='store_true')
    parser.add_argument('--id',type=int,choices=range(1,len(projects)+1))
    args=parser.parse_args()
    publish(args.check,args.id)
