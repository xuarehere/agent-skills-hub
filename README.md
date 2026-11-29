# Agent Skills Hub (`agent-skills-hub`)

> **跨智能体公开技能与子代理统一管理仓库** — 遵循开放的 **Agent Skills** 目录规范（`SKILL.md` + `scripts/` + `references/` + `examples/`），实现 **一次编写、多端同步、全平台复用**。
>
> 原生兼容：**Google Gemini / Antigravity** · **OpenAI GPT / Codex** · **Claude Code** · **Cursor** 及后续任意支持 Markdown Skill 规范的 AI 编程智能体。

---

## 1. 设计理念：双轨解耦（通用工程核心 vs 按需参赛叠加）

```mermaid
flowchart TB
    HUB["agent-skills-hub (Single Source of Truth)<br/>Track A 通用核心 · Track B 按需参赛叠加 · playbooks/ · registry.json"]
    SYNC["tools/sync_skills.py<br/>install --track general / all · harvest · security_scan"]

    AGY["Gemini / Antigravity<br/>~/.gemini/config/plugins/"]
    GPT["OpenAI GPT / Codex<br/>~/.codex/skills/"]
    CLAUDE["Claude Code / Cursor<br/>~/.claude/skills/ & agents/"]

    HUB <--> SYNC
    SYNC <--> AGY
    SYNC <--> GPT
    SYNC <--> CLAUDE
```

为兼顾**日常高复用强泛化能力**与**低频特定参赛包装**：
- **Track A · 通用工程核心层（完全 Kiro-agnostic / 零领域绑定）**：面向从零创建 GitHub 开源项目、已有项目开源治理、以及日常全生命周期产品研发、UI 对比度检查、跨平台 CI 与双语发布，不依赖任何 Kiro 或代理领域概念。
- **Track B · 参赛专项叠加层（按需挂载 / 默认休眠）**：面向“产品已基本开发成型，需临时包装参加 Kiro 2026 / Devpost 等黑客松”，按需加载而不污染 Track A。

---

## 2. 按场景快速索引 (`playbooks/`)

| 适用场景 | 所属轨道 | 入口指南 | 串联核心能力 |
| :--- | :---: | :--- | :--- |
| **从零开发并开源 GitHub 项目** | Track A (通用) | [01-github-oss-from-scratch.md](./playbooks/01-github-oss-from-scratch.md) | `oss-project-governance` → `product-engineering-lifecycle` → `bilingual-oss-release` |
| **将已有项目安全脱敏并开源** | Track A (通用) | [02-existing-project-opensource.md](./playbooks/02-existing-project-opensource.md) | `oss-security-auditor` → `oss-project-governance` → `bilingual-oss-release` |
| **日常产品全生命周期研发与交付** | Track A (通用) | [03-product-rnd-lifecycle.md](./playbooks/03-product-rnd-lifecycle.md) | `product-engineering-lifecycle` → `bilingual-oss-release` / `release-material-packager` |
| **项目成型后参与 Kiro 2026 竞赛** | Track B (按需) | [04-kiro-2026-contest-prep.md](./playbooks/04-kiro-2026-contest-prep.md) | Track A 基线 + `kiro-2026-contest-overlay` + `kiro-contest-producer` |

---

## 3. 已收录技能与子代理清单

### Track A · 通用工程核心（日常高频 · 零 Kiro 绑定）

| 名称 | 类型 | 版本 | 兼容平台 | 核心能力与泛化脚本 |
| :--- | :---: | :---: | :--- | :--- |
| **[oss-project-governance](./skills/oss-project-governance/SKILL.md)** | Skill + Plugin | `1.0.0` | Antigravity · Codex · Claude · Cursor | 通用 0→1 开源脚手架与既有仓库脱敏、双远端防误覆（`public`/`private` 镜像同步）、无损秘钥治理 + 泛化扫描脚本 [check_secret_hygiene.py](./skills/oss-project-governance/scripts/check_secret_hygiene.py) |
| **[product-engineering-lifecycle](./skills/product-engineering-lifecycle/SKILL.md)** | Skill + Plugin | `1.0.0` | Antigravity · Codex · Claude · Cursor | 行为规格 → 失败测试 → 不变量/回归锁定、Playwright 明暗 WCAG 对比度与响应式溢出质检 [check_ui_contrast.py](./skills/product-engineering-lifecycle/scripts/check_ui_contrast.py)、程序化零重叠 SVG 架构图、幂等防残留状态机与 Windows/POSIX CI 避坑 |
| **[bilingual-oss-release](./skills/bilingual-oss-release/SKILL.md)** | Skill + Plugin | `1.0.0` | Antigravity · Codex · Claude · Cursor | 英文优先默认 + 无损中英切换、双语文档对同步、跨技术栈自动探测版本校验 [check_release_versions.py](./skills/bilingual-oss-release/scripts/check_release_versions.py)、多平台 CI 门禁与 `SHA256SUMS.txt` 发布验收 |
| **[release-material-packager](./skills/release-material-packager/SKILL.md)** | Skill + Plugin | `1.1.0` | Antigravity · Codex · Claude · Cursor | 多模块图文白皮书、MD5 去重归档、Playwright+ffmpeg 720p H.264 演示录制、零断链/编码检查、token 安全型多远端打标同步 |
| **[oss-security-auditor](./agents/oss-security-auditor.md)** | Subagent | `1.0.0` | Antigravity · Claude Code | 只读开源安全与双远端防泄漏审计子代理（禁止 `git remote -v` / 原始秘钥读取） |
| **[oss-release-gatekeeper](./agents/oss-release-gatekeeper.md)** | Subagent | `1.0.0` | Antigravity · Claude Code | 通用版本一致性、i18n 对称性、全平台测试与 `SHA256SUMS.txt` 发布门禁子代理 |
| **[release-packager](./agents/release-packager.md)** | Subagent | `1.0.0` | Antigravity · Claude Code | 交付白皮书、媒体质检与打包发布自主子代理 |

### Track B · 按需参赛叠加层（低频使用 · 可选安装）

| 名称 | 类型 | 版本 | 兼容平台 | 核心能力 |
| :--- | :---: | :---: | :--- | :--- |
| **[kiro-2026-contest-overlay](./skills/kiro-2026-contest-overlay/SKILL.md)** | Skill + Plugin (`disabled: true`) | `1.0.0` | Antigravity · Codex · Claude · Cursor | 为已完成研发的产品非侵入叠加 `.kiro/`（specs/steering/hooks/agent/power）、裁判导航、零登录试玩、16:9 视觉素材及 Devpost / 视频门户 Human-in-the-Loop 提交流程 |
| **[kiro-contest-producer](./agents/kiro-contest-producer.md)** | Subagent | `1.0.0` | Antigravity · Claude Code | Kiro 2026 / 黑客松参赛打包与门户提交流程协作子代理 |

> 完整结构化元信息见 [registry.json](./registry.json)。

---

## 4. 快速上手（Quick Start）

```bash
# 1. 克隆本公开仓库
git clone https://github.com/xuarehere/agent-skills-hub.git
cd agent-skills-hub

# 2. 查看全部技能、轨道分类与本机安装状态
python tools/sync_skills.py list

# 3. 推荐日常研发安装：仅同步 Track A（通用工程核心，不包含低频参赛 Skill）
python tools/sync_skills.py install --target all --track general

# 4. 当项目完成、需要准备 Kiro 2026 等黑客松参赛时，按需单独挂载 Track B：
python tools/sync_skills.py install --target all --name kiro-2026-contest-overlay
```

### 从 GPT / Gemini / Claude 回收更新并安全检查

```bash
python tools/sync_skills.py harvest --source <codex|antigravity|claude> --name <skill-name>
python tools/security_scan.py --root .
```

---

## 5. 各智能体平台适配文档

- **Google Gemini / Antigravity**：[adapters/antigravity-gemini.md](./adapters/antigravity-gemini.md)
- **OpenAI GPT / Codex**：[adapters/codex-gpt.md](./adapters/codex-gpt.md)
- **Claude Code / Cursor**：[adapters/claude-cursor.md](./adapters/claude-cursor.md)
- **新技能收录与脱敏规范**：[CONTRIBUTING.md](./CONTRIBUTING.md)

---

## 6. License

本项目基于 [MIT License](./LICENSE) 开源，欢迎自由复用、改进与跨平台同步。
