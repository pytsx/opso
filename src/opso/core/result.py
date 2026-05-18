from typing import Literal
from dataclasses import dataclass

@dataclass(frozen=True)
class Error:
  message: str

Status = Literal["ok", "created", "failed"]

@dataclass(frozen=True)
class Result[I, O]:
  payload: I
  output: O
  status: Status

  @staticmethod
  def ok[I, O](payload: I, value: O) -> "Result[I, O]":
    return Result[I, O](payload, value, "ok")

  @staticmethod
  def created[I, O](payload: I, value: O) -> "Result[I, O]":
    return Result[I, O](payload, value, "created")

  @staticmethod
  def failed[I](payload: I, message: str) -> "Result[I, Error]":
    return Result[I, Error](payload, Error(message), "failed")