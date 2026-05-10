# 18.3 声控红绿 LED 灯

## 实验目标

默认使用声音传感器控制红绿 LED 灯；如果没有声音传感器，也可以改用光敏传感器：

- 声控模式：没有检测到声音时，红灯亮、绿灯灭；检测到声音后，绿灯亮、红灯灭。
- 光控模式：光线不足时，红灯亮、绿灯灭；检测到光照后，绿灯亮、红灯灭。
- 在命令行状态页或图形窗口中显示当前 LED 状态。

## 硬件准备

- 树莓派人工智能开发系统
- 声音传感器模块，或光敏传感器模块
- 红绿 LED 灯模块
- `S02` 或 `S07` 专用连接线
- `S12` 专用连接线

## 接线方式

| 模块 | 接口 |
| --- | --- |
| 声音传感器 | `S02` |
| 光敏传感器 | `S07` |
| 红绿 LED 灯 | `S12` |

程序沿用原课程脚本的 BCM 编号：

| 模块 | BCM GPIO |
| --- | --- |
| 声音传感器 `S02` | `GPIO4` |
| 光敏传感器 `S07` | `GPIO26` |
| 红灯 `S12` | `GPIO18` |
| 绿灯 `S12` | `GPIO23` |

实际接线时以 `S02` / `S07` / `S12` 接口为准。

## 运行方法

先 SSH 到树莓派，再进入本实验目录：

```bash
cd ~/raspberry-pi-course/实验代码/18-综合实验/18.3-声控红绿LED灯
python3 main.py
```

如果改用光敏传感器：

```bash
python3 main.py --sensor light
```

如果树莓派有桌面环境，可以打开图形窗口：

```bash
python3 main.py --mode gui
python3 main.py --sensor light --mode gui
```

推荐使用 PyQt 实验界面：

```bash
python3 main.py --sensor light --sensor-pin 4 --mode qt
```

如果接了显示器并用于课堂展示，可以全屏运行：

```bash
python3 main.py --sensor light --sensor-pin 4 --mode qt --fullscreen
```

如果希望 LED 变化更接近 GPIO 原始响应速度，可以降低保持时间和轮询间隔：

```bash
python3 main.py --sensor light --sensor-pin 4 --mode qt --fullscreen --hold 0.05 --poll 0.02
```

如果现场发现红绿灯状态相反，说明传感器触发电平与默认值相反，改用：

```bash
python3 main.py --active-level low
python3 main.py --sensor light --active-level low
```

在非树莓派电脑上预览状态变化，可使用模拟模式：

```bash
python3 main.py --simulate
python3 main.py --simulate --mode gui
python3 main.py --simulate --sensor light
```

## 实验步骤

1. 关闭树莓派电源，按表格完成传感器和 `S12` 红绿 LED 接线。
2. 声音传感器接 `S02` 时，开机运行 `python3 main.py`。
3. 光敏传感器接 `S07` 时，开机运行 `python3 main.py --sensor light`。
4. 声控模式下，在声音传感器附近拍手或说话，观察状态变化。
5. 光控模式下，用手遮住或用光照射光敏传感器，观察状态变化。
6. 按 `Ctrl+C` 结束实验，程序会关闭 LED 并清理 GPIO。

## 验收标准

- 程序启动后没有报错。
- 未触发时红灯亮，绿灯灭。
- 声音或光照触发后绿灯亮，红灯灭。
- 页面或命令行能同步显示当前传感器状态。
- 退出程序后 LED 熄灭，GPIO 被释放。

## 常见问题

| 现象 | 处理 |
| --- | --- |
| 红绿灯状态相反 | 声控用 `python3 main.py --active-level low`；光控用 `python3 main.py --sensor light --active-level low` |
| 一直显示检测到声音 | 调低声音传感器灵敏度，或远离持续噪声源 |
| 一直显示等待声音 | 调高声音传感器灵敏度，确认 `S02` 接线牢固 |
| 光敏没有变化 | 确认光敏传感器接 `S07`，并尝试遮挡/强光照射 |
| 提示没有 `RPi.GPIO` | 请在树莓派上运行；桌面预览用 `--simulate` |
| 图形窗口打不开 | SSH 环境下使用默认命令行模式 |

## 开机自动显示

当前树莓派实测接法是光敏传感器接 `S02/GPIO4`，红绿 LED 接 `S12`。

传统桌面环境可把本目录的 `light-led-experiment.desktop` 放入：

```bash
~/.config/autostart/
```

Raspberry Pi OS labwc 桌面可把本目录的 `labwc-autostart` 放到：

```bash
~/.config/labwc/autostart
```

桌面登录后会自动执行：

```bash
./start_light_led_experiment.sh
```

## 参考

- 参考旧脚本：`各类传感器python程序备份/各类传感器python程序备份/S2-声音传感器控制led.py`
- 光敏参考旧脚本：`各类传感器python程序备份/各类传感器python程序备份/S7-光敏传感器-.py`
- 复核接线：声音传感器接 `S02`，红绿 LED 灯接 `S12`
- 光敏接线：光敏传感器接 `S07`，红绿 LED 灯接 `S12`
