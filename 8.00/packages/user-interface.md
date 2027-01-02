---
title: User interface of a package
keywords: qml, qml ui, package ui, app ui, user interface, main.qml, several files, multiple files, multi-file, directory, folder, bundle, qml bundle, images in qml, widgets, Vedder.vesc.widgets, VescIf, Utility, tabTitle, tabBarItem, swipeViewItem, fullscreen, loadQml, loadQmlVesc, qrc:/mobile, unsupported import, size limit, cache, cached, checksum, crc, old version shown, clear cache, device_ui, hw_cache
sources: vesc_tool qmlbundle.cpp pack unpack checkImports isValidPath, qmlbundle.h, deviceuicache.cpp extract uisToKeep removeOldUis, vescinterface.cpp fwVersionReceived hwConfCrc cachedFileDescription, main.cpp loadQml loadQmlVesc, codeloader.cpp qmlCheckSize readPackageQml, pages/pagescripting.cpp openDeviceQml, mobile/main.qml updateHwAppUi
---

# User interface of a package

A [package](README.md) can have an interface in QML. VESC Tool reads it from the device when it connects and shows it as a tab, both on computers and on phones. It can be made in two ways:

| | A folder | A single file |
|---|---|---|
| Files | `main.qml`, and any other QML files, scripts, pictures and folders | One QML file |
| Can use | What it imports: A strictly defined interface, allowing better compatibility guarantees | What it imports, and also names from inside of VESC Tool, which are different on computers and phones |
| Needs | VESC Tool 8.00 on all computers and phones that connect to the device | Also works with older versions |

Use a folder for new packages that only need to work with VESC Tool 8.00 and later. Packages with a single file work as before and do not have to be changed.

## Making one from a folder

```
my_package/
    pkgdesc.qml
    main.lisp
    ui/
        main.qml
        Speed.qml
        format.js
        images/logo.svg
```

`main.qml` is what is shown. The other files next to it can be used without an import, and those in folders are imported by their path:

```qml
import QtQuick
import QtQuick.Controls
import QtQuick.Layouts
import Vedder.vesc.vescinterface 1.0
import Vedder.vesc.utility 1.0
import Vedder.vesc.commands 1.0
import Vedder.vesc.widgets 1.0
import "format.js" as Format

Item {
    property string tabTitle: "My Package"
    property Commands mCommands: VescIf.commands()
    property real temp: 0

    anchors.fill: parent

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 10

        Image {
            source: "images/logo.svg"
        }

        ValueTile {
            Layout.fillWidth: true
            title: "Motor"
            value: Format.temperature(temp)
            unit: "°C"
        }

        Item {
            Layout.fillHeight: true
        }
    }

    Timer {
        running: true
        repeat: true
        interval: 100
        onTriggered: mCommands.getValues()
    }

    Connections {
        target: mCommands

        function onValuesReceived(values, mask) {
            temp = values.temp_motor
        }
    }
}
```

Set `pkgQml` to the folder in the [description file](README.md#on-the-command-line), here `"ui"`. In the tab **Create Package**, the button next to **Qml** asks for a file or a folder.

All files in the folder become a part of the package, so keep notes and sources of pictures somewhere else. Hidden files, whose names start with a dot, are left out.

## What it can use

A folder only sees what it imports. This is the same on computers and phones:

| Import | What it has |
|---|---|
| `Vedder.vesc.vescinterface 1.0` | `VescIf`: the connection, the settings and messages to the user |
| `Vedder.vesc.utility 1.0` | `Utility`: colors, conversions and other helpers |
| `Vedder.vesc.commands 1.0` | The type `Commands` of `VescIf.commands()`, which talks to the device |
| `Vedder.vesc.configparams 1.0` | The type `ConfigParams` of `VescIf.mcConfig()` and `VescIf.appConfig()` |
| `Vedder.vesc.widgets 1.0` | The widgets of VESC Tool, below |
| `QtQuick` and other modules of Qt | Those that VESC Tool is built with. |

The [QML examples](../examples/qml) show how to read values, change settings and talk to a script. They are single files, and some of them use `import "qrc:/mobile"`. In a folder that is replaced by `import Vedder.vesc.widgets 1.0`.

`main.qml` also has these:

- `tabTitle`, when it is set, is the name of the tab.
- `parent.tabBarItem` and `parent.swipeViewItem` are the tabs of VESC Tool and the view with their pages. An interface that is fullscreen can use the tab bar for its own tabs, as in the example **ParentTabBar**.

### Widgets

| For | Widgets |
|---|---|
| Numbers and text | `DoubleSpinBox`, `LabeledSpinBox`, `InputField`, `HistoryInputField`, `InputBackground` |
| Choices and buttons | `SegmentedBar`, `Chip`, `ImageButton`, `PopupMenu`, `MenuEntry` |
| Values | `ValueTile`, `CustomGauge`, `CustomGaugeV2`, `BatteryGauge`, `RtDataSetup` |
| Structure | `PageHeader`, `SectionHeader`, `WarningBanner` |
| Dialogs | `SheetDialog`, `BusyDialog` |
| Settings | `ParamEditors`, `ParamList` |
| Size of the window | `UiMetrics`, with the margins at the notch and the rounded corners of a phone, and if it is a tablet |

They follow the dark and the light theme. For other items, use `Utility.getAppHexColor("lightText")` and not fixed colors. Their properties are at the top of the files in [mobile](https://github.com/vedderb/vesc_tool/tree/master/mobile) with the same names.

## Trying it

```bash
vesc_tool --loadQml ui --qmlAutoConn
```

This shows only the interface, in a window, and connects over USB. It finds the same mistakes as building the package. `--loadQmlVesc` shows the one that is on the device. Try the finished package in VESC Tool on a phone too.

The page **QML Scripting** is made for single files. It can run a `main.qml` with the files next to it, but then it also sees names that a package does not, so something can work there and not in the package. **Erase & Upload** on that page only takes the open file.

To look at the interface on a device, press **Open Qmlui App** there. It opens the `main.qml` and tells where the other files are. Copy them before changing something.

## Size

The interface can be at most 127 kB compressed, and the size is shown when the package is built. VESC Tool before 8.00 only installs up to 120 kB. QML becomes much smaller, but PNG and JPEG pictures do not. SVG is best for drawings and icons.

## Messages when building

| Message | Reason |
|---|---|
| Unsupported import | A folder can only import modules and its own files. Use `Vedder.vesc.widgets` in place of `qrc:/mobile`, and copy files from outside into the folder. |
| main.qml not found | The name has to be the same with upper and lower case |
| Unsupported file name | It would not work on all systems, such as Windows |
| File names that are the same on some systems | Two names differ only in upper and lower case, or the like |
| Cannot load native plugins | A `qmldir` file has a `plugin` line. Compiled code is not allowed in an interface. |
| A file, a line and an error | The QML or JavaScript code there is wrong |

## Older versions of VESC Tool

VESC Tool before 8.00 does not know interfaces from a folder:

- It installs the package without the interface, and does not tell.
- When such a package is already on the device, it shows an empty tab, or no tabs at all when the interface is fullscreen, until it is restarted.

Let `isCompatible` ask for `fwRxParams.major >= 8`, as in the [description file](README.md#on-the-command-line). On older firmware the package store then leaves the package out, and on firmware 8.00 older versions of VESC Tool ask for an update when they connect. Also tell in the description that the package needs VESC Tool 8.00.

## When the interface changes

Reading the interface from the device takes some time, so VESC Tool keeps a copy of it. There is no version number to increase and no cache to clear when you change something, as VESC Tool finds out by itself:

1. Each time VESC Tool connects, the device sends a checksum of its interface and of the custom settings in its firmware. It is calculated from what is stored on the device, with all files of the interface, also pictures and scripts.
2. VESC Tool uses its copy only if it was saved with the same checksum. Otherwise it reads the interface from the device again. This works in the same way on all computers and phones that connect to the device.
3. The unpacked files are compared with the copy each time, and written again if one is changed, missing or added.

The LispBM script of the package is not in the checksum and does not need to be, as it runs on the device and VESC Tool has no copy of it there.

### Where the copies are

| Folder | What it has | Removed |
|---|---|---|
| `hw_cache` in the data folder | The compressed interface and the custom settings as they were read, in a folder for each checksum | Only by hand, with **Package QML UIs and configurations of devices** in the list **Cached Files**, which is in the preferences, and on phones in the settings |
| `device_ui` in the cache folder | The unpacked files that are shown, in a folder for each interface | When there are more than 50, those that were not used for the longest time |

The 50 are interfaces and not packages: each changed version counts as one of them, and devices with the same interface share it. If a copy was removed, VESC Tool makes it again the next time it connects.
