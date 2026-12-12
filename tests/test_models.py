import pytest

from xyz_inspector.models import Atom, Molecule


@pytest.fixture
def sample_molecule() -> Molecule:
    molecule = Molecule(
        atoms=
        (
            Atom("O", 0.0, 0.0, 0.1173),
            Atom("H", 0.0, 0.7572, -0.4692),
            Atom("H", 0.0, -0.7572, -0.4692),
            Atom("S", 2.45, 0.0, 0.0),
        ),
        comment="Sample cluster",
)
    return molecule


def test_coords_atom_matches_case_whitespace(sample_molecule: Molecule) -> None:
    coords = sample_molecule.coords_for_atom(" h ")

    assert coords == (
        (0.0, 0.7572, -0.4692),
        (0.0, -0.7572, -0.4692),
    )

def test_coords_missing_atom(sample_molecule: Molecule) -> None:
    coords = sample_molecule.coords_for_atom(" c ")
    assert coords == ()

def test_molecule_length(sample_molecule: Molecule) -> None:
    molecule_length = len(sample_molecule)
    assert molecule_length == 4

def test_iterate_molecule(sample_molecule: Molecule) -> None:
    molecule_iterated = list(sample_molecule)
    assert molecule_iterated == list(sample_molecule.atoms)

def test_getitem_molecule(sample_molecule: Molecule) -> None:
    assert sample_molecule[0] == Atom("O", 0.0, 0.0, 0.1173)
    assert sample_molecule[1:3] == (
        Atom("H", 0.0, 0.7572, -0.4692),
        Atom("H", 0.0, -0.7572, -0.4692),
    )

def test_repr_molecule(sample_molecule: Molecule) -> None:
    assert (
        repr(sample_molecule)
        == f"Molecule: {sample_molecule.atoms}, Comment: 'Sample cluster'"
    )
    mol_without_comment = Molecule(atoms=sample_molecule.atoms)
    assert (
        repr(mol_without_comment) 
        == f"Molecule: {sample_molecule.atoms}, Comment: None"
    )
