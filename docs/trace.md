# 实验追溯与纠错

[首页](../README.md) · [对话纪要](journal.md) · [快照清单](../records/2026-12-26.json) · [勘误模板](template.md)

## 第一步　确认是在讨论哪批人

| 阶段 | 可以据此作出的判断 | 限制 |
| --- | --- | --- |
| R1–R2、R3 的 A–G | 每库 1–6 号首场开发结果，用于排除不合适的设想 | 反复试过的方案需要另行验证 |
| R3 的 H1 | 训练限 1–6 号首场，主检验为 7–15 号首场 | SEED-IV 追加第二场仍是原有 9 人。不能把这批人再当全新样本筛选算法 |
| R4 的 J、L、M 与 R5 的 N | 每库 1–6 号首场，比较设置、模型与对照 | 开发分析，不能替代 H1 |
| R4 的 K | 每库 1–6 号第一、二场 | 跨场次可能伴随刺激变化。同一人多场数据按人聚合 |
| 两库第三场 | 在本批记录中保留 | 新方案使用之前，先界定新场次、新刺激和新被试分别指什么 |

N3 仅涉及 SEED-IV。所有故障均由已有数据模拟，默认知道缺失位置。已知位置的模拟结果不能证明能自动检测实机故障。

<a id="lookup"></a>
## 第二步　从一句结论查到一张表

下表的文件路径均相对于授权持有的本机快照根目录。每轮实际 ZIP 名和关键文件 SHA-256 见[清单](../records/2026-12-26.json)。记录编号也对应本机对话的轮次。

| 记录 | 待核对的问题 | 文件和定位条件 |
| --- | --- | --- |
| R1 · 输入 | 切分或样本长度是否带来捷径？ | `literature.md`、`plan.md`、`pilot_results/duration_audit.csv` 与 `pilot_results/prefix_summary.csv` |
| R2 · 门控 | 为什么停止首个假设？ | `development/agreement_primary.csv` 取 `segment=start32`、`exposure=unseen`，核实与无新增模块时的差值 |
| R3 · A–G | 如何形成 H1，是否重选了对照？ | 从 `PROGRESS.md` 回查 `development/protocol_*.md`、`development/G_checks.md`，区别开发与首次验证 |
| R3 · H1 | “两库均通过”是否成立？ | 先看 `holdout/protocol.md` 与 `holdout/locked.json`，再核对 `holdout/H1_comparisons.csv` 的 `mode=S1`、`vs=carry`、`p_holm`。勿取未校正值或另一个场景替换 |
| R4 · J | 导联数是否改变判断？ | `development/J_protocol.md`、`development/J_summary.csv`。限定 `history=mixed`、`lambda=1`、`arm=sensor`，分别核对 `same4` 和 `area25`，同时看正常条件 |
| R4 · K | 同人跨日证据是否稳定？ | `development/K_summary.csv` 同时比较 `paired`、`pooled`、`wrong_person` 与 `wrong_class`，固定导联数、历史权限和目标日 |
| R4 · L、M | 换底层模型或故障起点会怎样？ | `development/L_summary.csv` 与 `development/M_starts.csv`。训练次数和起点数均不能代替被试数 |
| R5 · N1、N3 | 是否选择性剔除了异常记录？ | 对照 `development/N1_summary.csv` 与 `development/N3_summary.csv` 的同库同场景同归一化行，并核对追加方案 `development/N3_protocol.md` |
| R5 · N2 | 简单强基线是否缩小了差距？ | `development/N2_summary.csv` 先固定导联数和 `scenario=async25`，再看 `area25`、`intact` 与 `development/N_coverage.csv`。所有对照按同一批人统计 |

**常见差错**　Macro-F1 和 accuracy 是不同的列。分数在百分制上做差，单位为百分点。按未舍入的逐人值计算差值，展示时才保留小数。先看完整序列还是仅故障时段，再确认先预测后更新的权限和是否允许看到历史试次。

## 第三步　校验版本

有本地快照的研究者可在仓库根目录运行以下命令，末尾参数指向五份原始 ZIP 所在的文件夹。使用 Python 3.9 或以上版本，标准库即可。脚本只读本地文件，不解压到磁盘，不联网。

```sh
python tools/check_snapshots.py /path/to/snapshots
```

如果 ZIP 校验值变了但所列关键文件一致，先查重打包、时间戳和清单以外的文件。若原表发生变化，先保留两个版本，再从切分、预处理、种子、指标聚合和筛选条件逐项定位。指纹只能检验文件是否一致，无法证明研究结论正确。

## 第四步　追加更正

用[模板](template.md)记录旧提交、受影响的结论和重算结果，旧记录保留。新试验即使改变了判断，也应和修复计算错误分开记。不得将纠错之后重新调参的结果填回旧验证表。
