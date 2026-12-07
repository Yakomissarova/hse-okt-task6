"""Only dynamic mock configuration and the autouse pytest fixture. See report V2."""

from unittest.mock import Mock
from requests import Session
from tests.ru.hse.client.TestServerClientSystem import TestServerClientSystem

Mock.return_value
Mock.side_effect
TestServerClientSystem.server_for_tests

# requests consumes this option internally when preparing a request.
Session().trust_env
