# W14 — 软件著作权登记材料

## 何时用

要为自己的软件准备著作权登记申请材料。用户说「软著」「软件著作权」「申请资料」。

## 先说清边界

登记材料必须反映**真实存在的软件**。本流程帮用户整理、撰写和排版,不替用户编造程序。

- 源程序材料只能取自用户真实的源代码,不得凭描述现写一份「示例源码」来充数。
- 软件功能、版本、开发完成日期、权利归属,以用户提供的事实为准。
- 用户没有源代码时,流程在步骤 1 停下,说明无法继续,不用合成代码代替。

## 步骤

```
1 of 5  软件事实采集     → SOFTWARE_FACTS.md
2 of 5  业务与功能说明   → FUNCTION_SPEC.md
3 of 5  源程序材料整理   → source_excerpt/
4 of 5  申请表与手册     → FORM_DRAFT.md + MANUAL.md
5 of 5  成品导出与核对   → 正式 Word/TXT + CHECKLIST.md
```

预计 20–40 分钟。

## 各步骤

### 步骤 1 — 软件事实采集

向用户逐项确认并记录:软件全称与简称、版本号、开发完成日期、首次发表情况、开发方式(独立/合作/委托)、著作权人、运行环境、编程语言、代码规模、主要功能与技术特点。

缺项就列入「待用户补充」,不猜。

闸门:
```yaml
- {kind: machine, check: required_files, files: [SOFTWARE_FACTS.md]}
- {kind: falsifiable_check, claim: 每项事实标注来源为用户提供}
- {kind: semantic, claim: 用户已确认软件事实, verify_by: 用户验收}
```

### 步骤 2 — 业务与功能说明

据用户提供的材料写业务背景、用户角色、功能模块清单与各模块说明、技术架构。说明里的每个功能都要能在源代码或运行界面中对应。

### 步骤 3 — 源程序材料整理

从用户的真实代码中按登记机构的页数与行数要求节选(通常取前后连续若干页,具体页数和每页行数以登记机构当前要求为准,开始前核对)。保持原样,不改写、不补写。去除不宜提交的内容,如密钥、内部地址、个人信息,并说明去除了什么。

闸门:
```yaml
- {kind: machine, check: dir_exists, dir: source_excerpt}
- {kind: falsifiable_check, claim: 节选内容逐字来自用户代码仓库（可对照文件与行号）}
- {kind: falsifiable_check, claim: 已去除密钥与个人信息}
```

### 步骤 4 — 申请表与操作手册

申请表草稿的填写项取自步骤 1 的事实。操作手册按真实界面写,配截图;没有截图的位置写「待补截图」,不画虚构界面。

### 步骤 5 — 成品导出与核对

导出登记机构要求的格式,生成 `CHECKLIST.md`:每份材料对应的要求、是否满足、待办。提交由用户自己在登记系统完成。

闸门:
```yaml
- {kind: machine, check: required_files, files: [CHECKLIST.md]}
- {kind: semantic, claim: 各项材料与登记机构当前要求逐项核对, verify_by: 用户验收}
```

## 依赖关系

```
SOFTWARE_FACTS.md → FUNCTION_SPEC.md → FORM_DRAFT.md / MANUAL.md → 成品
source_excerpt/（独立，取自用户代码）
```
