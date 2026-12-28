---
title: Settings on mobile
keywords: settings, where are the settings, motor cfg, app cfg, change setting, write, read, save, backup, restore, undo, default, search setting, profiles, speed limit, eco mode, imperial, mph, miles, dark mode, light mode, language, multi settings, xml, temperature limit, current limit
sources: vesc_tool mobile/ConfigPageMotor.qml, mobile/ConfigPageApp.qml, mobile/ConfigPageCustom.qml, mobile/ParamEditFrame.qml, mobile/ParamSearch.qml, mobile/WriteButton.qml, mobile/Profiles.qml, mobile/ProfileEditor.qml, mobile/MultiSettings.qml, mobile/Settings.qml, mobile/CachedFiles.qml
---

# Settings

| What you want to change | Where it is |
|---|---|
| Motor: currents, voltages, temperatures, sensors, gear ratio | Tab **Motor Cfg** |
| Input: throttle, remote, brake lever, Bluetooth module, CAN ID | Tab **App Cfg** |
| A VESC Express, a BMS, or a package with settings | The tab with its name |
| Less speed or power for a while | Tab **Profiles** |
| Units, dark mode, connecting | The gear at the bottom left, then **Settings** |

**Motor Cfg** and **App Cfg** are there when a motor controller is connected. They have the same settings, with the same names, as **Motor Settings** and **App Settings** on the desktop.

## Changing a setting

![Motor Cfg with a changed setting](img/settings.png)

1. Choose the group at the top, such as **General**, and the tab below it, such as **Current**. Or tap the magnifying glass and search for the name.
2. Tap the setting. It opens, and shows the range, the current value and the default. **Help** explains it.
3. Change the value. It is marked, and the line below the name shows what it was.
4. Tap **Write**. A list shows all changes. Tap **Write** again to send them to the controller.

Nothing changes in the controller before that. If something is wrong afterwards, tap **Undo** in the message that it was written.

A dot on the tab, and a number on **Write**, mean that there are changes that are not written. The app reminds you when you leave the page or disconnect.

**Read** gets the settings from the controller again and forgets your changes. The three dots next to it have more, such as **Read Default Settings**, and **Save XML** and **Load XML** for keeping the settings in a file.

## Backup

**Backup Configs** on the page **Start** saves the settings of all motor controllers on the CAN-bus in the app. **Restore Configs** writes them back. Each controller gets its own settings, as the app knows them by their serial number.

Do this before a firmware update, as the update clears the settings. The page **Update Firmware** also has a button for it.

## Several motor controllers

**Multi Settings** on the page **Start** writes current limits, FOC settings and the battery settings to all motor controllers on the CAN-bus at once.

## Profiles

A profile limits speed, current and power, for example for a beginner or for a wet day. It can't give more than what is set in **Motor Cfg**.

1. Tap **Add Profile** on the page **Profiles**, choose the limits and save it.
2. Tap **Apply** to use it until the controller is turned off. Tap **Use permanently** in the message after that to keep it.

With several motor controllers on the CAN-bus, all of them get the profile.

## Settings of the app

Tap the gear at the bottom left and then **Settings**. They are saved on the phone, and not in the controller.

| Setting | What it does |
|---|---|
| Use Imperial Units | Miles and mph instead of km and km/h |
| Use Negative Speed | Shows a minus when driving backwards |
| Use Dark Mode | Dark or light colors, after the next start |
| Wrap parameter tabs | Shows all tabs of a group of settings at once, on several rows |
| Keep Screen On, Allow Screen Rotation | Only on Android |
| Reconnect CAN on connect | Selects the same [CAN device](can-devices.md) as last time |
| Scan CAN on connect | Looks for CAN devices each time you connect |
| Faster Bluetooth connection | Only on Android. Uses more battery. |
| Reconnect window | How long the app waits for a [lost Bluetooth connection](connecting.md#when-the-connection-is-lost) |
| Ride display on connect | Speed, battery and trip on the lock screen |
| Load QML UI on Connect | Shows the user interface that a package on the controller has. The two settings below it are whether to ask first, and whether to go to it. |
| Show firmware update message | Tells you when there is newer firmware |

**Cached Files** at the end shows how much space downloaded firmware, packages and maps use, and can remove them.

## Problems

- **Motor Cfg is missing**: no motor controller is connected, or another type of device is selected. Select the motor controller under [CAN Devices](can-devices.md).
- **A change has no effect**: it was not written. Look for the dot on the tab.
