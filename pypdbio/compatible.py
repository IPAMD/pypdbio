# pylint: disable=missing-module-docstring
# pylint: disable=missing-function-docstring
# pylint: disable=protected-access
import warnings
from .models import Atom, Chain, Model, PdbData, Residue
from .unit import unit_config


def from_cif(cif_path):
    """Reads the coordinate part of a mmCIF file into a PdbData object."""
    warnings.warn(
        "This conversion only reconstructs atom coordinates. Most CIF content is ignored."
    )
    try:
        from mmcif.io.IoAdapterPy import IoAdapterPy
    except ImportError as exc:
        raise ImportError(
            "from_cif requires the 'mmcif' package. "
            "Install it with: pip install mmcif"
        ) from exc

    container = IoAdapterPy().readFile(
        cif_path, selectList=["atom_site"]
    )[0]
    atom_site = container.getObj("atom_site")
    atom_site.setMapping("ATTRIBUTE")

    pdb_data = PdbData()
    model_id = None
    model = None
    chain = None
    chain_id = None
    residue = None
    residue_key = None

    for row in atom_site:
        current_model_id = row.get("pdbx_PDB_model_num", "1")
        if current_model_id != model_id:
            model_id = current_model_id
            model = Model()
            pdb_data.add_model(model)
            chain = None
            chain_id = None
            residue = None
            residue_key = None

        if row["auth_asym_id"] != chain_id:
            chain_id = row["auth_asym_id"]
            chain = Chain()
            chain.id = chain_id
            model.add_chain(chain)

        key = (chain_id, row["auth_seq_id"], row["pdbx_PDB_ins_code"])
        if key != residue_key:
            residue_key = key
            residue = Residue(row["auth_comp_id"])
            residue.het = row["group_PDB"] == "HETATM"
            residue.icode = (
                "" if row["pdbx_PDB_ins_code"] in {".", "?"}
                else row["pdbx_PDB_ins_code"]
            )
            chain.add_residue(residue)

        residue.add_atom(Atom(
            name=row["auth_atom_id"],
            coord=(
                float(row["Cartn_x"]) * unit_config.conversion_factor,
                float(row["Cartn_y"]) * unit_config.conversion_factor,
                float(row["Cartn_z"]) * unit_config.conversion_factor,
            ),
            temp_factor=float(row["B_iso_or_equiv"]) * unit_config.conversion_factor ** 2,
            occupancy=float(row["occupancy"]),
            element=row["type_symbol"],
        ))
    return pdb_data
