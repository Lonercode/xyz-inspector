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
