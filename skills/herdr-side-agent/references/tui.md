# TUI

用 `herdr pane current --current` 定位父 Pane、Tab 和 Workspace。按任务记住助手名称和返回的 Pane ID。

1. 右侧用 `herdr pane split --pane <主Pane> --direction right --cwd <目录> --no-focus`；下方用 down。后台用 `herdr tab create --workspace <Workspace> --cwd <目录> --label <标签> --no-focus`，取其根 Pane。
2. 在新 Pane 执行 `herdr agent start <唯一名称> --kind <CLI> --pane <子Pane>`。Codex 追加 `-- --no-daemon`；只读任务再加 `--sandbox read-only --ask-for-approval never`，关闭该会话可写的外接工具。若就绪却无法派单，读屏检查审批弹窗。
3. 用 `herdr agent prompt <子Pane> <任务>` 派单，让助手在本窗格作答。单项可加 `--wait --timeout 30000`；并行时先派完，再用 `herdr agent wait <子Pane> --timeout 30000`。用 `herdr agent read <子Pane> --source recent-unwrapped --lines 80` 验收本轮正文。超时先核对状态和屏幕；已完成但取不到正文时再约定结果文件。

**先收起来**用 `herdr pane move <子Pane> --new-tab --label <标签> --no-focus` 移到后台。每次 move 后从 `.result.move_result.pane.pane_id` 更新地址。

**放回右边**先确认目标会话仍在；已就位则直接复用。否则收起占位的本任务助手，用 `herdr pane move <子Pane> --tab <主Tab> --target-pane <主Pane> --split right --no-focus` 移回，核对右邻居。切换失败且右侧空着时恢复原助手。展开两个助手时以右侧助手为 target，向下分屏。保留用户正在接管的窗格。

**收工**按[回收条件](cleanup.md)复核，以主方读到本轮答案为准。对最新子 Pane 执行 `herdr pane close <子Pane>`，确认目标消失、主 Pane 仍在。
