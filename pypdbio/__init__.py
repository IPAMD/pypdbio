"""
PDB I/O library for Python.
"""
from .reader import PdbReader
from .writer import PdbWriter
from .models import PdbData, PdbMetaData, Model, Chain, Residue, Atom, ObsoleteInfo, JournalInfo
from .models import RevisionInfo, ReplaceInfo, CrystalInfo, ConnectivityInfo
from .models import SecondaryStructureInfo, SheetStrand, Helix, Site, Heterogen
from .models import SequenceDBInfo, SequenceDifferenceInfo, ResidueModificationInfo, SequenceInfo
from .models import NcsMatrix, SsBond, Link, CisPeptide
from .fetcher import fetch
from .unit import set_unit


def __getattr__(name):
    if name == "compatible":
        import importlib
        return importlib.import_module(".compatible", __name__)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")


__all__ = [
    "PdbReader",
    "PdbWriter",
    "compatible",
    "PdbData",
    "PdbMetaData",
    "Model",
    "Chain",
    "Residue",
    "Atom",
    "ObsoleteInfo",
    "JournalInfo",
    "RevisionInfo",
    "ReplaceInfo",
    "CrystalInfo",
    "ConnectivityInfo",
    "SecondaryStructureInfo",
    "SheetStrand",
    "Helix",
    "Site",
    "Heterogen",
    "SequenceDBInfo",
    "SequenceDifferenceInfo",
    "ResidueModificationInfo",
    "SequenceInfo",
    "NcsMatrix",
    "SsBond",
    "Link",
    "CisPeptide",
    "fetch",
    "set_unit",
]
