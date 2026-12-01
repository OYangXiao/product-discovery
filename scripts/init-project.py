#!/usr/bin/env python3
"""Create an isolated, generic product-discovery workspace; no domain assumptions."""
import argparse, json, re
from datetime import datetime, timezone
from pathlib import Path

def main():
    p=argparse.ArgumentParser()
    p.add_argument("name")
    p.add_argument("--root",type=Path,default=Path.cwd())
    a=p.parse_args()
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]*",a.name): p.error("name must be a safe directory name")
    root=(a.root/a.name).resolve()
    if root.exists(): p.error(f"refusing to overwrite existing project: {root}")
    root.mkdir(parents=True)
    (root/"03-reviews").mkdir()
    (root/"01-strategy.md").write_text("# 战略与价值假设\n\n- 服务谁：\n- 在什么场景：\n- 提供什么结果：\n- 区别于哪个替代方案：\n- 不做：\n- 可证伪的假设：\n",encoding="utf-8")
    (root/"00-brief.md").write_text("# 项目简报\n\n- 目标：\n- 目标用户：\n- 已有替代：\n- 合规边界：\n- 验证资源：\n- 原始战略来源：\n",encoding="utf-8")
    (root/"02-personas.json").write_text(json.dumps({"schemaVersion":1,"generationRules":[],"personas":[]},ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    for f,title in [("04-findings.md","问题聚类与证据等级"),("05-retro.md","复盘与保留分歧"),("06-proposal.md","当前方案与决策"),("07-real-test.md","真人验证计划与停止条件")]:
        (root/f).write_text(f"# {title}\n\n- 证据支持：\n- 尚存疑点：\n- 尚未验证：\n",encoding="utf-8")
    print(root)

if __name__=="__main__": main()