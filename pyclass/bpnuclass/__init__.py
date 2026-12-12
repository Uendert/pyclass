"""Python interface to an optionally installed B–P neutrino solver."""
from pkgutil import extend_path

__path__ = extend_path(__path__, __name__)

try:
    from .binding import (ClassEngine, Background, Thermodynamics, Primordial, Perturbations,
                          Transfer, Harmonic, Fourier, ClassInputError, ClassComputationError,
                          ClassRuntimeError)
except ModuleNotFoundError as exc:
    if exc.name != __name__ + '.binding':
        raise
    raise ModuleNotFoundError(
        'The bpnuclass engine requires an installed bpnuclass backend.',
        name=exc.name,
    ) from exc

from .utils import get_external_files, load_precision, load_ini
