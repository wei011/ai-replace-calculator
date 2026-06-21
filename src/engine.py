# -*- coding: utf-8 -*-
"""
引擎层 —— 查询职业、给出 AI 冲击指数、风险段位、同类对比、高危/安全榜。

一个重要的诚实声明（也写进 README 和产品里）：
  这里量的是「**暴露度 / 冲击面**」——你的工作内容，和大模型能干的事，重合得有多深。
  暴露度高 ≠ 一定失业，也可能是「被 AI 大幅增强、效率翻倍」。
  但它确实标出了：**AI 浪潮拍过来时，你站在浪头还是岸上。**
"""
import os
import gzip
import json

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
DATA = os.path.join(ROOT, "data", "occupations.json.gz")

# 暴露度百分位 -> (段位名, emoji, 一句话)
TIERS = [
    (80, "高危", "🔴", "AI 已经敲门，你的核心工作正被大模型大面积覆盖"),
    (60, "偏高", "🟠", "不少环节会被 AI 接管，得尽快往它干不了的地方挪"),
    (40, "中等", "🟡", "一半对一半：会用 AI 的人吃掉不会用的人"),
    (20, "较安全", "🟢", "短期冲击有限，但别躺平，AI 在变快"),
    (0,  "安全港", "🛡️", "你的工作高度依赖身体 / 现场 / 人际，AI 短期碰不到"),
]

_CACHE = {}


def load():
    if _CACHE:
        return _CACHE
    if not os.path.exists(DATA):
        raise SystemExit("缺少 data/occupations.json.gz —— 请先运行 `python3 -m src.fetch` 构建数据。")
    with gzip.open(DATA, "rt", encoding="utf-8") as f:
        blob = json.load(f)
    _CACHE.update(blob)
    _CACHE["by_soc"] = {o["soc"]: o for o in blob["occupations"]}
    return _CACHE


def tier_of(pct):
    for thr, name, icon, blurb in TIERS:
        if pct >= thr:
            return name, icon, blurb
    return TIERS[-1][1:]


def featured(c=None):
    c = c or load()
    return [o for o in c["occupations"] if o["featured"]]


def search(query):
    """按中文名 / 别名关键词 / 英文名模糊匹配，返回候选职业列表（最多 8 个）。"""
    c = load()
    q = (query or "").strip().lower()
    if not q:
        return []
    hits, seen = [], set()

    def add(o):
        if o and o["soc"] not in seen:
            seen.add(o["soc"]); hits.append(o)

    # 1) 关键词别名精确命中
    for kw, soc in c["keywords"].items():
        if q == kw.lower():
            add(c["by_soc"].get(soc))
    # 2) 中文名包含
    for o in featured(c):
        if q in o["zh"].lower():
            add(o)
    # 3) 关键词别名包含
    for kw, soc in c["keywords"].items():
        if q in kw.lower():
            add(c["by_soc"].get(soc))
    # 4) 英文名包含
    for o in c["occupations"]:
        if q in o["en"].lower():
            add(o)
    return hits[:8]


def assess(occ):
    """给一个职业对象，产出完整评估。"""
    c = load()
    pct = occ["exposure_pct"]
    name, icon, blurb = tier_of(pct)
    feat = sorted(featured(c), key=lambda o: -o["score"])
    rank = next((i for i, o in enumerate(feat) if o["soc"] == occ["soc"]), None)
    return {
        "soc": occ["soc"], "zh": occ["zh"], "en": occ["en"],
        "score": occ["score"],
        "exposure_pct": pct,          # 暴露度在全部 774 个职业里的百分位
        "tier": name, "tier_icon": icon, "tier_blurb": blurb,
        "rank_in_featured": (rank + 1) if rank is not None else None,
        "n_featured": len(feat),
    }


def rankings(n=10):
    """高危榜 / 安全榜（只取有中文名的，便于展示）。"""
    feat = featured()
    hi = sorted(feat, key=lambda o: -o["score"])[:n]
    lo = sorted(feat, key=lambda o: o["score"])[:n]
    return {"danger": hi, "safe": lo}
