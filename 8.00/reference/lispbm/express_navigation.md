# Offline Maps

## Build a map

In the folder of [vesc_express](https://github.com/vedderb/vesc_express/):

```sh
python -m pip install -r main/navigation/map_builder/requirements.txt
curl -L -o poland.osm.pbf https://download.geofabrik.de/europe/poland-latest.osm.pbf
python main/navigation/map_builder/map_builder.py poland.osm.pbf NAV/POL.NVA
```

Copy `NAV/POL.NVA` to the SD card under `NAV/`.
Roads and street names are in the same file.

## LispBM

```clj
(nav-open "/sdcard/NAV/POL.NVA")
(def frame (img-buffer 'rgb565 400 160))

(if (nav-render-async frame 52.2297f64 21.0122f64 15 'night) {
    (var status 0)
    (loopwhile (= (setq status (nav-render-ready frame)) 0)
        (sleep 0.02))
    (if (= status 1) (disp-render frame 70 45))
})
(nav-close)
```

### `nav-open`

```clj
(nav-open path)
```

Open the map file at `path`. Returns true, or nil if it can't be opened. Another map that is open gets closed.

### `nav-close`

```clj
(nav-close)
```

Close the map and free its memory.

### `nav-render-async`

```clj
(nav-render-async image latitude longitude zoom optPalette)
```

Start to draw the map around a position. The size is taken from `image`, which must be an `rgb565` image, but nothing is drawn in it yet. This runs in the background, so that the script can continue. Use [nav-render-ready](#nav-render-ready) to get the result.

`zoom` is 14 to 18. Local street names appear from zoom 15. Use 64-bit numbers for the position, such as `52.2297f64`, as other ones are not accurate enough.

`optPalette` is `'day` by default. The other choices are `'night` and a list with four colors, `'(background outline major-road local-road)`, such as 0xFF0000 for red.

Returns true when drawing has started, and nil if no map is open or the memory is not enough.

### `nav-render-ready`

```clj
(nav-render-ready image)
```

Returns 1 when the map is ready and was copied to `image`, 0 when it is not ready yet or nothing was started, and -1 if it failed. `image` must have the same size as the one that was used with [nav-render-async](#nav-render-async).

© OpenStreetMap contributors. [Open Database License](https://www.openstreetmap.org/copyright).
