from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class Atom:
    symbol: str
    x: float
    y: float
    z: float

@dataclass(frozen=True, slots=True)
class Molecule:
    atoms: tuple[Atom, ...]
    comment: str | None = None

    def coords_for_atom(self, symbol: str) -> tuple[tuple[float, float, float], ...]:
        normalized_symbol = symbol.strip().upper()
        return tuple(
            (atom.x, atom.y, atom.z)
            for atom in self.atoms
            if (atom.symbol).strip().upper() == normalized_symbol
        )
