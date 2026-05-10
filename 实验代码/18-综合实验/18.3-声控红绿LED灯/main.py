#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse
import sys
import time
from dataclasses import dataclass


SOUND_SENSOR_PIN = 4
LIGHT_SENSOR_PIN = 26
RED_LED_PIN = 18
GREEN_LED_PIN = 23

SENSOR_CONFIGS = {
    "sound": {
        "pin": SOUND_SENSOR_PIN,
        "pull": "up",
        "active_level": "high",
        "title": "声控红绿 LED 灯",
        "active_text": "检测到声音",
        "inactive_text": "等待声音",
    },
    "light": {
        "pin": LIGHT_SENSOR_PIN,
        "pull": "down",
        "active_level": "high",
        "title": "光控红绿 LED 灯",
        "active_text": "检测到光照",
        "inactive_text": "光线不足",
    },
}


@dataclass
class LedState:
    raw_value: int
    sensor_active: bool
    red_on: bool
    green_on: bool


class MockGPIO:
    BCM = "BCM"
    IN = "IN"
    OUT = "OUT"
    PUD_UP = "PUD_UP"
    PUD_DOWN = "PUD_DOWN"
    HIGH = 1
    LOW = 0

    def __init__(self):
        self.outputs = {}

    def setwarnings(self, _enabled):
        pass

    def setmode(self, _mode):
        pass

    def setup(self, pin, _mode, pull_up_down=None, initial=None):
        if initial is not None:
            self.outputs[pin] = initial

    def input(self, _pin):
        # Demo mode: one second of "sound" every four seconds.
        return self.HIGH if int(time.monotonic()) % 4 == 0 else self.LOW

    def output(self, pin, value):
        self.outputs[pin] = value

    def cleanup(self):
        self.outputs.clear()


class SensorLedController:
    def __init__(self, gpio, sensor_pin, pull_mode, active_level, hold_seconds):
        self.gpio = gpio
        self.sensor_pin = sensor_pin
        self.pull_mode = pull_mode
        self.active_level = active_level
        self.hold_seconds = hold_seconds
        self.last_active_at = 0.0
        self.cleaned_up = False

    def setup(self):
        self.gpio.setwarnings(False)
        self.gpio.setmode(self.gpio.BCM)
        if self.pull_mode == "up":
            pull_up_down = self.gpio.PUD_UP
        elif self.pull_mode == "down":
            pull_up_down = self.gpio.PUD_DOWN
        else:
            pull_up_down = None

        if pull_up_down is None:
            self.gpio.setup(self.sensor_pin, self.gpio.IN)
        else:
            self.gpio.setup(self.sensor_pin, self.gpio.IN, pull_up_down=pull_up_down)
        self.gpio.setup(RED_LED_PIN, self.gpio.OUT, initial=self.gpio.HIGH)
        self.gpio.setup(GREEN_LED_PIN, self.gpio.OUT, initial=self.gpio.LOW)

    def tick(self):
        raw_value = self.gpio.input(self.sensor_pin)
        now = time.monotonic()

        if raw_value == self.active_level:
            self.last_active_at = now

        sensor_active = (now - self.last_active_at) <= self.hold_seconds
        red_on = not sensor_active
        green_on = sensor_active

        self.gpio.output(RED_LED_PIN, self.gpio.HIGH if red_on else self.gpio.LOW)
        self.gpio.output(GREEN_LED_PIN, self.gpio.HIGH if green_on else self.gpio.LOW)

        return LedState(
            raw_value=raw_value,
            sensor_active=sensor_active,
            red_on=red_on,
            green_on=green_on,
        )

    def cleanup(self):
        if self.cleaned_up:
            return
        self.gpio.output(RED_LED_PIN, self.gpio.LOW)
        self.gpio.output(GREEN_LED_PIN, self.gpio.LOW)
        self.gpio.cleanup()
        self.cleaned_up = True


def load_gpio(simulate):
    if simulate:
        return MockGPIO()

    try:
        import RPi.GPIO as GPIO
    except ImportError as exc:
        raise RuntimeError(
            "当前环境未安装 RPi.GPIO。请在树莓派上运行，或加 --simulate 做桌面演示。"
        ) from exc

    return GPIO


def parse_args():
    parser = argparse.ArgumentParser(description="综合实验 18.3：声控红绿 LED 灯")
    parser.add_argument(
        "--sensor",
        choices=("sound", "light"),
        default="sound",
        help="传感器类型：sound 使用 S02/GPIO4，light 使用 S07/GPIO26",
    )
    parser.add_argument(
        "--sensor-pin",
        type=int,
        default=None,
        help="手动指定传感器 BCM GPIO；不填则按 --sensor 自动选择",
    )
    parser.add_argument(
        "--mode",
        choices=("cli", "gui", "qt"),
        default="cli",
        help="显示方式：cli 为命令行状态页，gui 为 Tkinter 窗口，qt 为 PyQt 界面",
    )
    parser.add_argument(
        "--fullscreen",
        action="store_true",
        help="图形界面全屏显示，适合树莓派开机展示",
    )
    parser.add_argument(
        "--active-level",
        choices=("high", "low"),
        default=None,
        help="传感器触发电平；不填则按 --sensor 自动选择",
    )
    parser.add_argument(
        "--pull",
        choices=("up", "down", "none"),
        default=None,
        help="输入引脚上下拉；不填则按 --sensor 自动选择",
    )
    parser.add_argument(
        "--hold",
        type=float,
        default=0.8,
        help="检测到声音后绿灯保持时间，单位秒",
    )
    parser.add_argument(
        "--poll",
        type=float,
        default=0.05,
        help="传感器轮询间隔，单位秒",
    )
    parser.add_argument(
        "--simulate",
        action="store_true",
        help="不访问 GPIO，使用模拟输入演示页面和状态变化",
    )
    return parser.parse_args()


def build_controller(args):
    gpio = load_gpio(args.simulate)
    config = SENSOR_CONFIGS[args.sensor]
    active_level_name = args.active_level or config["active_level"]
    pull_mode = args.pull or config["pull"]
    sensor_pin = args.sensor_pin if args.sensor_pin is not None else config["pin"]
    active_level = gpio.HIGH if active_level_name == "high" else gpio.LOW
    controller = SensorLedController(
        gpio,
        sensor_pin=sensor_pin,
        pull_mode=pull_mode,
        active_level=active_level,
        hold_seconds=args.hold,
    )
    controller.setup()
    return controller


def format_state(state, config):
    if state.sensor_active:
        return f"{config['active_text']} -> 绿灯亮，红灯灭"
    return f"{config['inactive_text']} -> 红灯亮，绿灯灭"


def run_cli(args):
    controller = build_controller(args)
    config = SENSOR_CONFIGS[args.sensor]
    sensor_pin = args.sensor_pin if args.sensor_pin is not None else config["pin"]
    print(f"综合实验 18.3：{config['title']}")
    print(f"传感器 BCM GPIO: {sensor_pin}")
    print("按 Ctrl+C 结束实验")

    try:
        while True:
            state = controller.tick()
            sys.stdout.write(
                f"\r传感器原始值: {state.raw_value} | {format_state(state, config)}      "
            )
            sys.stdout.flush()
            time.sleep(args.poll)
    except KeyboardInterrupt:
        print("\n实验结束，GPIO 已清理")
    finally:
        controller.cleanup()


def run_gui(args):
    try:
        import tkinter as tk
    except ImportError as exc:
        raise RuntimeError("当前 Python 环境没有 Tkinter，请改用 --mode cli。") from exc

    controller = build_controller(args)
    config = SENSOR_CONFIGS[args.sensor]

    try:
        root = tk.Tk()
    except tk.TclError as exc:
        controller.cleanup()
        raise RuntimeError("当前环境无法打开图形窗口，请改用 --mode cli。") from exc

    root.title(f"18.3 {config['title']}")
    root.geometry("420x260")
    root.resizable(False, False)

    title = tk.Label(root, text=config["title"], font=("Arial", 20, "bold"))
    title.pack(pady=(18, 8))

    status_text = tk.StringVar(value="正在读取传感器...")
    status = tk.Label(root, textvariable=status_text, font=("Arial", 14))
    status.pack(pady=(0, 12))

    canvas = tk.Canvas(root, width=360, height=110, highlightthickness=0)
    canvas.pack()
    red_circle = canvas.create_oval(70, 20, 150, 100, fill="#7f1d1d", outline="")
    green_circle = canvas.create_oval(210, 20, 290, 100, fill="#14532d", outline="")
    canvas.create_text(110, 106, text="红灯", anchor="n", font=("Arial", 12))
    canvas.create_text(250, 106, text="绿灯", anchor="n", font=("Arial", 12))

    raw_text = tk.StringVar(value="传感器原始值: -")
    raw_label = tk.Label(root, textvariable=raw_text, font=("Arial", 11))
    raw_label.pack(pady=(20, 0))

    def refresh():
        state = controller.tick()
        status_text.set(format_state(state, config))
        raw_text.set(f"传感器原始值: {state.raw_value}")
        canvas.itemconfig(red_circle, fill="#dc2626" if state.red_on else "#7f1d1d")
        canvas.itemconfig(green_circle, fill="#16a34a" if state.green_on else "#14532d")
        root.after(max(10, int(args.poll * 1000)), refresh)

    def close():
        controller.cleanup()
        root.destroy()

    root.protocol("WM_DELETE_WINDOW", close)
    refresh()
    root.mainloop()


class QtExperimentWindow:
    def __init__(self, qt_modules, controller, args, config):
        self.QtCore, self.QtGui, self.QtWidgets = qt_modules
        self.controller = controller
        self.args = args
        self.config = config
        self.sensor_pin = args.sensor_pin if args.sensor_pin is not None else config["pin"]

        self.window = self.QtWidgets.QWidget()
        self.window.setWindowTitle(f"18.3 {config['title']}")
        self.window.setMinimumSize(900, 540)
        self.window.setStyleSheet(
            """
            QWidget {
                background: #101820;
                color: #f8fafc;
                font-family: "Noto Sans CJK SC", "Microsoft YaHei", Arial;
            }
            QLabel#title {
                font-size: 38px;
                font-weight: 700;
            }
            QLabel#status {
                font-size: 30px;
                font-weight: 700;
                padding: 18px 26px;
                border-radius: 8px;
                background: #17212b;
            }
            QLabel#meta {
                font-size: 18px;
                color: #cbd5e1;
            }
            QLabel#raw {
                font-size: 24px;
                color: #e2e8f0;
            }
            QLabel#ledLabel {
                font-size: 22px;
                font-weight: 700;
            }
            QFrame#led {
                border-radius: 70px;
                border: 4px solid #334155;
                min-width: 140px;
                max-width: 140px;
                min-height: 140px;
                max-height: 140px;
            }
            QPushButton {
                background: #263442;
                color: #f8fafc;
                border: 1px solid #475569;
                border-radius: 6px;
                font-size: 18px;
                padding: 10px 18px;
            }
            QPushButton:hover {
                background: #334155;
            }
            """
        )

        layout = self.QtWidgets.QVBoxLayout(self.window)
        layout.setContentsMargins(48, 36, 48, 32)
        layout.setSpacing(24)

        header = self.QtWidgets.QHBoxLayout()
        title = self.QtWidgets.QLabel(config["title"])
        title.setObjectName("title")
        header.addWidget(title)
        header.addStretch(1)

        close_button = self.QtWidgets.QPushButton("退出")
        close_button.clicked.connect(self.window.close)
        header.addWidget(close_button)
        layout.addLayout(header)

        self.status_label = self.QtWidgets.QLabel("正在读取传感器...")
        self.status_label.setObjectName("status")
        self.status_label.setAlignment(self.QtCore.Qt.AlignCenter)
        layout.addWidget(self.status_label)

        leds = self.QtWidgets.QHBoxLayout()
        leds.setSpacing(80)
        leds.addStretch(1)
        self.red_led = self._build_led_panel("红灯", "#7f1d1d")
        self.green_led = self._build_led_panel("绿灯", "#14532d")
        leds.addLayout(self.red_led["layout"])
        leds.addLayout(self.green_led["layout"])
        leds.addStretch(1)
        layout.addLayout(leds)

        self.raw_label = self.QtWidgets.QLabel("传感器原始值: -")
        self.raw_label.setObjectName("raw")
        self.raw_label.setAlignment(self.QtCore.Qt.AlignCenter)
        layout.addWidget(self.raw_label)

        meta = self.QtWidgets.QLabel(
            f"传感器 GPIO{self.sensor_pin} | 红灯 GPIO{RED_LED_PIN} | 绿灯 GPIO{GREEN_LED_PIN}"
        )
        meta.setObjectName("meta")
        meta.setAlignment(self.QtCore.Qt.AlignCenter)
        layout.addWidget(meta)

        self.exit_shortcut = self.QtWidgets.QShortcut(
            self.QtGui.QKeySequence("Esc"), self.window
        )
        self.exit_shortcut.activated.connect(self.window.close)

        self.timer = self.QtCore.QTimer(self.window)
        self.timer.timeout.connect(self.refresh)
        self.timer.start(max(10, int(args.poll * 1000)))

    def _build_led_panel(self, label, color):
        layout = self.QtWidgets.QVBoxLayout()
        layout.setSpacing(14)
        frame = self.QtWidgets.QFrame()
        frame.setObjectName("led")
        frame.setStyleSheet(f"QFrame#led {{ background: {color}; }}")
        text = self.QtWidgets.QLabel(label)
        text.setObjectName("ledLabel")
        text.setAlignment(self.QtCore.Qt.AlignCenter)
        layout.addWidget(frame, alignment=self.QtCore.Qt.AlignCenter)
        layout.addWidget(text)
        return {"layout": layout, "frame": frame}

    def show(self):
        if self.args.fullscreen:
            self.window.showFullScreen()
        else:
            self.window.show()

    def refresh(self):
        state = self.controller.tick()
        self.status_label.setText(format_state(state, self.config))
        self.raw_label.setText(f"传感器原始值: {state.raw_value}")
        self.red_led["frame"].setStyleSheet(
            "QFrame#led { background: %s; }" % ("#ef4444" if state.red_on else "#7f1d1d")
        )
        self.green_led["frame"].setStyleSheet(
            "QFrame#led { background: %s; }" % ("#22c55e" if state.green_on else "#14532d")
        )

def run_qt(args):
    try:
        from PyQt5 import QtCore, QtGui, QtWidgets
    except ImportError as exc:
        raise RuntimeError("当前 Python 环境没有 PyQt5，请先安装 python3-pyqt5。") from exc

    controller = build_controller(args)
    config = SENSOR_CONFIGS[args.sensor]

    app = QtWidgets.QApplication(sys.argv[:1])
    window = QtExperimentWindow((QtCore, QtGui, QtWidgets), controller, args, config)
    app.aboutToQuit.connect(controller.cleanup)
    window.show()
    app.exec_()


def main():
    args = parse_args()
    if args.mode == "qt":
        run_qt(args)
    elif args.mode == "gui":
        run_gui(args)
    else:
        run_cli(args)


if __name__ == "__main__":
    try:
        main()
    except RuntimeError as error:
        sys.exit(f"错误：{error}")
