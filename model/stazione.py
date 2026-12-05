from dataclasses import dataclass


@dataclass
class Stazione:
    id : int
    nome: str
    localita: str
    altitudine: int
    binari: int
    attiva: int

    def __str__(self):
        return f"[{self.id}] {self.nome} ({self.localita})"


    def __eq__(self, other):
        return isinstance(other, Stazione) and self.id == other.id

    def __hash__(self) -> int:
        return hash(self.id)