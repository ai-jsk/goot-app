# 打包说明

## 方法1：使用 spec 文件打包（推荐）
```bash
pyinstaller CountdownWidget.spec
```

## 方法2：使用命令行直接打包
```bash
pyinstaller --name=CountdownWidget --onefile --noconsole --icon=ui/icon.png --add-data "ui/styles.qss;ui" --add-data "ui/icon.png;ui" --add-data "data/events.json;data" main.py
```

## 打包后的文件位置
- 可执行文件：`dist/CountdownWidget.exe`

## 使用说明
1. 双击 `CountdownWidget.exe` 运行
2. 首次运行会在程序目录下创建 `data` 文件夹
3. 可以编辑 `data/events.json` 添加事件
4. 可以编辑 `data/config.json` 修改配置

## 注意事项
- 打包后的 exe 文件较大（约 50-100MB），这是正常的
- 如果需要修改事件或配置，需要在 exe 同级目录下的 data 文件夹中修改
- 建议将 exe 放在固定位置，避免频繁移动
