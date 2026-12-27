# Documentation of VESC Tool

The pages, pictures and examples in the help of VESC Tool. The pages are also on [vesc-project.com/docs](https://vesc-project.com/docs/).

| Folder | What it has |
|---|---|
| `controllers` | The controllers of VESC Labs, their connectors and pins |
| `encoders`, `faults`, `can`, `data-analysis` | Position sensors, fault codes, CAN-bus, and the pages of VESC Tool that show data |
| `lispbm` | The LispBM page of VESC Tool |
| `examples/lispbm`, `examples/qml` | The examples on the LispBM and QML pages |
| `reference/lispbm` | The LispBM reference. `README.md` and `express_*.md` describe the extensions of the firmware, for controllers and the VESC Express. The rest is from LispBM. |

## Versions

Every version of VESC Tool has its own branch, such as `release_8_00`, and its betas use the same one. The default branch is that of the newest version. When something is wrong in several versions it is corrected in the oldest of them, and that branch is then merged into the newer ones.

- **When VESC Tool is built** it has a copy of its branch in the folder `documentation`. `update_documentation.sh` in [vesc_tool](https://github.com/vedderb/vesc_tool) makes that copy, so changes belong here and not there.
- **Between releases** *Help > Update Documentation* in VESC Tool downloads the branch of that version as a ZIP file. Everything that is pushed to a branch is what users get, so only push what is finished. Do not rename or remove the branch of a released version.

## Changing a page

The pages are Markdown. Each starts with a title, the words that people search for, and the source files that it describes. A new page, picture or example has to be in `documentation.qrc`. The first page of a folder is its `README.md`, and its links decide the order of the others.

- VESC is a trademark. Only controllers made by VESC Labs are VESC controllers. Others are VESC-based, and in general it is a motor controller.
- Pictures are drawn by `draw_images.py`, so that all of them look the same and work in the light and the dark theme.
- New and changed extensions of `bldc` and `vesc_express` are described in `reference/lispbm`, with a heading for each. The LispBM editor of VESC Tool takes its suggestions and help from there. The language, the libraries, the images and the fonts are described in [LispBM](https://github.com/vedderb/lispBM), and `update_reference.sh` copies them from there.
- In LispBM examples local variables are made with `var` inside `{ }`, and threads have a stack of at least 150.

## Checks

The checks compare the pages with the source code. They need the repositories `vesc_tool`, `bldc`, `vesc_express` and `vesc_pkg` in the same folder as this one, on the branches of the same version.

```bash
python3 check_ui.py
python3 check_can.py ../bldc ../vesc_express
python3 draw_images.py --check
```

## License

GPL version 3, as VESC Tool. See [LICENSE](LICENSE).
