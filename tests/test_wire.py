"""A problem's documented wire model, built without fastapi."""

import pydantic
import pytest

from fastapi_rfc9457 import NotFound, ProblemDetail, ValidationProblem, wire_model


def test_a_wire_model_pins_the_type_and_status_of_its_problem():
    model = wire_model(NotFound)

    properties = model.model_json_schema()["properties"]
    assert model.__name__ == "NotFound"
    assert properties["type"]["const"] == NotFound.type
    assert properties["status"]["const"] == 404


def test_a_wire_model_requires_the_extensions_its_problem_requires():
    assert "errors" in wire_model(ValidationProblem).model_json_schema()["required"]


def test_a_wire_model_refuses_a_member_its_problem_does_not_declare():
    with pytest.raises(pydantic.ValidationError):
        wire_model(NotFound).model_validate({"type": NotFound.type, "status": 404, "undeclared": 1})


def test_one_problem_reads_as_one_wire_model():
    assert wire_model(NotFound) is wire_model(NotFound)
    assert issubclass(wire_model(NotFound), ProblemDetail)
