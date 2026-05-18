from inspect import isawaitable

from starlette.applications import Starlette
from starlette.requests import Request as StarletteRequest
from starlette.responses import Response, JSONResponse
from starlette.routing import Route

from .handler import HandlerFunc
from .mid import applyMiddlewares, MidFunc

Request = StarletteRequest

class Web(Starlette):
  def __init__(self, addr: str, *mids: MidFunc):
    self.addr = addr
    self.mids = list(mids)
    super().__init__()

  def handlerFunc(self, method: str, path: str, handler: HandlerFunc, *mids: MidFunc):
    final_handler = applyMiddlewares([*self.mids, *mids], handler)

    async def endpoint(r: Request) -> Response:
      result = final_handler(r)

      if isawaitable(result):
        result = await result 

      data, content_type, err = result.encode()

      if err:
        return JSONResponse(
          {"error": str(err)},
          status_code=500
        )

      if content_type == "application/json":
        return JSONResponse(data)
    
      return Response(
        content=data,
        media_type=content_type
      )
    
    self.routes.append(Route(path, endpoint, methods=[method]))
