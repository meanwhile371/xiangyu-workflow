# W7 — 数据与图表

## 何时用

需要跑数据分析、出论文级图表、修图表排版。用户说「跑一下数据」「出个图」「图重叠了」「改图」「图不好看」。

可作为独立工作流,也可作为 W1、W2、W5、W16 的插入步骤。

## 步骤

```
1 of 4  数据检查     → DATA_CHECK.md
2 of 4  分析         → 分析脚本 + outputs/
3 of 4  出图         → figures/
4 of 4  排版自检     → 修复后的 figures/ + 图注
```

## 各步骤

### 步骤 1 — 数据检查

**操作:**

先看数据,再谈分析。

1. **读文件头与结构** — 行数、列数、每列类型、前几行。CSV 要核对编码(中文常见 UTF-8 / GBK)。
2. **字段含义** — 每个字段:含义、单位、取值范围。含义不明时**问用户**,不要假设。假设错了,后面所有解释全错。
3. **质量检查:**

   | 项目 | 做法 | 记录 |
   |------|------|------|
   | 缺失值 | 统计各列缺失比例,看是否随机缺失 | 比例与处理 |
   | 异常值 | 箱线图或 3σ,区分"错误"与"真实极端" | 阈值、条数 |
   | 重复 | 按业务键查重 | 条数 |
   | 样本量 | 总 n 与分组 n | 小样本警告 |
   | 时间跨度 | 起止、是否等间隔 | 缺口 |
   | 分布 | 偏态、双峰、跨量级 | 是否需要对数轴 |

4. **分组结构** — 有分组时,看每组样本量是否均衡。某组 n 过小要在后续图表中直接画点,不画均值柱。

5. **写已知局限** — 这份数据不能回答什么问题。

**产出** `DATA_CHECK.md`:字段说明表、质量检查结果、已知局限。

闸门:
```yaml
- {kind: machine, check: required_files, files: [DATA_CHECK.md]}
- {kind: falsifiable_check, claim: 每个字段的含义有依据,不是猜的}
- {kind: falsifiable_check, claim: 分组样本量已列出}
```

---

### 步骤 2 — 分析

**操作:**

1. **先写清要论证什么** — 同样的数据,论点不同,图就不同。动手前把一句话论点写在脚本顶部注释里。

2. **选分析方法** — 按数据形态:

   | 数据形态 | 常用分析 |
   |----------|----------|
   | 1 个连续变量 | 描述统计、分布检验 |
   | 1 分类 + 1 连续 | 组间比较(t 检验 / Mann-Whitney / ANOVA) |
   | 2 连续 | 相关、回归 |
   | 时间序列 | 趋势、季节性、自相关 |
   | 多变量 | 相关矩阵、降维、聚类 |

   检验选择要写依据(正态性、方差齐性、样本量)。多重比较要校正并写明校正方法。

3. **落盘** — 分析脚本放 `code/` 或 `analysis/`。**每个数值输出同时存 CSV**,放在同目录,文件名与主输出一致(除扩展名)。

4. **固定随机性** — 涉及抽样、重采样、聚类初始化的,设种子并记录。

5. **环境** — 所有 Python 脚本开头加 UTF-8 包装:

   ```python
   import sys, io
   sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
   sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')
   ```

   中文路径用 `os.path.join` 与 `r'...'` 构造。

6. **误差要交代** — 任何带误差的统计量,写清是标准差、标准误还是置信区间,以及 n。

闸门:
```yaml
- {kind: machine, check: dir_exists, dir: outputs}
- {kind: machine, check: glob_count, glob: outputs/*.csv, min: 1}
- {kind: falsifiable_check, claim: 每个统计量可用脚本复算}
- {kind: falsifiable_check, claim: 检验方法与多重比较校正已写明}
```

---

### 步骤 3 — 出图

**架构图与流程图的插图（按需）：** 从技能根目录调用 `python scripts/xy_image.py component.txt component.png [reference.png]`（方括号表示可选草图；默认 `gpt-image-2.5-flare`）。只发无字组件描述和必要草图，不上传论文。可一次生成一张四宫格，再切分、检查并嵌入 HTML/SVG；文字、公式、连线和数据图仍由代码绘制。若调用失败，改用本地矢量组件并注明来源。

可选配置：安装 Pillow，在本机设置 `ZHANGSAN_API_KEY`，可用 `ZHANGSAN_IMAGE_MODEL` 覆盖模型。仅在用户允许将组件素材发送给 `zhangsan.yun` 时调用；否则使用本地矢量图。

**操作:**

1. **按论点选图型** — 先判断,再画:

   | 数据与论点 | 推荐 | 不要用 |
   |-----------|------|--------|
   | 单个连续变量的分布 | 直方图 + 密度曲线 / 箱线图 | 饼图 |
   | 分类占比 | 横向柱状(按值排序) | 饼图、3D 图 |
   | 分类 + 连续,每组 n < 10 | 点图,直接画每个点 | 均值柱 |
   | 分类 + 连续,每组 n ≥ 10 | 箱线 / 小提琴 + 叠加散点 | 仅均值柱 |
   | 两个连续变量的关系 | 散点 + 回归线 + r 值 | 折线 |
   | 时间或剂量趋势 | 折线 + 误差带 | 柱状 |
   | 多变量相关 | 相关矩阵热力图 | 平行坐标 |
   | 矩阵数据 | 热力图 | 3D 曲面 |

2. **主动拦截的错误** — 遇到以下需求先说明再给替代:

   - n 很小还要画均值柱 → 掩盖分布,改点图
   - 双 Y 轴画无关变量 → 视觉相关是编出来的,拆成上下子图
   - 比例图 Y 轴不从 0 起 → 夸大差异,从 0 起或加断裂标记
   - 连续值映射无色条 → 读者不知深浅对应什么,必加色条并标单位
   - x 是分类却用折线连均值 → 暗示不存在的连续关系
   - 彩虹色图 → 感知不均匀,用 viridis 一类
   - 一张图塞五个论点 → 拆图

3. **尺寸按最终版面定** — 直接按论文里的实际尺寸设 `figsize`,单栏约 3.5 英寸、双栏约 7.2 英寸。导出后不要在 Word 里再缩放,缩放会让字号失控。

4. **配色** — 默认用色盲友好配色(seaborn colorblind 或 Okabe-Ito),同图不同类别再加线型或标记作冗余编码,保证黑白打印可分。

5. **字号** — 在最终尺寸下刻度和标签 7–9 pt,最小不低于 6 pt。

6. **格式** — 折线、柱状、散点、热力用矢量(PDF/SVG);照片、显微图才用位图(300–600 DPI)。不用 JPEG 存数据图。

7. **多面板图** — 面板标签 a、b、c 统一位置对齐;同一变量在各面板同色同标记;子图共用坐标轴时不重复标注。

8. **图注写进正文** — 图注不嵌在图里。写清:图是什么、n、数据来源、误差棒含义、显著性符号定义。

**产出** `figures/*.png`(以及 `.pdf` 或 `.svg`)

闸门:
```yaml
- {kind: machine, check: glob_count, glob: figures/*.png, min: 1}
- {kind: falsifiable_check, claim: 每张图的图型与论点匹配,未触发拦截项}
- {kind: falsifiable_check, claim: 带误差的图注明误差类型与 n}
- {kind: semantic, claim: 无图文交叉, verify_by: 人眼}
```

---

### 步骤 4 — 排版自检与修复

**操作:**

生成后立即自检。检测到图文交叉或比例失衡时,自动修复重出,**不提交有问题的图**。

#### 4.1 检测

```python
def check_tick_overlap(ax):
    fig = ax.get_figure(); fig.canvas.draw()
    for axis in (ax.xaxis, ax.yaxis):
        boxes = [t.get_window_extent() for t in axis.get_ticklabels()]
        for a, b in zip(boxes, boxes[1:]):
            if a.overlaps(b):
                return True, f"{axis.axis_name} 轴刻度重叠"
    return False, ""

def check_legend_overlap(ax):
    lg = ax.get_legend()
    if lg is None:
        return False, ""
    lb = lg.get_window_extent()
    for ln in ax.get_lines():
        if lb.overlaps(ln.get_window_extent()):
            return True, "图例遮挡数据线"
    return False, ""

def check_label_clipping(fig):
    fig.canvas.draw()
    tb = fig.get_tightbbox(fig.canvas.get_renderer())
    fb = fig.bbox
    if tb.xmin < 0 or tb.ymin < 0 or tb.xmax > fb.width or tb.ymax > fb.height:
        return True, "标签超出画布"
    return False, ""

def check_subplot_spacing(fig, min_px=20):
    if len(fig.axes) < 2:
        return False, ""
    fig.canvas.draw()
    bx = [a.get_window_extent() for a in fig.axes]
    for i in range(len(bx)):
        for j in range(i + 1, len(bx)):
            dx = min(abs(bx[i].x1 - bx[j].x0), abs(bx[j].x1 - bx[i].x0))
            dy = min(abs(bx[i].y1 - bx[j].y0), abs(bx[j].y1 - bx[i].y0))
            if dx < min_px or dy < min_px:
                return True, f"子图 {i} 与 {j} 间距过小"
    return False, ""
```

#### 4.2 修复方案

| 问题 | 修法 |
|------|------|
| x 轴刻度重叠 | 旋转标签 `plt.xticks(rotation=45, ha='right')` 或减少刻度数 |
| y 轴刻度重叠 | `ax.yaxis.set_major_locator(MaxNLocator(nbins=5))` |
| 图例遮挡数据 | `ax.legend(bbox_to_anchor=(1.05, 1), loc='upper left')` 移到图外 |
| 多子图图例遮挡 | 改用 `fig.legend(...)` 全图图例 |
| 标签被裁切 | `savefig(..., bbox_inches='tight', pad_inches=0.1)` |
| 子图间距过小 | `tight_layout(pad=1.5)` 或 `constrained_layout` |
| 中文变方框 | 设置中文字体并 `axes.unicode_minus=False` |
| 色条压住子图 | `colorbar(..., pad=0.05, shrink=0.8)` |

#### 4.3 修复循环

```python
def fix_and_save(fig, output_path, max_iter=3):
    for i in range(max_iter):
        issues = []
        for ax in fig.axes:
            for fn in (check_tick_overlap, check_legend_overlap):
                bad, msg = fn(ax)
                if bad: issues.append(("axis", ax, msg))
        for fn in (check_label_clipping, check_subplot_spacing):
            bad, msg = fn(fig)
            if bad: issues.append(("fig", None, msg))
        if not issues:
            fig.savefig(output_path, dpi=300, bbox_inches='tight')
            return True
        for kind, ax, msg in issues:
            apply_fix(kind, ax, fig, msg)
        fig.canvas.draw()
    fig.savefig(output_path.replace('.png', '_NEEDS_MANUAL_FIX.png'),
                dpi=300, bbox_inches='tight')
    return False
```

最多 3 轮。修不好的存为 `_NEEDS_MANUAL_FIX`,交给人眼处理,不静默提交。

#### 4.4 视觉复核

程序只能查可量化的问题。出图后**渲染成图片逐张看**,核对机器查不到的:

- [ ] 图例是否压到数据
- [ ] 面板标签 a/b/c 是否对齐
- [ ] 颜色在黑白打印下能否区分
- [ ] 坐标轴标签与单位是否齐全
- [ ] 流程图/架构图的模块名与实际结构是否一致,箭头方向是否对

#### 4.5 导出

```python
fig.savefig('figures/fig1.pdf', bbox_inches='tight')   # 矢量
fig.savefig('figures/fig1.png', dpi=300, bbox_inches='tight')
```

闸门:
```yaml
- {kind: machine, check: glob_count, glob: figures/*_NEEDS_MANUAL_FIX.png, max: 0}
- {kind: falsifiable_check, claim: 字号在最终版面下 ≥ 6 pt}
- {kind: semantic, claim: 逐图看过后确认无交叉, verify_by: 人眼}
```

## 依赖关系

```
DATA_CHECK.md → 分析脚本 + outputs/ → figures/ → 图注(正文)
```

- 数据变 → 分析重跑 → 图重出 → 图注与正文数字同步
- 改论点 → 图型可能变,从步骤 3 重来

## 交付

每个图配一段图注,写进正文:图是什么、n、数据来源、误差棒含义、显著性符号。数据文件(CSV)与图同目录同名,便于核对。

## 常见失效

| 现象 | 原因 | 处理 |
|------|------|------|
| 图上数与正文不符 | 改了数据没重出图 | 以 `outputs/` 为准重跑 |
| 中文变方框 | 未设中文字体 | 设字体并关 unicode_minus |
| Word 里图糊 | 位图被缩放 | 用矢量,按最终尺寸出图 |
| 图例压数据 | 默认位置不合适 | 移到图外 |
| 审稿人质疑均值柱 | n 太小仍画均值柱 | 改点图或箱线加点 |
