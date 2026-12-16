# -*- coding: utf-8 -*-
"""上传 agents-core 产物到 effective-agents-illustrated 仓库。
带 sha 自动获取：文件已存在时先 GET sha 再 PUT。"""
import base64
import http.client
import json
import os
import subprocess
import sys
import time
import urllib.parse
import urllib.request


def gh_token():
    out = subprocess.run(
        ['git', 'credential', 'fill'],
        input='protocol=https\nhost=github.com\n\n', capture_output=True, text=True,
        check=True, timeout=15
    ).stdout
    for line in out.splitlines():
        if line.startswith('password='):
            return line.split('=', 1)[1]
    raise RuntimeError('no github token via credential fill')


TOKEN = gh_token()
REPO = 'laowang-ai-xbb/effective-agents-illustrated'
WS = os.path.dirname(os.path.abspath(__file__))
API = f'https://api.github.com/repos/{REPO}/contents'


def api(url, method='GET', data=None):
    body = json.dumps(data).encode('utf-8') if data is not None else None
    for attempt in range(3):
        req = urllib.request.Request(url, data=body, method=method)
        req.add_header('Authorization', f'token {TOKEN}')
        req.add_header('Accept', 'application/vnd.github+json')
        req.add_header('User-Agent', 'workbuddy-agents-deploy')
        if data is not None:
            req.add_header('Content-Type', 'application/json')
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.status, json.loads(r.read().decode('utf-8') or '{}')
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read().decode('utf-8') or '{}')
        except (http.client.IncompleteRead, ConnectionError, TimeoutError,
                urllib.error.URLError) as exc:
            if attempt == 2:
                return 502, {'message': 'network retries exhausted: %s' % exc}
            time.sleep(1 + attempt)
    return 502, {'message': 'network retries exhausted'}


def upload(local, remote, message):
    remote_q = urllib.parse.quote(remote)
    sha = None
    st, cur = api(f'{API}/{remote_q}')
    if st == 200:
        sha = cur.get('sha')
    with open(os.path.join(WS, local), 'rb') as f:
        content = base64.b64encode(f.read()).decode('ascii')
    data = {'message': message, 'content': content, 'branch': 'main'}
    if sha:
        data['sha'] = sha
    st, resp = api(f'{API}/{remote_q}', 'PUT', data)
    print(f'{"OK " if st in (201, 200) else "ERR"} [{st}] {remote}')
    if st not in (201, 200):
        print('   ', json.dumps(resp, ensure_ascii=False)[:300])
    return st


if __name__ == '__main__':
    jobs = [
        # (本地文件, 仓库路径, 提交信息)
        ('../Building-Effective-Agents-图解教程.html', 'Building-Effective-Agents-图解教程.html', 'docs: 完整版 HTML'),
        ('../Building-Effective-Agents-图解教程.html', 'index.html', 'docs: GitHub Pages 根入口'),
        ('../Building-Effective-Agents-小红书小工具.zip', 'Building-Effective-Agents-小红书小工具.zip', 'docs: 小红书小工具 zip'),
        ('../Building-Effective-Agents-icon与封面.zip', 'Building-Effective-Agents-icon与封面.zip', 'docs: 图标封面 zip'),
        ('repo_readme.md', 'README.md', 'docs: README'),
        ('llms.txt', 'llms.txt', 'docs: llms.txt AI 爬虫索引'),
        ('../agents-minitool/index.html', 'agents-minitool/index.html', 'chore: 小工具入口'),
        ('../agents-minitool/app.js', 'agents-minitool/app.js', 'chore: 小工具脚本'),
        ('../agents-minitool/avatar.png', 'agents-minitool/avatar.png', 'chore: 小工具头像'),
        ('build.py', 'agents-core/build.py', 'chore: 生成工程 build'),
        ('content.py', 'agents-core/content.py', 'chore: 生成工程 content'),
        ('lessons.py', 'agents-core/lessons.py', 'chore: 生成工程 lessons'),
        ('extra_bank.py', 'agents-core/extra_bank.py', 'chore: 生成工程 extra_bank'),
        ('mobile_figs.py', 'agents-core/mobile_figs.py', 'chore: 生成工程 mobile_figs'),
        ('ghpath.py', 'agents-core/ghpath.py', 'chore: 官方 GitHub mark 渲染器'),
        ('make_assets.py', 'agents-core/make_assets.py', 'chore: 图标封面生成'),
        ('pack.py', 'agents-core/pack.py', 'chore: 打包脚本'),
        ('verify.cjs', 'agents-core/verify.cjs', 'chore: 回归测试 58 项'),
        ('upload.py', 'agents-core/upload.py', 'chore: 上传器超时重试与失败退出'),
        ('bea.txt', 'agents-core/bea.txt', 'docs: 官方原文备份'),
    ]
    failed = 0
    for local, remote, msg in jobs:
        try:
            if upload(local, remote, msg) not in (200, 201):
                failed += 1
        except (OSError, urllib.error.URLError, ValueError) as exc:
            failed += 1
            print(f'ERR [network/file] {remote}: {exc}')
    print('done' if not failed else f'failed: {failed}')
    sys.exit(1 if failed else 0)
