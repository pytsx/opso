from typing import Any
from .handler import Encoder

class JSONEncoder(Encoder):
  def __init__(self, data: Any):
    self.data = data

  def encode(self) -> tuple[Any, str, Exception | None]:
    return self.data, "application/json", None