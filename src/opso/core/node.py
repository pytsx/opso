from .executable import Executable
from abc import abstractmethod

from .result import Result

class Node[I, O](Executable):

  @abstractmethod
  def run(self, arg: I) -> Result[I, O]:...

  def complete(self):
    self.isComplete = True
 