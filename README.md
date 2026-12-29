# Documentation of VESC Tool and the VESC firmware

This repository has the pages, pictures and examples in the help of [VESC Tool](https://github.com/vedderb/vesc_tool), the LispBM reference and the glossary. They are also on [vesc-project.com/docs](https://vesc-project.com/docs/).

They have a repository of their own so that they can be corrected and extended after a release, and so that there is only one place to do it.

## Where it is used

| Place | What it shows |
|---|---|
| Help panel of VESC Tool | The pages, the LispBM reference and the glossary, with one search for all of it |
| LispBM and QML pages of VESC Tool | The examples, in the same folders as here. The LispBM editor takes its suggestions and the help for each function from the reference. |
| Assistants in VESC Tool | They look things up in the pages, the reference, the glossary and the examples |
| [vesc-project.com/docs](https://vesc-project.com/docs/) | The same pages and search as the help panel |

### In VESC Tool

- **Built in:** the build scripts of VESC Tool run `update_documentation.sh`, which gets the newest commit from here. Releases always have the documentation, so it works without internet.
- **Updates:** *Help > Update Documentation* downloads the newest version of this repository. VESC Tool does not download it by itself. The newer one of the built-in and the downloaded documentation is used.

The download is the ZIP file that GitHub makes of the branch `main`. GitHub writes the commit and its date into `version.txt`, which tells VESC Tool how new it is.

### On vesc-project.com

The website has no copy of the pages. It gets them from a VESC Tool that runs on the server without a window:

1. `vesc_tool --helpServer` asks GitHub for the newest commit when it starts and then every 5 minutes, and downloads this repository when there is a newer one.
2. It makes web pages of the Markdown files, and answers searches in the same way as the help panel.
3. The website asks it for the pages and shows them in its own design.

What is pushed to `main` is therefore on the website within some minutes. The help texts of the settings and the search are parts of VESC Tool, so changes in them need a new VESC Tool on the server.

## Versions

There is one branch, `main`, with a folder for each version of VESC Tool and the firmware, such as `8.00`. Every download has all of them, and VESC Tool uses the folder of its own version. If there is none, it uses the newest one before it:

| VESC Tool | Folders here | Uses |
|---|---|---|
| 8.00 | `8.00`, `8.01` | `8.00` |
| 8.01 | `8.00`, `8.01` | `8.01` |
| 8.01 beta | `8.00` | `8.00`, until there is a folder `8.01` |

- Betas and the release of a version use the same folder.
- A new version starts as a copy of the one before it: `cp -r 8.00 8.01`. Do that when the first page has to be different for the new version.
- When something is wrong in several versions, correct it in each of them.
- The website shows the version of the VESC Tool on the server.
- The glossary is in the folder `glossary` next to the versions, and all of them use the same one.
- 8.00 is the first version. For older firmware the LispBM reference is on the release branches of [bldc](https://github.com/vedderb/bldc), such as [release_7_00](https://github.com/vedderb/bldc/blob/release_7_00/lispBM/README.md).

## What is in a version

| Folder | What it has |
|---|---|
| `controllers` | The controllers of VESC Labs, their connectors and pins |
| `encoders`, `faults`, `can` | Position sensors, fault codes and the CAN-bus, with DBC files |
| `data-analysis`, `lispbm` | The pages of VESC Tool for data and for LispBM scripts |
| `mobile` | The interface on phones and tablets, and the log viewer, which is on computers too |
| `examples/lispbm`, `examples/qml` | The examples, in a folder for each subject |
| `examples/logs` | Simulated rides, which are on the SD card of the simulated VESC Express in VESC Tool |
| `reference/lispbm` | The LispBM reference. `README.md` and `express_*.md` describe the extensions of the firmware, for motor controllers and the VESC Express. The rest is about LispBM itself and comes from the copy of it in `bldc`, on the branch of that version. |

The help shows some things that are not in this repository:

| What | Where it is |
|---|---|
| Help texts of the settings | `res/config` in [vesc_tool](https://github.com/vedderb/vesc_tool) |
| FAQ about the products of VESC Labs | [vesclabs.com](https://www.vesclabs.com/). *Help > Update Documentation* updates it too. |
| Changelogs | [vesc_tool](https://github.com/vedderb/vesc_tool) and [bldc](https://github.com/vedderb/bldc) |

## Changing something

If something is wrong or missing, use *Feedback* on [vesc-project.com/docs](https://vesc-project.com/docs/) or open an issue here.

Everything on `main` goes to the users and the website, so only push what is finished. Use another branch until then.

**Pages** are Markdown files that start like this:

```
---
title: CAN setup and frame format
keywords: words that people search for
sources: the files and functions that the page describes
---
```

- The `README.md` of a folder is its first page. The links in it decide the order of the others.
- The name of a file is its address on the website: `can/setup.md` is `/docs/can/setup/`. Renaming it breaks links to it.
- VESC is a trademark. Only controllers made by VESC Labs are VESC controllers. Others are VESC-based, and in general it is a motor controller.

**The glossary** has a file for each term, with its `title` and optional `aliases`, which are other words for it that people search for. The text is Markdown without pictures. A term can link to a page of the newest version, such as `../8.00/can/README.md`, and VESC Tool opens that page of its own version. When a new version starts, change the links to it.

**Pictures** are drawn by `draw_images.py`, so that all of them look the same and work in the light and the dark theme. The search and the assistants cannot read pictures, so the text next to those of windows (`ui-*.svg`) has to say where things are too, with numbers and a table when there are many. The PNG files in `mobile/img` are pictures of the real program with the dark theme, twice as large as on the screen. They have 256 colors at most, to keep them small, and show made-up rides and the Virtual VESC. The ones in `reference/lispbm/images` are different: LispBM makes them from the code in its documentation, so don't edit them here.

**The DBC files** in `can/dbc` are made from `can/vesc-can.dbc` by `make_dbc.py`, so only change that one and run it.

**The example logs** in `examples/logs` are made by `make_logs.py`, so change the rides there and run it.

**The LispBM reference** needs a heading for each extension that is added to `bldc` or `vesc_express`, as the editor finds the functions by their headings. `update_reference.sh` in the folder of a version copies the parts that come from LispBM, so changes in them belong in [LispBM](https://github.com/vedderb/lispBM). It takes them from `bldc` on GitHub: from the release branch of that version, such as `release_8_00`, or from `master` when there is none yet. Another branch can be given, such as `./update_reference.sh lc-hfi`.

**Examples** make local variables with `var` inside `{ }`, and give threads a stack of at least 150. The comment `; @hw Express` at the top tells the editor that a script is for the VESC Express, and `; @hw ESC Express` that it is for both platforms.

To see changes in VESC Tool, commit them to your local `main`, run this in the folder of `vesc_tool` and build it:

```bash
./update_documentation.sh ../vesc_documentation
```

It makes the folder `documentation` in `vesc_tool`. That is only a copy, so don't edit it there.

### Checks

They compare the pages with the source code. The repositories `vesc_tool`, `bldc`, `vesc_express` and `vesc_pkg` have to be next to this one, on the branches of that version. In the folder of the version:

```bash
python3 check_ui.py
python3 check_can.py ../../bldc ../../vesc_express
python3 draw_images.py --check
```

### What has to stay as it is

Released versions of VESC Tool depend on these, and can't update the documentation without them:

- The name of this repository and of the branch `main`
- The names of the version folders, with two decimals as in `8.00`, and of the folder `glossary`
- `version.txt` and `.gitattributes`
- `can/README.md` in each version, which VESC Tool looks for to know that the download is complete
- A size of less than 100 MB for all versions together, unpacked. It is about 6 MB now.

## License

GPL version 3, as VESC Tool. See [LICENSE](LICENSE).
