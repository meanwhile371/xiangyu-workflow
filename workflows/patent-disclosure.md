# W15 — 专利技术交底书

## 何时用

要把一项技术整理成专利技术交底书,交给专利代理人。用户说「交底书」「专利」「技术交底」。

## 先说清边界

交底书描述的是**用户真实完成的技术**。本流程整理和撰写,不替用户发明,也不编造实施效果。

- 技术方案、参数、实验数据以用户提供为准,没有的写「待补」。
- 现有技术对比必须来自真实检索,专利号、论文标题不杜撰;查不到就写「未检索到」。
- 「有益效果」只写有依据的:有实验或测试数据就引用,没有就写成预期并注明未验证。

## 步骤

```
1 of 5  技术理解与问答   → TECH_FACTS.md
2 of 5  现有技术检索     → PRIOR_ART.md
3 of 5  交底书撰写       → DISCLOSURE.md
4 of 5  图示绘制         → figures/（框图、流程图）
5 of 5  Word 导出        → DISCLOSURE.docx
```

预计 20–40 分钟。

## 各步骤

### 步骤 1 — 技术理解与问答

用户先用一两句话描述技术。流程据此向用户追问,直到能回答:要解决什么技术问题、现有做法有什么缺点、你的方案由哪些部分组成、各部分如何协作、与现有做法的关键区别。每次只追问一两个最关键的问题。

闸门:
```yaml
- {kind: machine, check: required_files, files: [TECH_FACTS.md]}
- {kind: semantic, claim: 用户确认技术理解无误, verify_by: 用户验收}
```

### 步骤 2 — 现有技术检索

检索专利与论文,找出与本方案最接近的若干条,逐条写:标识、做了什么、与本方案的相同点和区别。

闸门:
```yaml
- {kind: machine, check: min_entries, file: PRIOR_ART.md, min: 3}
- {kind: falsifiable_check, claim: 每条现有技术都有可核验的公开号或标题}
```

### 步骤 3 — 交底书撰写

结构:技术领域、背景技术与存在的问题、发明目的、技术方案(整体到细节)、关键技术点与保护点、有益效果、具体实施方式、附图说明。

技术方案要写到「本领域技术人员能照着实现」的程度:模块、数据流、关键参数范围、可替代方案。保护点单独列出并排序。

闸门:
```yaml
- {kind: machine, check: regex, file: DISCLOSURE.md, pattern: '^##\s*(技术方案|保护点|有益效果)', min_matches: 3}
- {kind: falsifiable_check, claim: 每个保护点都能在技术方案中找到对应描述}
- {kind: falsifiable_check, claim: 有益效果中的量化数字都有来源}
```

### 步骤 4 — 图示绘制

用文本描述的图(如 mermaid)画系统框图和方法流程图,渲染成图片后再嵌入。图中的模块名与正文用语一致,并给附图标记编号。

闸门:
```yaml
- {kind: machine, check: glob_count, glob: 'figures/*.png', min: 2}
- {kind: semantic, claim: 图中名称与正文一致, verify_by: 人眼}
```

### 步骤 5 — Word 导出

导出 Word,检查图片清晰度、编号连续、页眉页脚。保密信息的提示由用户自行决定是否添加。

## 依赖关系

```
TECH_FACTS.md → PRIOR_ART.md → DISCLOSURE.md → figures/ → DISCLOSURE.docx
```

技术方案改动后,保护点、有益效果和图示都要复核。
