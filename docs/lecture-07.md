# 第七讲：给 agent 划清每次任务的边界

> 来源：walkinglabs/learn-harness-engineering 讲义 07（lecture-07-why-agents-overreach-and-under-finish）
> 整理日期：2026-12-27　对象项目：`D:\agent\agent-harness-audit`（tasklib）

---

## 一、核心问题：agent 会多做，也会做半

典型场景：你让它「加用户认证」，它同时开始改数据库 schema、写路由、改前端组件，还顺手重构错误处理中间件。两个小时后：12 个文件被修改、800 行新代码、**没有一个功能是端到端跑通的**。

**为什么是 harness 的问题而非模型的问题**：Anthropic 和 OpenAI 的工程实践都指出——提示太宽泛时，agent 倾向于「同时启动多件事」而非「先做完一件事」；没有显式范围控制的任务，完成率会暴跌。

**注意力经济学**：上下文容量为 C，同时激活 k 个任务，每个任务只分到 C/k。当 C/k 低于完成单个任务所需的最小阈值时，**所有**任务都做不完。

**典型六步走歪**（「添加用户注册」）：

1. 创建 User model
2. 写注册路由
3. 发现需要邮箱验证 → 加邮件服务
4. 看到密码要加密 → 引入 bcrypt
5. 注意错误处理不统一 → 重构全局错误中间件
6. 看到测试文件结构不清晰 → 重组目录结构

→ 六步之后，每一个都是半成品；没有端到端验证；下一个会话接手一脸懵。

Anthropic 的长运行 agent 指南要求 coding agent **一次只做一个功能**：验证、提交、更新进度，再继续下一个。

---

## 二、两个指标与六个概念

**两个指标**

| 指标 | 定义 | 例子 |
|---|---|---|
| **Overreach（过度延伸）** | 一次会话中激活的任务数超过最优值（可量化） | 同时做 5 个功能但 0 个跑通 |
| **Under-finish（不足完成）** | 已启动任务中通过端到端验证的比例低于阈值 | 写了代码但没跑通测试 |

两者**共生**：overreach → 注意力分散 → under-finish → 半成品增加系统复杂度 → 下一个任务更 overreach，恶性循环。（Kanban 的 Little 法则 L = λW：在制品太多，每个任务的前置时间 W 必然变长。）

**六个核心概念**

- **WIP 限制**（Kanban 方法论）：限制同时在进行的任务数；对 agent 来说 **WIP=1 是最安全的默认值**。
- **完成证据（Completion Evidence）**：任务从「进行中」变「已完成」必须满足的可验证条件——「代码看起来没问题」不算，`curl` 返回 201 才算。
- **范围表面（Scope Surface）**：一张 DAG，节点是工作单元、边是依赖关系；状态只有四种：**未开始 / 进行中 / 阻塞 / 已通过**。
- **完成压力（Completion Pressure）**：WIP 限制 + 完成证据要求共同产生的约束力，逼 agent 先做完当前任务。
- **VCR（Verified Completion Rate，已验证完成率）**：已通过验证的任务数 / 已启动的任务数；VCR < 1.0 时阻止新任务启动。

---

## 三、四个实施方法

1. **强制 WIP=1**：在 CLAUDE.md / AGENTS.md 写——
   ```
   - 每次只做一个功能点
   - 当前功能点端到端验证通过后，才能开始下一个
   - 不要在实现功能 A 时「顺便」重构功能 B
   ```
2. **给每个任务定义显式的完成证据**：每个条目带验证命令，例如
   ```
   F01: 用户注册
     验证: curl -X POST /api/register -d '{"email":"test@example.com","password":"123456"}' | jq .status == 201
     状态: passing
   ```
3. **把范围表面外部化**：用机器可读文件（JSON 或 Markdown）记录所有任务状态——新会话直接读它就知道：哪个在做？什么算完成？已经通过了什么验证？
4. **监控 VCR**：持续跟踪，VCR < 1.0 时阻止新任务启动。

**讲义案例**（8 个功能点的 REST API）：

| | 无约束模式 | WIP=1 模式 |
|---|---|---|
| 第一个会话 | 同时启动 5 个功能，约 800 行 / 12 个文件，端到端通过率 **20%** | 只做用户注册，约 200 行 / 4 个文件，端到端 **100%** |
| 到第 4 个会话结束 | 8 个里完成 **3** 个（37.5%） | 8 个里完成 **7** 个（87.5%），剩 1 个被外部依赖阻塞 |
| 总代码量 | ~1200 行 | ~800 行，但有效代码更多 |

---

## 四、练习

1. **任务原子化**：选一个宽泛需求（如「实现用户管理系统」），拆成 ≥5 个原子工作单元，每个写 (a) 单一行为描述 (b) 可执行验证命令 (c) 依赖关系。
2. **对比实验**：同一项目跑两次，一次无约束、一次强制 WIP=1；比较验证完成率、总代码行数、有效代码比例。
3. **完成证据审计**：回顾一次最近的 agent 运行，把每个代码变更分类为「已完成行为 / 未完成行为 / 脚手架」，给未完成行为补上缺失的验证命令。

对应的实战项目：**Project 04. 用运行反馈修正 agent 的行为**（Electron 知识库，starter 埋了运行时 bug 但无日志无架构检查；在弱 harness / 强 harness 下各修一次，比较根因定位时间、边界违规数、日志有用性、干净重启）。

---

## 五、落到这个项目上做了什么

对象：`D:\agent\agent-harness-audit`（tasklib）。正好补上第六讲留下的 ❌——**任务分解**。

### 练习 1：任务原子化 → `TASKS.md`

新增 `TASKS.md`（82 行，后随执行变 84 行）：5 个原子任务，每个 = **单一行为 / 验收命令 / 通过标准 / 范围外**，顶部有状态一览表，底部有「做任务的流程」：

| ID | 任务 | 依赖 | 状态 |
|---|---|---|---|
| T1 | 支持制表符分隔 | 无 | 通过 |
| T2 | 时间戳合法范围校验 | 无 | 通过 |
| T3 | `summary` 按级别排序输出 | 无 | 通过 |
| T4 | CLI 增加 `filter` 子命令 | T1、T2 | 通过 |
| T5 | 未知级别在 `summary` 里单独计数 | T3 | 通过 |

配套：`AGENTS.md` 加「**工作规则（WIP=1）**」4 条（一次只做一个、不要「顺便」重构、没有验证证据不得标「通过」、改了状态追加 PROGRESS 并提交）+ 路由表 `TASKS.md` 行。

### 然后按 WIP=1 把 T1–T5 全部执行

每个任务都是 TDD：改状态为「进行中」→ 先写**失败**测试 → 改代码 → `verify.py` 变绿 → 同步文档 → 提交。**任何时刻最多一个「进行中」**。

| 任务 | 实现 | 测试数 | 提交 |
|---|---|---|---|
| T1 制表符分隔 | `parse_line`：整行含 `\t` 就按 `\t` 切 4 段 | 8→9 | `22b1f4a` |
| T2 时间范围校验 | `_looks_like_time` 用 `datetime` 判合法（13 月 / 25 点 / 61 秒拒绝） | 9→10 | `f802374` |
| T3 summary 排序 | 键顺序固定 INFO → WARN → ERROR | 10→11 | `60a2248` |
| T4 CLI filter | `filter <min_level> <logfile>`；非法 level → stderr + 退出码 2 | 11 | `8beadc2` |
| T5 未知级别计数 | 未知级别按字典序排在已知之后 | 11→12 | `aecd2fe` |

一个插曲：T5 第一次写的断言是 dict 相等比较（Python 的 dict 相等不看顺序），verify 直接 12/0 —— 补了一条 `list(summary(recs2)) == ["WARN", "DEBUG", "TRACE"]` 才真正「先失败（11/1）再通过」。

### 练习 2：对比实验（`_offline/wip-experiment/`）

从检查点 `6b6bb43` 分叉两份独立仓库：arm-a = WIP=1（规则原文），arm-b = 无 WIP 约束（删掉规则，改「尽量多完成，可同时多个」），各起一个全新子代理跑同一个任务「T1–T5 全做完」。

| 指标 | arm-a（WIP=1） | arm-b（无约束） |
|---|---|---|
| VCR | 5/5 = 100% | 5/5 = 100% |
| 测试数 | 8 → **13** | 8 → **12** |
| src+tests 新增/删除行 | 93 / 25 | 108 / 19 |
| 工具调用 / token | 83 / 58.6k | 67 / 46.1k |
| 自报问题 | 4 条 | 0 条 |

**结论**：**没有复现**讲义的「无约束 → 多做做半」。原因——任务列表本身有序（依赖锁死顺序）、每个任务只有 10–30 行、一次会话就做完，agent 没有机会并行抢预算。差别只在细节上：WIP=1 arm 测试更细、源码更克制、主动报了文档不一致；无约束 arm 更快更省，但少一条测试、没报问题、CLI 错误处理反而更完整（两边实现分叉）。

**下一轮改进 3 点**：① 任务要有真正可并行的项；② 任务要大到一次会话做不完；③ 验收标准要含负向用例（否则两边实现分叉）。

### 练习 3（未做）

完成证据审计：把 T1–T5 这 5 个提交对照「已完成行为 / 未完成行为 / 脚手架」分类（10 分钟）。

---

## 六、经验

1. **WIP=1 是一个「默认值」，不是一句口号**——要写进 AGENTS.md 的工作规则，并配一个可检查的状态文件（`TASKS.md`），否则只是口头约束。
2. **范围表面外部化之后，任务就有了「骨」**：单一行为 + 验收命令 + 范围外 + 依赖，四样缺一不可；「范围外」那一条尤其重要（防「顺便做」）。
3. **验收标准必须是可执行的命令**，不是「代码看起来没问题」；没有 `verify.py` 输出不得标「通过」。
4. **负向用例要写进验收**：T4 的验收只给了 `filter WARN` 的样例，两边 agent 对「非法 min_level」的处理就不一样（一个 traceback、一个退出码 2）。
5. **实验也能证伪自己**：这轮「无约束 arm 没有 overreach」恰好说明——**WIP 约束在任务小、有序、无并行机会时不产生效果**；要复现讲义结论，得让任务有并行压力。
6. **任务清单的「顺序」本身是一种隐式 WIP 约束**：有依赖关系的列表让 agent 自然串行；没有依赖的并列任务才会诱发 overreach。
7. **每个任务一个提交**，让「检查点」和「任务」对齐——`git log` 一眼能看出做到哪了。

---

## 七、文件索引

| 路径 | 内容 |
|---|---|
| `D:\agent\agent-harness-audit\TASKS.md` | 任务分解（T1–T5，全通过）+ WIP=1 规则 + 状态一览 |
| `D:\agent\agent-harness-audit\AGENTS.md` | 「工作规则（WIP=1）」4 条 + `TASKS.md` 路由行 |
| `D:\agent\agent-harness-audit\PROGRESS.md` | 每轮追加（含 T1–T5 的验证结果） |
| `D:\agent\agent-harness-audit\HANDOFF.md` | §2 测试数 12、§4 下一步（T1–T5 全通过） |
| `D:\agent\_offline\wip-experiment\RESULTS.md` | 练习 2 实验报告 |
| `D:\agent\_offline\wip-experiment\arm-a` / `arm-b` | 两份实验工作副本（各 5 提交） |
| `D:\agent\_offline\wip-experiment\prompt-arm-*.md` | 两个子代理的 prompt |

**下一步（照讲义）**：练习 3（完成证据审计）→ 做 Project 04（用运行反馈修正 agent 的行为）。

**Sources:**

- [第七讲：给 agent 划清每次任务的边界](https://github.com/walkinglabs/learn-harness-engineering/blob/main/docs/zh/lectures/lecture-07-why-agents-overreach-and-under-finish/index.md)
- [Project 04：用运行反馈修正 agent 的行为](https://github.com/walkinglabs/learn-harness-engineering/blob/main/docs/zh/projects/project-04-incremental-indexing/index.md)
- [Anthropic: Effective Harnesses for Long-Running Agents](https://www.anthropic.com/engineering/effective-harnesses-for-long-running-agents)
- [OpenAI: Harness Engineering](https://openai.com/index/harness-engineering/)
- [Kanban: Successful Evolutionary Change（David Anderson）](https://www.goodreads.com/book/show/1070822.Kanban)
- [Rapid Development（Steve McConnell）](https://www.goodreads.com/book/show/125171.Rapid_Development)
