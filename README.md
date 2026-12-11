<h3 align="center">
	<img src="https://raw.githubusercontent.com/catppuccin/catppuccin/main/assets/logos/exports/1544x1544_circle.png" width="100" alt="Logo"/><br/>
	<img src="https://raw.githubusercontent.com/catppuccin/catppuccin/main/assets/misc/transparent.png" height="30" width="0px"/>
	Catppuccin for <a href="https://changedetection.io">changedetection.io</a>
	<img src="https://raw.githubusercontent.com/catppuccin/catppuccin/main/assets/misc/transparent.png" height="30" width="0px"/>
</h3>

<p align="center">
	<a href="https://github.com/dgtlmoon/changedetection.io-skin-catppuccin/stargazers"><img src="https://img.shields.io/github/stars/dgtlmoon/changedetection.io-skin-catppuccin?colorA=363a4f&colorB=b7bdf8&style=for-the-badge"></a>
	<a href="https://github.com/dgtlmoon/changedetection.io-skin-catppuccin/issues"><img src="https://img.shields.io/github/issues/dgtlmoon/changedetection.io-skin-catppuccin?colorA=363a4f&colorB=f5a97f&style=for-the-badge"></a>
	<a href="https://github.com/dgtlmoon/changedetection.io-skin-catppuccin/contributors"><img src="https://img.shields.io/github/contributors/dgtlmoon/changedetection.io-skin-catppuccin?colorA=363a4f&colorB=a6da95&style=for-the-badge"></a>
</p>

<p align="center">
	<img src="https://raw.githubusercontent.com/dgtlmoon/changedetection.io-skin-catppuccin/main/assets/preview.webp"/>
</p>

## Previews

<details>
<summary>🌻 Latte</summary>
<img src="https://raw.githubusercontent.com/dgtlmoon/changedetection.io-skin-catppuccin/main/assets/latte.webp"/>
</details>
<details>
<summary>🪴 Frappé</summary>
<img src="https://raw.githubusercontent.com/dgtlmoon/changedetection.io-skin-catppuccin/main/assets/frappe.webp"/>
</details>
<details>
<summary>🌺 Macchiato</summary>
<img src="https://raw.githubusercontent.com/dgtlmoon/changedetection.io-skin-catppuccin/main/assets/macchiato.webp"/>
</details>
<details>
<summary>🌿 Mocha</summary>
<img src="https://raw.githubusercontent.com/dgtlmoon/changedetection.io-skin-catppuccin/main/assets/mocha.webp"/>
</details>

## Usage

[changedetection.io](https://changedetection.io) 0.71.2 or newer is needed.

1. Install the package into the environment that runs changedetection.io, then restart it:

   ```
   pip install changedetection.io-skin-catppuccin
   ```

   With Docker, the image installs it at startup:

   ```yaml
   environment:
     - EXTRA_PACKAGES=changedetection.io-skin-catppuccin
   ```

2. Open **Settings** > **UI Options** > **Skin**.
3. Select **Catppuccin Mocha**, **Catppuccin Macchiato** or **Catppuccin Frappé** and save.

Each one is its flavor in dark mode and 🌻 Latte in light mode: the sun/moon button of changedetection.io
switches between the two.

## 🙋 FAQ

- Q: **_"How to switch themes?"_**\
  A: Go to **Settings**, then the **UI Options** tab, and choose one in the **Skin** list (for example
  **Catppuccin Mocha**), then **Save**. "Default" in the same list takes you back to the look
  changedetection.io comes with.

- Q: **_"Why three skins for four flavors?"_**\
  A: A changedetection.io skin holds a light and a dark mode. So there is one skin for each dark flavor,
  and Latte is the light mode of all three. The dark flavors share their pastels, what you choose is the
  contrast: Mocha is the darkest and crispest, Frappé the lightest and softest.

- Q: **_"Can I have a look before I change the setting?"_**\
  A: Add `?skin=catppuccin-mocha` (or `catppuccin-macchiato`, `catppuccin-frappe`) to the address of any
  page. Only your own browser shows it, `?skin=default` puts it back.

- Q: **_"Can I use it without installing a package?"_**\
  A: A skin is one file. Copy the one you like from [`cdio_skin_catppuccin/skins/`](https://github.com/dgtlmoon/changedetection.io-skin-catppuccin/tree/main/cdio_skin_catppuccin/skins)
  into the `skins/` folder of your datastore, and it is in Settings on the next page load.

- Q: **_"How can I change a color, or the accent?"_**\
  A: The three files are written by [whiskers](https://whiskers.catppuccin.com) from
  [`changedetection-io.tera`](https://github.com/dgtlmoon/changedetection.io-skin-catppuccin/blob/main/changedetection-io.tera), where each color of the palette
  gets its job once for all flavors (mauve is the accent). Change it there and run
  `whiskers changedetection-io.tera`.

## 💝 Thanks to

- [Leigh Morresi](https://github.com/dgtlmoon) and the [changedetection.io](https://github.com/dgtlmoon/changedetection.io) contributors

&nbsp;

<p align="center">
	<img src="https://raw.githubusercontent.com/catppuccin/catppuccin/main/assets/footers/gray0_ctp_on_line.svg?sanitize=true" />
</p>

<p align="center">
	Copyright &copy; 2021-present <a href="https://github.com/catppuccin" target="_blank">Catppuccin Org</a>
</p>

<p align="center">
	<a href="https://github.com/dgtlmoon/changedetection.io-skin-catppuccin/blob/main/LICENSE"><img src="https://img.shields.io/static/v1.svg?style=for-the-badge&label=License&message=MIT&logoColor=d9e0ee&colorA=363a4f&colorB=b7bdf8"/></a>
</p>
