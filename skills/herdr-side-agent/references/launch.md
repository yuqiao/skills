# 启动与投递

- **本机只读 Codex**：用能在 `-I` 下导入 `mcp.server.fastmcp` 的 Python，将启动程序设为 `<Python> -I <技能目录>/scripts/readonly_codex.py`。它提供仅向父终端回报的 `herdr_report.send_report`。其他 stdio MCP 客户端可接入 `<Python> -I <技能目录>/scripts/report_to_parent.py --hc <hc绝对路径>`，继承孩子的 HC_TERMINAL_ID、HC_TERMINAL_SOCKET 及适用的 HC_SCOPE。
- **跨机**：在执行端核实 CLI、模板与目录，给 hc run 加 `--on <机器>`。沿用返回的完整地址，并给孩子一个从执行端可达的父地址。
- **模板或启动时须带任务的 CLI**：把任务随启动传入。模板的 `first_message.sent=true` 即已投递；为 false 时先看原终端，处理就绪或用户审批，确认未收到才补发一次。开空助手选可空载的 CLI。
- **测试**：用仓库约定的命令。写入缓存或产物需要额外权限时依用户授权处理。

## 异常处理

- **消息不明**：超时、回执缺失时检查原地址、屏幕和 turn，再决定是否重试。唤醒或退出状态只说明状态变化。若孩子已完成而回传失败，可读原终端或约定文件取得结果，并向用户说明来源。
- **布局未定**：pending 后用 herdr-app ls 核对 Space、Tab、子 Pane。方向有疑问时从父 Pane 执行 pane.go:right 或 pane.go:down，核对 focused_pane 后还原焦点；复杂布局以实际画面为准。同 Tab 调位可用 pane.swap。
