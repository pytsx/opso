from ..core import Node 

from ..foundation.web import Request

from typing import Callable, Awaitable
from inspect import isawaitable

class ParseRequest[O](Node[Request, O]):
  def __init__(self, func: Callable[[Request], O | Awaitable[O]] = lambda _: None):
    self.func = func 

  async def run(self, req: Request) -> O:
    res = self.func(req)
    if isawaitable(res):
      res = await res 

    return res   
 