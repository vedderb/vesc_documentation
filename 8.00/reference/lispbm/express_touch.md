# Documentation for touch library 

Only one touch driver can be loaded at a time. Loading another one replaces it.

## Drivers for I2C

These functions all have the same arguments:

* `sda`, `scl`: I2C pins
* `rst`: reset pin, or -1 if it is not connected
* `int`: interrupt pin, or -1 if it is not connected. [Touch events](#touch-events) need it.
* `width`, `height`: resolution of the touch panel
* `optFreq`: optional I2C frequency, 400000 by default

They return true when the driver was loaded, and an error otherwise. Example for a round display with 240 * 240 pixels:

```clj
(touch-load-cst816s 4 5 1 0 240 240)
```

### `touch-load-cst816s`

```clj
(touch-load-cst816s sda scl rst int width height optFreq)
```

Load the driver for the CST816S, which is connected over I2C.

### `touch-load-cst836u`

```clj
(touch-load-cst836u sda scl rst int width height optFreq)
```

Load the driver for the CST836U, which is connected over I2C.

### `touch-load-cst9217`

```clj
(touch-load-cst9217 sda scl rst int width height optFreq)
```

Load the driver for the CST9217, which is connected over I2C.

### `touch-load-gt911`

```clj
(touch-load-gt911 sda scl rst int width height optFreq)
```

Load the driver for the GT911, which is connected over I2C.

### `touch-load-axs15231`

```clj
(touch-load-axs15231 sda scl rst int width height optFreq)
```

Load the driver for the AXS15231, which is connected over I2C. It is the controller that is built into displays with the AXS15231.

### `touch-load-axs5106`

```clj
(touch-load-axs5106 sda scl rst int width height optFreq)
```

Load the driver for the AXS5106, which is connected over I2C.

## Drivers for SPI

### `touch-load-xpt2046`

```clj
(touch-load-xpt2046 spi-host mosi miso sclk cs int width height optFreq)
```

Load the driver for the XPT2046, which is used for resistive touch panels. `spi-host` is 1 for SPI2 or 2 for SPI3, if the ESP32 has it. `int` can be -1 if it is not connected. The other arguments are the same as for the I2C drivers.

## Reading the Touch Panel

### `touch-read`

```clj
(touch-read)
```

Returns `(x y strength track-id)`, or nil when the panel is not touched. The coordinates are in pixels.

```clj
(loopwhile t {
        (var pos (touch-read))
        (if pos (print (list "x" (ix pos 0) "y" (ix pos 1))))
        (sleep 0.02)
})
```

### `touch-read-all`

```clj
(touch-read-all)
```

Returns a list with all points that are touched, for controllers that support more than one. Each of them is `(x y strength track-id)`, and `track-id` tells which finger it is. Returns nil when the panel is not touched.

### `touch-apply-transforms`

```clj
(touch-apply-transforms swap-xy mirror-x mirror-y)
```

Match the coordinates of the touch panel to the orientation of the display. Each argument is 0 or 1. Start with `(touch-apply-transforms 0 0 0)` and try the combinations until the coordinates are right. The driver must be loaded first.

### `touch-delete`

```clj
(touch-delete)
```

Remove the touch driver and release its pins.

## Touch Events

To receive interrupt-driven touch events:

```clj
(event-register-handler (spawn touch-event-handler))
(event-enable 'event-touch-int)
```

Event format:

```clj
(event-touch-int driver-symbol pressed x y strength track-id)
```

`driver-symbol` is one of: `cst816s`, `gt911`, `cst9217`, `cst836u`, `xpt2046`, `axs15231`, `axs5106`. `pressed` is true while the panel is touched and nil when it is released.

## Examples

There are examples for several touch panels under *displays* in the examples of VESC Tool. *cst816s_touch_events* shows both ways to use a panel: `touch-read` in a loop, and events that arrive when it is touched.

## Easy Way to Port a New Touch Driver

The easiest and safest way is to follow the existing structure in `main/touch/lispif_touch_extensions.c`.

1. Add the new ESP-IDF touch component in `main/idf_component.yml`.
2. Add the driver include in `main/touch/lispif_touch_extensions.c`.
3. Add a Lisp symbol (like `sym_cst816s`) and a new `touch-load-*` extension function.
4. Implement init using existing helpers:
   - I2C drivers: follow `touch_init_i2c_esp_lcd(...)`
   - SPI drivers: use `touch_init_xpt2046_esp_lcd(...)` as reference
5. In the new `touch-load-*` function:
   - Validate GPIO, resolution, and bus speed
   - Call `touch_runtime_init()`
   - Call `touch_delete_locked()` before loading a new driver
   - Return `touch_load_driver(...)` on success
6. Register the symbol and extension in `lispif_load_touch_extensions()`.

Why this approach is good:

1. `touch-read` stays unchanged
2. `event-touch-int` stays unchanged
3. `touch-apply-transforms` works immediately
4. Lisp scripts keep a stable API

## Test Checklist

After porting a driver, run this quick test:

1. `touch-load-*`
2. `touch-apply-transforms`
3. `touch-read`
4. `event-touch-int`
5. `touch-delete`
