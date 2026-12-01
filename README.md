# Product Discovery

> 一句话：把「我有个想法」变成「可验证的产品方案」——用多角色调研、集体复盘和真人验证标准，
> 而不是靠一两轮头脑风暴就开工。

---

## 这个仓库解决什么

产品前期最贵的错误不是做错功能，而是**在没想清楚之前就开始做**。常见症状：

- 想法只有自己认同，没有反对意见
- 调研问题自己设计的，答案当然符合预期
- 几个模型各说各话，汇总时挑了最顺耳的那个
- 方案很漂亮，但没法验证——上线后才知道错了

本仓库给一套**强制流程**来对抗这些：

| 阶段 | 产出 | 防的是什么 |
|---|---|---|
| 0 建档案 | 目标用户 / 场景 / 问题 / 替代方案 / 合规边界 | 避免"先做再说" |
| 1 战略澄清 | 一句话价值主张 + 不做什么 | 避免范围无限膨胀 |
| 2 设计拆解 | 功能边界与优先级 | 避免堆功能 |
| 3 多角色调研 | 每角色的**原话**与分歧 | 避免自我确认 |
| 4 集体复盘 | 冲突点与少数派意见 | 避免拍平分歧 |
| 5 真人验证 | 可执行的验证标准 | 避免无法证伪 |

> **本 Agent 不做什么**：不把模型扮演的虚拟用户当真人证据；不把多模型投票当真相；
> 不为了方案通过而美化问题；不直接写业务代码。

---

## 快速开始

```bash
# 新建一个调研项目（不覆盖已有目录）
python3 scripts/init-project.py <项目目录名> --root <工作目录>
```

生成独立档案目录，然后按 [SKILL.md](SKILL.md) 的阶段推进。

### 前置：先有模型档案

本 Agent 会用**当前机器真实可用**的模型组织多角色评审，所以先装并跑一次
[harness-model-router](https://github.com/OYangXiao/harness-model-router)：

```bash
python3 ~/.harness-agents/skills/harness-model-router/scripts/probe-harness.py --write
```

输出 `~/.harness-agents/registry.json`。**只探测，不推理，不消耗配额。**

没有这份档案时，本 Agent 会明确告诉你缺什么，而不是假装模型可用。

---

## 完整工作流

详细阶段判定、退出条件与文件结构见 [SKILL.md](SKILL.md)。这里是要点：

### 阶段 3：多角色调研（最容易做假的一步）

- 角色不是"用户 A/B/C"，要有**具体处境**：谁、在什么场景、被什么卡住
- 每个角色保留**原话**，不做二次概括
- **题面不得诱导**：不问"你是不是觉得 X 很好"，而问"你上次遇到这个问题时怎么处理的"
- 证据与停止规则见 [references/research-method.md](references/research-method.md)

### 阶段 4：集体复盘

汇总时**必须保留冲突**。如果 5 个角色 5 种意见，不要归纳成"大家普遍认为"。
少数派意见往往是真问题所在。

### 阶段 5：真人验证标准

方案交付时必须同时交付**怎么证伪它**：

```
如果 [具体可观测的行为] 在 [时间窗口] 内没有出现，
说明 [方案的核心假设] 不成立。
```

不是"收集用户反馈"这种无法执行的表述。

---

## 安装

```bash
# 1. 装同步器（一次）
gh repo clone OYangXiao/agent-skills ~/.harness-agents/agent-skills
chmod +x ~/.harness-agents/agent-skills/*.sh

# 2. 装本 Agent 及其依赖
~/.harness-agents/agent-skills/sync-agents.sh install OYangXiao/harness-model-router
~/.harness-agents/agent-skills/sync-agents.sh install OYangXiao/product-discovery
```

安装位置：`~/.harness-agents/skills/product-discovery/`

### 检查升级

```bash
~/.harness-agents/agent-skills/sync-agents.sh check OYangXiao/product-discovery
```

---

## 文档地图

| 文档 | 内容 |
|---|---|
| [SKILL.md](SKILL.md) | 完整工作流与阶段判定 |
| [references/research-method.md](references/research-method.md) | 非诱导题面、证据等级、停止规则 |

---

## 版本与同步

`version.json` 是版本与内容指纹的唯一事实来源：

```json
{
  "id": "product-discovery",
  "version": "0.1.1",
  "contentSha256": "d6a6eef4c4859247...",
  "releasedAt": "2026-12-01T16:20:00Z"
}
```

**每次正式改动后必须重跑发布脚本**，否则同步器会因哈希不符拒绝安装：

```bash
~/.harness-agents/agent-skills/release-agent.sh . 0.1.2
```

不要用文件修改时间判断升级——Git 不保留源文件 mtime。

---

## 依赖

同步与发布：**gh（已登录）+ git + Bash**。
调研脚本：**Python 3**。
模型档案：需要 [harness-model-router](https://github.com/OYangXiao/harness-model-router)。

## 相关仓库

| 仓库 | 关系 |
|---|---|
| [harness-model-router](https://github.com/OYangXiao/harness-model-router) | **上游依赖**：提供本机模型档案 |
| [agent-skills](https://github.com/OYangXiao/agent-skills) | 安装器与发布工具 |
| [ashare-agent-kit](https://github.com/OYangXiao/ashare-agent-kit) | 消费本仓库方法论的业务工程 |
