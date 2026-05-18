from typing import Any

from .executable import Executable
from .sequence import Sequence

from .result import Result

from ..sdk.safe import safe_call

def run_executable(executable: Executable, payload: Any) -> Result[Any, Any]:
  current: Any = payload

  if isinstance(executable, Sequence):
    for child in executable.children:
      if not child.enabled():
        continue

      result = run_executable(child, current)

      if result.status == "failed":
        return result

      current = result.output

    return Result.ok(payload, current)

  return safe_call(executable.run, payload)