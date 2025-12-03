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
5. 左键拖动窗口可以调整位置
6. 右键点击窗口可以打开上下文菜单：
   - **Show Tools**：
     - Refresh：刷新事件列表
     - Add Event：添加新事件
     - Hide：隐藏窗口
   - **Always on Top**：设置窗口是否总是置顶
   - **Quit**：退出程序
7. 点击系统托盘图标可以显示/隐藏窗口，右键可以选择显示或退出

## 功能说明
1. **事件显示**：显示即将到来的事件及其剩余天数
2. **颜色编码**：根据剩余天数自动显示不同颜色
   - 绿色：剩余天数 > 30 天
   - 黄色：7 天 < 剩余天数 ≤ 30 天
   - 红色：剩余天数 ≤ 7 天
3. **自动翻页**：当事件数量超过每页显示条目数时，会自动翻页
4. **系统托盘**：程序最小化时会显示在系统托盘中，不会关闭
5. **配置保存**：窗口位置、总是置顶状态等配置会自动保存

## 配置文件说明
### events.json
```json
[
    {
        "name": "事件名称",
        "date": "YYYY-MM-DD"
    }
]
```

### config.json
```json
{
    "window_position": {"x": 100, "y": 100},
    "always_on_top": true,
    "items_per_page": 3,
    "flip_interval": 10
}
```
- `window_position`：窗口位置
- `always_on_top`：是否总是置顶
- `items_per_page`：每页显示的事件数量
- `flip_interval`：自动翻页间隔（秒）

## 注意事项
- 打包后的 exe 文件较大（约 50-100MB），这是正常的
- 如果需要修改事件或配置，需要在 exe 同级目录下的 data 文件夹中修改
- 建议将 exe 放在固定位置，避免频繁移动
- 程序运行时会在后台运行，退出程序需要右键点击窗口或系统托盘选择"Quit"
