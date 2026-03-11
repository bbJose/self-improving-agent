#!/bin/bash
# Self-Improvement 强制检查 Hook
# 在会话结束时强制检查是否需要记录

set -e

# 调用 Python hook 脚本
python3 ~/.openclaw/workspace/scripts/self_improvement_hook.py

# 如果 hook 返回非零退出码，输出提醒
if [ $? -ne 0 ]; then
    cat << 'EOF'
<self-improvement-reminder>
⚠️ Self-Improvement 提醒：

会话即将结束，请检查：
1. 是否遇到错误？→ ERRORS.md
2. 是否学到新东西？→ LEARNINGS.md
3. 是否有功能需求？→ FEATURE_REQUESTS.md

如果今天还没有记录任何学习或错误，请立即记录！

检查命令：
  grep "$(date +%Y-%m-%d)" ~/.openclaw/workspace/.learnings/*.md

强制执行，不能跳过！
</self-improvement-reminder>
EOF
fi
