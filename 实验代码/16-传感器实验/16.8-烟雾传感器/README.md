# 16.8 烟雾传感器

- 要求：有可视化页面，`PyQt` / `PySide` 更优，不强求。
- 当前维护脚本：
  - `smoke_probe_cli.py`：先用于确认实际接入 GPIO。
  - `smoke_cli.py`：确认 GPIO 后用于正式实验。
- 参考旧脚本：
  - `各类传感器python程序备份/各类传感器python程序备份/S11-烟雾传感器-24-MQ-2-sensor-new.py`
  - `各类传感器python程序备份/各类传感器python程序备份/S3-烟雾传感器-27-MQ-2-sensor.py`
- 目标：读取烟雾传感器状态，并在页面中显示正常 / 报警。

## 当前待验证点

当前实物说明：烟雾传感器插在扩展板 `S02`。

`S02` 接口可用的两根信号线：

- `IO7`：BCM `GPIO4`，物理针脚 `7`
- `IO0`：BCM `GPIO17`，物理针脚 `11`

课程资料里存在冲突：图片显示烟雾模块插在 `S03`，但正文给的脚本是 `S11-烟雾传感器-24-MQ-2-sensor-new.py`，代码里使用 `CHANNEL = 24`。当前不按这个冲突资料走，先按实物 `S02` 验证。

已用候选通道监视脚本确认实际响应通道：

- `GPIO4`：S02 的 `IO7`，作为烟雾 DQ/DO 信号，已观察到 `0 -> 1 -> 0` 变化。
- `GPIO17`：S02 的 `IO0`，本次观察一直为 `0`，不作为当前实验信号。

## 启动候选通道监视

先 SSH 到树莓派：

```bash
ssh pi-raspi-course
```

进入实验目录：

```bash
cd '/home/pi/raspi-course/实验代码/16-传感器实验/16.8-烟雾传感器'
```

启动监视脚本：

```bash
python3 smoke_probe_cli.py
```

输出示例：

```text
烟雾传感器监视启动，BCM 通道：4, 17
GPIO4=0 | GPIO17=0
GPIO4=1 | GPIO17=0
```

靠近烟雾或按模块测试时，观察哪一路从 `0` 变 `1` 或从 `1` 变 `0`。

## 正式启动

本次实测：`GPIO4` 会随烟雾模块状态变化，`GPIO17` 不变。当前正式实验使用 `GPIO4`。

优先使用 `GPIO4` 启动正式实验：

```bash
python3 smoke_cli.py --channel 4
```

如果后续确认模块 D0 实际接在 `GPIO17`：

```bash
python3 smoke_cli.py --channel 17
```

如果换了模块，且模块是高电平报警：

```bash
python3 smoke_cli.py --channel 4 --active-high
```

停止实验：

```text
Ctrl+C
```

## 2026-04-13 S02 试运行记录

- 已启动 `smoke_probe_cli.py --channels 4,17`。
- 下拉模式下：`GPIO4=0 | GPIO17=0`，未观察到触发变化。
- 上拉模式下：`GPIO4=1 | GPIO17=1`，未观察到触发变化。
- 再次试运行时观察到触发：`GPIO4=1 | GPIO17=1` 变为 `GPIO4=0 | GPIO17=0` 并保持低电平。
- 2026-04-13 再次试运行：观察到 `GPIO4=0 | GPIO17=0` 变为 `GPIO4=1 | GPIO17=0`，随后 `GPIO4` 又回到 `0`；`GPIO17` 始终未变化。
- 当前记录为：S02 烟雾实验已确认使用 `GPIO4` 读取状态。
