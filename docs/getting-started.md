---
type: guide
status: active
tags:
  - career-os/guide
---

# 安装与首次使用

## 1. 准备环境

需要：

- macOS；
- Python 3.11 或更高版本；
- `uv`；
- Obsidian（启用内置 Bases）；
- 已登录的 Codex CLI。

Python 内核只有 `pydantic` 和 `PyYAML` 两个运行时依赖。Obsidian 社区插件只需：

1. Meta Bind；
2. Shell Commands；
3. Note Toolbar；
4. Templater。

Obsidian 不会因为仓库包含插件清单就自动安装插件。请在“设置 → 社区插件”中逐一安装并
启用；仓库已提供对应的最小配置。

## 2. 安装与初始化

```bash
git clone https://github.com/chick26/career-os.git
cd career-os
uv sync
uv run careeros init
uv run careeros validate
```

`careeros init` 会创建私有数据目录，并在缺失时生成：

- `profile/preferences.md`；
- `experiences/projects/README.md`；
- `resumes/master/README.md`。

命令不会覆盖已有文件，可以安全重复运行。

## 3. 打开工作台

1. 在 Obsidian 中选择“Open folder as vault”，打开仓库根目录。
2. 确认内置 Bases 和四个社区插件均已启用。
3. 打开 `Home.md`。
4. 先填写 `profile/preferences.md`，再用“新增项目经历”补充 Experience Library。

如果按钮没有动作，先在 Obsidian 命令面板中确认以下命令存在：

- `CareerOS：收录职位`；
- `CareerOS：准备当前 Job 申请`；
- `CareerOS：同步 Gmail 职位提醒`。

## 4. 做一次脱敏烟雾测试

仓库提供一个不含真实邮箱、Cookie 或个人履历的示例：

```bash
uv run careeros write-job --input examples/linkedin-alert-only.json
uv run careeros validate
```

命令成功后，回读 `jobs/records/` 下生成的 Job Note。它应为 `alert-only`，不能直接生成
申请材料。测试完成后可在 Obsidian 中手动删除这条示例记录。

## 5. 收录真实职位

在 `Home.md` 点击“收录职位”，输入公开 `http/https` 职位链接。CareerOS 会：

1. 清除常见追踪参数；
2. 读取公开页面；
3. 保存 Job Posting；
4. 取得完整 JD 时保存不可变 Snapshot；
5. 页面受阻时保留 `alert-only` 或进入待复核，不伪造 JD。

准备申请前必须确认 Job Note 已有 `jd_snapshot` 与 `jd_hash`。

## 6. Gmail 周同步

先在 Gmail 建立专用标签 `CareerOS/JobAlerts`，再按
[[automations/gmail-job-ingestion]] 做一次人工验收。邮箱连接默认只读，且自动化不会
发送邮件、点击 Apply 或提交表单。

## 7. 日常校验

```bash
uv run careeros validate
```

每次自动化完成后，仍要回读实际生成的 Job 与 Weekly Brief，不能只依赖命令返回成功。
