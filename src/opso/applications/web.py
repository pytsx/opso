from typing import Any
from inspect import isawaitable

from ..core import (
  Executable,
  run_executable
)

from ..foundation.web import (
  Web,
  Encoder,
  Request,
  JSONEncoder,
  MidFunc,
)

class WebApp(Web):
  def __init__(self, addr: str = "127.0.0.1:8080", *mids: MidFunc):
    super().__init__(addr, *mids)
  
  async def handler(self, request: Request,  *executable: Executable) -> Any:
    result = request
    for node in executable:
      result = run_executable(node, result)
      if isawaitable(result):
        result = await result

    if isinstance(result, Request):
      return None

    return result

  def route(self, method: str, path: str, *executable: Executable):

    async def handler(request: Request) -> JSONEncoder:
      result = await self.handler(request, *executable)
      if isinstance(result, Encoder):
        return result
      
      if hasattr(result, "to_dict"):
        result = result.to_dict(orient="records")
      
      return JSONEncoder(result) 

    self.handlerFunc(method, path, handler)
    return self 
