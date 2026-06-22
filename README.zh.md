# ⚡ AI 冲击指数计算器：你的工作多久会被 AI 干掉？

**[English](README.md) | 中文**

> 大模型每 1.5 天更新一次。输入你的职业，用一份 **774 个职业的学术数据集**，
> 算出你的 **AI 冲击指数**——你在浪头，还是在岸上。零第三方依赖，自带 Web 界面。

![Python](https://img.shields.io/badge/python-3.8%2B-blue)
![Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen)
![License](https://img.shields.io/badge/license-MIT-yellow)
![Data](https://img.shields.io/badge/data-AIOE%20dataset-orange)

**为什么值得一试：**

- 🚫 **零第三方依赖** —— 纯 Python 标准库 + 原生 HTML/CSS/JS，`git clone` 完直接跑
- 📚 **数据是学术的，不是拍脑袋的** —— 用 Felten 等人 2021 年发表于《Strategic Management Journal》的 **AIOE 数据集**，仓库里不手写任何一个职业的分数
- 🎯 **生成式 AI 专用口径** —— 用的是数据集里的 **Language Modeling AIOE**，专门衡量「大模型能干的事」和你工作的重合度
- 🖥️ **CLI + Web + API 三件套**
- 🤚 **诚实** —— 它量的是「暴露度」，不是「死刑判决」，这一点写在最显眼的地方

---

## 🚀 快速开始

```bash
git clone https://github.com/wei011/ai-replace-calculator.git
cd ai-replace-calculator

# Web 界面（推荐）
python3 webapp/server.py --port 8050
# 打开 http://localhost:8050

# 命令行
python3 run.py 程序员
python3 run.py 大学老师
python3 run.py --rank     # 高危榜 / 安全港榜

# 重新从开源数据集构建数据（可选）
python3 -m src.fetch
```

---

## 🔴 高危榜 vs 🛡️ 安全港榜（真实数据，节选）

| AI 冲击高危榜 | 暴露度 | | AI 安全港榜 | 暴露度 |
|---|---|---|---|---|
| 电话销售 | 100% | | 舞蹈演员 | 0.4% |
| 大学文学教授 | 99.9% | | 建筑工人 | 6.3% |
| 大学外语 / 历史教授 | 99% | | 货车司机 | 6.6% |
| 律师 | 94% | | 焊工 | 9.0% |
| 翻译 / 口译 | 90% | | 消防员 | 9.3% |
| 程序员 | 77% | | 厨师 / 理发师 | <15% |

一句话总结这份数据：**越是「跟语言、文字、知识打交道」的脑力活，暴露度越高；
越是「靠身体、靠现场、靠双手」的活，AI 越够不着。** 连程序员自己都排到了 77%。

---

## 🧠 这个分是怎么来的

### 数据源：AIOE 数据集（`src/fetch.py`）

[AIOE-Data/AIOE](https://github.com/AIOE-Data/AIOE) 把 10 类 AI 能力，和 O*NET 定义的
52 项职业能力做了关联（关联强度来自 Amazon Mechanical Turk 众包矩阵），
再按每个职业用到哪些能力，加权算出它的 AI 暴露度。我们用其中专门针对大语言模型的
**Language Modeling AIOE**，覆盖 774 个职业。

### 指标：AI 冲击指数（`src/engine.py`）

把你的职业暴露度，换算成它在全部 774 个职业里的**百分位**——
80% 就代表「你的暴露度，高过 80% 的职业」。按百分位分五个段位：

**🔴 高危(80+) → 🟠 偏高 → 🟡 中等 → 🟢 较安全 → 🛡️ 安全港(<20)**

### 中文职业映射（`src/zh_names.py`）

AIOE 的职业是美国 SOC 英文名，我们给最常见的 137 个职业挑了中文名 + 搜索别名
（「码农」「程序员」都能搜到软件工程师）。百分位仍在全部 774 个职业里算。

---

## 🤚 重要：它量的是「暴露度」，不是「失业判决」

这一点必须说清，不然就成了制造焦虑的玩具：

- **暴露度高 ≠ 一定失业。** 它说的是「你的工作内容和大模型能干的事，重合得有多深」。
  重合度高，可能是被取代，**也可能是你最该学会用 AI 把自己效率翻十倍。**
- AIOE 衡量的是**能力层面的关联**，不含「这个国家这个行业的具体落地速度」——
  现实里还受成本、监管、人际信任等一堆因素影响。
- 它是一面**照见趋势的镜子**，帮你提前看清风往哪吹，不是给你判刑。

**正确用法**：看清自己的暴露度，然后把精力挪向 AI 干不了的部分——
现场、关系、判断、责任，以及「指挥 AI」本身。

---

```
License: MIT  ｜  依赖: 0  ｜  数据: AIOE (Felten et al. 2021)  ｜  启动: python3 webapp/server.py
```
