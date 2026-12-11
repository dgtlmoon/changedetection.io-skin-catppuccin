#!/usr/bin/env python3
"""Basic checks of the skins, made with changedetection.io's own skin code: what passes here is what the app accepts.

Needs changedetection.io importable and this package installed beside it (the app finds the skins through the
package's entry point, so this is a check of the packaging too).

    pytest tests/                 # where pytest is available
    python tests/test_skin.py     # anywhere else, such as inside the changedetection.io container
"""
import importlib.util
import os
import re

_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SKINS = {
    'catppuccin-mocha': 'Catppuccin Mocha',
    'catppuccin-macchiato': 'Catppuccin Macchiato',
    'catppuccin-frappe': 'Catppuccin Frappé',
}


def _skins():
    from changedetectionio import skins
    return skins


def _builder():
    spec = importlib.util.spec_from_file_location('build_skins', os.path.join(_ROOT, 'tools', 'build_skins.py'))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _contrast(foreground, background):
    """WCAG contrast ratio of two #rrggbb colours."""
    def luminance(colour):
        channels = [int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
        r, g, b = [c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
        return 0.2126 * r + 0.7152 * g + 0.0722 * b
    lighter, darker = sorted((luminance(foreground), luminance(background)), reverse=True)
    return (lighter + 0.05) / (darker + 0.05)


def test_skins_are_not_offered_to_an_older_app():
    """Under MINIMUM_APP_VERSION the package registers nothing, so the skins are not in Settings."""
    import changedetectionio
    import cdio_skin_catppuccin
    assert cdio_skin_catppuccin.register_skins()
    real = changedetectionio.__version__
    changedetectionio.__version__ = '0.71.1'
    try:
        assert cdio_skin_catppuccin.register_skins() is None
        assert not set(SKINS.items()) & set(_skins().available_skins())
    finally:
        changedetectionio.__version__ = real
    assert set(SKINS.items()) <= set(_skins().available_skins())


def test_app_finds_the_skins_through_the_package():
    assert set(SKINS.items()) <= set(_skins().available_skins())


def test_skins_pass_the_apps_checks():
    skins = _skins()
    for skin_id in SKINS:
        # Raises SkinError, saying which line it is, for a variable the app does not have or a value it does not take
        skin = skins.load_skin(skin_id)
        assert skin['id'] == skin_id
        assert skin['light'] and skin['dark'], "both light and dark mode are styled"
        # The same variables in both modes: nothing of the default look shows through in one of them
        assert set(skin['light']) == set(skin['dark'])

        css = skins.skin_css(skin)
        assert f'html[data-skin="{skin_id}"]' in css
        # Nothing in it but variables
        assert 'url(' not in css and '@font-face' not in css


def test_skin_files_are_what_the_builder_writes():
    """The files that ship are tools/build_skins.py's: one edited by hand would be overwritten by the next build."""
    builder = _builder()
    assert {s[0] for s in builder.SKINS} == set(SKINS)
    for skin_id in SKINS:
        with open(os.path.join(builder.SKINS_DIR, f'{skin_id}.yml'), encoding='utf-8') as f:
            assert f.read() == builder.render(skin_id), f"{skin_id}.yml is not what `python tools/build_skins.py` writes"


def test_colours_are_the_flavours_own():
    """Light mode is Latte in every skin, dark mode the flavour the skin is named after."""
    builder = _builder()
    for skin_id, _name, flavour, _short in builder.SKINS:
        skin = _skins().load_skin(skin_id)
        for mode, palette in (('light', builder.PALETTE['latte']), ('dark', builder.PALETTE[flavour])):
            for part in ('base', 'mantle', 'crust', 'text', 'mauve', 'blue'):
                assert palette[part] in skin[mode].values(), f"{skin_id} {mode}: {part} {palette[part]} is not used"
            assert skin[mode]['color-background'] == palette['base']
            assert skin[mode]['color-text'] == palette['text']


def test_pictures_are_packed_and_may_be_served():
    skins = _skins()
    for skin_id in SKINS:
        directory, name, mimetype = skins.skin_asset_path(skin_id, 'screenshot.png')
        assert mimetype == 'image/png'
        with open(os.path.join(directory, name), 'rb') as f:
            assert f.read(8) == b'\x89PNG\r\n\x1a\n', f"{skin_id}/screenshot.png is not a PNG file"


def test_text_can_be_read_on_its_background():
    for skin_id in SKINS:
        skin = _skins().load_skin(skin_id)
        for mode in ('light', 'dark'):
            colours = skin[mode]
            # 4.5 for what is read. Latte's blue on its base is 4.3: the palette's own link colour, kept as it is
            for text, background, least in (('color-text', 'color-background', 4.5),
                                            ('color-text-on-page', 'color-background-page', 4.5),
                                            ('color-text', 'color-background-input', 4.5),
                                            ('color-text-input-description', 'color-background', 4.5),
                                            ('color-text-button', 'color-background-button-primary', 4.5),
                                            ('color-link', 'color-background', 4.0)):
                ratio = _contrast(colours[text], colours[background])
                assert ratio >= least, f"{skin_id} {mode}: {text} on {background} has a contrast of {ratio:.2f}, under {least}"


if __name__ == '__main__':
    failed = 0
    for name, test in sorted(globals().items()):
        if name.startswith('test_') and callable(test):
            try:
                test()
                print(f'PASSED {name}')
            except Exception as e:
                failed += 1
                print(f'FAILED {name}: {type(e).__name__}: {e}')
    raise SystemExit(1 if failed else 0)
