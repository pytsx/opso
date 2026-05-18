from typing import Callable

from .handler import HandlerFunc

MidFunc = Callable[[HandlerFunc], HandlerFunc]

def applyMiddlewares(mids: list[MidFunc], handler: HandlerFunc) -> HandlerFunc:

  for mid in reversed(mids):
    handler = mid(handler)

  return handler
