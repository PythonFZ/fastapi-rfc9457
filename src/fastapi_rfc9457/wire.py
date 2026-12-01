"""A problem type's documented wire model, built without fastapi."""

from __future__ import annotations

import dataclasses
from typing import Any, Literal

from pydantic import BaseModel, ConfigDict, create_model

from .models import ProblemDetail
from .problem import Problem, extension_fields

_WIRE_CACHE: dict[type[Problem], type[BaseModel]] = {}


class _WireBase(ProblemDetail):
    """Closed variant of :class:`ProblemDetail`: a documented type's extensions are known."""

    model_config = ConfigDict(extra="forbid")


def _literal(value: object) -> Any:
    return Literal[value]  # type: ignore[valid-type]


def wire_model(cls: type[Problem]) -> type[BaseModel]:
    """Return the wire model of `cls`: closed, with ``type`` and ``status`` const.

    Parameters
    ----------
    cls : type[Problem]
        The authored problem type.

    Returns
    -------
    type[BaseModel]
        One model per type, named ``cls.__name__``.
    """
    cached = _WIRE_CACHE.get(cls)
    if cached is not None:
        return cached
    defaults = {f.name: f.default for f in dataclasses.fields(cls)}
    fields: dict[str, Any] = {
        name: (typ, ... if defaults[name] is dataclasses.MISSING else defaults[name])
        for name, typ in extension_fields(cls).items()
    }
    model = create_model(  # type: ignore[call-overload]
        cls.__name__,
        __base__=_WireBase,
        type=(_literal(cls.type), cls.type),
        status=(_literal(cls.status), cls.status),
        title=(str, cls.title),
        **fields,
    )
    model.__problem_source__ = cls  # type: ignore[attr-defined]
    _WIRE_CACHE[cls] = model
    return model
