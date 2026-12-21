import pytest

from example_hello import greet


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        ("Alice", "Hello, Alice!"),
        ("", "Hello, !"),
        ("Маша", "Hello, Маша!"),
    ],
)
def test_greet(name: str, expected: str) -> None:
    assert greet(name) == expected
