# W11 — 实验桥接

## 何时用

已有 idea 或实验计划,需要把它落成代码、实验结果和论文级图表。用户说「按这个计划跑实验」「帮我写代码跑一下」「出实验结果和图」。

不适用:还没选定 idea → W10;只做图表排版 → W7。

## 步骤

```
1 of 4  实验计划     → EXPERIMENT_PLAN.md
2 of 4  代码实现     → code/
3 of 4  运行与记录   → EXPERIMENT_LOG.md + outputs/
4 of 4  图表与表格   → figures/ + tables/
```

预计 20–40 分钟(不含长时间训练)。

## 各步骤

### 步骤 1 — 实验计划

以「主张」为单位组织实验:先列主张图(每个主张由哪些实验支撑),再列实验块(主结果、消融、其他),最后定运行顺序、算力预算和风险。

产出 `EXPERIMENT_PLAN.md`。

闸门:
```yaml
- {kind: machine, check: regex, file: EXPERIMENT_PLAN.md, pattern: '^##\s*(Claim Map|主张)', min_matches: 1}
- {kind: machine, check: regex, file: EXPERIMENT_PLAN.md, pattern: '^###\s*(Block|实验块)', min_matches: 2}
- {kind: falsifiable_check, claim: 每个核心主张至少对应一个实验块}
```

### 步骤 2 — 代码实现

产出 `code/`,含运行入口、依赖清单、随机种子设置。所有 Python 脚本开头加 UTF-8 包装。

闸门:
```yaml
- {kind: machine, check: dir_exists, dir: code}
- {kind: machine, check: required_files, files: [code/requirements.txt]}
- {kind: falsifiable_check, claim: 入口脚本用一条命令即可复现主实验}
```

### 步骤 3 — 运行与记录

按计划的运行顺序执行。先跑代表性小规模,通过后再跑全量。

每个实验在 `EXPERIMENT_LOG.md` 记一节:设置、结果、结论(支持/不支持哪个主张)、复现命令。多次运行报告均值与标准差,写明种子数。

长任务放后台运行,记录任务目的与输出位置,不在前台阻塞。

闸门:
```yaml
- {kind: machine, check: required_files, files: [EXPERIMENT_LOG.md]}
- {kind: machine, check: glob_count, glob: outputs/*.csv, min: 1}
- {kind: falsifiable_check, claim: 日志里的每个数值都能在 outputs/ 的原始输出中找到}
```

**铁律**:没有跑出来的数不写。实验失败就如实记为失败并写明原因,不用估算值代替。

### 步骤 4 — 图表与表格

从 `outputs/` 的 CSV 生成图和 LaTeX 表,不手抄数字。每个图配图注:是什么、n、误差棒含义。

闸门:
```yaml
- {kind: machine, check: glob_count, glob: figures/*.png, min: 1}
- {kind: falsifiable_check, claim: 图表数值与 outputs/ 一致}
- {kind: semantic, claim: 无图文交叉, verify_by: 人眼}
```

## 依赖关系

```
RESEARCH_CONTRACT.md → EXPERIMENT_PLAN.md → code/ → EXPERIMENT_LOG.md → figures/
```

改计划后,代码与日志标 stale。日志里的结论变了,图表必须重生成。

## 常见失效

| 现象 | 原因 | 处理 |
|------|------|------|
| 论文数字对不上日志 | 手抄或改过代码未重跑 | 以 outputs/ 为准重生成 |
| 复现不出结果 | 种子或依赖版本未记 | 补记到日志的复现节 |
| 基线分数偏低 | 基线未按原论文设置复现 | 在日志注明「复现」或「引用」 |
