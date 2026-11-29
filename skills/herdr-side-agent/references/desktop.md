# 桌面版

1. 用 `HC_TERMINAL_ID` 和 `herdr-app ls` 定位父 Pane。用 `hc run --bg --cwd <目录> -- <交互程序及参数>` 创建助手，核对 parent、机器、目录与完整子地址。Codex 加 `--no-daemon`。只读 Codex、跨机及模板见[启动](launch.md)。
2. 显示助手时聚焦父 Pane，用 `herdr-app do terminal.keep --terminal <子地址> --place right`，也可指定 down 或 tab。确认目标就位，焦点归还主方。后台助手保持无窗格。
3. 普通 CLI 就绪后用 `hc send` 派单，指定已接入的 `send_report` 或 `hc send <父地址> <结果>`。主方用 `hc wait --children any` 等待，按发送地址核对正文。测试给计数、退出码和关键失败，审查给发现和位置。超时、回报缺失或布局 pending 见[异常处理](launch.md#异常处理)。

**先收起来**用 `herdr-app do terminal.park --terminal <子地址>`，确认窗格消失、原进程仍 live。放回时 keep 原地址；若已退出则告知用户。切换右侧或展开多个助手见[多助手](multiple.md)。

**收工**按[回收条件](cleanup.md)逐个复核。有窗格用 `herdr-app do pane.close --pane <子Pane>`，已收起用 `hc kill <子地址>`。确认目标 finished 或移除、窗格消失、主方仍在；出现恢复 shell 时重新核对身份。
