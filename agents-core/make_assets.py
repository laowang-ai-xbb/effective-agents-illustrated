# -*- coding: utf-8 -*-
"""Building Effective Agents icon ×2 / 封面 ×2（沿用 v3 设计语言）。
   A 标记 = 三笔等宽细线；陶土橙 + 暖中性；Noto Sans SC Medium。"""
import os
from PIL import Image, ImageDraw, ImageFont

import ghpath

D = os.path.dirname(os.path.abspath(__file__))

CREAM = (240, 238, 230)
PAPER = (255, 255, 255)
INK = (25, 25, 25)
CLAY = (217, 119, 87)
CLAY_D = (184, 92, 60)
FOG = (138, 135, 128)
LINE = (222, 216, 204)
WARM = (233, 228, 217)

TITLE_FONT = "C:/Windows/Fonts/Noto Sans SC Medium (TrueType).otf"
SANS_CN = "C:/Windows/Fonts/Noto Sans SC (TrueType).otf"
SANS_MD = "C:/Windows/Fonts/Noto Sans SC Medium (TrueType).otf"


def font(path, size):
    try:
        return ImageFont.truetype(path, size)
    except Exception:
        return ImageFont.truetype("C:/Windows/Fonts/msyh.ttc", size)


def a_mark(d, cx, cy, h, fill):
    """Anthropic 式三笔 A：两条等宽斜腿 + 一条横杠，平头端点。"""
    w = h * 0.70
    t = max(3, int(round(h * 0.095)))
    top = cy - h / 2
    bot = cy + h / 2
    d.line([(cx - w / 2 + t / 2, bot), (cx, top + t / 2)], fill=fill, width=t)
    d.line([(cx, top + t / 2), (cx + w / 2 - t / 2, bot)], fill=fill, width=t)
    d.rectangle((int(cx - t / 2), int(top), int(cx + t / 2), int(top + t)), fill=fill)
    by = int(cy + h * 0.13)
    bw = w * 0.45
    d.rectangle((int(cx - bw / 2), by - t // 2, int(cx + bw / 2), by + t // 2), fill=fill)


_GH_CACHE = {}


def gh_mark(im, cx, cy, size, fill):
    """GitHub octicon 官方 mark（skia 渲染），直接粘贴到 RGB 图上。
    颜色带缓存，避免每次重渲染。"""
    key = tuple(fill)
    if key not in _GH_CACHE:
        _GH_CACHE[key] = ghpath.github_mark(1024, color=fill)
    mark = _GH_CACHE[key].resize((size, size), Image.LANCZOS)
    im.paste(mark, (int(cx - size / 2), int(cy - size / 2)), mark)


def paste_avatar(im, x, y, size):
    av = Image.open(os.path.join(D, '..', 'avatar.png')).convert('RGB').resize((size, size), Image.LANCZOS)
    mask = Image.new('L', (size, size), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, size - 1, size - 1), fill=255)
    im.paste(av, (x, y), mask)


GH_REPO = 'github.com/laowang-ai-xbb/effective-agents-illustrated'


def cover_footer(im, d):
    W, H = im.size
    d.rectangle((0, H - 176, W, H), fill=PAPER)
    d.line((0, H - 176, W, H - 176), fill=LINE, width=3)
    d.ellipse((96, H - 144, 188, H - 52), fill=CREAM)
    paste_avatar(im, 101, H - 139, 82)
    d.text((212, H - 140), '老王AI瞎bb', font=font(SANS_MD, 42), fill=INK)
    d.text((212, H - 82), '小红书 · 零基础图解', font=font(SANS_CN, 30), fill=FOG)
    gh_mark(im, W - 96 - 23, H - 112 + 23, 46, INK)
    repo_text = '已在 GitHub 开源'
    rf = font(SANS_MD, 32)
    tw = d.textbbox((0, 0), repo_text, font=rf)[2]
    d.text((W - 96 - 46 - 18 - tw, H - 112 + 6), repo_text, font=rf, fill=FOG)
    d.text((W - 96 - d.textbbox((0, 0), GH_REPO, font=font(SANS_CN, 22))[2], H - 58),
           GH_REPO, font=font(SANS_CN, 22), fill=FOG)


def cover_header(im, d, kicker, title_lines, subtitle_lines):
    d.rounded_rectangle((100, 126, 168, 132), radius=3, fill=CLAY)
    d.text((188, 110), kicker, font=font(SANS_MD, 36), fill=CLAY_D)
    y = 222
    for line in title_lines:
        d.text((96, y), line, font=font(TITLE_FONT, 104), fill=INK)
        y += 150
    d.rounded_rectangle((100, y + 10, 236, y + 16), radius=3, fill=CLAY)
    y += 66
    for line in subtitle_lines:
        d.text((100, y), line, font=font(SANS_CN, 42), fill=FOG)
        y += 66


def icon_a():
    S = 1024
    im = Image.new('RGB', (S, S), CREAM)
    d = ImageDraw.Draw(im)
    m = 88
    d.rounded_rectangle((m, m, S - m, S - m), radius=190, fill=CLAY)
    a_mark(d, S / 2, S / 2 + 6, 470, PAPER)
    out = os.path.join(D, '图标-EffectiveAgents-A标记.png')
    im.save(out, 'PNG', optimize=True)
    print('saved', out)
    return out


def icon_b():
    S = 1024
    im = Image.new('RGB', (S, S), CREAM)
    d = ImageDraw.Draw(im)
    m = 76
    d.rounded_rectangle((m, m, S - m, S - m), radius=180, fill=PAPER, outline=LINE, width=5)
    a_mark(d, S / 2, S / 2 - 26, 430, CLAY)
    y = 782
    d.line((272, y, 752, y), fill=LINE, width=4)
    for i, x in enumerate((272, 392, 512, 632, 752)):
        r = 9 if i < 4 else 15
        col = CLAY if i == 4 else WARM
        d.ellipse((x - r, y - r, x + r, y + r), fill=col, outline=CLAY if i == 4 else LINE, width=3)
    out = os.path.join(D, '图标-EffectiveAgents-描边版.png')
    im.save(out, 'PNG', optimize=True)
    print('saved', out)
    return out


def cover_a():
    W, H = 1536, 2048
    im = Image.new('RGB', (W, H), CREAM)
    d = ImageDraw.Draw(im)
    cover_header(im, d,
        'ANTHROPIC  ·  BUILDING EFFECTIVE AGENTS',
        ['Anthropic 教你', '造 AI Agent'],
        ['一块积木 · 五种套路 · 一个 Agent', '零基础也能看懂的官方方法论'])
    pts = [(300, 1360), (520, 1278), (740, 1305), (960, 1130), (1220, 1000)]
    d.line(pts, fill=LINE, width=6, joint='curve')
    for i, (x, y) in enumerate(pts):
        last = i == len(pts) - 1
        r = 30 if last else 18
        d.ellipse((x - r, y - r, x + r, y + r),
                  fill=CLAY if last else CREAM,
                  outline=CLAY if last else FOG, width=5 if last else 4)
    d.text((1220, 1070), 'Agent', font=font(SANS_MD, 34), fill=CLAY_D, anchor='ma')
    d.text((W // 2, 1530), '从一块积木到自主 Agent', font=font(TITLE_FONT, 54), fill=INK, anchor='mm')
    d.text((W // 2, 1602), 'Building Effective Agents 图解版', font=font(SANS_CN, 32), fill=FOG, anchor='mm')
    cover_footer(im, d)
    out = os.path.join(D, '封面-EffectiveAgents-A-暖白杂志.png')
    im.save(out, 'PNG', optimize=True)
    print('saved', out)
    return out


def cover_b():
    W, H = 1536, 2048
    im = Image.new('RGB', (W, H), CREAM)
    d = ImageDraw.Draw(im)
    cover_header(im, d,
        '五种套路 · 一条学习路线',
        ['Anthropic 教你', '造 AI Agent'],
        ['提示词链 · 路由 · 并行 · 调度 · 评估循环', '最后才是 Agent——每一步都有数据的许可'])
    stages = [('积木', 0.42), ('链', 0.54), ('路由', 0.66), ('并行', 0.78), ('调度', 0.90), ('Agent', 1.0)]
    x0, x1 = 230, 1100
    y0, dy = 1010, 106
    d.line((x0, y0 - 40, x0, y0 + dy * 5 + 40), fill=LINE, width=4)
    for i, (label, scale) in enumerate(stages):
        y = y0 + i * dy
        end = int(x0 + (x1 - x0) * scale)
        last = i == len(stages) - 1
        d.line((x0, y, end, y), fill=CLAY if last else WARM, width=8 if last else 4)
        d.ellipse((x0 - 11, y - 11, x0 + 11, y + 11), fill=CLAY if last else CREAM,
                  outline=CLAY if last else FOG, width=4)
        d.text((end + 24, y - 18), label, font=font(SANS_MD, 36), fill=CLAY_D if last else FOG)
    d.text((W // 2, 1750), '从简单到复杂，每步都算数', font=font(TITLE_FONT, 48), fill=INK, anchor='mm')
    cover_footer(im, d)
    out = os.path.join(D, '封面-EffectiveAgents-B-套路阶梯.png')
    im.save(out, 'PNG', optimize=True)
    print('saved', out)
    return out


if __name__ == '__main__':
    icon_a()
    icon_b()
    cover_a()
    cover_b()
