---
title: Connecting with Bluetooth and Wi-Fi
keywords: connect bluetooth, can't find device, device not found, connecting on mobile, connect, bluetooth, ble, pair, scan, phone, find device, not found, cannot find, reconnect, wifi, wi-fi, tcp, usb, hub, preferred, device name, pin, location permission, wireless bridge
sources: vesc_tool mobile/ConnectScreen.qml, mobile/StartPage.qml, mobile/Settings.qml, mobile/BleSetupDialog.qml, mobile/TcpBox.qml, mobile/TcpHubBox.qml
---

# Connecting

The list of devices opens when you start the app, and looks for controllers over Bluetooth and Wi-Fi at the same time.

![The list of devices, with the last one at the top](img/connect.png)

1. Turn on the controller and stay close to it.
2. Tap **Connect** next to its name.

The first time, the phone asks for permission. On Android this is for the precise location, as Android needs it to find Bluetooth devices. On iPhone and iPad it is for Bluetooth.

If you have closed the list, tap **Connect** on the page **Start**, or the status at the bottom.

## In the list

- **Last connected** at the top is the device that you used last. **Reconnect** connects to it without waiting for the scan.
- The bars show how strong the signal is. The strongest one is listed first, which helps when several devices have the same name.
- The star marks a device as preferred. It is then listed before the others.
- **BLE**, **Wi-Fi** and **Hub** only show devices of that type.
- Hold a Bluetooth device to give it a name of your own. The name is only kept on this phone.
- The round arrow scans again.

## Types of connection

| Type | What is needed |
|---|---|
| Bluetooth | A controller with Bluetooth or a Bluetooth module, or a VESC Express |
| Wi-Fi | A VESC Express in the same network as the phone. Turn on Wi-Fi in the settings of the Express first. |
| Hub | A server on the internet, for a controller that is somewhere else |

Bluetooth is the easiest one. It is slower than Wi-Fi, which you notice when you update the firmware or read a log from an SD card. USB is only for VESC Tool on a computer.

## When the connection is lost

When a Bluetooth connection drops, for example as you walk away, the app waits for the device and connects again when it is back. **Reconnect window** in [the settings of the app](settings.md#settings-of-the-app) is how long it waits, from 1 to 60 minutes. Tap **Cancel** if you want to stop it.

It does not do this after you have tapped **Disconnect**.

## Name and PIN of the Bluetooth module

**Setup Bluetooth Module** on the page **Start** changes the name that everybody sees. It can also set a PIN with 6 digits, so that others can't connect. The app has to know the PIN from then on, so write it down.

For the Bluetooth of a VESC Express, use the settings of the Express instead.

## Connecting a computer through the phone

**Wireless Bridge to Computer (TCP)** on the page **Start** lets VESC Tool on a computer use the connection of the phone. Phone and computer have to be in the same network.

1. Connect the phone to the controller.
2. Open **Wireless Bridge to Computer (TCP)** and turn on **Activate Bridge**. It shows the address of the phone.
3. On the computer, open **Connection > TCP**, enter that address and the port 65102, and connect.

## Problems

- **The device is not in the list**: check that it has power, and that nothing else is connected to it. A Bluetooth device can only be connected to one phone or computer at a time, and is not listed anywhere else during that time.
- **Nothing at all is found**: check that Bluetooth is on. On Android the location also has to be on, and the app needs the permission for the precise location. Tap **Allow** when it shows at the bottom of the list.
- **It connects and stops after some seconds**: the controller does not answer. Check that the Bluetooth module is connected to the right port, and that the **Baudrate** in **App Cfg > UART** is the one of the module.
