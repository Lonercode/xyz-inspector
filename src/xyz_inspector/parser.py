from pathlib import Path

from .models import Atom, Molecule


def parse_xyz_file(path: Path) -> Molecule:
    with path.open("r", encoding="utf-8") as handle:
        lines = handle.read().splitlines()

        while lines and not lines[-1].strip():
            lines.pop()

        if len(lines) < 2:
            raise ValueError("Invalid xyz file")

        atom_count = int(lines[0])
        atom_lines = lines[2:]
        comment = lines[1]

        if atom_count < 0:
            raise ValueError("Invalid number of atoms")
        
        if atom_count != len(atom_lines):
            raise ValueError("Atom count and data do not match")
        
        atom_list: list[Atom] = []
        for line in atom_lines:
            symbol, x_str, y_str, z_str = line.split()
            x, y, z = float(x_str), float(y_str), float(z_str)
            atom_list.append(Atom(symbol, x, y, z))
        
        atoms: tuple[Atom, ...] = tuple(atom_list)
        parsed_file = Molecule(atoms, comment)
    return parsed_file
