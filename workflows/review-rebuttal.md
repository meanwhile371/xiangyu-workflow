# W8 — 审稿与返修

## 何时用

收到审稿意见,需要回复审稿人并修改论文。用户说「审稿意见」「rebuttal」「返修」「被拒了怎么办」。

不适用:首次投稿前的自审 → W1 步骤 6 或 W12;论文还没成稿 → W1。

## 步骤

```
1 of 4  意见拆解         → REVIEWS_ANALYSIS.md
2 of 4  逐条回应         → RESPONSE_DRAFT.md
3 of 4  改稿             → paper/main_v2.md + CHANGES.md
4 of 4  最终检查         → REBUTTAL_PACKAGE/
```

预计 1–2 周(小改)到 3–4 周(大改);需要补实验时另加 1–2 个月。

## 各步骤

### 步骤 1 — 意见拆解

**操作:**

1. **原样收录** — 把每位审稿人和编辑的意见逐字录入 `REVIEWS_ANALYSIS.md`,不改写、不省略,保留编号(如 R1-C3)。意见原文是后续核对"是否回应了"的唯一依据。

2. **逐条拆四层** — 每条意见填写四栏:

   | 栏位 | 要回答的问题 | 示例 |
   |------|--------------|------|
   | 原话 | 他具体说了什么 | "Baselines are insufficient; MethodX (2024) is missing" |
   | 真实关切 | 他担心的是什么 | 担心 cherry-pick 弱基线,实际性能可能不如最新方法 |
   | 可执行行动 | 我们具体做什么 | 补 MethodX 对比实验;若代码未公开,复现并注明 |
   | 可否只解释 | 能否不改论文 | 不能,这是合理要求 |

3. **分类定级** — 每条标 Major / Minor / Optional:
   - **Major**:方法缺陷、实验不足、结论可信度、与已有工作区分不清、写作严重不清
   - **Minor**:细节缺失、图表不清、引用遗漏、语言问题
   - **Optional**:建议性意见、超出合理范围的要求、与另一位审稿人矛盾的要求

4. **识别冲突** — 两位审稿人要求相反时(如 R1 要删某段、R2 要展开),单独列出,在步骤 2 设计折中方案,不当成两条独立意见处理。

**产出** `REVIEWS_ANALYSIS.md`,结构:

```markdown
## Reviewer 1
### Major
#### R1-C1 [一句话概括]
- 原话:
- 真实关切:
- 行动:
- 可否只解释:
- 优先级:
```

闸门:
```yaml
- {kind: machine, check: required_files, files: [REVIEWS_ANALYSIS.md]}
- {kind: machine, check: regex, file: REVIEWS_ANALYSIS.md, pattern: '^#{3,4}\s*R\d+-C\d+', min_matches: 5}
- {kind: falsifiable_check, claim: 每条 Major 都有行动栏,且不是「已解释」}
- {kind: semantic, claim: 与审稿意见原件逐条核对无遗漏, verify_by: 用户验收}
```

---

### 步骤 2 — 逐条回应

**操作:**

1. **选模板** — 按意见类型套用,三种基本结构:

   **合理批评(感谢 + 承认 + 行动):**
   ```
   We thank the reviewer for this comment. We agree that [问题] matters.
   We have now [具体改动], as described in [位置]. Specifically, [细节].
   ```

   **误解(尊重 + 澄清 + 佐证):**
   ```
   We appreciate the reviewer raising this point. We would like to clarify
   that [澄清]. This is stated in [原文位置]. To make it clearer, we have
   now [加强表述].
   ```

   **不合理或做不到(礼貌 + 原因 + 替代):**
   ```
   We thank the reviewer for this suggestion. [为何不可行].
   As an alternative, we have [替代方案], which addresses the underlying
   concern about [关切].
   ```

2. **写清位置和证据** — 每条回应必须给:改在哪(节/页/行)、补了什么(表/图编号)、为什么这能解决问题。没有对应改动的回应,必须写明为何不改。

3. **冲突意见的写法:**
   ```
   We note R1 suggested [A] while R2 suggested [B]. We have [取舍],
   because [理由], and added a discussion of [另一观点] in Section X.
   ```

4. **语气底线** — 不质疑审稿人专业性,不说"审稿人没仔细读",不推卸责任,不使用情绪化表达。即使意见有误,也先承认关切再澄清事实。

**产出** `RESPONSE_DRAFT.md`,按审稿人分节,编号与 REVIEWS_ANALYSIS 一一对应。

闸门:
```yaml
- {kind: machine, check: required_files, files: [RESPONSE_DRAFT.md]}
- {kind: falsifiable_check, claim: 每条 Major 都有回应,编号与 REVIEWS_ANALYSIS 一致}
- {kind: falsifiable_check, claim: 每条回应标注了修改位置或明确的「不改」理由}
- {kind: semantic, claim: 语气专业、无攻击性, verify_by: 用户通读}
```

---

### 步骤 3 — 改稿

**操作:**

1. **先改后写** — 按步骤 2 承诺的顺序改稿。改动量大的先做,小改动最后做。禁止在改稿过程中新增未承诺的大幅重写。

2. **留痕** — 保存为 `paper/main_v2.md`,保留 v1 不动。用以下任一方式记录差异:
   - Git:`git diff v1..v2 > CHANGES.diff`
   - Word:开启"修订"模式
   - LaTeX:`\usepackage{changes}` + `\added{}` / `\deleted{}` / `\replaced{}{}`

3. **改动的四类** — 补充内容(新实验、新表、细节)、修改表述、调整结构、删除内容。删除只在审稿人明确要求或确无价值时做,并在回应中说明。

4. **一致性自查** — 新加内容的行文风格与原文一致;图表编号连续;新增引用已进入参考文献;正文引用与列表对应。

5. **写改动清单** `CHANGES.md`,按 Major/Minor 分组,每条给:"改动内容、回应了哪条意见、位置"。

闸门:
```yaml
- {kind: machine, check: required_files, files: [paper/main_v2.md, CHANGES.md]}
- {kind: falsifiable_check, claim: 回应信里承诺的每处改动都能在 v2 中找到}
- {kind: falsifiable_check, claim: 新增引用都在参考文献列表中}
- {kind: semantic, claim: 新加内容与原文风格一致, verify_by: 用户抽读}
```

**铁律**:为迎合审稿而改动数字、扩大结论或删掉不利结果,一律不写。数据与证据边界不因审稿意见而变。

---

### 步骤 4 — 最终检查

**操作:**

1. **交叉核对** — 回应信、改动清单、v2 三方对齐:

   ```python
   import re
   resp = open('RESPONSE_DRAFT.md', encoding='utf-8').read()
   changes = open('CHANGES.md', encoding='utf-8').read()
   locs = set(re.findall(r'(?:Section|Table|Figure)\s*\d+', resp))
   missing = [x for x in locs if x not in changes]
   print('承诺了但清单未列:', missing)
   ```

2. **写投稿信** — 给编辑的 cover letter:稿件编号、主要改动 2–3 条、对所有意见已回应的声明、感谢。

3. **打包** — 目录结构:

   ```
   REBUTTAL_PACKAGE/
   ├── CoverLetter.pdf
   ├── ResponseToReviewers.pdf
   ├── Manuscript_Revised.pdf
   ├── Manuscript_Revised_Tracked.pdf
   ├── figures/
   ├── tables/
   └── supplementary/
   ```

4. **逐项自检** — 所有意见已回应;回应信位置准确;修订稿可编译;新引用齐全;文件命名符合期刊要求;PDF 可打开可搜索;带修订痕迹版本与干净版本内容一致。

闸门:
```yaml
- {kind: machine, check: required_files, files: [REBUTTAL_PACKAGE/ResponseToReviewers.pdf, REBUTTAL_PACKAGE/Manuscript_Revised.pdf]}
- {kind: falsifiable_check, claim: 回应信引用的图表编号都存在于 v2}
- {kind: semantic, claim: 全部材料齐全、命名合规, verify_by: 用户最终确认}
```

## 依赖关系

```
审稿意见 → REVIEWS_ANALYSIS.md → RESPONSE_DRAFT.md ⇄ paper/main_v2.md → CHANGES.md → REBUTTAL_PACKAGE/
```

回应与改稿要反复迭代:改稿中发现回应写得不实,回头改回应;回应中承诺了新改动,补进 v2。两者不同步是最常见的退稿原因。

## 常见失效

| 现象 | 原因 | 处理 |
|------|------|------|
| 编辑说"未回应 R2-C4" | 回应信漏条 | 按编号逐条对表 |
| 改动与回应不符 | 改稿时临时改主意 | 以 v2 为准回改回应 |
| 新实验数据与旧结论冲突 | 补实验后未更新讨论 | 同步改结论与摘要 |
| 修订稿编译失败 | 只改了 md 没改 tex | 以编译通过的版本为准 |

## 心态与节奏

第一眼看到意见时情绪化是正常的,给自己 1 天再动手。Major Revision 不等于拒稿。多数学会期刊的 major revision 接受率在 60%–80% 量级(经验值,非官方统计,不能作为承诺)。把期限前一周留给意外情况。
