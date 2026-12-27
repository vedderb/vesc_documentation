# Documentation of VESC Tool and the VESC firmware

The pages, pictures and examples in the help of VESC Tool, and the LispBM reference. The pages are also on [vesc-project.com/docs](https://vesc-project.com/docs/).

There is a folder for each version of VESC Tool and the firmware, such as `8.00`:

| Folder | What it has |
|---|---|
| `controllers` | The controllers of VESC Labs, their connectors and pins |
| `encoders`, `faults`, `can` | Position sensors, fault codes and the CAN-bus |
| `data-analysis`, `lispbm` | Pages of VESC Tool |
| `examples/lispbm`, `examples/qml` | The examples on the LispBM and QML pages |
| `reference/lispbm` | The LispBM reference. `README.md` and `express_*.md` describe the extensions of the firmware, for controllers and the VESC Express. The rest is from LispBM. |

## Versions

- Betas and the release of a version use the same folder.
- A new version starts as a copy of the folder before it: `cp -r 8.00 8.01`.
- When something is wrong in several versions, correct it in each of them.
- There is one branch, `main`. *Help > Update Documentation* in VESC Tool downloads it as a ZIP file, so everything that is pushed is what users get. Only push what is finished, and do not rename the branch or the folder of a version.
- VESC Tool also has a copy built in, in its folder `documentation`. `update_documentation.sh` in [vesc_tool](https://github.com/vedderb/vesc_tool) makes it, so changes belong here and not there.

## Changing a page

The pages are Markdown. Each starts with a title, the words that people search for, and the source files that it describes. The first page of a folder is its `README.md`, and its links decide the order of the others.

- VESC is a trademark. Only controllers made by VESC Labs are VESC controllers. Others are VESC-based, and in general it is a motor controller.
- Pictures are drawn by `draw_images.py`, so that all of them look the same and work in the light and the dark theme.
- New and changed extensions of `bldc` and `vesc_express` are described in `reference/lispbm`, with a heading for each. The LispBM editor of VESC Tool takes its suggestions and help from there. The language, the libraries, the images and the fonts are described in [LispBM](https://github.com/vedderb/lispBM), and `update_reference.sh` copies them from there.
- In LispBM examples local variables are made with `var` inside `{ }`, and threads have a stack of at least 150.

## Checks

The checks compare the pages with the source code. They need the repositories `vesc_tool`, `bldc`, `vesc_express` and `vesc_pkg` in the same folder as this one, on the branches of that version. In the folder of the version:

```bash
python3 check_ui.py
python3 check_can.py ../../bldc ../../vesc_express
python3 draw_images.py --check
```

## License

GPL version 3, as VESC Tool. See [LICENSE](LICENSE).
