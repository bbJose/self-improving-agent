# Self-Improving Agent Skill

🎓 强制执行的自我改进技能，自动捕获学习、错误和功能请求。

## 特性

- ✅ **三层保障机制** - AGENTS.md + HEARTBEAT.md + Hook 自动检测
- ✅ **强制执行** - 不会遗漏任何学习或错误
- ✅ **自动检测** - Hook 脚本自动提醒
- ✅ **持续改进** - 定期回顾，提升高频问题
- ✅ **OpenClaw 集成** - 完美集成到 OpenClaw 工作流

## 安装

### Via ClawdHub (推荐)

```bash
clawdhub install self-improving-agent
```

### 手动安装

```bash
git clone https://github.com/bbJose/self-improving-agent.git
cd self-improving-agent
mkdir -p ~/.openclaw/skills/self-improving-agent
cp -r * ~/.openclaw/skills/self-improving-agent/
```

### 创建学习文件

```bash
mkdir -p ~/.openclaw/workspace/.learnings
cd ~/.openclaw/workspace/.learnings
touch LEARNINGS.md ERRORS.md FEATURE_REQUESTS.md
```

## 使用方法

### 自动触发

**三层保障机制会自动触发：**

1. **AGENTS.md**（每次会话）- 强制检查指令
2. **HEARTBEAT.md**（每次心跳）- 定期检查
3. **Hook**（实时检测）- 自动提醒

### 手动检查

```bash
# 检查是否需要记录
python3 ~/.openclaw/workspace/scripts/self_improvement_hook.py
```

### 记录格式

**LEARNINGS.md:**
```markdown
## [LRN-YYYYMMDD-XXX] category

**Logged**: 2026-03-11T10:00:00+08:00
**Priority**: medium
**Status**: resolved
**Area**: config

### Summary
一句话描述学到了什么

### Details
完整上下文

### Suggested Action
改进建议

### Metadata
- Source: user_feedback
- Tags: tag1, tag2
```

## 三层保障机制

### 1️⃣ AGENTS.md 指令

每次会话必读，强制执行检查。

### 2️⃣ HEARTBEAT.md 检查

每次心跳时检查：
- 今天的记录
- Pending 问题
- 高频问题提升

### 3️⃣ Hook 自动触发

实时检测：
- 自动检查今天是否有记录
- 自动检查 pending 问题
- 如果需要，输出提醒

## 提升策略

**何时提升到 MEMORY.md/TOOLS.md/SOUL.md：**
- 重复出现 3 次以上
- 影响多个任务
- 项目关键约定

## 监控

```bash
# 统计记录
echo "Learnings: $(grep -c '## \[LRN-' ~/.openclaw/workspace/.learnings/LEARNINGS.md)"
echo "Errors: $(grep -c '## \[ERR-' ~/.openclaw/workspace/.learnings/ERRORS.md)"

# 检查今天的记录
grep "$(date +%Y-%m-%d)" ~/.openclaw/workspace/.learnings/*.md
```

## 文件结构

```
self-improving-agent/
├── SKILL.md                    # 技能文档
├── _meta.json                  # 元数据
├── scripts/
│   ├── self_improvement_hook.py    # Hook 脚本
│   ├── check_and_remind.sh         # 检查脚本
│   ├── activator.sh                # 激活器
│   ├── error-detector.sh           # 错误检测
│   └── extract-skill.sh            # 技能提取
├── hooks/
│   └── openclaw/
│       └── handler.js              # OpenClaw Hook
├── assets/
│   ├── LEARNINGS.md                # 学习模板
│   └── SKILL-TEMPLATE.md           # 技能模板
└── references/
    └── ...                         # 参考文档
```

## 更新日志

### v2.0.0 (2026-03-11)
- ✨ 集成三层保障机制
- ✨ 强制执行功能
- ✨ 自动检测 Hook
- 📝 优化文档结构
- 🔧 集成到 AGENTS.md 和 HEARTBEAT.md
- 🐛 修复 Hook 脚本日期检测

### v1.0.0
- 🎉 初始版本

## 原始仓库

Remade for OpenClaw from original:
- https://github.com/pskoett/pskoett-ai-skills/tree/main/skills/self-improvement

## 许可证

MIT License

## 作者

Optimized by 炭烤🐲🦐 (OpenClaw Assistant)

Original by Peter Skøtt

---

**记住：持续改进是强制执行的，不是可选的！** 🎓
