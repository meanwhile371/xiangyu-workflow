# W10 — 想法发现

## 何时用

只有研究方向,还没有可执行的题目。用户说「没想好做什么」「给个方向帮我找 idea」「帮我选题」。

不适用:已经有明确 idea 和实验计划 → W11;要直接写论文 → W1。

## 步骤

```
1 of 4  文献调研     → literature_scan.md
2 of 4  头脑风暴     → IDEA_REPORT.md（候选池）
3 of 4  新颖性验证   → novelty_check.md
4 of 4  收敛与选定   → IDEA_CANDIDATES.md + RESEARCH_CONTRACT.md
```

预计 30–60 分钟。步骤 4 带人工检查点(选哪个 idea)。

## 各步骤

### 步骤 1 — 文献调研

围绕研究方向检索近年工作,记录每条的问题、方法、结论、遗留缺口。每条必须有可核验的标识(DOI、arXiv 号或可检索的完整标题)。

产出 `literature_scan.md`。

闸门:
```yaml
- {kind: machine, check: min_size, file: literature_scan.md, bytes: 1200}
- {kind: machine, check: min_entries, file: literature_scan.md, min: 10}
- {kind: falsifiable_check, claim: 每条文献都能通过标识或标题在权威源找到}
```

检索不到就写「未检索到」。不杜撰作者、标题、年份、DOI。

### 步骤 2 — 头脑风暴

基于文献缺口生成候选池,数量宜多(8–12 个),每个写清:一句话描述、要解决的缺口、预期方法、最小可行实验、主要风险。

产出 `IDEA_REPORT.md`。

闸门:
```yaml
- {kind: machine, check: regex, file: IDEA_REPORT.md, pattern: '^##\s*(Idea|候选)', min_matches: 5}
- {kind: falsifiable_check, claim: 每个候选都能指回 literature_scan.md 中的某个缺口}
```

### 步骤 3 — 新颖性验证

对每个候选单独检索,判断是否已有人做过。分三档:已被做过、部分重叠、未见先例。重叠的要写明与哪篇重叠、差异在哪。

产出 `novelty_check.md`。

闸门:
```yaml
- {kind: machine, check: required_files, files: [novelty_check.md]}
- {kind: falsifiable_check, claim: 标为「未见先例」的候选附有检索式与检索范围}
- {kind: semantic, claim: 「未见先例」只表示在所查范围内未见,不表示一定无人做过, verify_by: 用户验收}
```

### 步骤 4 — 收敛与选定

把候选收敛到 3–5 个,其余归入「已否决」并写明原因。**人工检查点**:由用户从中选定一个。

选定后生成 `RESEARCH_CONTRACT.md`,只含当前这个 idea:选定理由、核心主张、方法概要、实验设计、基线、关键决策、状态清单。

为什么要拆出这份契约:候选池留在上下文里会污染后续工作。新会话和上下文压缩后只读契约,不读整个候选池。

`IDEA_CANDIDATES.md` 结构:当前 idea、候选列表、已否决列表、idea 切换记录。

闸门:
```yaml
- {kind: machine, check: required_files, files: [IDEA_CANDIDATES.md, RESEARCH_CONTRACT.md]}
- {kind: machine, check: regex, file: RESEARCH_CONTRACT.md, pattern: '^##\s*(Selected Idea|选定|核心主张|Core Claims)', min_matches: 2}
- {kind: semantic, claim: 用户已明确选定一个 idea, verify_by: 检查点记录}
```

## 依赖关系

```
literature_scan.md → IDEA_REPORT.md → novelty_check.md → IDEA_CANDIDATES.md → RESEARCH_CONTRACT.md
```

切换 idea 时,在 `IDEA_CANDIDATES.md` 记一条切换记录,重新生成契约,下游(W11 的实验计划)全部标 stale。

## 与其他工作流的衔接

- 选定后接 W11 做实验,或接 W1 直接成稿。
- 全流程 W9 的步骤 1–2 即本流程。
