---
title: LogView, the log viewer
keywords: logview, log viewer, view log on phone, open log, map, route, gps, gnss, track, ride, trip, statistics, average speed, max speed, wh per km, wh per mile, efficiency, consumption, faults, cursor, zoom, graph, compare values, csv, sd card log, logui, share log, desktop
sources: vesc_tool mobile/LogAnalysis.qml parseCsvText computeZoomedStats jumpToNearestCoord openRtLogBrowser, utility.cpp logDistance, res/qml/WelcomeQmlPanel.qml
---

# LogView, the log viewer

Shows a ride on the map with graphs, statistics and faults. It is on the page **LogView** of the mobile interface, and works without a connection to a controller.

It is also in VESC Tool on a computer: open **Welcome & Wizards** and the tab **LogView**. It works in the same way there. The desktop also has [Log Analysis](../data-analysis/log-analysis.md), with more plots and an export to PDF.

![A ride in LogView: the route on the map, the graphs below it and the values at the cursor](img/log-viewer.png)

To record a ride, see [Recording logs](logging.md).

## Opening a log

Tap **File** and choose where the log is:

| Entry | What it opens |
|---|---|
| Open RT Log... | The logs that this phone or computer has recorded |
| Open Local CSV... | Any log file on the phone or computer |
| Open Device CSV... | Logs on the SD card of a connected VESC Express, such as those of the package **LogUI** |
| Recent Logs... | The latest logs that you opened, and then the others that were recorded here |

![The list of recorded logs, with date, size and distance](img/log-list.png)

- Type in the search field to find a log by its name or date.
- Tap **Date**, **Distance** or **Size** to sort. Tap it again to turn the order around.
- The number on the right of a log is the distance of the ride.
- The red button deletes the log. It asks first.

### From an SD card

**Open Device CSV...** lists the folders and logs on the SD card. Tap a folder to open it, and **Up** to go back.

![A log on the SD card of the connected device](img/log-device.png)

The log is downloaded when you tap it, and the progress shows how far it is. The button with the disk saves a copy on the phone, so that you don't have to download it again.

### Saving a copy

**Save Local Backup...** in the menu **File** saves the log that is open as a file.

### Trying it without a ride

The Virtual VESC is a simulated controller. The VESC Express on its CAN-bus has a few [example logs](../data-analysis/log-analysis.md#example-logs) on its SD card: a ride in a city, a long climb, and one with a nearly empty battery and three faults.

1. Open the list of devices, tap the three dots and choose **Connect Virtual VESC**. On a computer it is on the page **Connection**, on the tab **Virtual VESC**.
2. Select **Express** in the [list of CAN devices](can-devices.md).
3. On **LogView**, tap **File** and **Open Device CSV...**.
4. Tap the folder `example_logs` and then a log.

## The cursor

The red arrow on the map and the vertical line in the graphs are at the same moment of the ride. The arrow points in the direction of travel.

- **Tap the route** to go to that place. The graphs show the values there.
- **Tap the graphs**, or drag over them, to go to that moment. The arrow follows on the map.

## The map

The green dot is the start and the blue one is the end. Drag to move the map, and pinch to zoom.

| Button | What it does |
|---|---|
| Values | Shows [all values](#all-values) in place of the map |
| Fit Route | Shows the whole route, or the part that you have zoomed in to |
| Follow | Keeps the arrow in the middle. It goes off when you move the map yourself. |
| Faults | Shows or hides the faults. It is only there when the log has any. |

The map comes from OpenStreetMap and needs internet. The rest works without it.

The map in the pictures here is © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright).

### Wrong positions

**Filter** at the top removes positions that jump away from the route, as they do between high buildings or right after the start. The distance next to it is how far a position can be from the one before. Make it longer if a fast ride has gaps, and shorter if there are still spikes.

## The graphs

There are four lines, and each has a color. Next to the color are the name and the value at the cursor, and below them the lowest and the highest value of the part that you see.

- Tap the color to hide or show the line.
- Tap the name to choose another value for it.

Each line has a scale of its own and uses the whole height. Compare the shapes, and read the numbers above.

![Choosing the value for a line, with the lowest and highest value of each one](img/log-picker.png)

The list has a search field, and shows the range of each value in this log. With many values there are also buttons for groups, such as **Temperature**, or one for each motor. Values that never change in the log are not in the list.

### Looking at a part of the ride

Pinch in the graphs to zoom in to a part, or drag the ends of the slider **Zoom** below them. On a computer, use the mouse wheel. The map and the statistics then only show that part.

**Save Zoomed CSV...** in the menu **File** saves only that part, for example to send somebody the 20 seconds with a problem.

Drag the handle above the graphs down to make them small when you want to see more of the map.

## Statistics

They show when a log opens. Tap **Stats** to hide them or to show them again, and drag them to another place if they cover the route. They are for the part that you see, so zoom in to get the consumption of a single hill.

![The statistics of a part of the ride](img/log-stats.png)

| Name | What it is |
|---|---|
| Distance | From the positions, or from the motor when there are none |
| Duration, Samples, Sample Rate | How long the part is, and how many readings it has |
| Avg Speed, Max Speed | The average includes stops |
| Energy | Taken from the battery, minus what braking gave back |
| Regen | What braking gave back, when the log has it |
| Efficiency | Energy for each km or mile |
| Capacity | The same as the energy, in Ah |
| Peak Power | The highest power from the battery. Only for logs that VESC Tool has recorded. |
| Faults | How many there were. Tap it to see them. |

## Faults in the ride

Faults are red dots on the map. In the graphs, a red line shows where a fault starts and a red area how long it lasts. Hold the button **Faults** on the map, or tap **Faults** in the statistics, to see a list of them in place of the map.

![The list of faults with the time and what they mean](img/log-faults.png)

The list says when each fault came, how long it lasted and what can cause it. Tap a fault to go to that moment. Zoom in there to see what the current, voltage and temperature did just before it. The [fault codes](../faults/README.md) explain what to do about each fault.

A fault that is shorter than the time between two readings can be missing in the log. The controller remembers it until it is turned off: tap **faults** on the page **Terminal**.

## All values

**Values** shows everything in the log at the cursor. Move the cursor in the graphs, and the values follow. The ones with a colored bar are in the graphs.

![All values at the cursor](img/log-values.png)

Tap a value to put it in the graphs in place of one of the four lines. **Map** goes back.

## On tablets and computers

With enough room the map, the values and the graphs are next to each other, and nothing has to be switched.

![LogView on a computer, with map, values and graphs at the same time](img/log-desktop.png)

A phone that is held sideways has the map on the left and the graphs on the right.

## Units

Speeds and distances are in km or miles. Turn on **Use Imperial Units** in [the settings of the app](settings.md#settings-of-the-app) for miles.

## Which files it can read

- The logs that VESC Tool records
- The logs of the package **LogUI**, also with several motors
- Your own CSV files, with semicolons, commas or tabs between the columns. The first row has the names, as in [Making your own log files](../data-analysis/log-analysis.md#making-your-own-log-files).

## Problems

- **There is no route**: the log has no positions. The phone needs permission to use the location when it [records the log](logging.md).
- **The map is empty or gray**: there is no internet.
- **A part of the route is missing**: make the distance next to **Filter** longer, or turn it off.
- **Open Device CSV... does not work**: connect to the VESC Express that has the SD card, or select it under [CAN Devices](can-devices.md). Motor controllers have no log files.
