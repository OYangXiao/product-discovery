# Product Discovery

将产品战略转化为可验证的方案：多角色调研、集体复盘、方案优化与真人验证。

## 快速开始

```bash
python3 scripts/init-project.py <项目目录名> --root <工作目录>
```

## 文档

- [SKILL.md](SKILL.md)：完整工作流
- [references/research-method.md](references/research-method.md)：非诱导题面、证据与停止规则

## 版本与同步

版本以 `version.json` 为准，不以文件修改时间为依据；Git/ZIP 下载不保留可靠的 mtime。

每次正式改动递增版本号并更新内容哈希。多机同步使用共享同步器比较版本，而不是按日期猜测。

## 依赖

同步与发布只需要 **gh（已登录）+ git + Bash**，不需要 Python。
