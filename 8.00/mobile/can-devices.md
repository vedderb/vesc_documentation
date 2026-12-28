---
title: CAN devices on mobile
keywords: can, can bus, can devices, can forward, second motor, dual motor, slave, other controller, switch controller, bms, express, scan, local, mobile, phone
sources: vesc_tool mobile/CanScreen.qml, mobile/main.qml, mobile/Settings.qml, mobile/MultiSettings.qml
---

# CAN devices

One connection is enough for all devices on the CAN-bus: other motor controllers, a BMS, a VESC Express or a display.

![The list of CAN devices, where one is selected](img/can-devices.png)

1. Tap **CAN** at the bottom right.
2. The list opens and scans when it is empty. Tap **Scan** at the bottom to scan again.
3. Tap a device.

All pages are now about that device: its settings, live data, terminal and firmware. The status at the bottom shows which one it is, such as CAN 41. Tap the device with **LOCAL** to go back to the one that the phone is connected to.

The number after **ID** is the CAN ID of the device. Every device on the bus needs an ID of its own.

## Several motors

With two or more motor controllers on the bus, the **Dashboard** in [RT Data](live-data.md) shows all of them together. The gauges only show the selected one.

**Multi Settings** on the page **Start** writes the most common settings to all motor controllers at once.

## When the phone is connected to a VESC Express or a BMS

The page **Start** and the profiles then use the first motor controller on the bus. For **Motor Cfg** and **App Cfg**, select the motor controller in the list.

## Automatically

These are in [the settings of the app](settings.md#settings-of-the-app):

- **Scan CAN on connect** scans each time you connect.
- **Reconnect CAN on connect** also selects the device that you had selected last time.

## Problems

- **A device is missing**: check that it has power and that CAN-H and CAN-L are connected to it. See [CAN troubleshooting](../can/troubleshooting.md).
- **Only one of two controllers shows**: they may have the same ID. Connect to one of them on its own and change **VESC ID** in **App Cfg**.
