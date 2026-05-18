from abc import ABC

class Executable(ABC):
  def __init__(self):
    self.isComplete = False
  
  def enabled(self) -> bool:
    return True
