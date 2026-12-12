from collections.abc import Iterator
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

    def __len__(self) -> int:
        return len(self.atoms)

    def __iter__(self) -> Iterator[Atom]:
        return iter(self.atoms)
    
    def __getitem__(self, index: int | slice) -> Atom | tuple[Atom, ...]:
        return self.atoms[index]

    def __repr__(self) -> str:
        return f"Molecule: {self.atoms}, Comment: {self.comment!r}"
    