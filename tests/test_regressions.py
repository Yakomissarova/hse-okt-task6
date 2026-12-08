"""Behavioural regressions for the defects found by static analysis."""

import base64
from types import SimpleNamespace
from unittest.mock import Mock, create_autospec

import pytest
import requests

from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse as R
from ru.hse.client.AccountManager import AccountManager
from ru.hse.client.ApiClient import ApiClient


@pytest.mark.parametrize("body", ["detail", 42, R(R.NOT_LOGGED)])
def test_response_str_with_body(body):
    assert str(R(R.UNDEFINED_ERROR, body)) == f"UNDEFINED ERROR[{body}]"


def test_exception_keeps_response_and_formats_it():
    response = R(R.NO_MONEY, 12.0)
    error = OperationException(response)
    assert error.response is response
    assert str(error) == "NOT ENOUGH MONEYS ON BALANCE[12.0]"
    assert error.to_result_string() == response.to_result_string()


@pytest.mark.parametrize("text", ["oops", "-1", "0|9|body", "0|2|bad", "0|", "0|1"])
def test_malformed_response_is_reported_with_original_input(text):
    response = R.from_string(text)
    assert response.code == R.UNDEFINED_ERROR
    assert response.body == text


@pytest.mark.parametrize("text, code", [("0", R.SUCCEED), ("11", R.CONNECTION_ERROR)])
def test_plain_response_code(text, code):
    response = R.from_string(text)
    assert response.code == code
    assert response.body is None


def test_text_and_nested_response_preserve_delimiters():
    response = R.from_string("4|3|5|1|a|b")
    assert response.code == R.INCORRECT_RESPONSE
    assert isinstance(response.body, R)
    assert response.body.code == R.UNDEFINED_ERROR
    assert response.body.body == "a|b"
    assert response.to_result_string() == "4|3|5|1|a|b"


def test_outbound_binary_serialization_keeps_original_pickle_bytes():
    assert (
        R(0, 42).to_result_string()
        == "0|2|" + base64.b64encode(b"\x80\x04K*.").decode()
    )


@pytest.mark.parametrize(
    "method,args,endpoint,payload",
    [
        (
            "withdraw",
            ("alice", 7, 2.0),
            "/account/withdraw",
            {"login": "alice", "session": 7, "amount": 2.0},
        ),
        (
            "deposit",
            ("alice", 7, 2.0),
            "/account/deposit",
            {"login": "alice", "session": 7, "amount": 2.0},
        ),
        (
            "get_balance",
            ("alice", 7),
            "/account/balance",
            {"login": "alice", "session": 7},
        ),
        (
            "register",
            ("alice", "synthetic"),
            "/register",
            {"login": "alice", "password": "synthetic"},
        ),
        (
            "login",
            ("alice", "synthetic"),
            "/login",
            {"login": "alice", "password": "synthetic"},
        ),
        ("logout", ("alice", 7), "/account/logout", {"login": "alice", "session": 7}),
    ],
)
def test_api_keeps_endpoint_payload_tls_and_timeout(
    monkeypatch, method, args, endpoint, payload
):
    http = Mock()
    http.return_value = SimpleNamespace(text="0", raise_for_status=lambda: None)
    monkeypatch.setattr(requests, "post", http)
    response = getattr(ApiClient("https://bank.example/"), method)(*args)
    assert response.code == R.SUCCEED
    http.assert_called_once_with(
        f"https://bank.example{endpoint}",
        json=payload,
        headers={"Content-Type": "application/json"},
        timeout=(3.05, 10.0),
        verify=True,
    )


@pytest.mark.parametrize(
    "error,expected",
    [
        (requests.ConnectionError("offline"), R.CONNECTION_ERROR),
        (requests.Timeout("slow"), R.UNDEFINED_ERROR),
        (requests.HTTPError("status"), R.UNDEFINED_ERROR),
        (TypeError("unsupported JSON value"), R.UNDEFINED_ERROR),
        (ValueError("invalid request data"), R.UNDEFINED_ERROR),
    ],
)
def test_api_maps_network_errors(monkeypatch, error, expected):
    monkeypatch.setattr(requests, "post", Mock(side_effect=error))
    response = ApiClient("https://bank.example").get_balance("alice", 7)
    assert response.code == expected
    assert response.body == str(error)


@pytest.mark.parametrize("host", ["-c", "x;touch owned", "$(id)", "a b", "", "a..b"])
def test_ping_rejects_untrusted_host_before_launch(monkeypatch, host):
    launch = Mock()
    monkeypatch.setattr("ru.hse.client.ApiClient.subprocess.run", launch)
    with pytest.raises(ValueError):
        ApiClient("https://bank.example").ping(host, 1)
    launch.assert_not_called()


def test_ping_uses_absolute_executable_argv_and_retry_count(monkeypatch):
    monkeypatch.setattr(
        "ru.hse.client.ApiClient.shutil.which", lambda name: "/usr/bin/ping"
    )
    launch = Mock(return_value=SimpleNamespace(returncode=0))
    monkeypatch.setattr("ru.hse.client.ApiClient.subprocess.run", launch)
    assert ApiClient("https://bank.example").ping("127.0.0.1", 2) is True
    args, kwargs = launch.call_args
    assert args[0][1:] == ["-c", "2", "127.0.0.1"]
    assert args[0][0].startswith("/")
    assert kwargs["timeout"] == 15
    assert "shell" not in kwargs


def test_ping_missing_executable(monkeypatch):
    monkeypatch.setattr("ru.hse.client.ApiClient.shutil.which", lambda name: None)
    with pytest.raises(FileNotFoundError):
        ApiClient("https://bank.example").ping("localhost", 1)


def test_ping_requires_positive_retry_count():
    with pytest.raises(ValueError):
        ApiClient("https://bank.example").ping("localhost", 0)


@pytest.mark.parametrize("operation", ["call_login", "call_register"])
def test_auth_rejects_non_integer_session(operation):
    auth = create_autospec(IAuthorizationSource)
    data = create_autospec(IAccountDataSource)
    getattr(auth, "login" if operation == "call_login" else "register").return_value = (
        R(R.SUCCEED, "7")
    )
    response = getattr(AccountManager(auth, data), operation)("alice", "synthetic")
    assert response.code == R.INCORRECT_RESPONSE


def test_unexpected_logout_response_is_wrapped_and_recorded():
    auth = create_autospec(IAuthorizationSource)
    data = create_autospec(IAccountDataSource)
    auth.login.return_value = R(R.SUCCEED, 7)
    auth.logout.return_value = R(999)
    manager = AccountManager(auth, data)
    account = manager.login("alice", "synthetic")
    assert manager.logout(account) is False
    response = manager.get_exceptions()[-1].response
    assert response.code == R.INCORRECT_RESPONSE
    assert response.body.code == 999


def test_get_exceptions_returns_an_independent_snapshot():
    manager = AccountManager(
        create_autospec(IAuthorizationSource), create_autospec(IAccountDataSource)
    )
    manager.register_exception(OperationException(R(R.CONNECTION_ERROR)))
    snapshot = manager.get_exceptions()
    snapshot.clear()
    assert len(manager.get_exceptions()) == 1


@pytest.mark.parametrize("operation", ["deposit", "withdraw", "get_balance"])
def test_missing_storage_takes_priority_over_missing_session(operation):
    account = Account("alice")
    args = () if operation == "get_balance" else (1.0,)
    response = getattr(account, operation)(*args)
    assert response is R.CONNECTION_ERROR_RESPONSE


@pytest.mark.parametrize("operation", ["deposit", "withdraw", "get_balance"])
def test_bad_numeric_body_is_not_a_success(operation):
    account = Account("alice")
    account.active_session = 7
    storage = create_autospec(IAccountDataSource)
    getattr(storage, operation).return_value = R(R.SUCCEED, "not-a-number")
    account.init_data_storage(storage)
    args = () if operation == "get_balance" else (1.0,)
    assert getattr(account, operation)(*args).code == R.INCORRECT_RESPONSE


@pytest.mark.parametrize("operation", ["register", "login"])
def test_zero_is_a_valid_server_session(operation):
    auth = create_autospec(IAuthorizationSource)
    data = create_autospec(IAccountDataSource)
    getattr(auth, operation).return_value = R(R.SUCCEED, 0)
    auth.logout.return_value = R(R.SUCCEED)
    manager = AccountManager(auth, data)
    account = getattr(manager, operation)("alice", "synthetic")
    assert account is not None
    assert account.active_session == 0
    assert manager.logout(account) is True
    auth.logout.assert_called_once_with("alice", 0)


def test_register_wraps_unexpected_server_code_without_type_error():
    auth = create_autospec(IAuthorizationSource)
    data = create_autospec(IAccountDataSource)
    server_response = R(R.ALREADY_INITIATED)
    auth.register.return_value = server_response
    manager = AccountManager(auth, data)
    assert manager.register("alice", "synthetic") is None
    response = manager.get_exceptions()[-1].response
    assert response.code == R.INCORRECT_RESPONSE
    assert response.body is server_response
