---
title: Recording logs with the phone
keywords: log, record, logging, realtime data logging, ride, csv, gps, gnss, position, save, log folder, background, screen off, lock screen, ride display, live activity, transfer log, send log, phone, mobile
sources: vesc_tool mobile/LogBox.qml, mobile/StartPage.qml, mobile/main.qml, mobile/ridesession.cpp, vescinterface.cpp openRtLogFile, res/config info.xml help_rt_logging
---

# Recording logs with the phone

The phone can record a ride with the values of the controller and your position. It needs nothing but the phone and a connection, which makes it the easiest way to get a log.

![Realtime Data Logging on the page Start while it records](img/logging.png)

1. [Connect](connecting.md) to the controller.
2. On the page **Start**, open **Realtime Data Logging** and tap **Start Logging**.
3. The first time, allow the app to use the precise location. Without it the log has no positions.
4. Ride. You can use other pages and other apps meanwhile.
5. Tap **Stop Logging**.

**Open in LogView** shows the recorded rides. What you can do there is in [LogView](log-viewer.md).

Everything is saved while it is recorded, so nothing is lost if the app is closed or the battery of the phone is empty. Stop and start again to get a new file, for example for each test.

## What is recorded

- Voltage, currents, temperatures, speed, duty cycle, energy and faults of the connected or selected controller
- Speed, distance, currents, energy and battery level of all motor controllers on the CAN-bus together
- The IMU
- The position, altitude and speed from the phone

There are up to 20 readings per second. With Bluetooth or several devices it can be fewer. **Help** next to the button describes every column of the file.

## From the lock screen

The ride display shows speed, battery and trip in a notification on Android, and as a Live Activity on iPhone. It also has a button that starts and stops the log. Turn on **Ride display on connect** in [the settings of the app](settings.md#settings-of-the-app).

## Where the files are

| Phone | Folder |
|---|---|
| Android | The folder that is shown in **Realtime Data Logging**. **Browse** chooses another one, and **Reset** goes back to the first one. |
| iPhone, iPad | In the app Files, in the folder of VESC Tool. **Show in Files** opens it. |

The name of a file is the date and time when it started. It is a CSV file, so you can send it to somebody, or copy it to a computer and open it there in [LogView](log-viewer.md#on-tablets-and-computers) or [Log Analysis](../data-analysis/log-analysis.md).

## Without a phone

A VESC Express with an SD card can record every ride by itself with the package **LogUI**. LogView opens these logs too, see [Opening a log](log-viewer.md#opening-a-log).

## Problems

- **The log has no positions**: allow the app to use the precise location in the settings of the phone. The phone can need a moment outside to find the position after the log starts.
- **There are gaps**: the connection was lost for that time. The log goes on in the same file when the phone is connected again.
