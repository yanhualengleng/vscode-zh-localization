# VS Code 简体中文界面补译

适用于 Windows 上构建提交为 `661626d0e72f97806550790a98fb87116c9db825` 的 VS Code。补丁替换官方简体中文缓存中的 13,449 条资源，包括内置智能体相关文案；不改第三方扩展名称、简介或其自带界面。不保证界面中不存在未被语言缓存覆盖的英文。

## 使用与还原

1. 安装官方简体中文语言包，将显示语言切换为简体中文，重启一次生成缓存，然后保存工作并关闭全部 VS Code 窗口。
2. 在 `%APPDATA%\Code\clp` 下定位当前简体中文语言包对应的 `nls.messages.json`；在 VS Code 安装目录中找到当前构建的 `resources\app\product.json`。脚本会核对构建与原始缓存 SHA-256，不匹配时不要强行套用。
3. 使用 Python 3.8 或更新版本运行以下命令，将示例路径换成实际路径。需要还原时，将 `apply` 换成 `restore` 并再次运行。

```powershell
python patch.py apply --cache "C:\path\to\nls.messages.json" --product "C:\path\to\product.json"
```

通过 VS Code 命令面板的“配置显示语言”（`Configure Display Language`）可在 `zh-cn` 与 `en` 间切换，按提示重启。补丁只改简体中文缓存，切换到英文不需要还原。更新 VS Code 或语言包可能重建缓存；本补丁只支持上述构建和原始缓存。
