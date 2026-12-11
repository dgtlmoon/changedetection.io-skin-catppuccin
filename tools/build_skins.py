#!/usr/bin/env python3
"""Writes the skin files of cdio_skin_catppuccin/skins/ from the Catppuccin palette.

One skin for each dark flavour (Mocha, Macchiato, Frappé). Latte, the light flavour, is the light mode of
all three. What each colour of the palette is used for is said once, in ROLES below, so the three files
cannot drift apart: change it here and run

    python tools/build_skins.py

The files it writes are what ships, commit them with this one. Needs nothing but Python.
"""
import os

SKINS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'cdio_skin_catppuccin', 'skins')

# https://github.com/catppuccin/palette (MIT), the four flavours as published
_NAMES = ('rosewater', 'flamingo', 'pink', 'mauve', 'red', 'maroon', 'peach', 'yellow', 'green', 'teal', 'sky',
          'sapphire', 'blue', 'lavender', 'text', 'subtext1', 'subtext0', 'overlay2', 'overlay1', 'overlay0',
          'surface2', 'surface1', 'surface0', 'base', 'mantle', 'crust')
PALETTE = {
    'latte': dict(zip(_NAMES, (
        '#dc8a78', '#dd7878', '#ea76cb', '#8839ef', '#d20f39', '#e64553', '#fe640b', '#df8e1d', '#40a02b', '#179299',
        '#04a5e5', '#209fb5', '#1e66f5', '#7287fd', '#4c4f69', '#5c5f77', '#6c6f85', '#7c7f93', '#8c8fa1', '#9ca0b0',
        '#acb0be', '#bcc0cc', '#ccd0da', '#eff1f5', '#e6e9ef', '#dce0e8'))),
    'frappe': dict(zip(_NAMES, (
        '#f2d5cf', '#eebebe', '#f4b8e4', '#ca9ee6', '#e78284', '#ea999c', '#ef9f76', '#e5c890', '#a6d189', '#81c8be',
        '#99d1db', '#85c1dc', '#8caaee', '#babbf1', '#c6d0f5', '#b5bfe2', '#a5adce', '#949cbb', '#838ba7', '#737994',
        '#626880', '#51576d', '#414559', '#303446', '#292c3c', '#232634'))),
    'macchiato': dict(zip(_NAMES, (
        '#f4dbd6', '#f0c6c6', '#f5bde6', '#c6a0f6', '#ed8796', '#ee99a0', '#f5a97f', '#eed49f', '#a6da95', '#8bd5ca',
        '#91d7e3', '#7dc4e4', '#8aadf4', '#b7bdf8', '#cad3f5', '#b8c0e0', '#a5adcb', '#939ab7', '#8087a2', '#6e738d',
        '#5b6078', '#494d64', '#363a4f', '#24273a', '#1e2030', '#181926'))),
    'mocha': dict(zip(_NAMES, (
        '#f5e0dc', '#f2cdcd', '#f5c2e7', '#cba6f7', '#f38ba8', '#eba0ac', '#fab387', '#f9e2af', '#a6e3a1', '#94e2d5',
        '#89dceb', '#74c7ec', '#89b4fa', '#b4befe', '#cdd6f4', '#bac2de', '#a6adc8', '#9399b2', '#7f849c', '#6c7086',
        '#585b70', '#45475a', '#313244', '#1e1e2e', '#181825', '#11111b'))),
}

LIGHT = 'latte'
# id of the skin, its name, the flavour of its dark mode, the few words under its picture, and what sets its
# dark mode apart: the three share their pastels, the background gets lighter and the contrast softer from
# Mocha to Frappé
SKINS = (
    ('catppuccin-mocha', 'Catppuccin Mocha', 'mocha', 'The darkest Catppuccin, with the crispest contrast',
     'the darkest background and the strongest contrast of the three'),
    ('catppuccin-macchiato', 'Catppuccin Macchiato', 'macchiato', 'Catppuccin in the middle, a medium contrast',
     'a step lighter than Mocha, with a medium contrast'),
    ('catppuccin-frappe', 'Catppuccin Frappé', 'frappe', 'The softest Catppuccin, muted and low in contrast',
     'the lightest background and the softest contrast of the three'),
)


def _rgb(colour):
    return tuple(int(colour[i:i + 2], 16) for i in (1, 3, 5))


def c(name):
    """A colour of the palette, as it is."""
    return lambda p, mode: f'"{p[name]}"'


def a(name, alpha):
    """A colour of the palette, see-through."""
    return lambda p, mode: 'rgba({}, {}, {}, {})'.format(*_rgb(p[name]), alpha)


def mix(name, onto, share):
    """`share` of one colour of the palette over another, as one solid colour: a tint."""
    def value(p, mode):
        return '"#{:02x}{:02x}{:02x}"'.format(*(round(x * share + y * (1 - share)) for x, y in zip(_rgb(p[name]), _rgb(p[onto]))))
    return value


def ld(light, dark):
    """One thing in light mode, another in dark."""
    return lambda p, mode: (light if mode == 'light' else dark)(p, mode)


def raw(text):
    return lambda p, mode: text


# What the app's variables get, in both modes unless ld() says otherwise. The names are those of
# changedetection.io's static/styles/scss/parts/_variables.scss without the leading "--".
#
# The surfaces, from the back: crust is the page, base the panels and tables on it, mantle what is set into a
# panel (inputs, code, the table's heading) and the sidebar. Mauve is the accent (the main button, what
# changed, what is selected), blue the links. Text is never lighter than subtext0.
ROLES = (
    ("The greys, darkest first: whatever still reaches for one of them stays in the flavour", (
        ('color-grey-50', ld(c('text'), c('crust'))),
        ('color-grey-100', ld(c('text'), c('mantle'))),
        ('color-grey-200', ld(c('subtext1'), c('base'))),
        ('color-grey-300', ld(c('subtext0'), c('surface0'))),
        ('color-grey-325', ld(c('overlay2'), c('surface0'))),
        ('color-grey-350', ld(c('overlay2'), c('surface1'))),
        ('color-grey-400', ld(c('overlay1'), c('surface2'))),
        ('color-grey-500', ld(c('overlay0'), c('overlay0'))),
        ('color-grey-600', ld(c('surface2'), c('overlay1'))),
        ('color-grey-700', ld(c('surface1'), c('overlay2'))),
        ('color-grey-750', ld(c('surface0'), c('subtext0'))),
        ('color-grey-800', ld(c('crust'), c('subtext1'))),
        ('color-grey-850', ld(c('mantle'), c('text'))),
        ('color-grey-900', ld(c('base'), c('text'))),
    )),
    ("The page: crust, flat, no gradient. Boxes on it are panels with a plain line", (
        ('color-background-page', c('crust')),
        ('color-background-gradient-first', c('crust')),
        ('color-background-gradient-second', c('crust')),
        ('color-background-gradient-third', c('crust')),
        ('color-text-on-page', c('text')),
        ('color-border-on-page', c('surface0')),
        ('color-background-on-page', c('base')),
    )),
    ("Panels and text", (
        ('color-background', c('base')),
        ('color-border-panel', c('surface0')),
        ('color-text', c('text')),
        ('color-link', c('blue')),
        ('color-menu-accent', c('mauve')),
        ('color-accent-input', c('mauve')),
        ('color-api-key', c('mauve')),
        ('color-background-code', c('mantle')),
        ('color-ai-incoming', c('teal')),
        ('color-ai-incoming-soft', a('teal', 0.12)),
    )),
    ("Errors and warnings", (
        ('color-dark-red', c('red')),
        ('color-light-red', c('red')),
        ('color-error', c('red')),
        ('color-error-input', mix('red', 'base', 0.15)),
        ('color-warning', c('red')),
        ('color-link-new-version', c('maroon')),
        ('color-text-notification-setup-error', c('red')),
    )),
    ("Tables and the watch list", (
        ('color-table-background', c('base')),
        ('color-table-stripe', mix('mantle', 'base', 0.6)),
        ('color-background-table-thead', c('mantle')),
        ('color-text-table-thead', c('subtext1')),
        ('color-border-table-cell', c('surface0')),
        ('color-border-watch-table-cell', c('surface0')),
        ('color-table-line', c('surface0')),
        ('color-watch-table-row-text', c('text')),
        ('color-watch-table-icon', c('overlay2')),
        ('color-watch-table-pinned', c('yellow')),
        ('color-watch-table-quiet-text', c('subtext0')),
        ('color-watch-table-url', c('subtext0')),
        ('color-watch-table-error', c('red')),
        ('watchlist-row-selected', mix('mauve', 'base', 0.18)),
        ('watchlist-row-hover', mix('surface0', 'base', 0.5)),
        ('color-last-checked', c('subtext0')),
        ('color-text-watch-tag-list', c('subtext0')),
    )),
    ("The Status column, one colour per state. Mauve for what changed, as the unread dot", (
        ('color-watch-state-same', c('subtext1')),
        ('color-watch-state-changed', c('mauve')),
        ('color-watch-state-error', c('red')),
        ('color-watch-state-paused', c('subtext0')),
        ('color-watch-state-queued', c('blue')),
        ('color-watch-state-checking', c('green')),
        ('color-status-live', c('green')),
    )),
    ("Tabs, on the page; sub-tabs, inside a panel", (
        ('color-text-tab', c('subtext1')),
        ('color-background-tab', c('surface0')),
        ('color-background-tab-hover', c('surface1')),
        ('color-text-tab-active', c('text')),
        ('color-text-subtab', c('subtext1')),
        ('color-background-subtabs', c('mantle')),
        ('color-background-subtab-hover', c('surface0')),
    )),
    ("Buttons: a colour of the flavour with the base colour for its words", (
        ('color-text-button', c('base')),
        ('color-text-button-error', c('base')),
        ('color-text-button-warning', c('base')),
        ('color-background-button-primary', c('mauve')),
        ('color-background-button-secondary', c('blue')),
        ('color-background-button-bulk', c('subtext0')),
        ('color-background-button-cancel', c('surface1')),
        ('color-text-button-cancel', c('text')),
        ('color-background-button-green', c('green')),
        ('color-background-button-success', c('green')),
        ('color-background-button-red', c('red')),
        ('color-background-button-error', c('red')),
        ('color-background-button-warning', c('red')),
        ('color-background-button-tag', c('overlay2')),
        ('color-background-button-tag-active', c('mauve')),
        ('color-background-snapshot-age', c('surface0')),
        ('color-error-background-snapshot-age', c('red')),
        ('color-error-text-snapshot-age', c('base')),
    )),
    ("Messages", (
        ('color-background-toast', c('mantle')),
        ('color-toast-success', c('green')),
        ('color-toast-error', c('red')),
        ('color-toast-warning', c('yellow')),
        ('color-toast-info', c('blue')),
        ('color-text-messages', c('text')),
        ('color-background-messages-message', mix('green', 'base', 0.2)),
        ('color-background-messages-error', mix('red', 'base', 0.2)),
        ('color-background-messages-notice', mix('yellow', 'base', 0.2)),
        ('color-border-notification', c('surface1')),
    )),
    ("Price and stock history", (
        ('color-stock-in', c('green')),
        ('color-stock-out', c('red')),
        ('color-price-graph-band', a('overlay1', 0.15)),
        ('color-background-restock-inline-first', c('mantle')),
        ('color-background-restock-inline-second', c('mantle')),
        ('color-border-restock-inline', c('surface1')),
        ('color-text-restock-inline', c('text')),
    )),
    ("Forms", (
        ('color-border-input', c('surface2')),
        ('color-shadow-input', a('surface2', 0.35)),
        # Set into the panel in light mode; in dark mode a step lighter than it, or an empty field is not seen
        ('color-background-input', ld(c('mantle'), c('surface0'))),
        ('color-text-input-description', c('subtext1')),
        ('color-text-input-placeholder', c('overlay2')),
        ('color-text-legend', c('text')),
        ('color-background-new-watch-form', c('mantle')),
        ('color-background-new-watch-input', c('base')),
        ('color-background-new-watch-input-transparent', a('base', 0.6)),
        ('color-background-checkbox-operations', a('mantle', 0.94)),
    )),
    ("Text highlighted in a snapshot: what triggers, what is ignored, what blocks", (
        ('highlight-trigger-text-bg-color', mix('blue', 'base', 0.45)),
        ('highlight-ignored-text-bg-color', c('surface1')),
        ('highlight-blocked-text-bg-color', mix('red', 'base', 0.45)),
    )),
    ("Menus, the sidebar and the footer", (
        ('color-text-menu-heading', c('text')),
        ('color-text-menu-link', c('subtext1')),
        ('color-background-menu-link-hover', c('surface0')),
        ('color-text-menu-link-hover', c('text')),
        ('color-shadow-jump', c('surface1')),
        ('color-icon-github', c('text')),
        ('color-text-footer', c('subtext1')),
        ('color-sidebar-bg', c('mantle')),
        ('color-background-rail', c('mantle')),
        ('color-border-rail', c('surface0')),
        ('color-sidebar-text', c('text')),
        ('color-sidebar-shadow', ld(raw('10px 0 30px rgba(76, 79, 105, 0.14)'), raw('10px 0 30px rgba(0, 0, 0, 0.45)'))),
        ('color-sidebar-item-hover-bg', c('surface0')),
        ('color-sidebar-item-active-bg', mix('mauve', 'mantle', 0.2)),
        ('color-background-drawer', c('mantle')),
        ('color-background-drawer-badge', c('surface0')),
    )),
)


def _palette_table(dark):
    lines = [f'#   {"":10} {LIGHT:<9} {dark}']
    for name in _NAMES:
        lines.append(f'#   {name:<10} {PALETTE[LIGHT][name]:<9} {PALETTE[dark][name]}')
    return '\n'.join(lines)


def _section(flavour, mode):
    out = []
    for comment, roles in ROLES:
        out.append(f'  # {comment}')
        out.extend(f'  {name}: {value(PALETTE[flavour], mode)}' for name, value in roles)
        out.append('')
    return '\n'.join(out).rstrip()


def render(skin_id):
    """The text of one skin file."""
    skin_id, name, dark, short, contrast = next(s for s in SKINS if s[0] == skin_id)
    label = name.split(' ', 1)[1]
    return f'''# {name}: the Catppuccin palette as a skin for changedetection.io. {label} in dark mode, Latte in light.
#
# Written by tools/build_skins.py, change it there: the three Catppuccin skins share what each colour is for.
#
# Each key is a CSS variable of changedetection.io without its leading "--"
# (static/styles/scss/parts/_variables.scss). Every colour below is one of the palette, or a tint of two:
{_palette_table(dark)}
id: {skin_id}
name: "{name}"
description: "Soothing pastels from the Catppuccin palette. {label} in dark mode, {contrast}. Latte in light mode."
# A few words, shown under the skin's picture where a skin is chosen, and the picture ({skin_id}/screenshot.png)
short_description: "{short}"
screenshot: screenshot.png
author: "Leigh Morresi and the changedetection.io contributors, colours by Catppuccin"
homepage: https://changedetection.io
skin_format: 1

# Both light and dark mode
tokens:
  # Boxes on the page have a plain line around them
  border-style-on-page: solid

# Light mode only: Latte
light:
{_section(LIGHT, 'light')}

# Dark mode only: {label}
dark:
{_section(dark, 'dark')}
'''


def main():
    for skin_id, *_ in SKINS:
        path = os.path.join(SKINS_DIR, f'{skin_id}.yml')
        # A .tmp beside it, then a rename: the app reads these while they are edited
        with open(path + '.tmp', 'w', encoding='utf-8') as f:
            f.write(render(skin_id))
        os.replace(path + '.tmp', path)
        print(f'wrote {os.path.relpath(path)}')


if __name__ == '__main__':
    main()
