from starlette.requests import Request
from typing import Callable, Awaitable, Any, Protocol, runtime_checkable

@runtime_checkable
class Encoder(Protocol):
  def encode(self) -> tuple[Any, str, Exception | None]:...

HandlerFunc = Callable[[Request], Awaitable[Encoder] | Encoder]
