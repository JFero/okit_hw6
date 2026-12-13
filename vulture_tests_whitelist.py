"""Names read dynamically by pytest and unittest.mock, not dead assignments."""
from unittest.mock import Mock

Mock.return_value
Mock.side_effect
Mock.__enter__
Mock.__exit__
# pytest discovers this autouse fixture by its decorator.
server_for_tests
