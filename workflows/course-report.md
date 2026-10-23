# W16 — 课程报告

## 何时用

课程设计报告、实习/实验报告、项目报告。与课程论文(W5)的区别:报告以「做了什么、怎么做的」的事实为主,论文以论证为主。用户说「课程报告」「实验报告」「课设报告」。

不执行顶刊对标,按课程评分标准交付。

## 步骤

```
1 of 6  事实提取与大纲   → FACTS.md + OUTLINE.md
2 of 6  数据分析与图表   → outputs/ + figures/        （可选）
3 of 6  架构图           → figures/架构图.png          （可选）
4 of 6  撰写（嵌入图）   → paper/main.md
5 of 6  审查             → AUDIT_REPORT.md
6 of 6  Word 导出        → paper/main.docx
```

预计 25–50 分钟。步骤 2、3 按课程要求决定是否启用,跳过时在 `.xy/` 记 `skipped` 并写原因。

## 各步骤

### 步骤 1 — 事实提取与大纲

从用户提供的材料(任务书、代码、日志、截图、数据)中提取事实,逐条记入 `FACTS.md`:事实、来源文件、是否经核对。再按课程要求给出 `OUTLINE.md`。

**写作只许用 `FACTS.md` 里的事实。** 材料里没有的数据、参数、结论不写;需要但缺失的,列入「待用户补充」。

闸门:
```yaml
- {kind: machine, check: required_files, files: [FACTS.md, OUTLINE.md]}
- {kind: machine, check: min_entries, file: FACTS.md, min: 8}
- {kind: falsifiable_check, claim: 每条事实标注了来源文件}
```

### 步骤 2 — 数据分析与图表(可选)

同 W7 步骤 1–4。数值输出同时落一份 CSV。

### 步骤 3 — 架构图(可选)

画系统结构图、流程图或模块图。图中的模块名必须与代码或材料中的实际结构一致。

闸门:
```yaml
- {kind: machine, check: glob_count, glob: 'figures/*架构*.png', min: 1}
- {kind: semantic, claim: 图中模块名与实际结构一致, verify_by: 人眼}
```

### 步骤 4 — 撰写(嵌入图)

按大纲扩写,图表就近嵌入正文并编号,正文引用每个图表号。

闸门:
```yaml
- {kind: machine, check: min_size, file: paper/main.md, bytes: 3000}
- {kind: falsifiable_check, claim: 正文引用的每个图号表号都存在}
- {kind: falsifiable_check, claim: 正文的数据与 FACTS.md 或 outputs/ 一致}
```

### 步骤 5 — 审查

检查结构完整性、事实与材料是否一致、图表编号与引用、语言问题。产出 `AUDIT_REPORT.md`,逐条处理。

### 步骤 6 — Word 导出

用课程要求的格式导出 `paper/main.docx`,转换后逐页检查公式、表格、图片、页眉页脚。

闸门:
```yaml
- {kind: machine, check: required_files, files: [paper/main.docx]}
- {kind: semantic, claim: 转换后格式无错乱, verify_by: 人眼查页}
```

## 依赖关系

```
FACTS.md → OUTLINE.md → paper/main.md → AUDIT_REPORT.md → paper/main.docx
```
