import os
from uuid import uuid4

import pytest

from ru.hse.client.Client import Client
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse as R
from tests.support.server import running_server


class TestServerClientSystem:
    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self):
        if os.getenv("SERVER_URL"):
            yield "external-server"
            return
        with running_server():
            yield "local-server"

    def setup_method(self):
        self.client = Client(os.getenv("SERVER_URL", "http://localhost:7000"), None)

    def test_client_register_success(self):
        # arrange
        rand_value = uuid4().hex[:16]
        login = f"loginRegisterCorrect_{rand_value}"

        # act
        account = self.client.register(login, "somePassword")

        # assert
        assert account is not None
        assert isinstance(account.active_session, int)

        self.client.logout(account)

    def test_client_login_success(self):
        # arrange
        rand_value = uuid4().hex[:16]
        login = f"loginCorrectForRelogin_{rand_value}"
        account = self.client.register(login, "somePassword")
        self.client.logout(account)

        # act
        account = self.client.login(login, "somePassword")

        # assert
        assert account is not None
        assert isinstance(account.active_session, int)

        self.client.logout(account)

    def test_client_cashflow_and_relogin(self):
        login = f"cashflow_{uuid4().hex}"
        account = self.client.register(login, "test-only-passphrase")
        assert account is not None
        assert self.client.deposit(account, 100.0) == 100.0
        assert self.client.withdraw(account, 30.0) == 70.0
        with pytest.raises(OperationException) as error:
            self.client.withdraw(account, 100.0)
        assert error.value.response.code == R.NO_MONEY
        assert error.value.response.body == 70.0
        assert self.client.get_balance(account) == 70.0
        assert self.client.logout(account) is True
        with pytest.raises(OperationException) as error:
            self.client.deposit(account, 10.0)
        assert error.value.response.code == R.NOT_LOGGED
        account = self.client.login(login, "test-only-passphrase")
        assert account is not None
        assert self.client.get_balance(account) == 70.0
        assert self.client.logout(account) is True
