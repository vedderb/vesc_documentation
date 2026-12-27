---
title: Bluetooth in LispBM scripts
keywords: bluetooth, ble, bluetooth low energy, xbox, xbox controller, xbox remote, gamepad, game controller, joystick, remote control, wireless remote, pairing, pair, pair button, address, scan, differential steering, tank steering, skid steer, two motors, robot, rover, mower, small vehicle, phone, app, live values, heart rate, media remote, music, hid, server, client, vesc express, duet
sources: vesc_express main/ble/lispif_ble_extensions.c lispif_load_ble_extensions, vesc_express main/config/settings.xml ble_mode_lbm ble_service_capacity ble_chr_descr_capacity, examples/lispbm/bluetooth/ble_xbox_duet.lbm main find-controller use-controller, examples/lispbm/bluetooth/ble_hid_gamepad.lbm
---

# Bluetooth in LispBM scripts

A script on the VESC Express can connect to other Bluetooth devices, such as a game controller or a heart rate sensor. It can also be such a device itself, for example to show values on a phone or to control its music. This needs firmware 7.00, and the devices must have Bluetooth Low Energy (BLE).

The functions are described in the [reference](../reference/lispbm/express_ble.md). VESC Tool still connects over Bluetooth while a script uses it.

## Settings

They are on the page **VESC Express**, in the tab **Bluetooth**. Write them and restart the VESC Express, as they are only used from then on.

| Setting | Value |
|---|---|
| Bluetooth Mode LBM | **Client** to connect to other devices, **Server** so that others connect to the script, or both |
| BLE Service Capacity | Only for a server: how many services the script makes, which is 1 in all examples |
| BLE Characteristic and Descriptor Capacity | Only for a server: how many values these services have. Each example tells how many it needs. |

## Examples

These are in the folder **bluetooth** in the **Examples** tab of the LispBM page:

| Example | What it does |
|---|---|
| ble_scan | Lists the devices in range with their name and address |
| ble_xbox_duet | [Drives a vehicle](#driving-with-an-xbox-controller) that has two motors with an Xbox controller |
| ble_hid_gamepad | Prints the buttons of a game controller and plots its sticks. It reads what the controller has, so it works with many of them. |
| ble_client_heart_rate | Reads a heart rate sensor. This shows the steps for sensors that don't need pairing. |
| ble_server_live_values | Sends the voltage, power and temperature of the motor controller to a phone |
| ble_hid_media_remote | Buttons on the handlebar that control the music on a phone |
| ble_server_read_only, ble_server_write_events, ble_server_explicit_cccd | The basics of values that others read, write or subscribe to |
| ble_advertising_fields, ble_advertising_raw | What the VESC Express sends so that others find it |

## Driving with an Xbox controller

The example **ble_xbox_duet** is for a small vehicle that steers by driving its two motors at different speeds. It runs on the VESC Express in the [VESC Duet](../controllers/README.md#vesc-duet), so nothing else is needed. With other controllers for two motors, or two controllers on one CAN-bus, it runs on a VESC Express that is connected to that bus.

| Control | What it does |
|---|---|
| Right trigger | Forward |
| Left trigger | Backward |
| Left stick | Steer, also while standing still |

The controller must have Bluetooth Low Energy, which those of the Xbox Series X and S have. Older ones with Bluetooth got it with an update of their firmware.

1. Set up both motors and lift the wheels off the ground.
2. With VESC Tool connected to the VESC Express, open the example and press **Upload**. The first time it turns on **Client** in the settings and asks for a restart.
3. Turn the Duet off and on. The script starts by itself, and the Console shows what it does.
4. Turn on the controller and hold its pair button until the light flashes fast. After some seconds the Console shows *Ready*.
5. Press the right trigger a little. Both wheels must turn forward. If one of them turns backward, change **Invert Motor Direction** for that motor. If the vehicle steers to the wrong side, put the two CAN IDs into `motor-ids` in the other order.

The script remembers the controller. After that it is enough to turn both on. `(forget-controller)` in the REPL pairs another one.

These values at the start of the script change how the vehicle drives:

| Value | What it is |
|---|---|
| `max-duty` | Duty cycle at full throttle, which limits the speed. It is only 0.2 at first. |
| `steering` | How strong the stick steers |
| `ramp-time` | Seconds from standing still to full throttle |
| `deadband` | How far the stick can be from its center without steering |

The vehicle stops when the controller doesn't answer for half a second, for example when it is out of range or its battery is empty.

## If it doesn't work

| What happens | What to do |
|---|---|
| The Console says that a `ble-` function is not defined | The role in **Bluetooth Mode LBM** is missing, or the VESC Express was not restarted after it was set |
| The controller is not found | Hold the pair button until the light flashes fast. A controller that is connected to a console or computer is not found. |
| It worked before, but not after the controller was used with something else | It has to be paired again. The script notices that and asks for the pair button. |
| `Set motor-ids in the script` | There are more than two devices on the CAN-bus. The message lists their IDs. Put those of the left and right motor into `motor-ids`, such as `'(10 11)`. |
| *Looking for the motors...* is repeated | The motor controllers don't answer on the CAN-bus. Their CAN IDs must be different and the baud rate the same, see [CAN setup](../can/setup.md). |
