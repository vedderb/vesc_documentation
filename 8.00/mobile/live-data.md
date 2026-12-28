---
title: Live data on mobile
keywords: rt data, realtime data, live data, gauges, dashboard, speedometer, speed, battery, range, consumption, trip, odometer, statistics, top speed, max current, trend, imu, bms, cells, fault, mobile, phone
sources: vesc_tool mobile/main.qml, mobile/RtData.qml, mobile/RtDataModern.qml, mobile/RtDataSetup.qml, mobile/RtDataSettings.qml, mobile/RtDataIMU.qml, mobile/StatPage.qml, mobile/RtTrend.qml, mobile/BMS.qml, mobile/Terminal.qml
---

# Live data

The page **RT Data** shows what the controller measures. It starts by itself when you open it, so there is nothing to turn on.

![The dashboard](img/dashboard.png)

Choose the view at the top, or swipe up and down:

| View | What it shows |
|---|---|
| Gauges | Current, duty cycle, ERPM and power of one motor controller, with temperatures, voltage and energy |
| Dashboard (**Dash** on phones) | Speed, battery, range, consumption and trip for riding. It adds up all motor controllers on the CAN-bus. |
| IMU | Angles, acceleration and rotation, and a 3D model that turns with the controller |
| Statistics (**Stats** on phones) | Energy, distance, and the average and highest values |
| Trend | A graph of one value over the latest seconds |

To record the values, see [Recording logs](logging.md).

## Dashboard

The gear on the dashboard has its settings:

- **Layout** switches between **Classic**, with round gauges, and **Modern**.
- **Update Odometer** sets the odometer, for example after a new controller.
- **Use Negative Speed** shows a minus when driving backwards.

The speed is calculated from **Motor Poles**, **Gear Ratio** and **Wheel Diameter** in **Motor Cfg > Additional Info > Setup**, and the battery level from the battery settings there. If the speed or the range is wrong, correct those first.

## Statistics

**Since Start** is for the time since the controller was turned on, and **Trip** for the time since you pressed **Reset**. The controller counts them, so they also include the time when the phone was not connected.

## Trend

![The battery current of the last 15 seconds](img/trend.png)

Choose the value and how many seconds to show, from 5 to 60. Below the graph are the lowest, the average and the highest value of that time. **Pause** stops the graph so that you can look at it.

Use this to see a quick change that the gauges are too slow for. For a whole ride, record a log instead.

## When a fault happens

When a fault happens, the status at the bottom turns red and shows its name. For the values at the time of the fault, tap **faults** on the page **Terminal**. The [fault codes](../faults/README.md) explain what they mean.

## The page of the BMS

![The cells and temperatures of a battery](img/bms.png)

The page **BMS** shows when a BMS on the CAN-bus sends its values. It has the voltage of each cell, which ones are balancing, the temperatures and the energy counters. It is the same page as **BMS Data** on the desktop, see [BMS Data](../data-analysis/bms-data.md).

## Problems

- **Everything is 0**: the selected device is not a motor controller. Select one under [CAN Devices](can-devices.md).
- **The speed is 0 but ERPM is not**: the wheel diameter or the gear ratio is not set.
