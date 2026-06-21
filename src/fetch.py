# -*- coding: utf-8 -*-
"""
数据获取层 —— 唯一的真实数据源。

数据来自学术开源数据集 AIOE-Data/AIOE（Felten, Raj & Seamans, 2021，
发表于 Strategic Management Journal）。我们用其中的
「Language Modeling AIOE」——专门衡量**生成式 / 大语言模型** AI 对每个职业的
「暴露度」：分数越高，说明这个职业的核心能力，和大模型能干的事重合越多。

  https://github.com/AIOE-Data/AIOE

和世界杯项目用 FIFA API、高考项目用开源录取数据是一个道理：
仓库里不手写任何一个职业的分数，全部来自可验证的公开数据集。

输出 data/occupations.json.gz：774 个职业 × (SOC码, 英文名, 中文名, 暴露度, 百分位)。

纯标准库（zipfile + xml.etree），零第三方依赖。
"""
import io
import os
import gzip
import json
import zipfile
import urllib.request
import xml.etree.ElementTree as ET

from .zh_names import ZH_NAMES, ZH_KEYWORDS

REPO = "AIOE-Data/AIOE"
FILE = "Language Modeling AIOE and AIIE.xlsx"
RAW = f"https://raw.githubusercontent.com/{REPO}/main/" + urllib.request.quote(FILE)

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
RAW_XLSX = os.path.join(ROOT, "data", "lm_aioe.xlsx")
OUT = os.path.join(ROOT, "data", "occupations.json.gz")

M = "{http://schemas.openxmlformats.org/spreadsheetml/2006/main}"


def _download():
    os.makedirs(os.path.dirname(RAW_XLSX), exist_ok=True)
    req = urllib.request.Request(RAW, headers={"User-Agent": "ai-replace/1.0"})
    with urllib.request.urlopen(req, timeout=60) as r:
        blob = r.read()
    with open(RAW_XLSX, "wb") as f:
        f.write(blob)


def _parse(path):
    z = zipfile.ZipFile(path)
    ss = []
    if "xl/sharedStrings.xml" in z.namelist():
        r = ET.fromstring(z.read("xl/sharedStrings.xml"))
        for si in r.iter(M + "si"):
            ss.append("".join(t.text or "" for t in si.iter(M + "t")))

    def cv(c):
        v = c.find(M + "v")
        if v is None or v.text is None:
            isn = c.find(M + "is")
            return "".join(t.text or "" for t in isn.iter(M + "t")) if isn is not None else ""
        return ss[int(v.text)] if c.get("t") == "s" else v.text

    sf = sorted(n for n in z.namelist() if n.startswith("xl/worksheets/sheet"))[0]
    rows = ET.fromstring(z.read(sf)).find(M + "sheetData").findall(M + "row")
    out = []
    for row in rows[1:]:
        cells = [cv(c) for c in row.findall(M + "c")]
        if len(cells) >= 3 and cells[0] and cells[2]:
            try:
                out.append((cells[0].strip(), cells[1].strip(), float(cells[2])))
            except ValueError:
                continue
    return out


def build(verbose=True):
    if not os.path.exists(RAW_XLSX):
        if verbose:
            print("[1/3] 下载 AIOE 开源数据集 ...")
        _download()
    if verbose:
        print("[2/3] 解析 + 计算百分位 ...")
    rows = _parse(RAW_XLSX)
    assert len(rows) > 700, f"职业数过少（{len(rows)}），数据异常"

    # 百分位：暴露度越高，越靠前（替代风险越高）。pct = 高于多少比例的职业
    scores = sorted(v for _, _, v in rows)
    n = len(scores)
    import bisect

    occs = []
    for soc, en, v in rows:
        pct = 100.0 * bisect.bisect_right(scores, v) / n
        zh = ZH_NAMES.get(soc, "")
        occs.append({
            "soc": soc, "en": en, "zh": zh,
            "score": round(v, 4),
            "exposure_pct": round(pct, 1),   # 暴露度在所有职业中的百分位
            "featured": bool(zh),            # 是否有中文名（进入可搜索列表）
        })
    occs.sort(key=lambda o: -o["score"])

    meta = {
        "source": f"https://github.com/{REPO}",
        "dataset": "Language Modeling AIOE (Felten, Raj & Seamans, 2021)",
        "n_occupations": n,
        "n_featured": sum(1 for o in occs if o["featured"]),
        "score_min": round(min(scores), 4),
        "score_max": round(max(scores), 4),
    }
    with gzip.open(OUT, "wt", encoding="utf-8") as f:
        json.dump({"meta": meta, "occupations": occs,
                   "keywords": ZH_KEYWORDS}, f,
                  ensure_ascii=False, separators=(",", ":"))
    if verbose:
        print(f"[3/3] 完成：{n} 个职业（{meta['n_featured']} 个带中文名）-> {OUT}")
    return meta


if __name__ == "__main__":
    build()
