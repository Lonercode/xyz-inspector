from pathlib import Path

from .models import Atom, Molecule


def parse_xyz_file(path: Path) -> Molecule:
    with path.open("r", encoding="utf-8") as handle:
        lines = handle.read().splitlines()
        if len(lines) < 2:
            raise ValueError
        while lines and not lines[-1].strip():
            lines.pop()
        atom_count = lines[0]
        atom_lines = lines[2:]
        comment = lines[1]
        if int(atom_count) < 0:
            raise ValueError
        if int(atom_count) != len(atom_lines):
            raise ValueError
        atoms = tuple()
        for line in atom_lines:
            symbol, x_str, y_str, z_str = line.split()
            x, y, z = float(x_str), float(y_str), float(z_str)
            atom = Atom(symbol, x, y, z)
            atoms = atoms + (atom,)
        parsed_file = Molecule(atoms, comment)
    return parsed_file
