# -*- coding: utf-8 -*-
"""把《Building Effective Agents》组装成与 fde 版同规格的单文件 HTML。
   骨架复用 anthropic-fde-agent-field-guide 的最终产物（已含 Anthropic 主题/无障碍/证书）。"""
import io, os, re, json, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.join(os.path.dirname(ROOT), 'Anthropic大企业AI落地指南.html')
OUT = os.path.join(os.path.dirname(ROOT), 'Building-Effective-Agents-图解教程.html')
sys.path.insert(0, ROOT)
from lessons import LESSONS
from content import ANSWERS
from extra_bank import CH1, CH2, CH3, ALL as EXTRA
from mobile_figs import make_mobile_figure

TITLE = 'Anthropic 教你造 AI Agent｜零基础图解教程'
SHORT = 'Anthropic 教你造 AI Agent'
DESC = ('Anthropic《Building Effective Agents》中文零基础图解版：一块积木（增强型 LLM）+ 五种工作流套路'
        '（提示词链、路由、并行、调度者、评估循环）+ 自主 Agent + 工具设计 ACI。不要求编程基础。')
SRC_URL = 'https://www.anthropic.com/research/building-effective-agents'

s = io.open(BASE, encoding='utf-8').read()
orig = len(s)

# ---------- 1. head 元信息 ----------
s = re.sub(r'<title>.*?</title>', '<title>' + TITLE + '</title>', s, count=1)
s = re.sub(r'<meta name="description" content="[^"]*"',
           '<meta name="description" content="' + DESC + '"', s, count=1)
s = re.sub(r'<meta name="keywords" content="[^"]*"',
           '<meta name="keywords" content="AI Agent,Building Effective Agents,Anthropic,工作流,提示词链,路由,并行,调度者,评估循环,ACI,工具设计,零基础图解教程"',
           s, count=1)
s = re.sub(r'<meta property="og:title" content="[^"]*"',
           '<meta property="og:title" content="' + SHORT + '"', s, count=1)
s = re.sub(r'<meta property="og:description" content="[^"]*"',
           '<meta property="og:description" content="14 节中文图解课，把 Anthropic 的 Building Effective Agents 讲成零基础也能懂的造 Agent 指南。"', s, count=1)

# ---------- 2. JSON-LD ----------
ld_start = s.index('<script type="application/ld+json">')
ld_end = s.index('</script>', ld_start) + len('</script>')
chapters = []
for i, lv in enumerate(LESSONS):
    m = re.search(r'<h2>(.*?)<span class="lesson-tag"', lv)
    name = re.sub('<[^>]+>', '', m.group(1)).strip() if m else '第 %d 课' % i
    chapters.append({'@type': 'Chapter', 'name': '第 %d 课 %s' % (i, name), 'position': i + 1})
chapters.append({'@type': 'Chapter', 'name': '术语速查表', 'position': 15})
ld = {
    '@context': 'https://schema.org', '@type': 'LearningResource',
    'name': TITLE, 'description': DESC, 'inLanguage': 'zh-CN',
    'learningResourceType': 'tutorial', 'educationalLevel': 'beginner',
    'teaches': ['工作流与 Agent 的区别', '增强型 LLM', '提示词链', '路由', '并行化',
                '调度者-工人', '评估器-优化器', '自主 Agent', 'ACI 工具设计'],
    'license': 'https://creativecommons.org/licenses/by/4.0/', 'isAccessibleForFree': True,
    'author': [
        {'@type': 'Organization', 'name': 'Anthropic（原文《Building Effective Agents》，Erik S. & Barry Zhang）'},
        {'@type': 'Person', 'name': '老王AI瞎bb（中文图解版）', 'url': 'https://github.com/laowang-ai-xbb'}
    ],
    'citation': SRC_URL, 'hasPart': chapters
}
s = s[:ld_start] + '<script type="application/ld+json">\n' + json.dumps(ld, ensure_ascii=False, indent=2) + '\n</script>' + s[ld_end:]

# ---------- 3. 侧边栏目录 ----------
nav_groups = [
    ('心法 · 想清楚再动手', [(0, '工作流 vs Agent'), (1, '能不用就不用'), (2, '框架的甜头与代价')]),
    ('积木与五种套路', [(3, '积木：增强型 LLM'), (4, '套路一 · 提示词链'), (5, '套路二 · 路由'),
                     (6, '套路三 · 并行'), (7, '套路四 · 调度者'), (8, '套路五 · 评估循环')]),
    ('Agent 与实战', [(9, 'Agent 本体'), (10, '工具设计 ACI'), (11, '客服与编码实战'), (12, '组合与定制'), (13, '三原则收尾')]),
]
nav = '<aside class="sidebar" aria-label="课程目录">\n'
nav += ('  <div class="brand">\n    <div class="brand-top">\n      <div class="logo"><span class="dot">✦</span><span class="logo-text">' + SHORT + '</span></div>\n'
        '      <button class="drawer-close" data-act="close" aria-label="关闭目录">×</button>\n    </div>\n'
        '    <p>Building Effective Agents 中文图解版<br>重组为 14 课 + 1 张术语表</p>\n  </div>\n  <nav>\n')
for gt, items in nav_groups:
    nav += '    <div class="nav-group">\n      <div class="gt">' + gt + '</div>\n'
    for n, label in items:
        nav += '      <a href="#c%d"><span class="n">%d</span><span class="lbl">%s</span></a>\n' % (n, n, label)
    nav += ('    </div>\n')
nav += ('    <div class="nav-group">\n      <div class="gt">附录 · 查与练</div>\n'
        '      <a href="#gloss"><span class="n">★</span><span class="lbl">术语速查表</span></a>\n'
        '      <a href="#exams"><span class="n">✎</span><span class="lbl">章节测试</span></a>\n'
        '      <a href="#finalexam"><span class="n">🏁</span><span class="lbl">全书测试</span></a>\n'
        '    </div>\n  </nav>\n</aside>')
a = s.index('<aside class="sidebar"')
b = s.index('</aside>', a) + len('</aside>')
s = s[:a] + nav + s[b:]

# ---------- 4. hero 区 ----------
s = s.replace('<b>20</b><span>节课程</span>', '<b>14</b><span>节课程</span>')
s = s.replace('<b>20</b><span>张原创图解</span>', '<b>14</b><span>张原创图解</span>')
s = s.replace('<b>60</b><span>张术语卡</span>', '<b>45</b><span>张术语卡</span>')
s = re.sub(r'<p class="lead">.*?</p>',
           '<p class="lead">把 Anthropic 内部构建有效AI智能体的实战经验拆成一条零基础学习路线：'
           '一块积木、五种工作流套路、一个自主 Agent。从「能不能不用」讲到「工具怎么设计」，不需要编程基础。</p>',
           s, count=1, flags=re.S)
s = s.replace('目标 · 从 0 到看懂大企业怎么落地 AI Agent',
              '目标 · 从 0 到看懂AI大厂怎么落地 AI Agent')
s = re.sub(r'(<h1[^>]*>).*?(</h1>)', r'\1Anthropic 教你造 AI Agent\2', s, count=1, flags=re.S)

# ---------- 5. 课程正文 ----------
a = s.index('<section class="lesson" id="c0">')
b = s.index('<section class="lesson" id="exams">')
body = '\n<!-- ==================== 正文：Building Effective Agents ==================== -->\n'
body += '\n\n'.join(LESSONS) + '\n\n'
s = s[:a] + body + s[b:]
# 课内自测的权威答案随 DOM 输出，运行时不再依赖共享骨架的固定数组。
if len(LESSONS) != len(ANSWERS):
    raise RuntimeError('LESSONS 与 ANSWERS 数量不一致')
for _qi, _answer in enumerate(ANSWERS):
    _old = '<div class="quiz" data-quiz="%d">' % _qi
    _new = '<div class="quiz" data-quiz="%d" data-correct="%d">' % (_qi, _answer)
    if s.count(_old) != 1:
        raise RuntimeError('课内自测序号异常: %d' % _qi)
    s = s.replace(_old, _new, 1)

# ---------- 6. 术语表 ----------
GLOSS = [
 ('智能体系统','Agentic system','所有用大模型干活的系统的总称'),
 ('工作流','Workflow','按提前写好的路径走的大模型系统'),
 ('Agent','Agent','模型自己决定步骤和工具用法的系统'),
 ('延迟','Latency','等结果出来的时间'),
 ('检索','Retrieval','干活前先把相关资料找出来喂给模型'),
 ('框架','Framework','别人写好的工具包，起步快但挡住底层'),
 ('抽象层','Abstraction','把底层细节包起来不让你看的代码层'),
 ('API','API','程序直接调用模型的方式，最透明'),
 ('增强型 LLM','Augmented LLM','装了检索/工具/记忆外挂的大模型积木'),
 ('MCP','Model Context Protocol','把外部工具接给模型的开放标准'),
 ('记忆','Memory','模型把重要信息存下来留着后面用'),
 ('提示词链','Prompt chaining','把任务拆成固定顺序几步，前一步输出喂后一步'),
 ('闸门','Gate','链条中间的程序化检查点，不合格打回'),
 ('分解','Decomposition','把一个大任务拆成几个小任务'),
 ('路由','Routing','先分类输入，再送进对应专属通道'),
 ('关注点分离','Separation of concerns','每类活单独伺候，互不拖累'),
 ('分类','Classification','判断输入属于哪一类'),
 ('并行化','Parallelization','多个调用同时跑，程序汇总'),
 ('分块','Sectioning','切成独立子块并行，各管一摊'),
 ('投票','Voting','同题跑多次取多数，提高置信度'),
 ('护栏','Guardrail','专查违规内容的独立模型调用'),
 ('调度者','Orchestrator','中心模型：拆任务、派活、汇总'),
 ('工人','Worker','被派活的模型调用，处理子任务'),
 ('动态分解','Dynamic decomposition','拆几块怎么拆，模型看输入现场定'),
 ('评估器','Evaluator','第二个模型调用：对照标准给反馈'),
 ('迭代','Iteration','按反馈反复修改，一轮算一次'),
 ('评判标准','Clear criteria','能说清好在哪差在哪的尺子'),
 ('环境反馈','Ground truth','工具结果/代码输出等真实信号'),
 ('停止条件','Stopping condition','最大循环次数等硬闸，防失控'),
 ('沙箱','Sandbox','隔离测试环境，出错不伤真实系统'),
 ('ACI','Agent-Computer Interface','Agent-计算机接口：工具定义与文档总和'),
 ('Poka-yoke','Poka-yoke','防呆：把设计改成想犯错都难'),
 ('diff','Diff','只写改动差异的格式，模型数行号很难'),
 ('SWE-bench','SWE-bench','真实 GitHub 问题测试集，编码 Agent 考场'),
 ('按解决收费','Usage-based pricing','只在问题真解决时收钱的模式'),
 ('人审','Human review','人把关方案是否符合更大局'),
 ('基线','Baseline','最简单版本的成绩，加东西前先有它'),
 ('简单','Simplicity','设计从简，复杂度必须由数据换'),
 ('透明','Transparency','显式展示规划步骤，过程可见'),
 ('上下文示例','In-context examples','在提示词里给几个好例子'),
]
rows = '\n'.join('        <tr><td>%s</td><td>%s</td><td>%s</td></tr>' % r for r in GLOSS)
gloss_new = ('<section class="lesson" id="gloss">\n  <div class="lesson-head">\n'
             '    <span class="lesson-num">附录</span>\n'
             '    <div><h2>术语速查表：一张表看懂所有黑话<span class="lesson-tag">收藏</span></h2>'
             '<p class="lesson-sub">忘了哪个词，回来查。</p></div>\n  </div>\n\n'
             '  <div class="tbl-wrap">\n    <table>\n      <thead><tr><th>中文</th><th>英文</th><th>大白话</th></tr></thead>\n'
             '      <tbody>\n' + rows + '\n      </tbody>\n    </table>\n  </div>\n'
             '</section>')
a = s.index('<section class="lesson" id="gloss">')
b = s.index('</section>', a) + len('</section>')
s = s[:a] + gloss_new + s[b:]

# ---------- 7. 题库 ----------
quiz_items = []
for i, lv in enumerate(LESSONS):
    m = re.search(r'<div class="quiz" data-quiz="\d+">(.*?)</div><!-- src:', lv, re.S)
    if not m:
        continue
    chunk = m.group(1)
    qm = re.search(r'<div class="quiz-q"><span class="quiz-n">[^<]*</span>(.*?)</div>', chunk, re.S)
    opts = re.findall(r'data-i="\d+">[A-D]\. ([^<]*)</button>', chunk)
    exp = re.search(r'<div class="quiz-exp"[^>]*>(.*?)</div>', chunk, re.S)
    srcm = re.search(r'<!-- src:([^ ]+) -->', lv)
    if not (qm and len(opts) == 4 and exp):
        print('WARN quiz parse fail at', i)
        continue
    qq = re.sub('<[^>]+>', '', qm.group(1)).strip()
    e = re.sub('<[^>]+>', '', exp.group(1)).strip()
    quiz_items.append({'q': qq, 'o': opts, 'a': ANSWERS[i % len(ANSWERS)],
                       'e': e, 's': (srcm.group(1) if srcm else '课程自测')})

# 分组：每 5 课一个 board（14 课 → 3 个板：0-4 / 5-9 / 10-13）
boards2 = {}
for i, item in enumerate(quiz_items):
    key = 'board%d' % (i // 5 + 1)
    boards2.setdefault(key, {'chapters': [], 'items': []})
    boards2[key]['chapters'].append(i)
    boards2[key]['items'].append(item)
boards = {}
for bname, items in [('board1', CH1), ('board2', CH2), ('board3', CH3)]:
    boards.setdefault(bname, {'chapters': [], 'items': []})
    boards[bname]['items'].extend(items)
extra_mix = CH1[:5] + CH2[:6] + CH3[:6]
boards.setdefault('board4', {'chapters': [], 'items': []})['items'].extend(extra_mix)

for k, v in boards2.items():
    v['chapters'] = sorted(set(v['chapters']))
    if k in boards:
        boards[k]['chapters'] = v['chapters'] + boards[k]['chapters']
        boards[k]['items'] = v['items'] + boards[k]['items']
    else:
        boards[k] = v

# 重排补充题选项，让整体答案分布均匀
_target = [1, 2, 0, 3, 2, 0, 3, 1, 0, 3, 1, 2, 3, 1, 2, 0]
for _bi, (_bk, _bv) in enumerate(sorted(boards.items())):
    for _ii, _q in enumerate(_bv['items']):
        if _ii < 5:
            continue
        _want = _target[(_bi * 5 + _ii) % len(_target)]
        if _q['a'] == _want:
            continue
        _corr = _q['o'][_q['a']]
        _rest = [o for j, o in enumerate(_q['o']) if j != _q['a']]
        _new, _ri = [], 0
        for _j in range(4):
            if _j == _want: _new.append(_corr)
            else: _new.append(_rest[_ri]); _ri += 1
        _q['o'] = _new
        _q['a'] = _want

bank = 'var QUIZ_BANK=' + json.dumps(boards, ensure_ascii=False, separators=(',', ':')) + ';'
s = re.sub(r'var QUIZ_BANK=\{.*?\};\n', lambda m: bank + '\n', s, count=1, flags=re.S)

# ---------- 8. 品牌口径 ----------
s = s.replace('Anthropic FDE教你在大厂落地 AI 智能体', SHORT)
s = s.replace('Anthropic 工程师教你落地 AI Agent', SHORT)
s = s.replace('内容原作：Anthropic FDE 团队《How Anthropic\'s engineers turn ideas into AI agents》',
              '内容原作：Anthropic《Building Effective Agents》（Erik S. & Barry Zhang）')
s = s.replace('h1.innerHTML=\'Anthropic FDE教你<br><span class="grad">大厂落地 AI 智能体</span>\';',
              'h1.innerHTML=\'Anthropic 教你<br><span class="grad">造 AI Agent</span>\';')
s = s.replace("ctx.fillText('Anthropic 工程师',W/2,235);", "ctx.fillText('Anthropic 工程师',W/2,235);")
s = s.replace('Anthropic FDE 团队实战手册中文图解版', 'Building Effective Agents 中文图解版')
s = s.replace("{min:19, name:'FDE 预备役', sub:'FDE Ready'}",
              "{min:13, name:'Agent 架构师预备役', sub:'Agent Architect Ready'}")
s = s.replace('满分！你已经摸到 FDE 的门了', '满分！你已经摸到 Agent 架构师的门了')
s = s.replace('title:\'看懂大厂落地 AI · \'+courseName(id)', 'title:\'看懂怎么造 Agent · \'+courseName(id)')
s = s.replace('· Anthropic FDE 落地课', '· Anthropic 造 Agent 图解课')
s = s.replace("title:'我看懂了大厂怎么落地 AI'", "title:'我看懂了怎么造 AI Agent'")
s = s.replace('段位：FDE 预备役', '段位：Agent 架构师预备役')
s = s.replace('我看到你在读《Anthropic FDE教你在大厂落地 AI 智能体》', '我看到你在读《Anthropic 教你造 AI Agent》')
s = s.replace('Anthropic FDE教你在大厂落地 AI 智能体', SHORT)
s = s.replace("'Anthropic FDE 团队'", "'Anthropic'")
s = s.replace('你距离Anthropic团队更近了', '你离 Agent 架构师更近了')
# 图内水印
s = s.replace('class="wm" aria-hidden="true">Anthropic FDE · 大厂落地 AI 智能体',
              'class="wm" aria-hidden="true">Anthropic · Building Effective Agents')
# 开源链接指向新仓库
s = s.replace('https://github.com/laowang-ai-xbb/anthropic-fde-agent-field-guide',
              'https://github.com/laowang-ai-xbb/effective-agents-illustrated')

# ---------- 8b. 文案清理：正文不反复转述「原文」；✦ 换 A 字标记 ----------
_COPY_RULES = [
    ('原文原话：', '原话：'),
    ('原文明确说：', '关键提醒：'),
    ('原文认为', '在 Anthropic 看来'),
    ('原文观察到的', '一线观察到的'),
    ('原文给的核心提醒', '核心提醒'),
    ('原文恰恰说', '有意思的是'),
    ('原文：', '原文出处：'),
    ('原文总结', '原文出处：Summary'),
    ('原文：', ''),
    ('原文', ''),
]
for _old2, _new2 in _COPY_RULES:
    s = s.replace(_old2, _new2)
s = s.replace('原文出处：原文出处：', '原文出处：')

_ANTH_A2 = ('<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true" focusable="false">'
            '<path d="M4 20.5 12 3.5l8 17" fill="none" stroke="currentColor" stroke-width="2.4" '
            'stroke-linejoin="miter" stroke-linecap="butt"/>'
            '<path d="M8.2 14h7.6" stroke="currentColor" stroke-width="2.4" stroke-linecap="butt"/></svg>')
s = s.replace('<span class="dot">✦</span>', '<span class="dot">' + _ANTH_A2 + '</span>')
s = s.replace('<a href="#gloss"><span class="n">★</span>', '<a href="#gloss"><span class="n">Aa</span>')
s = s.replace('<a href="#exams"><span class="n">✎</span>', '<a href="#exams"><span class="n">?</span>')
s = s.replace('<div class="cert-star" aria-hidden="true">✦</div>',
              '<div class="cert-star" aria-hidden="true">A</div>')
s = s.replace('✦ 满分 · 金卡 ✦', '满分 · 金卡')
s = s.replace('段位：我学会造了 AI 智能体', '段位：Agent 架构师预备役')

# ---------- 8c. 移动端竖版图解：一屏看全，不横滑 ----------
import re as _re2
# 模板是 fde 产物，自带 20 张旧移动图 —— 先全删，再按 14 张新宽图重新生成
s = _re2.sub(r'\n?<figure class="mobile-only".*?</figure>', '', s, flags=_re2.S)
_figs = _re2.findall(r'<figure aria-label=.*?</figure>', s, _re2.S)
print('mobile figures generated:', len(_figs))
for _i, _fig in enumerate(_figs, 1):
    _mf = make_mobile_figure(_fig, _i)
    if _mf:
        s = s.replace(_fig, _fig + '\n' + _mf, 1)

_MOBILE_CSS = '''
/* ---------- 图解双版本：PC 横版 / 手机竖版 ---------- */
figure.mobile-only{display:none}
@media (max-width:640px){
  figure:not(.mobile-only){display:none}
  figure.mobile-only{display:block}
  .diagram{overflow:visible!important}
  .diagram .wm+svg{min-width:0!important;width:100%!important;height:auto!important}
  .diagram svg{width:100%!important;height:auto!important;max-width:100%!important}
}
'''
_l2 = s.rindex('</style>')
s = s[:_l2] + '\n' + _MOBILE_CSS + '\n' + s[_l2:]

# ---------- 9. 无障碍课程地图 ----------
s = re.sub(r'(<nav data-a11y-map[^>]*>).*?(</nav>)',
           lambda m: m.group(1) + ''.join('<a href="#c%d">第%d课</a>' % (i, i) for i in range(14)) +
           '<a href="#gloss">术语表</a><a href="#exams">章节测试</a><a href="#finalexam">全书测试</a>' + m.group(2),
           s, count=1, flags=re.S)

# ---------- 10. 证书画布口径 ----------
s = s.replace("ctx.fillText('大厂落地 AI 智能体',W/2,305)", "ctx.fillText('造 AI Agent',W/2,305)")
s = s.replace("ctx.fillText('大厂怎么落地 AI',W/2,580)", "ctx.fillText('怎么造 AI Agent',W/2,580)")
s = s.replace("if(document.title.indexOf('大厂落地')>-1)", "if(true)")

io.open(OUT, 'w', encoding='utf-8').write(s)
print('OUT:', OUT)
print('size:', len(s), 'bytes (was', orig, ')')
print('lessons:', len(LESSONS), 'quiz items:', len(quiz_items), 'gloss:', len(GLOSS))
print('boards:', {k: len(v['items']) for k, v in boards.items()})
