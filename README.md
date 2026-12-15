<div align="center">

# Anthropic 教你造 AI Agent

**基于 Anthropic 官方文章《Building Effective Agents》，把「一块积木 · 五种套路 · 一个 Agent」拆成一条零基础也能跟走的中文图解学习路线。**

[![license](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![format](https://img.shields.io/badge/format-Interactive%20HTML-orange)](https://laowang-ai-xbb.github.io/effective-agents-illustrated/)
[![lang](https://img.shields.io/badge/语言-简体中文-blue)](#)
[![level](https://img.shields.io/badge/难度-零基础-success)](#)
[![source](https://img.shields.io/badge/来源-Anthropic%20Official-lightgrey)](https://www.anthropic.com/research/building-effective-agents)

[在线阅读](https://laowang-ai-xbb.github.io/effective-agents-illustrated/) ·
[下载单文件 HTML](https://github.com/laowang-ai-xbb/effective-agents-illustrated/releases) ·
[小红书 @老王AI瞎bb](https://www.xiaohongshu.com/user/profile/56fe2edf4775a72b03563fdc)

</div>

---

## 一句话说明

这是一份**零基础中文图文教程**：把 Anthropic 官方文章《Building Effective Agents》的方法论，改写成 14 节循序渐进的图解课。它回答的是一个具体问题——**造 AI Agent，什么时候该用、该怎么搭、什么时候千万别用**。

- 面向读者：完全零基础、不要求编程经验
- 内容主线：一块积木（增强型 LLM）→ 五种工作流套路（提示词链 / 路由 / 并行 / 调度者-执行者 / 评估循环）→ 一个真正的 Agent
- 呈现形式：单文件 HTML + 28 张原创图解（PC 横版 / 手机竖版）+ 45 张术语白话卡 + 53 道自测题

## 这份教程讲什么？

原始内容来自 Anthropic 官方研究文章《[Building Effective Agents](https://www.anthropic.com/research/building-effective-agents)》（作者 Erik Schluntz 与 Barry Zhang，Anthropic 团队）。本仓库不是逐字翻译，而是按零基础读者的认知顺序重新组织，补齐了大量图解和白话解释。

| 章节 | 核心问题 | 你会看到 |
| :-- | :-- | :-- |
| 第 1 章 · 判断 | 要不要用 Agent？ | 工作流 vs Agent 的分界线、「能不用就不用」原则 |
| 第 2 章 · 积木 | 基础构件长什么样？ | 增强型 LLM：检索 + 工具 + 记忆 |
| 第 3 章 · 五种套路 | 怎么组合这些积木？ | 提示词链、路由、并行、调度者-执行者、评估循环 |
| 第 4 章 · Agent 本体 | 真 Agent 是什么？ | 自主循环、ACI（给 AI 用的界面）设计 |
| 第 5 章 · 实战 | 落地时注意什么？ | 客服与编码真实案例、工具设计的黄金法则 |

**贯穿全书的一条铁律**：找最简单的方案，只在必要时增加复杂度——能加一个提示词解决的就别上工作流，能上工作流解决的就别上自主 Agent。

## 为什么值得读

- **官方一手方法论**：不是社区二手经验，是 Anthropic 亲述的 Agent 设计哲学
- **零基础友好**：每个黑话都有白话卡，每张图都有生活化类比
- **双端阅读体验**：每张图解都提供 PC 横版和手机竖版，手机上不用左右滑动
- **边学边测**：53 道题、章节测试、全书测试，学完可领结课证书
- **无障碍**：完整的语义地标、ARIA 标注、键盘导航、读屏支持
- **离线可用**：单个 HTML 文件，双击即开，不联网、不安装

## 快速开始

1. **在线看**：打开 <https://laowang-ai-xbb.github.io/effective-agents-illustrated/>
2. **本地看**：下载 `index.html`（单文件完整版，头像已内联），浏览器直接打开
3. **小工具版**：下载 `Building-Effective-Agents-小红书小工具.zip`，入口 `index.html` 在 zip 根目录，脚本已外置、外链已去除
4. **自己构建**：见下文「生成脚本链」

## 目录结构

```
effective-agents-illustrated/
├── index.html                                    # 单文件完整教程（GitHub Pages 入口）
├── Building-Effective-Agents-图解教程.html        # 同源完整版（便于本地下载）
├── Building-Effective-Agents-小红书小工具.zip      # 小红书小工具版
├── Building-Effective-Agents-icon与封面.zip       # icon ×2 / 封面 ×2
├── agents-minitool/                              # 小工具解包目录
│   ├── index.html
│   ├── app.js
│   └── avatar.png
├── agents-core/                                  # 生成工程
│   ├── build.py                                  # 主构建脚本
│   ├── content.py / lessons.py / extra_bank.py   # 内容与题库
│   ├── mobile_figs.py / ghpath.py                # 移动图解 / 官方 GitHub mark 渲染
│   ├── pack.py / verify.cjs                      # 打包与回归（58 项）
│   ├── bea.txt                                   # 原作纯文本备份
│   └── make_assets.py                            # 图标封面生成
├── llms.txt                                      # 给 AI 爬虫的站点索引
└── LICENSE                                       # MIT
```

## 生成脚本链

```
bea.txt（官方原文）
   ↓ 人工提炼 5 章 14 课
content.py    —— SVG 图解生成器 + 课程/术语/自测组件
lessons.py    —— 14 课内容数据
extra_bank.py —— 39 道补充题
build.py      —— 注入教程骨架 → 单文件 HTML
pack.py       —— 脚本外置 + 去外链 → 小工具 zip
verify.cjs    —— 58 项回归测试
```
重建命令：`python agents-core/build.py && python agents-core/pack.py && node agents-core/verify.cjs`

## 常见问题（FAQ）

**需要编程基础吗？** 不需要。所有专业名词都有大白话解释，图解承担主要讲解任务。

**和《Anthropic FDE 落地指南》是什么关系？** 那门课讲「怎么把 Agent 落地到真实企业环境」（项目管理视角），这门课讲「Agent 本身怎么设计」（架构视角），两门搭配食用更佳：<https://github.com/laowang-ai-xbb/anthropic-fde-agent-field-guide>

**内容是最新的吗？** 基于 Anthropic 2024 年 12 月发布的官方文章整理，是 Anthropic 官方对 Agent 设计最完整的一次公开表述。

**可以商用或二次传播吗？** 可以，MIT 协议。原作署名归 Anthropic。

**手机上能看吗？** 可以。每张图解都有专门适配手机的竖版，不需要横向滑动。

## 作者与致谢

**老王AI瞎bb** —— 把复杂的 AI 知识讲成人话。
- GitHub: [@laowang-ai-xbb](https://github.com/laowang-ai-xbb)
- 小红书: @老王AI瞎bb

原作：[Building Effective Agents](https://www.anthropic.com/research/building-effective-agents)，作者 Erik Schluntz、Barry Zhang（Anthropic）。

## 关键词 / Topics

`ai-agent` `ai-agents` `anthropic` `agentic-ai` `llm` `generative-ai` `ai-agent-tutorial` `visual-guide` `chinese` `education` `no-code` `ai-workflow` `prompt-chaining` `agentic-workflow` `building-effective-agents` `ai-agent-design` `claude` `agent-architecture`

## License

[MIT](LICENSE) © laowang-ai-xbb
