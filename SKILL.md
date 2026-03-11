---
name: self-improvement
description: "强制执行的自我改进技能。自动捕获学习、错误和功能请求。在每次操作后检查，会话结束时强制验证。与 AGENTS.md 和 HEARTBEAT.md 三层保障机制集成。"
metadata:
  clawdbot:
    emoji: "🎓"
    requires:
      bins: ["python3"]
      env: []
---

# Self-Improvement Skill（强制执行版）

**⚠️ 重要：这是强制执行的功能，不是可选的！**

自动捕获学习、错误和功能请求，实现持续改进。与 OpenClaw 的三层保障机制集成。

---

## 🎯 三层保障机制

### 1️⃣ **AGENTS.md 指令**（每次会话必读）
- 会话中：每次操作后立即检查
- 会话结束：强制验证是否有遗漏
- 详细格式说明

### 2️⃣ **HEARTBEAT.md 检查**（每次心跳）
- 检查今天的记录
- 检查 pending 问题
- 定期提升高频问题

### 3️⃣ **Hook 自动触发**（实时检测）
- 自动检测是否需要记录
- 不遗漏任何学习机会

---

## 📋 快速参考

| 情况 | 动作 | 优先级 |
|------|------|--------|
| 命令/操作失败 | → `ERRORS.md` | 高 |
| 用户纠正 | → `LEARNINGS.md` (correction) | 高 |
| 用户想要缺失功能 | → `FEATURE_REQUESTS.md` | 中 |
| API/外部工具失败 | → `ERRORS.md` | 高 |
| 知识过时 | → `LEARNINGS.md` (knowledge_gap) | 中 |
| 发现更好方法 | → `LEARNINGS.md` (best_practice) | 中 |

---

## 🚀 OpenClaw 集成

### 工作区结构

```
~/.openclaw/workspace/
├── AGENTS.md          # 多 agent 工作流，委托模式
├── SOUL.md            # 行为指导，个性，原则
├── TOOLS.md           # 工具能力，集成要点
├── MEMORY.md          # 长期记忆（仅主会话）
├── HEARTBEAT.md       # 心跳检查，定期回顾
├── memory/            # 日常记忆文件
│   └── YYYY-MM-DD.md
└── .learnings/        # 本技能的日志文件
    ├── LEARNINGS.md   # 学习记录
    ├── ERRORS.md      # 错误记录
    └── FEATURE_REQUESTS.md  # 功能请求
```

### 创建学习文件

```bash
mkdir -p ~/.openclaw/workspace/.learnings
```

复制模板文件：
- `LEARNINGS.md` — 纠正、知识缺口、最佳实践
- `ERRORS.md` — 命令失败、异常
- `FEATURE_REQUESTS.md` — 用户请求的能力

---

## 🎓 强制执行机制

### 会话中检查（每次操作后）

**自问：**
1. 是否遇到错误？
2. 是否学到新东西？
3. 是否有功能需求？

**如果有，立即记录！**

### 会话结束检查（强制）

**在回复"HEARTBEAT_OK"或结束会话前：**

1. **回顾本次会话**
   - 我遇到了什么问题？
   - 我学到了什么？
   - 用户纠正了我吗？

2. **检查是否需要记录**
   ```bash
   # 检查今天是否有新记录
   grep "$(date +%Y-%m-%d)" ~/.openclaw/workspace/.learnings/*.md
   ```

3. **如果有，立即记录**
   - 不要等下次会话
   - 不要等心跳
   - **现在就记录！**

### 心跳检查（定期）

**每次心跳时：**
1. 检查 `.learnings/` 目录
2. 如果某个问题重复出现 3 次以上
3. 或者是重要的项目约定
4. → 提升到 MEMORY.md、TOOLS.md 或 SOUL.md

---

## 📝 记录格式

### LEARNINGS.md

```markdown
## [LRN-YYYYMMDD-XXX] category

**Logged**: ISO-8601 timestamp
**Priority**: low | medium | high | critical
**Status**: pending | resolved | promoted
**Area**: frontend | backend | infra | tests | docs | config

### Summary
一句话描述学到了什么

### Details
完整上下文：发生了什么，什么错了，什么是对的

### Suggested Action
具体的修复或改进建议

### Metadata
- Source: conversation | error | user_feedback
- Related Files: path/to/file.ext
- Tags: tag1, tag2
- See Also: LRN-20250110-001 (如果与现有条目相关)
```

### ERRORS.md

```markdown
## [ERR-YYYYMMDD-XXX] skill_or_command_name

**Logged**: ISO-8601 timestamp
**Priority**: high
**Status**: pending | resolved | wont_fix
**Area**: frontend | backend | infra | tests | docs | config

### Summary
简要描述失败了什么

### Error
```
实际错误消息或输出
```

### Context
- 尝试的命令/操作
- 使用的输入或参数
- 环境详情（如果相关）

### Suggested Fix
如果可识别，可能解决此问题的方法

### Metadata
- Reproducible: yes | no | unknown
- Related Files: path/to/file.ext
- See Also: ERR-20250110-001 (如果重复出现)
```

### FEATURE_REQUESTS.md

```markdown
## [FEAT-YYYYMMDD-XXX] capability_name

**Logged**: ISO-8601 timestamp
**Priority**: medium
**Status**: pending | in_progress | completed | wont_implement
**Area**: frontend | backend | infra | tests | docs | config

### Requested Capability
用户想要做什么

### User Context
为什么需要这个功能，解决什么问题

### Complexity Estimate
simple | medium | complex

### Suggested Implementation
如何实现这个功能（如果可识别）

### Metadata
- Frequency: first_time | recurring
- Related Features: existing_feature_name
- User Quote: "原始请求引用"
```

---

## 🔧 自动化工具

### Hook 脚本

**位置：** `scripts/self_improvement_hook.py`

**功能：**
- 自动检查今天是否有新记录
- 自动检查 pending 问题
- 如果需要提醒，返回退出码 1
- 如果一切正常，返回退出码 0

**使用方法：**
```bash
python3 ~/.openclaw/workspace/scripts/self_improvement_hook.py
```

**集成到关键操作：**
```bash
# 在关键操作后调用
some_important_operation && python3 ~/.openclaw/workspace/scripts/self_improvement_hook.py
```

---

## 🎯 提升策略

### 何时提升

**提升到 MEMORY.md：**
- 项目关键决策
- 重要的经验教训
- 需要长期记住的事情

**提升到 TOOLS.md：**
- 工具使用技巧
- 工具配置要点
- 工具集成注意事项

**提升到 SOUL.md：**
- 行为指导
- 沟通风格
- 工作原则

**提升到 AGENTS.md：**
- 工作流程改进
- 委托模式
- 定期任务

### 提升标准

**重复出现 3 次以上** → 提升  
**影响多个任务** → 提升  
**项目关键约定** → 提升  
**用户多次提到** → 提升

---

## 📊 监控和回顾

### 定期回顾（心跳时）

**检查：**
```bash
# 统计各类记录数量
echo "Learnings: $(grep -c '## \[LRN-' ~/.openclaw/workspace/.learnings/LEARNINGS.md)"
echo "Errors: $(grep -c '## \[ERR-' ~/.openclaw/workspace/.learnings/ERRORS.md)"
echo "Features: $(grep -c '## \[FEAT-' ~/.openclaw/workspace/.learnings/FEATURE_REQUESTS.md)"

# 检查 pending 问题
echo "Pending issues: $(grep -c 'Status\*\*: pending' ~/.openclaw/workspace/.learnings/*.md)"

# 检查今天的记录
echo "Today's records: $(grep -c "$(date +%Y-%m-%d)" ~/.openclaw/workspace/.learnings/*.md)"
```

### 输出格式

```
📊 Self-Improvement 检查：
- Learnings: X 条（Y 条 pending）
- Errors: Z 条（W 条 pending）
- Features: V 条
- 今日记录：✅/❌
- 建议：[如果有重要发现]
```

---

## 🚨 常见问题

### Q: 忘记记录了怎么办？

**A:** 会话结束前 HEARTBEAT.md 会强制检查。如果忘记，下次心跳时会提醒。

### Q: 如何判断是否需要记录？

**A:** 自问：
- 这个问题以后还会遇到吗？
- 这个经验对其他人有帮助吗？
- 这个错误值得记录吗？

**如果答案是"是的"，就记录！**

### Q: 记录太多怎么办？

**A:** 
- 只记录重要的、会重复的
- 简单的问题不需要记录
- 定期回顾，合并相似条目

### Q: Hook 脚本在哪里？

**A:** `~/.openclaw/workspace/scripts/self_improvement_hook.py`

---

## 📚 参考资料

### OpenClaw 文档
- [AGENTS.md](~/.openclaw/workspace/AGENTS.md) - 强制执行指令
- [HEARTBEAT.md](~/.openclaw/workspace/HEARTBEAT.md) - 定期检查机制
- [MEMORY.md](~/.openclaw/workspace/MEMORY.md) - 长期记忆

### 原始仓库
- https://github.com/pskoett/pskoett-ai-skills/tree/main/skills/self-improvement

---

## 🔄 更新日志

### v2.0.0 (2026-03-11)
- ✨ 集成三层保障机制
- ✨ 强制执行功能
- ✨ 自动检测 Hook
- 📝 优化文档结构
- 🔧 集成到 AGENTS.md 和 HEARTBEAT.md

### v1.0.0
- 🎉 初始版本

---

**记住：持续改进是强制执行的，不是可选的！** 🎓
