from typing import Any
from ..core.executable import Executable
from ..core.sequence import Sequence

from ..sdk.safe import safe_call

import pandas as pd 

class Dataframe(Sequence[Any, pd.DataFrame]):
  def __init__(
    self, 
    *children: Sequence[pd.DataFrame, pd.DataFrame], 
    sources: list[Sequence[Any, Any]] | None= None
  ):
    self.sources: list[Sequence[Any, Any]] = sources or []
    super().__init__(*children)
    
  def run(self, value: Any) -> pd.DataFrame:
    df = pd.DataFrame()
    
    resource = value 
    for source in self.sources:
      if isinstance(source, Sequence) and source.enabled():
          resource = safe_call(source.run, resource)
    
    if isinstance(resource, pd.DataFrame):
      df = resource
    elif isinstance(resource, dict):
      df = pd.DataFrame(resource)
    elif isinstance(value, dict):
      df = pd.DataFrame(value)

    for child in self.children:
      if child.enabled():
        partial = safe_call(child.run, df)
        if isinstance(partial, pd.DataFrame):
          df = partial

    return df 
