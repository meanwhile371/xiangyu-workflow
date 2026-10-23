# W2 — 数学建模竞赛

## 何时用

数模竞赛论文:国赛(CUMCM)、美赛(MCM/ICM)、华为杯、MathorCup、深圳杯等。用户说「写数模」「比赛」「竞赛论文」「美赛」「国赛」。

与学术论文的区别:赛题给定、时间压在 3–4 天(研究生赛 5 天)、评审重实效轻理论深度、交付物是 PDF 加承诺书与支撑材料。

不适用:要投稿期刊 → W1;只做图表 → W7。

## 先定赛事

不同赛事的步骤链、语言、默认页数、封面样式不同,先查 `references/competitions.md` 确认:

- 中文标准链:赛题分析 → 建模 → 编程 → 图表 → 论文 → 编译
- 英文标准链:Analysis → Modeling → Code → Figures → Paper → Compile
- 统计建模大赛:选题规划 → 数据采集分析 → 图表 → 论文 → 编译
- MathorCup 大数据赛:多一个「结果文件」「提交包」独立交付物

表里的页数与时间是默认值,**不是官方规定**。开始前向用户核对:今年的格式要求(摘要页、页数上限、是否匿名、附录要求)、提交方式、截止时间。拿不到通知就看赛题首页附的说明,不凭往年经验断言。

## 步骤

```
1 of 9  赛题分析       → PROBLEM_ANALYSIS.md
2 of 9  文献速查       → literature_brief.json
3 of 9  数据理解       → DATA_CHECK.md
4 of 9  建模方案       → MODELING_REPORT.md
5 of 9  求解实现       → code/ + RESULTS.md + figures/
6 of 9  架构图/流程图   → figures/workflow.png
7 of 9  初稿           → paper/main.md
8 of 9  自审           → REVIEW_REPORT.md
9 of 9  定稿           → paper/main.pdf + submission/
```

依赖链:

```
PROBLEM_ANALYSIS.md → MODELING_REPORT.md → RESULTS.md → figures/ → paper/main.md → paper/main.pdf
```

`MODELING_REPORT.md` 改了必须重跑 `RESULTS.md`,否则论文里的图还是旧假设。这是本工作流最常见的失效源。

## 各步骤

### 步骤 1 — 赛题分析

**操作:**

1. **逐问拆解** — 每个小问单独成节,写清:题目要求、可用的输入、要求的输出形式(数值、表、图、方案)。三问以上的赛题,先做出一道完整的小问,再并行推进其余小问,不要三问同时起步。

2. **识别题型** — 判断每问偏向哪类:

   | 题型 | 识别特征 | 常见陷阱 |
   |------|----------|----------|
   | 优化 | 有目标函数和约束、"最优""最小成本" | 约束漏写、目标与约束混淆 |
   | 预测 | 有时间序列或趋势 | 用未来数据回测、忽略平稳性 |
   | 评价 | 多指标排序 | 权重拍脑袋、未做敏感性 |
   | 分类/聚类 | 有标签或无监督分组 | 未标准化、类别不平衡 |
   | 仿真 | 随机过程、排队、传播 | 随机种子单一、未给置信区间 |
   | 机理建模 | 物理/化学/生物规律 | 量纲不一致、参数无来源 |

3. **估评分点** — 按赛题措辞推断:(a) 必答项;(b) 加分项(如灵敏度分析、模型推广);(c) 评审最可能扣分处(结果没有验证、假设没有依据)。这一栏是推测,写明"推测"。

4. **排时间表** — 按剩余小时数分配,给每问和每步定截止点。留出最后 6–8 小时只做编译、检查、打包。

5. **列数据缺口** — 赛题附件是否齐全、单位是否明确、是否有缺失。缺口要在假设里显式写出处理方式。

**产出** `PROBLEM_ANALYSIS.md`:

```markdown
## 问题一
### 要求
### 输入与输出
### 题型判断
### 关键难点
### 数据缺口

## 评分点推测
## 时间表
```

若比赛要求先选一道题,把选题理由也写进来(数据可得性、方法把握、时间可行性)。

闸门:
```yaml
- {kind: machine, check: required_files, files: [PROBLEM_ANALYSIS.md]}
- {kind: machine, check: regex, file: PROBLEM_ANALYSIS.md, pattern: '^#{2,3}\s*(问题|第\s*\d+\s*问|[Qq]\d+)', min_matches: 2}
- {kind: machine, check: min_size, file: PROBLEM_ANALYSIS.md, bytes: 1200}
- {kind: falsifiable_check, claim: 每个小问都写明了要求与输出形式}
- {kind: semantic, claim: 题目理解与赛题原文一致, verify_by: 用户核对}
```

---

### 步骤 2 — 文献速查

**操作:**

比赛只给几小时做调研,目标不是综述,而是**找到可用的方法**。

1. **定向检索** — 按题型找方法,不按关键词泛搜:
   - 优化类:查同类赛题的建模思路、常用求解器
   - 预测类:查该数据领域的常用模型(如交通流、销量、电力负荷)
   - 评价类:查指标体系怎么定、权重方法怎么选
   - 机理类:查原始定律与经验公式

2. **检索渠道:**
   - 中文:知网、万方(方法类综述优先)
   - 英文:Google Scholar、arXiv、Web of Science
   - 历年优秀论文:只用来参考结构和方法,不引用、不抄

3. **核验可用性** — 每条记下:方法是只给了思路,还是给了可直接用的公式和参数?有没有开源实现?没有实现的要有把握自己写。

**产出** `literature_brief.json`:

```json
[{
  "title": "...",
  "authors": ["..."],
  "year": 2023,
  "venue": "...",
  "identifier": "DOI 或 arXiv 号或可检索标题",
  "method": "一句话说明方法",
  "usable": "direct | concept | no",
  "note": "能否直接用,缺什么"
}]
```

**禁止**:杜撰文献。只在网上看到转述、没找到原文的,标 `"verified": false` 并写明来源。

闸门:
```yaml
- {kind: machine, check: required_files, files: [literature_brief.json]}
- {kind: machine, check: json_array_size, file: literature_brief.json, min: 3}
- {kind: falsifiable_check, claim: 每条有标识符或可检索标题,未核实的已标注}
```

时间上限:小时级。查不到就直接用自己的办法,不要卡在文献上。

---

### 步骤 3 — 数据理解

**操作:**

1. **逐列过一遍** — 字段名、单位、取值范围、缺失比例。字段含义看不懂就问用户或从赛题附件推断,把推断写进假设。

2. **按问题分类处理:**

   | 问题 | 处理 | 必须记录 |
   |------|------|----------|
   | 缺失值 | 删除/均值/中位数/插值/模型插补 | 用了哪种、影响了多少行 |
   | 异常值 | 3σ 或 IQR 判定,保留或剔除 | 阈值、剔除条数 |
   | 单位不一致 | 统一到 SI | 换算系数 |
   | 时间不等间隔 | 插值或重采样 | 方法、频率 |
   | 重复记录 | 按业务键去重 | 键、去掉多少 |
   | 类别编码混乱 | 建映射表 | 原值→标准值 |

3. **画一张数据画像** — 分布直方图、缺失热力图、时间趋势。图不是给论文用的,是给自己看数据长什么样。

4. **落地清洗脚本** — 清洗写成脚本,不手工改 Excel。脚本输出 `data/clean/`,保留原始数据不动。这样论文里的数都能复算。

**产出** `DATA_CHECK.md` + `data/clean/`:

```markdown
## 数据来源
## 字段说明
| 字段 | 含义 | 单位 | 类型 | 缺失率 |
## 清洗记录
| 处理 | 规则 | 影响行数 |
## 已知局限
```

闸门:
```yaml
- {kind: machine, check: required_files, files: [DATA_CHECK.md]}
- {kind: machine, check: dir_exists, dir: data/clean}
- {kind: falsifiable_check, claim: 每个字段的含义有依据,不是猜的}
- {kind: falsifiable_check, claim: 清洗前后行数差额等于各规则影响之和}
```

无原始数据时不得生成数值。赛题没给的数据不能"合理假设"出一组来充数;只能写"缺 X,未做推断"或在假设里声明替代量。

---

### 步骤 4 — 建模方案

**操作:**

1. **每个小问一节** — 每节写:模型选择与理由、数学表达(目标/约束/递推式)、假设、求解思路、备选方案与取舍。

2. **模型选择要有理由** — 不说"本文采用 X 模型",要说"因为数据只有 N 条且呈 Y 形态,X 比 Z 更适配,代价是 W"。理由写不出就换一个理由更清楚的模型。

3. **假设写到可检验** — 每条假设:为什么可以这样假设、不成立会怎样。例如"假设需求在 24 小时内平稳"——依据是赛题给的是日尺度数据;若实际有峰谷,结论偏保守。

4. **符号表先定** — 全篇符号在建模阶段一次定好,写进表:符号、含义、单位、取值范围。后面正文、公式、图注都用这一套。

5. **公式用 LaTeX 写清** — 目标函数、约束、递推、评价函数。每个公式给编号,后文引用编号。

6. **准备备选方案** — 每问至少写一个备选模型和不用它的理由。评审常问"为什么不用 X"。

**产出** `MODELING_REPORT.md`:

```markdown
## 符号说明
## 问题一
### 模型假设
### 模型建立
### 求解思路
### 备选方案与取舍
## 问题二
...
```

闸门:
```yaml
- {kind: machine, check: min_size, file: MODELING_REPORT.md, bytes: 2000}
- {kind: machine, check: regex, file: MODELING_REPORT.md, pattern: '^#{2,3}\s*(问题|第\s*\d+\s*问)', min_matches: 2}
- {kind: machine, check: contains, file: MODELING_REPORT.md, text: 假设}
- {kind: machine, check: contains, file: MODELING_REPORT.md, text: 符号}
- {kind: falsifiable_check, claim: 每个小问都有模型、假设、求解思路三段}
- {kind: falsifiable_check, claim: 公式中的符号都在符号表里}
- {kind: semantic, claim: 模型与问题的匹配关系说清了, verify_by: 用户验收}
```

---

### 步骤 5 — 求解实现

**操作:**

1. **代码按问题拆文件:**

   ```
   code/
     problem1.py
     problem2.py
     problem3.py
     utils.py          共享函数
     requirements.txt
     README.md         怎么跑
   ```

2. **先跑通再优化** — 用简化设置(小样本、少迭代)跑通全链路,确认输入输出格式对了,再上正式规模。

3. **固定随机性** — 涉及随机的(GA、粒子群、蒙特卡洛、K-means)设随机种子,记录在脚本里。多次运行报告均值与标准差,写清跑了多少次。

4. **结果逐条落盘** — 每个数值结果存 CSV,与论文表格一一对应;每条结果写清来自哪个脚本、哪组参数、哪次运行。

5. **图表生成即自检** — 出图后自动检查刻度重叠、图例遮挡、标签裁切,最多修 3 轮(检测代码见 `data-figures.md` 步骤 4)。修不好的图不交,人工调整。

6. **写 RESULTS.md** — 表格化所有要进论文的数,每行注明来源脚本。

7. **编码环境** — Python 脚本加 UTF-8 包装,中文路径用 `os.path.join`。Windows 上的中文字体要显式设置,否则图上汉字变方框。

**产出** `code/` + `outputs/*.csv` + `RESULTS.md` + `figures/`

闸门:
```yaml
- {kind: machine, check: dir_exists, dir: code}
- {kind: machine, check: required_files, files: [RESULTS.md, code/requirements.txt]}
- {kind: machine, check: glob_count, glob: outputs/*.csv, min: 1}
- {kind: machine, check: glob_count, glob: figures/*.png, min: 2}
- {kind: falsifiable_check, claim: RESULTS.md 里的每个数都能用 code/ 复算}
- {kind: falsifiable_check, claim: 随机算法写了种子和重复次数}
```

时间分配:这是整场最大的时间消耗,一般占 40%。小问做不完时,优先保证前两问完整,第三问写清思路与部分结果,不写假结果。

---

### 步骤 6 — 架构图 / 流程图

**操作:**

1. **按需画三类图:**
   - **建模总流程**:数据 → 预处理 → 各问模型 → 结果
   - **算法流程**:迭代类算法(GA、粒子群、模拟退火)的循环体
   - **系统/网络结构**:图论题、调度题、传播模型

2. **用代码画,不手绘** — graphviz 或 mermaid,保证可重画、字号一致。示例:

   ```python
   from graphviz import Digraph
   dot = Digraph(comment='建模流程')
   dot.attr(rankdir='LR', fontname='Microsoft YaHei')
   dot.node('A', '赛题数据', fontname='Microsoft YaHei')
   dot.node('B', '清洗与特征', fontname='Microsoft YaHei')
   dot.node('C', '模型一：优化', fontname='Microsoft YaHei')
   dot.node('D', '模型二：预测', fontname='Microsoft YaHei')
   dot.node('E', '结果与检验', fontname='Microsoft YaHei')
   dot.edges([('A','B'), ('B','C'), ('B','D'), ('C','E'), ('D','E')])
   dot.render('figures/workflow', format='png', cleanup=True)
   ```

3. **图内模块名与正文一致** — 图上写"模型一：优化",正文就得用同一称呼,不换词。

4. **若赛题确实不需要架构图** — 在 `MODELING_REPORT.md` 里写"本论文无架构图",该步按 `skipped` 记录,不算失败。

闸门:
```yaml
- {kind: machine, check: glob_count, glob: 'figures/workflow*.png', min: 1}
- {kind: semantic, claim: 图中模块名与 code/ 和正文一致, verify_by: 人眼}
```

---

### 步骤 7 — 初稿

**操作:**

1. **按固定章节结构写**(中文赛事):

   ```
   摘要(1 页,独立成页)
   一、问题重述
   二、问题分析
   三、模型假设
   四、符号说明
   五、模型建立与求解(逐问)
     5.x.1 模型建立
     5.x.2 模型求解
     5.x.3 结果分析
   六、模型检验(灵敏度/稳健性)
   七、模型评价与推广
   八、参考文献
   附录(代码、长表)
   ```

   英文赛事:Summary → Introduction/Problem Restatement → Assumptions → Notation → Model Development → Results → Sensitivity → Discussion → References → Appendix。

2. **摘要最后写,但要写得最狠** — 摘要是评审的第一印象。结构:问题 → 方法(每问一句) → 关键结果(带数) → 结论/特色。不写"本文进行了深入研究"这类空话。赛题要求摘要单独成页的要照做。

3. **问题重述不要抄题** — 用自己的话压缩成 3–5 句,保留关键参数和输出要求。

4. **假设逐条编号** — 每条一句假设、一句理由。正文后面用到假设时引用编号。

5. **正文每个结果都配解释** — 不只给数,要说"这意味着什么"。评审扣分最多的是"只有表没有分析"。

6. **图和表就近插入** — 图下一行写图注(是什么、n 多少、数据来源),表上方写表注。每个图表都要在正文被引用一次。

7. **检验章不能省** — 至少一种:参数敏感性(改 ±20% 看结果怎么变)、模型对比(备选模型也给结果)、误差分析(预测类算残差,优化类算松弛)。

**产出** `paper/main.md`

闸门:
```yaml
- {kind: machine, check: min_size, file: paper/main.md, bytes: 6000}
- {kind: machine, check: contains, file: paper/main.md, text: 摘要}
- {kind: machine, check: contains, file: paper/main.md, text: 假设}
- {kind: machine, check: contains, file: paper/main.md, text: 符号说明}
- {kind: machine, check: contains, file: paper/main.md, text: 参考文献}
- {kind: falsifiable_check, claim: 正文引用的每个图号、表号、公式号都存在}
- {kind: falsifiable_check, claim: 正文数值与 RESULTS.md 一致}
```

页数预检:正文计到附录之前,图表按折算占用计入。超限时先删重复论述和冗余图,不靠缩字号凑。

---

### 步骤 8 — 自审

**操作:**

1. **六角色红队**(同一套,换到竞赛语境):

   | 角色 | 问题 |
   |------|------|
   | 矛盾查找 | 摘要结论与正文结果是否一致?符号前后是否统一? |
   | 评审视角 | 哪一问的回答最敷衍?哪里只有结果没有解释? |
   | 反向推导 | 从结论倒推假设,中间有断的环节吗? |
   | 破坏测试 | 参数改 20% 结论还成立吗?换个数据分布会怎样? |
   | 假设压力测试 | 最脆弱的三条假设是什么?不成立会崩在哪? |
   | 观点刷新 | 读完通篇,最该补的一件事是什么? |

2. **数模特有检查:**

   - [ ] 每个小问都有明确回答,不是只给方法
   - [ ] 每个假设都在正文被用到,没用到的删掉
   - [ ] 符号表与正文完全一致,无遗漏、无多余
   - [ ] 代码可运行,输出与论文数字一致
   - [ ] 图表有编号、有说明、被正文引用
   - [ ] 检验章存在且结论明确
   - [ ] 参考文献格式统一,无编造
   - [ ] 附录代码与 `code/` 一致(不是手改过的旧版)

3. **修一轮,记录** — 每个发现写进 `REVIEW_REPORT.md`:问题、位置、改法/不改理由。

**产出** `REVIEW_REPORT.md`

闸门:
```yaml
- {kind: machine, check: required_files, files: [REVIEW_REPORT.md]}
- {kind: falsifiable_check, claim: 六角色逐条有回应}
- {kind: falsifiable_check, claim: 不改的问题写了理由}
- {kind: semantic, claim: 用户通读认可, verify_by: 用户验收}
```

---

### 步骤 9 — 定稿

**操作:**

1. **转 PDF** — pandoc 或 LaTeX:

   ```bash
   pandoc paper/main_final.md -o submission/论文.pdf \
     --pdf-engine=xelatex \
     -V CJKmainfont="SimSun" \
     -V geometry:margin=2.5cm \
     --number-sections
   ```

   LaTeX 源稿直接用 xelatex 编译两遍(交叉引用要两遍)。

2. **套封面** — 有官方封面的赛事(国赛、华为杯、美赛)用官方模板,不自制。匿名赛事去掉校名、姓名、指导教师信息,**文档属性里的作者也要清**(Word 文件检查属性,PDF 检查元数据)。

3. **页数与格式核对** — 按当年通知逐项:页数上限、摘要页、页边距、字号、是否允许彩图、附录要求。

4. **打包:**

   ```
   submission/
     论文.pdf
     代码.zip
       code/
       outputs/
       requirements.txt
       README.txt
     承诺书.pdf        (按赛事要求)
     支撑材料.zip      (若要求)
   ```

   代码包要能独立运行:README 写清环境、数据放哪、怎么跑、预期输出。

5. **提交前最后一遍** — PDF 能打开、图清晰、无乱码、文件命名符合要求。提交系统上传后回读一次确认。

**产出** `paper/main.pdf` + `submission/`

闸门:
```yaml
- {kind: machine, check: required_files, files: [paper/main.pdf]}
- {kind: machine, check: min_size, file: paper/main.pdf, bytes: 50000}
- {kind: falsifiable_check, claim: PDF 页数在赛题限制内}
- {kind: falsifiable_check, claim: 匿名赛事已清除姓名与文档属性}
- {kind: semantic, claim: 图表清晰、无乱码、封面正确, verify_by: 人眼查页}
```

## 依赖关系

```
PROBLEM_ANALYSIS.md → MODELING_REPORT.md → RESULTS.md → figures/ → paper/main.md → paper/main.pdf
```

- 改 `MODELING_REPORT.md` → `RESULTS.md` 及下游全部 stale
- 改 `RESULTS.md` 的数 → 图表与正文数值必须重出
- 改假设 → 检验章与结论同步改

## 时间分配(以 4 天为例)

| 时段 | 步骤 | 占比 |
|------|------|------|
| 第 1 天上午 | 1–3 | 12% |
| 第 1 天下午 – 第 2 天 | 4–5 | 40% |
| 第 3 天 | 6–7 | 30% |
| 第 4 天上午 | 8 | 10% |
| 第 4 天下午 | 9 | 8% |

研究生赛 5 天、统计建模赛周期更长时,把多出的时间全给步骤 4–5。

## 常见失效

| 现象 | 原因 | 处理 |
|------|------|------|
| 图与正文对不上 | 改了模型没重跑代码 | 重跑步骤 4–5 |
| 符号前后不一致 | 符号表没跟着正文改 | 以符号表为准,全文替换 |
| 摘要与结论矛盾 | 结论后改、摘要没改 | 摘要永远最后写 |
| 附录代码与 code/ 不符 | 手改附录没改脚本 | 以 `code/` 为准重新粘贴 |
| 匿名不彻底 | 只删了首页校名 | 查文档属性、页眉页脚、致谢 |
| 第三问草草了事 | 时间全耗在前两问 | 第 1 天就把三问各跑一个最小版本 |
