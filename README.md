# Skills

这里维护我日常在 Codex、Pi 和 Claude Code 等助手中使用的 Agent Skills，也分享实践中形成的工作流和判断方法。

每个技能放在 `skills/<name>/` 下，可独立安装，也可以直接阅读 `SKILL.md` 了解它适合解决什么问题、怎么做。

## 技能

| 技能 | 用途 |
| --- | --- |
| [draft-commit-message](skills/draft-commit-message/SKILL.md) | 根据 Git 暂存区和仓库约定起草提交说明。 |
| [herdr-side-agent](skills/herdr-side-agent/SKILL.md) | 在 Herdr 桌面版或 TUI 分屏派单、收回结果并按需回收助手。桌面版用 `hc` 和 `herdr-app`，TUI 用 `herdr`。 |

## 安装

用 `npx` 查看仓库里的技能。 [Vercel Skills CLI 文档](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)

```sh
npx skills@latest add yuqiao/skills --list
```

在目标项目目录运行以下命令，将指定技能安装到 Codex。

```sh
npx skills@latest add yuqiao/skills --skill draft-commit-message --agent codex
```

安装到 Claude Code 时使用 `--agent claude-code`。加上 `--global` 可安装到用户级目录。测试本地修改时，将 `yuqiao/skills` 换成这个仓库的本地路径。

安装后，可在目标项目里输入「使用 `draft-commit-message`，根据暂存变更帮我起草提交说明」。

本机同时用 Codex CLI 和 Pi 维护技能时，在本仓库根目录执行一次下面的命令。两个 CLI 共用这一个用户级入口，之后直接编辑仓库里的文件即可。

```sh
mkdir -p "$HOME/.agents/skills"
ln -s "$PWD/skills/herdr-side-agent" "$HOME/.agents/skills/"
```

## 新增技能

在 `skills/<name>/SKILL.md` 写入 YAML frontmatter 和操作说明。`name` 使用小写字母、数字和连字符，最多 64 个字符。名称与目录名一致，连字符只用于分隔且不能连续出现。用 `description` 写明技能的用途和触发场景。

技能需要的脚本、参考资料和资源分别放在自己的 `scripts/`、`references/` 和 `assets/` 目录里，并从 `SKILL.md` 用相对路径引用。这样单独安装时也能带齐所需文件。新增技能后更新上面的目录。

推送和拉取请求会触发 GitHub Actions，对 `skills/` 下的技能进行格式校验。安装 `skills-ref` 后，也可在本地运行以下命令。 [校验器安装说明](https://github.com/agentskills/agentskills/tree/main/skills-ref#installation)

```sh
skills-ref validate skills/draft-commit-message
```

## 参考

- 技能目录和元数据格式。[Agent Skills 规范](https://agentskills.io/specification)
- 独立技能目录与示例。[anthropics/skills](https://github.com/anthropics/skills)
- 按名称浏览和安装技能的文档写法。[addyosmani/agent-skills](https://github.com/addyosmani/agent-skills#quick-start)
