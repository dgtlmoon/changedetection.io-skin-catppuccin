<h3 align="center">
  <img src="https://raw.githubusercontent.com/dgtlmoon/changedetection.io-skin-catppuccin/main/assets/catppuccin-logo.webp" width="100" alt="The Catppuccin logo: a sleepy cat in a coffee cup"/><br/>
  Catppuccin for <a href="https://changedetection.io">changedetection.io</a>
</h3>

<p align="center">
  🐾 Soothing pastel skins for your website change monitor. Pour a coffee, pet the cat, see what changed. ☕
</p>

<p align="center">
  <a href="https://github.com/dgtlmoon/changedetection.io-skin-catppuccin/actions/workflows/test.yml"><img src="https://img.shields.io/github/actions/workflow/status/dgtlmoon/changedetection.io-skin-catppuccin/test.yml?style=for-the-badge&label=tests&colorA=363a4f&colorB=a6da95" alt="Tests"/></a>
  <a href="https://pypi.org/project/changedetection.io-skin-catppuccin/"><img src="https://img.shields.io/pypi/v/changedetection.io-skin-catppuccin?style=for-the-badge&colorA=363a4f&colorB=c6a0f6" alt="PyPI"/></a>
  <a href="https://changedetection.io/themes"><img src="https://img.shields.io/badge/more-skins-f5bde6?style=for-the-badge&labelColor=363a4f" alt="More skins"/></a>
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/dgtlmoon/changedetection.io-skin-catppuccin/main/assets/preview.webp" alt="The watch list in the four Catppuccin flavours: Latte, Frappé, Macchiato and Mocha"/>
</p>

## 🍨 The flavours

Three skins in one package, one for each dark flavour. They share the same pastels: what you choose is how
much contrast you like in the dark, from crisp Mocha to soft Frappé. Whichever you pick, light mode is ☀️ **Latte**, so
the sun/moon switch of [changedetection.io](https://changedetection.io) takes you from a milky morning
to a cosy evening and back.

| Skin | Dark mode | Light mode |
| --- | --- | --- |
| **Catppuccin Mocha** | 🌿 Mocha: the darkest background, the crispest contrast | ☀️ Latte |
| **Catppuccin Macchiato** | 🌺 Macchiato: a step lighter, a medium contrast | ☀️ Latte |
| **Catppuccin Frappé** | 🪴 Frappé: the lightest background, the softest contrast | ☀️ Latte |

<details open>
<summary>🌿 Mocha</summary>
<img src="https://raw.githubusercontent.com/dgtlmoon/changedetection.io-skin-catppuccin/main/assets/watch-list-mocha.webp" alt="The watch list in Mocha"/>
<img src="https://raw.githubusercontent.com/dgtlmoon/changedetection.io-skin-catppuccin/main/assets/settings-mocha.webp" alt="Settings in Mocha"/>
</details>

<details>
<summary>🌺 Macchiato</summary>
<img src="https://raw.githubusercontent.com/dgtlmoon/changedetection.io-skin-catppuccin/main/assets/watch-list-macchiato.webp" alt="The watch list in Macchiato"/>
</details>

<details>
<summary>🪴 Frappé</summary>
<img src="https://raw.githubusercontent.com/dgtlmoon/changedetection.io-skin-catppuccin/main/assets/watch-list-frappe.webp" alt="The watch list in Frappé"/>
</details>

<details>
<summary>☀️ Latte (light mode of all three)</summary>
<img src="https://raw.githubusercontent.com/dgtlmoon/changedetection.io-skin-catppuccin/main/assets/watch-list-latte.webp" alt="The watch list in Latte"/>
<img src="https://raw.githubusercontent.com/dgtlmoon/changedetection.io-skin-catppuccin/main/assets/settings-latte.webp" alt="Settings in Latte"/>
</details>

## 🐈 Install

It needs [changedetection.io](https://changedetection.io) 0.71.2 or newer. On an older one the skins are
not offered in Settings, and the log says why.

With pip, into the same environment that runs changedetection.io, then restart it:

    pip install changedetection.io-skin-catppuccin

With Docker, the image installs it at startup:

    environment:
      - EXTRA_PACKAGES=changedetection.io-skin-catppuccin

Then **Settings > UI Options > Skin**, pick a flavour and save. "Default" switches it off again.

Just want a peek first? Add `?skin=catppuccin-mocha` (or `catppuccin-macchiato`, `catppuccin-frappe`) to
the address of any page. It only changes what your own browser shows, `?skin=default` puts it back.

### Without installing anything

A skin is one file. Copy the one you like from
[`cdio_skin_catppuccin/skins/`](https://github.com/dgtlmoon/changedetection.io-skin-catppuccin/tree/main/cdio_skin_catppuccin/skins)
(for example `catppuccin-mocha.yml`) into the `skins/` folder of your datastore, and it is in Settings on
the next page load.

## 🎨 What is in it

A skin is a YAML file of values for changedetection.io's own CSS variables. changedetection.io checks
every value and writes the stylesheet itself, so there is no CSS, markup or script in here, and nothing
is loaded from anywhere. Only colours: the fonts and the layout stay as you have them.

Every colour is one of the [Catppuccin palette](https://catppuccin.com/palette), or a tint of two of them:

- **crust** is the page, **base** the panels and tables on it, **mantle** the sidebar and what is set into a panel
- **mauve** is the accent: the main button, what changed, what is selected
- **blue** for links, **green** for what is fine, **red** for what is not

## 🧶 Changing it

The three files are written by `tools/build_skins.py`, where the palette is and where each colour's job
is said once for all flavours. Change it there, then:

    python tools/build_skins.py

Fancy another accent than mauve (pink? peach? teal?), or a fourth skin? That file is the place. Pull
requests are very welcome. 🐾

## 🧪 Tests

`tests/test_skin.py` loads the skins with changedetection.io's own skin code. The GitHub workflow runs it
inside the `dgtlmoon/changedetection.io` images (`:dev` and `:latest`) every day and on each push, and
checks that the skins are offered and served.

    pytest tests/

## 💝 Thanks

To the [Catppuccin](https://github.com/catppuccin/catppuccin) community for the palette, the logo and the
cats below, all under the MIT licence. This is a port made by the
[changedetection.io](https://changedetection.io) project, it is not an official Catppuccin project.

More skins for changedetection.io: [changedetection.io/themes](https://changedetection.io/themes) and the
[awesome list](https://github.com/dgtlmoon/changedetection.io-awesome-skin-themes).

## 📜 Licence

MIT, as Catppuccin itself. The palette and the Catppuccin images in `assets/` are Catppuccin's, see `NOTICE`.

<p align="center">
  <img src="https://raw.githubusercontent.com/dgtlmoon/changedetection.io-skin-catppuccin/main/assets/catppuccin-cats.svg?sanitize=true" alt="Cats sitting on a line"/>
</p>
