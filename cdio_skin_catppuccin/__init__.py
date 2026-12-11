"""
Catppuccin - skins for changedetection.io in the Catppuccin palette: soothing pastels.

Three skins, one for each dark flavour (Mocha, Macchiato, Frappé). Latte is the light mode of all three.

Once this package is installed in the environment that runs changedetection.io, the skins can be picked
in Settings > UI > Skin. Nothing changes until one is picked.

A skin is a YAML file of colours for the app's own CSS variables, with no code and no CSS of its own.
This package is only the way to hand them out with pip: a file of skins/ and the folder of the same
name, copied into the `skins` folder of a data directory, work without it.
"""
import os
import re

from changedetectionio.plugin_api import hookimpl

__version__ = '0.1.4'

# The first changedetection.io that has every variable these skins set
MINIMUM_APP_VERSION = '0.71.2'

_warned = False


def _version_tuple(version):
    """'0.71.2' and '0.71.2.dev3' as (0, 71, 2), for comparing."""
    return tuple(int(n) for n in re.findall(r'\d+', str(version))[:3])


def app_is_new_enough():
    """False only when changedetection.io says it is older than MINIMUM_APP_VERSION."""
    try:
        from changedetectionio import __version__ as app_version
        return _version_tuple(app_version) >= _version_tuple(MINIMUM_APP_VERSION)
    except Exception:
        # No version to read: let the app's own checks of the skins decide
        return True


@hookimpl
def register_skins():
    """The directory of this package's skins. Asked on page renders while a skin is selected."""
    global _warned
    if not app_is_new_enough():
        if not _warned:
            _warned = True
            import logging
            logging.getLogger(__name__).warning(
                f"The Catppuccin skins need changedetection.io {MINIMUM_APP_VERSION} or newer, they are not offered in this one."
            )
        return None
    return os.path.join(os.path.dirname(os.path.abspath(__file__)), 'skins')
