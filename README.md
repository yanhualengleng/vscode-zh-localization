# VS Code 简体中文界面补译

适用于 Windows 上构建提交为 `661626d0e72f97806550790a98fb87116c9db825` 的 VS Code 和匹配的官方简体中文语言包。补译 13,449 条资源（含内置智能体界面），不修改第三方扩展名称、简介或自带界面。

## 单脚本安装

[下载 Install-VSCode-Chinese.ps1](https://raw.githubusercontent.com/yanhualengleng/vscode-zh-localization/main/Install-VSCode-Chinese.ps1)，保存工作并退出全部 VS Code 窗口，在脚本所在目录运行：

```powershell
powershell.exe -NoProfile -File .\Install-VSCode-Chinese.ps1
```

脚本已内置补丁，无需 Python、管理员权限或下载其他仓库文件。尚未生成中文缓存时，脚本会尝试安装匹配的官方语言包并打开 VS Code；等待窗口打开后正常退出，再回到同一次脚本运行按 Enter。这个分支需要联网。非默认安装可加 `-CodePath "D:\Apps\VS Code\Code.exe"`。如果 Windows 阻止运行下载的脚本，请先审阅脚本内容，再对该文件执行 `Unblock-File -LiteralPath .\Install-VSCode-Chinese.ps1`；不必改系统执行策略。

安装会备份原始缓存并以中文打开 VS Code。关闭 VS Code 后，在安装命令末尾加 `-Action English` 或 `-Action Chinese` 可用指定语言启动本次会话；加 `-Action Restore` 可还原官方中文缓存。要永久设定默认语言，可用命令面板的“配置显示语言”（`Configure Display Language`）。

脚本拒绝不匹配的构建和缓存。VS Code 或语言包更新后可能需要新版补丁。`patch.py` 保留供手动指定缓存，`patch.zh-cn.json` 是可审阅的翻译差量。
