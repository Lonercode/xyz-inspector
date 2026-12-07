from xyz_inspector.models import Atom, Molecule


def test_coords_atom_matches_case_whitespace() -> None:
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
    coords = molecule.coords_for_atom(" h ")

    assert coords == (
        (0.0, 0.7572, -0.4692),
        (0.0, -0.7572, -0.4692),
    )

def test_coords_missing_atom() -> None:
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
    coords = molecule.coords_for_atom(" c ")

    assert coords == ()
