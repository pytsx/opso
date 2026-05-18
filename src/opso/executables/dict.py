
from typing import Any
from ..core.sequence import Sequence

class Dict(Sequence[Any, dict]):
  def __init__(self, value: dict | None = None): 
    self.value = value 
    super().__init__()
  
  def run(self, arg: Any) -> dict:
    if isinstance(self.value, dict):
      return self.value
    
    if isinstance(arg, dict):
      return arg

    return dict()
