---
title: Mobile interface overview
keywords: mobile, phone, app, tablet, android, ios, iphone, ipad, mobile interface, mobile ui, tabs, menu, where is, status, footer
sources: vesc_tool mobile/main.qml, mobile/StartPage.qml, mobile/BottomMenu.qml, mainwindow.cpp on_actionLaunchMobileTool_triggered
---

# Mobile Interface

VESC Tool on phones and tablets has its own interface. It connects over Bluetooth, and it can change the settings, show live data, record rides and update the firmware.

![The start page while it is connected, with the tabs at the top and the status at the bottom](img/start.png)

| Page here | What it is about |
|---|---|
| [Connecting](connecting.md) | Bluetooth and Wi-Fi, and what happens when the connection is lost |
| [CAN devices](can-devices.md) | Going to another device on the CAN-bus |
| [Settings](settings.md) | Changing the settings of the controller, profiles, backups and the settings of the app |
| [Live data](live-data.md) | Gauges, dashboard, statistics, trend and BMS |
| [Recording logs](logging.md) | Recording a ride with the phone |
| [LogView](log-viewer.md) | Looking at a ride with map, graphs, statistics and faults |

The setup wizards and the page **LispBM** are not described yet, as they are being worked on.

## Finding your way

**The tabs at the top** are the pages. Tap one, or swipe left and right. The button with the four squares at the end shows **All pages** at once.

![All pages, opened with the button at the top right](img/all-pages.png)

| Tab | What it has |
|---|---|
| Start | The connected device, the wizards, tools and logging |
| RT Data | [Live data](live-data.md) |
| BMS | Cells and temperatures of the battery. It only shows when a BMS sends them. |
| Profiles | [Limits](settings.md#profiles) that you switch between |
| Motor Cfg, App Cfg | The [settings](settings.md) of the motor controller |
| LogView | [Recorded rides](log-viewer.md) |
| Terminal | Commands, such as **faults** for the latest faults |

Other devices and some packages add a tab with their own name for their settings, or a page with their own user interface next to **Start**.

A dot on a tab means that it has changes that are not written yet.

**At the bottom** are, from left to right:

- **The gear**: the menu, with the connection, messages and the settings of the app
- **The status**: the connected device, its voltage and temperature, and faults. Tap it for details and to disconnect. When nothing is connected, it opens the list of devices.
- **CAN**: the [other devices on the CAN-bus](can-devices.md)

## Trying it without a controller

Tap the three dots in the list of devices and choose **Connect Virtual VESC**. It is a simulated motor controller with live data, settings and other devices on its CAN-bus, so you can try everything without risk.

The mobile interface can also run on a computer. Choose **File > Restart + Launch Mobile Tool** in VESC Tool. It is the normal desktop interface again the next time you start it.
