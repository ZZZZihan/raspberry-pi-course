#!/usr/bin/env python3
# -*- coding: utf-8 -*-

from __future__ import annotations

import argparse
import time
from dataclasses import dataclass


DEFAULT_ADDRESS = 0x48
CHANNEL_COMMAND_BASE = 0x40


def load_smbus_module():
    errors = []
    for module_name in ("smbus", "smbus2"):
        try:
            return __import__(module_name)
        except ModuleNotFoundError as exc:
            errors.append("%s: %s" % (module_name, exc))
    raise RuntimeError(
        "未找到 smbus / smbus2 模块。请先在树莓派上安装 I2C Python 库。\n"
        + "\n".join(errors)
    )


def parse_bus(value):
    if value == "auto":
        return value
    bus_id = int(value)
    if bus_id < 0:
        raise argparse.ArgumentTypeError("I2C 总线编号不能小于 0")
    return bus_id


def parse_address(value):
    return int(value, 0)


def parse_args():
    parser = argparse.ArgumentParser(description="17.3 土壤湿度传感器实验")
    parser.add_argument(
        "--bus",
        default="auto",
        type=parse_bus,
        help="I2C 总线编号，默认 auto 自动探测；常见值为 1 或 2",
    )
    parser.add_argument(
        "--address",
        default=hex(DEFAULT_ADDRESS),
        type=parse_address,
        help="PCF8591 I2C 地址，默认 0x48",
    )
    parser.add_argument(
        "--channels",
        type=int,
        nargs="+",
        default=[1, 2],
        help="要读取的模拟通道，17.3 默认读取 A1 和 A2",
    )
    parser.add_argument("--samples", type=int, default=5, help="每次输出前的采样次数")
    parser.add_argument("--interval", type=float, default=0.5, help="输出间隔秒数")
    parser.add_argument(
        "--count",
        type=int,
        default=0,
        help="输出次数，0 表示持续运行直到 Ctrl+C",
    )
    return parser.parse_args()


def candidate_buses(requested_bus):
    if requested_bus != "auto":
        return [requested_bus]
    return [2, 1, 0, 3]


def channel_command(channel):
    if channel < 0 or channel > 3:
        raise ValueError("PCF8591 通道范围只能是 0-3")
    return CHANNEL_COMMAND_BASE | channel


def read_raw(bus, address, channel):
    command = channel_command(channel)
    # 第一次读取会带出上一轮转换的缓存值，先丢弃再读一次。
    bus.read_byte_data(address, command)
    return bus.read_byte_data(address, command)


def detect_device(smbus_module, requested_bus, address, channels):
    checked = []
    last_error = None

    for bus_id in candidate_buses(requested_bus):
        try:
            bus = smbus_module.SMBus(bus_id)
        except Exception as exc:
            checked.append("bus %s 打不开: %s" % (bus_id, exc))
            last_error = exc
            continue

        try:
            read_raw(bus, address, channels[0])
            return bus_id, bus
        except Exception as exc:
            checked.append("bus %s 读地址 0x%02X 失败: %s" % (bus_id, address, exc))
            last_error = exc
            try:
                bus.close()
            except Exception:
                pass

    details = "\n".join(checked) if checked else "没有可检查的 I2C 总线。"
    raise RuntimeError(
        "未找到可用的 PCF8591 设备。\n"
        "请确认：\n"
        "1. PCF8591 已接开发系统 S01；\n"
        "2. 土壤湿度传感器接在 PCF8591 的 A1/A2；\n"
        "3. SDA/SCL、3V3、GND 接线正确；\n"
        "4. 树莓派已启用 I2C。\n"
        "探测详情：\n%s" % details
    ) from last_error


@dataclass
class ChannelSample:
    channel: int
    raw: int

    @property
    def percent(self):
        return self.raw / 255.0 * 100.0

    @property
    def level(self):
        if self.percent < 30:
            return "偏干"
        if self.percent < 60:
            return "适中"
        return "偏湿"


def sample_channel(bus, address, channel, samples):
    values = [read_raw(bus, address, channel) for _ in range(samples)]
    average_raw = round(sum(values) / len(values))
    return ChannelSample(channel=channel, raw=average_raw)


def main():
    args = parse_args()
    smbus_module = load_smbus_module()
    bus_id, bus = detect_device(smbus_module, args.bus, args.address, args.channels)

    print("17.3 土壤湿度传感器实验启动")
    print("PCF8591 地址: 0x%02X" % args.address)
    print("I2C 总线: %s" % bus_id)
    print("读取通道: %s" % ", ".join("A%d" % channel for channel in args.channels))
    print("按 Ctrl+C 停止实验")

    iteration = 0
    try:
        while True:
            iteration += 1
            print("-" * 36)
            print("第 %d 次采样" % iteration)
            for channel in args.channels:
                result = sample_channel(bus, args.address, channel, args.samples)
                print(
                    "A%d 原始值=%3d  湿度=%6.2f%%  状态=%s"
                    % (result.channel, result.raw, result.percent, result.level)
                )
            if args.count and iteration >= args.count:
                break
            time.sleep(args.interval)
    except KeyboardInterrupt:
        pass
    finally:
        try:
            bus.close()
        except Exception:
            pass


if __name__ == "__main__":
    main()
