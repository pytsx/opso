from typing import Any

from .executable import Executable

class Sequence[I, O](Executable):
  def __init__(self, *children: Executable):
    self.children: list[Executable] = list(children)
