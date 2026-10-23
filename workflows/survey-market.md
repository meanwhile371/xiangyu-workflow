# W13 — 市场调研（市调大赛）

## 何时用

市场调研类比赛或课程项目:要设计问卷、收集数据、做统计分析并成稿。用户说「市调」「问卷」「市场调研报告」。

## 步骤

```
1 of 8  选题             → TOPIC.md（候选题目 + 选定）
2 of 8  研究设计         → DESIGN.md
3 of 8  问卷设计         → questionnaire.json + questionnaire.md
4 of 8  预调查与定稿     → pilot_report.md → 问卷定稿（人工关）
5 of 8  数据收集与确认   → data/raw/ + DATA_CONFIRM.md（人工关）
6 of 8  清洗与分析       → data/clean/ + outputs/
7 of 8  成稿             → paper/main.md
8 of 8  Word 交付        → paper/main.docx
```

本流程在项目页逐步推进,不适合一键全自动,因为有两道人工关。

## 各步骤

### 步骤 1 — 选题

给出若干候选题目,按推荐程度排序并附理由。**人工检查点**:用户选定一个。选定后才进入研究设计。

### 步骤 2 — 研究设计

写清研究问题、假设、调查对象与抽样方式、变量与量表、拟用分析方法、**样本量测算**。

样本量按设计类型分别算:单个比例估计(误差限、置信水平、总体规模、设计效应)、两组比较(效应量、功效)、相关分析(相关系数、功效),并为无效问卷留余量(无效率需写明假设值)。

闸门:
```yaml
- {kind: machine, check: required_files, files: [DESIGN.md]}
- {kind: falsifiable_check, claim: 样本量测算的每个参数都有取值依据}
```

### 步骤 3 — 问卷设计

问卷用结构化文件保存(题号、题型、选项编码、量表范围、跳转与终止条件、所属构念)。再由它生成可读版和问卷平台导入版,保证三者同源。

闸门:
```yaml
- {kind: machine, check: required_files, files: [questionnaire.json]}
- {kind: falsifiable_check, claim: 每个构念至少有 3 个题项（或写明理由）}
- {kind: falsifiable_check, claim: 每题的选项编码与量表范围自洽}
```

### 步骤 4 — 预调查与定稿

小范围预调查,检查题意歧义、答题时长、选项分布、量表信度。**人工检查点**:用户逐题审阅并改问卷,定稿后再正式发放。

### 步骤 5 — 数据收集与确认

用户把平台导出的真实数据交给流程。导入时把导出表的列对应到问卷题号,记录文件哈希,不能对应的列明确报出,不猜。

**人工检查点**:用户确认数据量是否够用。低于测算下限仍要继续时,必须由用户显式确认,并在成稿里如实写明实际样本量。

> **硬性规则**:可以生成「模拟答卷」,但只用于演练流程、检查分析代码能否跑通。模拟数据**不得**进入成稿的数据、表格、结论,也不得写成真实调查结果。练习结束后要撤销并换回真实数据,`DATA_CONFIRM.md` 里记录当前用的是真实数据还是演练数据。

闸门:
```yaml
- {kind: machine, check: required_files, files: [DATA_CONFIRM.md]}
- {kind: falsifiable_check, claim: DATA_CONFIRM.md 注明数据来源为真实收集}
- {kind: falsifiable_check, claim: 成稿使用的数据文件哈希与记录一致}
```

### 步骤 6 — 清洗与分析

清洗规则先于分析写明:缺失值、答题时间过短、整块选同一选项(直线作答)、注意力题未过、逻辑矛盾。每条剔除都记原因,不静默删除。需要时对样本做加权校正,并说明边际分布来源。

分析方法按设计选用:描述统计、信度与效度(信度系数、因子分析)、差异检验、回归,以及市场研究常用的 Kano 分类、价格敏感度、联合分析等。所列方法必须与 `DESIGN.md` 一致。

闸门:
```yaml
- {kind: machine, check: dir_exists, dir: outputs}
- {kind: falsifiable_check, claim: 清洗前后样本数差额与剔除原因合计一致}
- {kind: falsifiable_check, claim: 报告的每个统计量可由 data/clean/ 复算}
```

### 步骤 7 — 成稿

章节:摘要、背景与问题、研究设计、数据与样本、分析结果、结论与建议、局限、附录(问卷全文与编码本)。公式与符号统一,方法章写出所用公式。

闸门:
```yaml
- {kind: machine, check: min_size, file: paper/main.md, bytes: 5000}
- {kind: falsifiable_check, claim: 正文数字都能追到 outputs/}
- {kind: falsifiable_check, claim: 样本量与 DATA_CONFIRM.md 一致}
```

### 步骤 8 — Word 交付

按比赛要求导出 Word。若比赛要求匿名,在导出前把学校、姓名等信息替换或清除,并清理文档属性中的个人信息。导出后渲染成 PDF 逐页检查,留意图表被页面断开的情况。

闸门:
```yaml
- {kind: machine, check: required_files, files: [paper/main.docx]}
- {kind: semantic, claim: 匿名要求已满足,版面无错乱, verify_by: 人眼查页}
```

## 依赖关系

```
TOPIC.md → DESIGN.md → questionnaire.json → (定稿) → data/raw → data/clean → outputs → paper/main.md → .docx
```

问卷定稿后再改题项,已收集的数据全部失效,必须提醒用户。
