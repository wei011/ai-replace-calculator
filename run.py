# -*- coding: utf-8 -*-
"""
AI 冲击指数计算器 · 命令行
===========================

    python3 run.py 程序员
    python3 run.py 大学老师
    python3 run.py --rank        # 看高危榜 / 安全榜

数据来自学术开源数据集 AIOE（Language Modeling AIOE, Felten et al. 2021）。
纯标准库，零依赖。
"""
import sys
import argparse

from src import engine

BAR = 30


def bar(pct):
    n = int(round(pct / 100 * BAR))
    return "█" * n + "░" * (BAR - n)


def main():
    ap = argparse.ArgumentParser(description="AI 冲击指数计算器")
    ap.add_argument("job", nargs="?", help="职业（中文，如 程序员 / 律师 / 大学老师）")
    ap.add_argument("--rank", action="store_true", help="显示高危榜 / 安全榜")
    args = ap.parse_args()

    c = engine.load()
    print(f"\n数据：{c['meta']['n_occupations']} 个职业 · "
          f"{c['meta']['dataset']} · 来源 {c['meta']['source']}")

    if args.rank or not args.job:
        r = engine.rankings(10)
        print("\n🔴 AI 冲击高危榜（暴露度最高）")
        for i, o in enumerate(r["danger"], 1):
            print(f"  {i:>2}. {o['exposure_pct']:5.1f}%  {o['zh']}")
        print("\n🛡️ AI 安全港榜（暴露度最低）")
        for i, o in enumerate(r["safe"], 1):
            print(f"  {i:>2}. {o['exposure_pct']:5.1f}%  {o['zh']}")
        if not args.job:
            print("\n（输入职业查询：python3 run.py 程序员）")
            return

    hits = engine.search(args.job)
    if not hits:
        print(f"\n没找到「{args.job}」。试试：程序员 / 会计 / 律师 / 大学老师 / 设计师 / 司机")
        return
    occ = hits[0]
    a = engine.assess(occ)
    print(f"\n  {a['tier_icon']}  {a['zh']}")
    print(f"  AI 冲击指数  {bar(a['exposure_pct'])} {a['exposure_pct']:.1f}%")
    print(f"  段位：「{a['tier']}」—— {a['tier_blurb']}")
    print(f"  在 {a['n_featured']} 个常见职业里，AI 暴露度排第 {a['rank_in_featured']} 高")
    if len(hits) > 1:
        print(f"\n  你是不是想找：" + " / ".join(o["zh"] for o in hits[1:5]))
    print("\n  ⚠️ 提示：这是「暴露度」，不是「死刑判决」。暴露高也可能意味着"
          "「最该学会用 AI 把自己效率翻倍」。")


if __name__ == "__main__":
    main()
