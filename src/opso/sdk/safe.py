from typing import Any, Callable, get_type_hints, get_origin, get_args, Union

from inspect import signature

def check_type(value: Any, expected: Any) -> bool:
  if expected is Any:
    return True

  origin = get_origin(expected)
  args = get_args(expected)

  if origin is Union:
    return any(check_type(value, arg) for arg in args)

  if origin is list:
    return isinstance(value, list) and all(
      check_type(item, args[0]) for item in value
    )

  if origin is dict:
    key_type, value_type = args
    return isinstance(value, dict) and all(
      check_type(k, key_type) and check_type(v, value_type)
      for k, v in value.items()
    )

  if origin is tuple:
    return isinstance(value, tuple)

  return isinstance(value, expected)


  
def safe_call[I, O](func: Callable[[I], O], *args: I) -> O:
  try:
    bound = signature(func).bind(*args)
  except TypeError as e:
    raise e
  
  hints = get_type_hints(func)
  for name, value in bound.arguments.items():
    if name in hints and not check_type(value, hints[name]):
      raise TypeError(f"[{func.__qualname__}] invalid type {name}={type(value)} -> {name}={hints[name]}")
  return func(*args)