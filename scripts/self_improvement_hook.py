#!/usr/bin/env python3
"""
Self-Improvement Hook（修复版）
在每次操作后自动检查是否需要记录学习或错误
"""

import sys
import re
from pathlib import Path
from datetime import datetime

LEARNINGS_DIR = Path.home() / ".openclaw/workspace/.learnings"
TODAY = datetime.now().strftime("%Y-%m-%d")

def check_today_records():
    """检查今天是否有新的记录"""
    records = []
    
    for md_file in LEARNINGS_DIR.glob("*.md"):
        content = md_file.read_text(encoding='utf-8')
        # 查找今天的记录（两种格式）
        # 格式1: [LRN-YYYY-MM-DD-XXX]
        matches = re.findall(rf"\[LRN-{TODAY}-\d+\]", content)
        matches += re.findall(rf"\[ERR-{TODAY}-\d+\]", content)
        matches += re.findall(rf"\[FEAT-{TODAY}-\d+\]", content)
        
        # 格式2: **Logged**: YYYY-MM-DDT...
        logged_matches = re.findall(rf"\*\*Logged\*\*: {TODAY}T", content)
        records.extend(matches)
        records.extend(logged_matches)
    
    return records

def check_pending_issues():
    """检查待解决的问题"""
    pending = []
    
    errors_file = LEARNINGS_DIR / "ERRORS.md"
    if errors_file.exists():
        content = errors_file.read_text(encoding='utf-8')
        # 查找 pending 状态的错误
        matches = re.findall(r"\[ERR-\d{8}-\d+\].*?Status\*\*: pending", content, re.DOTALL)
        pending.extend(matches)
    
    return pending

def should_remind():
    """判断是否需要提醒"""
    # 检查今天的记录
    today_records = check_today_records()
    
    # 检查 pending 问题
    pending_issues = check_pending_issues()
    
    # 如果今天没有记录，或者有 pending 问题，需要提醒
    return len(today_records) == 0 or len(pending_issues) > 0

def main():
    today_records = check_today_records()
    pending_issues = check_pending_issues()
    
    print(f"📊 Self-Improvement 检查：")
    print(f"- 今日记录：{len(today_records)} 条")
    print(f"- Pending 问题：{len(pending_issues)} 条")
    
    if len(today_records) == 0:
        print("\n💡 今天还没有记录任何学习或错误！")
        print("   回顾最近的操作，看看是否需要记录。")
    
    if len(pending_issues) > 0:
        print(f"\n⚠️ 有 {len(pending_issues)} 个待解决的问题")
    
    if len(today_records) == 0 or len(pending_issues) > 0:
        sys.exit(1)  # 返回非零退出码，表示需要提醒
    else:
        print("\n✅ 一切正常！")
        sys.exit(0)  # 一切正常

if __name__ == "__main__":
    main()
