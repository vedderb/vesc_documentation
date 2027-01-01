---
title: Making VESC Packages
keywords: package, vesc package, vescpkg, make a package, create package, build package, pkgdesc, package description, isCompatible, fullscreen, buildPkg, buildPkgFromDesc, package store, install package, distribute, share a script
sources: vesc_tool codeloader.cpp createPackageFromDescription shouldShowPackage packVescPackage qmlCheckSize, pages/pagevescpackage.cpp on_saveButton_clicked, main.cpp buildPkg buildPkgFromDesc testPkgDesc
---

# Making VESC Packages

A package is one file, `.vescpkg`, that installs on a device with one button. All of its parts are optional:

| Part | What it does |
|---|---|
| LispBM script | Runs on the device, with the files that it imports. See [LispBM Scripting](../lispbm/README.md). |
| User interface in QML | A tab in VESC Tool, on computers and phones, while the device is connected. See [User interface of a package](user-interface.md). |
| Description in Markdown | What the package store shows |

The script and the interface are stored on the device. So everybody who connects to it with VESC Tool gets the interface, also without having the package.

## In VESC Tool

Use the tab **Create Package** of the page **VESC Packages**. Check **LispBM** and **Qml** for the parts that the package has, choose the files, and press **Save Package**. Install the file with **Load Custom** to try it.

## On the command line

Packages that are developed for longer are easier to build from a description file, as those in [vesc_pkg](https://github.com/vedderb/vesc_pkg):

```qml
import QtQuick 2.15

Item {
    property string pkgName: "My Package"
    property string pkgDescriptionMd: "README.md"
    property string pkgLisp: "main.lisp"
    property string pkgQml: "ui"
    property bool pkgQmlIsFullscreen: false
    property string pkgOutput: "my_package.vescpkg"

    function isCompatible (fwRxParams) {
        return fwRxParams.hwTypeStr().toLowerCase() == "vesc" && fwRxParams.major >= 8
    }
}
```

```bash
vesc_tool --buildPkgFromDesc pkgdesc.qml
```

- The paths start from the folder where the command runs.
- Leave a path empty when the package does not have that part.
- `pkgQml` is a QML file, or a folder with a `main.qml`.
- The package is not saved when something is wrong, and the exit code is not 0.
- `isCompatible` decides if the package store shows the package for the connected device. `hwTypeStr()` is `VESC` for motor controllers and `Custom Module` for devices such as the VESC Express. Try it with `--testPkgDesc`, which `vesc_tool --help` describes.

The [README of vesc_pkg](https://github.com/vedderb/vesc_pkg) tells how libraries work, how pictures get in the description, and how to get a package into the store.
