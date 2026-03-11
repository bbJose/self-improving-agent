# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [2.0.0] - 2026-03-11

### Added
- ✨ **三层保障机制** - AGENTS.md + HEARTBEAT.md + Hook 自动检测
- ✨ **强制执行功能** - 不会遗漏任何学习或错误
- ✨ **自动检测 Hook** - 实时检测是否需要记录
- ✨ **集成到 OpenClaw 工作流** - 完美集成到 AGENTS.md 和 HEARTBEAT.md
- 📝 **优化文档结构** - 更清晰的分层说明
- 🔧 **监控和回顾机制** - 定期检查和提升

### Fixed
- 🐛 **Hook 日期检测** - 修复只搜索 `[LRN-YYYY-MM-DD-XXX]` 格式的问题
- 🐛 **统计不准确** - 现在同时搜索两种日期格式

### Changed
- 📝 **SKILL.md 重构** - 更清晰的三层保障说明
- 🎯 **强制执行标记** - 明确标注"⚠️ 重要：这是强制执行的功能，不是可选的！"

### Technical Details
- Hook 脚本优化：同时搜索 `[LRN-YYYY-MM-DD-XXX]` 和 `**Logged**: YYYY-MM-DDT...`
- 退出码：0 = 一切正常，1 = 需要提醒
- 集成点：AGENTS.md（会话）+ HEARTBEAT.md（心跳）+ Hook（实时）

### Migration Guide
从 v1.x 升级到 v2.0.0：
1. 更新 skill 文件
2. 复制 Hook 脚本到 workspace
3. 更新 AGENTS.md 和 HEARTBEAT.md（参考 SKILL.md）

---

## [1.0.0] - 2026-02-19

### Added
- 🎉 初始版本
- ✅ 基本的学习记录功能
- ✅ 错误记录功能
- ✅ 功能请求记录
- ✅ OpenClaw 集成

---

## Version History

- **v2.0.0** - 2026-03-11 - 三层保障机制，强制执行
- **v1.0.0** - 2026-02-19 - 初始版本
