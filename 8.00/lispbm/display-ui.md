---
title: Making a user interface for a dash
keywords: dash, dashboard, display, user interface, ui, own dash, custom dash, gps, gnss, position, route, map, dash35b, dash35s, dash16, vdisp 900, screen size, resolution, buttons, backlight, font, fonts, ttf, memory, draw, image, speed on the display, status messages, package, starter, template, example, simulated display, check, language model, llm, ai, assistant, command line, simDash, simCheck, simServer
sources: vesc_tool dashsim/dashcheck.cpp start, dashsim/dashcli.cpp, virtualdisplay.cpp check, virtualplant.cpp outputs play, virtualvesclisp.cpp canSend statusValues, main.cpp simDash simCheck simServer simTo lispCheck lispDoc, res/virtual_vesc/DashView.qml checkPopup, res/virtual_vesc/SimPage.qml
---

# Making a user interface for a dash

The Dash35B, Dash35S and Dash16 of VESC Labs run LispBM code that draws all that they show. An own interface can be made with VESC Tool alone, as it simulates the displays with their speed and memory and a vehicle around them. The real display is only needed at the end.

## Starting

1. Open the example **displays > dash_ui_starter** in the tab **Examples** of the page **LispBM Scripting**. It shows the speed, four values and a second page, and has the buttons and the backlight of all three displays.
2. Save it in a folder of its own.
3. Choose a simulated display with the arrow next to **Upload**, and press **Upload**. The display opens in a window. Press the button again after each change.
4. Change what `draw` and `on-button` do. The first part of the file is what is different between the displays, which can stay as it is.

The same code runs on the real display.

## The displays

| | Dash35B | Dash35S | Dash16 |
|---|---|---|---|
| `(sysinfo 'hw-name)` | `VDisp 900` | `Dash35S` | `Dash16` |
| Size in pixels | 480 x 320 | 480 x 320 | 172 x 320, from x = 34 |
| Buttons, from the left | M, -, + and PWR | M, -, + and PWR | 2 |
| Memory for images and data | 64 kB | 2 MB | 64 kB |
| Heap cells | 5120 | 32768 | 5120 |
| Start | `disp-reset`, `disp-orientation` 3 | `disp-reset`, `disp-orientation` 3 | `disp-init`, `ext-disp-orientation` 0 |
| Backlight | `disp-set-bl`, 0 to 7 | `disp-set-bl`, 0 to 100 | PWM channel 0 on pin 2, 0.0 to 1.0 |
| Read buttons | ADC on I2C | `btn-read` | `bt1-pressed`, `bt2-pressed` |
| Also has | | GNSS, memory card | Throttle lever on `(get-adc 0)` |

- With both WiFi and BLE on, the Dash35B and the Dash16 only have half of the memory and of the cells, and new ones have both on. The starter turns WiFi off then.
- The buttons of the Dash35B and the Dash35S share pins with USB, so they do not work while USB is connected.

## Drawing

Draw in an image and show it with [disp-render](../reference/lispbm/displayref.md). `disp-clear` fills all of the display with a color.

- Use small images. One with 4 colors as large as a display with 480 x 320 pixels takes 38 kB, which is most of the memory of a Dash35B. Draw each value in an image of its own.
- Use few colors for each image. `indexed2` takes 1 bit per pixel, `indexed4` 2 and `indexed16` 4. The list of colors in `disp-render` says what they are, so each image can have others, and the same image can be shown in red for a warning.
- Only draw what has changed. The display keeps the rest.
- Give every loop a `sleep`. `disp-render` waits until the image is sent, and the buttons wait with it.

### Fonts

A font has the characters it was made with, in one size. Those of the dash packages can be imported:

| Import from `://vesc_packages/dash16/dash16.vescpkg` | Height | Characters |
|---|---|---|
| `font-12`, `font-16`, `font-24` | 12, 16, 24 | All of ASCII |
| `font-32` | 32 | Digits, point and N, P, R, D |
| `font-90` | 90 | Digits, point and D, in 2 colors |

Other ones are made from a TTF file with [ttf-prepare](../reference/lispbm/ttfref.md). It takes more memory than a Dash35B has for a large font, so let the simulated Dash35S do it. Save this next to the TTF file and run it there:

```clj
(import "Roboto-Bold.ttf" 'ttf)
(def f (f-open "font_110.bin" "w"))
(f-write f (ttf-prepare ttf 110 'indexed4 "0123456789"))
(f-close f)
```

The font is then in the folder `sdcard` that **Open Folder** in the window of the display shows. Copy it to the code and import it with `(import "font_110.bin" 'font-110)`.

The package `lib_disp_ui` has gauges, buttons and symbols, and `lib_files` a font for `img-text`.

## Values from the vehicle

An ESC sends its values in status messages, and a display only knows those that it has received:

| Status message | Functions |
|---|---|
| 1 | `canget-rpm`, `canget-current`, `canget-duty`, and that `can-list-devs` has the ESC |
| 4 | `canget-temp-fet`, `canget-temp-motor`, `canget-current-in` |
| 5 | `canget-vin`, `canget-dist` |
| 6 | `canget-adc`, `canget-ppm` |

- The setup wizard turns on 1 to 4. So there is no voltage until message 5 is turned on, with **App Settings > General > Can Messages Rate 1**. The simulated ESC is the same, and the simulator prints a note when code reads a value that is not sent.
- `(can-msg-age id 1)` is the age of message 1 in seconds. The values stay as they were when the ESC is off, so show that they are old.
- A display does not have the settings of the ESC. `canget-speed` gives the ERPM there, and the speed has to be calculated with the motor poles, the gear ratio and the wheel, as in the starter.
- `get-bms-val` has the values of a BMS on the CAN-bus, such as `(get-bms-val 'bms-soc)`.

The package Dash ESC on the ESC sends the speed, the distance and more, without any settings on the display. The dash packages use it. See `vesc_pkg/dash_esc`.

## Testing

The window of a simulated display has its buttons, and shows how much of the processor, the memory and the heap the code takes. **Check** runs the code in all that it meets on a vehicle:

- every button short, long and twice
- no Dash ESC package, no BMS, a CAN-bus that is lost, and a display that starts before the ESC
- a new display with WiFi and BLE on, and a restart
- charging, hot, empty, fast and backwards, and a fault
- a position that is poor or lost, on the Dash35S

It lists the errors that were printed and what is too much for the display, with a picture of each. That the pictures are right has to be seen by eye.

Connect to the Virtual VESC to try more by hand. Its page **Sim** has:

- the throttle, scenarios and faults
- **Forced values**, which the devices then report, such as a motor temperature of 130 degrees
- **Play**, for a log of a real ride or one of the [example logs](../data-analysis/log-analysis.md)
- **Route**, for the positions that the vehicle drives along with the speed of the throttle. It can be a log from where there are maps.
- **GNSS signal**, which can be good, poor or lost. It is in the window of the Dash35S too.

A real display is up to a quarter slower than the simulated one, mostly with WiFi on. Leave some margin when the processor is close to 100 %.

## Making a package

A package installs with one button and starts with the display. Make it in the tab **Create Package** of the page **VESC Packages**, with the LispBM file and a description. A [user interface](../packages/user-interface.md) in VESC Tool for its settings is optional. [Making VESC Packages](../packages/README.md) has the details. The folders `dash35b`, `dash35s` and `dash16` of [vesc_pkg](https://github.com/vedderb/vesc_pkg) are complete ones.

Install it on a simulated display first. Without another device, it is connected while its window is open, so **Install** and the page of the package work as with a real one.

## With a language model

The assistant of the LispBM page writes code for a display when one is chosen next to **Upload**, and tries it there.

An agent that can run commands can make all of an interface, as it can see what it has made. Give it the starter, this page and these commands:

| Command | What it does |
|---|---|
| `vesc_tool --lispDoc "ttf-text img-arc"` | Prints the documentation of functions |
| `vesc_tool --lispCheck main.lisp:Express` | Lists mistakes without running the code |
| `vesc_tool --simDash 35b --simLisp main.lisp --simTime 8 --simDo "3:press 0 0.1" --simDo "5:png page2.png"` | Runs it for 8 seconds, presses the left button, saves a picture, and prints errors and the load |
| `vesc_tool --simDash 35b --simLisp main.lisp --simCheck out` | The same as **Check**, with the pictures in the folder `out` |
| `vesc_tool --simDash 35b --simLisp main.lisp --simServer` | Keeps running, for the next command |
| `vesc_tool --simTo --simDo "0:sim force temp_motor 130" --simDo "1:png hot.png"` | Changes something in it and looks at it. `0:load main.lisp` starts new code and `0:quit` stops it. |
| `vesc_tool --simDash 35s --simLisp main.lisp --simFiles sdcard --simDo "0:sim route ride.csv" --simDo "0:sim throttle 0.5" --simDo "5:gnss poor" --simDo "8:png map.png"` | Drives along the positions of a log on the Dash35S, with the maps in the folder `sdcard/NAV`, and looks at it with a poor position. `gnss off` is no signal, and `gnss good` ends it. |

The exit code is 0 when all is well and 2 when there were errors. `sim help` prints what can be changed on the vehicle.

## On the real display

1. Set the motor poles, the gear ratio and the wheel at the start of the code.
2. Connect to the display, choose the connected device with the arrow next to **Upload**, and upload the code or install the package.
3. Disconnect USB to use the buttons. Over CAN or BLE they work while VESC Tool is connected.

WiFi, BLE and TCP functions, sleep modes and native libraries are not simulated, so test those there.
