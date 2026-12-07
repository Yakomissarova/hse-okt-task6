from collections import deque
from threading import Lock
from typing import Callable

from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationException import OperationException
from ru.hse.OperationResponse import OperationResponse as R


class AccountManager:
    def __init__(
        self,
        serv: IAuthorizationSource | None,
        server_accounts_data: IAccountDataSource | None,
    ):
        self.server_auth_data: IAuthorizationSource | None = None
        self.server_accounts_data: IAccountDataSource | None = None
        self.exceptions_list: deque[OperationException] = deque()
        self.accounts_lock = Lock()
        self.exceptions_lock = Lock()
        self.active_accounts: dict[str, Account] = {}
        self.init(serv, server_accounts_data)

    @staticmethod
    def get_encoded_password(password: str | None = None) -> str | None:
        # This encoding is the existing server contract, not a password hash.
        return f"encoded_{password}" if password else None

    def init(
        self,
        auth_source: IAuthorizationSource | None,
        data_source: IAccountDataSource | None,
    ) -> None:
        if self.server_auth_data or self.server_accounts_data:
            raise OperationException(R(R.ALREADY_INITIATED))
        if auth_source is None or data_source is None:
            raise OperationException(R(R.NULL_ARGUMENT))
        self.server_auth_data = auth_source
        self.server_accounts_data = data_source

    def _record_error(self, response: R, allowed_codes: tuple[int, ...]) -> None:
        if response.code not in allowed_codes:
            response = R(R.INCORRECT_RESPONSE, response)
        self.register_exception(OperationException(response))

    def _reject_duplicate(self, active: Account, code: int) -> None:
        body = active.active_session if code == R.ALREADY_LOGGED else None
        self.register_exception(OperationException(R(code, body)))

    def _authenticate(
        self,
        login: str | None,
        password: str | None,
        operation: Callable[[str, str], R],
        duplicate_code: int,
        error_codes: tuple[int, ...],
    ) -> Account | None:
        if not login or not password:
            self.register_exception(OperationException(R(R.NULL_ARGUMENT)))
            return None
        with self.accounts_lock:
            active = self.active_accounts.get(login)
            if active is not None:
                self._reject_duplicate(active, duplicate_code)
                return None
            response = operation(login, self.get_encoded_password(password) or "")
            if response.code == R.SUCCEED and isinstance(response.body, Account):
                account = response.body
                self.active_accounts[login] = account
                return account
            self._record_error(response, error_codes)
            return None

    def register(self, login: str | None, password: str | None) -> Account | None:
        return self._authenticate(
            login,
            password,
            self.call_register,
            R.ALREADY_INITIATED,
            (
                R.CONNECTION_ERROR,
                R.UNDEFINED_ERROR,
                R.INCORRECT_RESPONSE,
                R.ALREADY_LOGGED,
            ),
        )

    def login(self, login: str | None, password: str | None) -> Account | None:
        return self._authenticate(
            login,
            password,
            self.call_login,
            R.ALREADY_LOGGED,
            (
                R.CONNECTION_ERROR,
                R.UNDEFINED_ERROR,
                R.NO_USER_INCORRECT_PASSWORD,
                R.INCORRECT_RESPONSE,
                R.ALREADY_LOGGED,
            ),
        )

    def _auth_source(self) -> IAuthorizationSource:
        if self.server_auth_data is None:
            raise OperationException(R(R.NULL_ARGUMENT))
        return self.server_auth_data

    def _account_response(
        self, login: str, response: R, error_codes: tuple[int, ...]
    ) -> R:
        if response.code != R.SUCCEED:
            if response.code in error_codes:
                return response
            return R(R.INCORRECT_RESPONSE, response)
        session = response.body
        if not isinstance(session, int):
            return R(R.INCORRECT_RESPONSE, response)
        account = Account(login)
        account.active_session = session
        account.init_data_storage(self.server_accounts_data)
        return R(R.SUCCEED, account)

    def call_register(self, login: str, password: str) -> R:
        response = self._auth_source().register(login, password)
        return self._account_response(
            login,
            response,
            (R.CONNECTION_ERROR, R.UNDEFINED_ERROR, R.ALREADY_INITIATED),
        )

    def call_login(self, login: str, password: str) -> R:
        response = self._auth_source().login(login, password)
        return self._account_response(
            login,
            response,
            (
                R.CONNECTION_ERROR,
                R.UNDEFINED_ERROR,
                R.NO_USER_INCORRECT_PASSWORD,
                R.ALREADY_LOGGED,
            ),
        )

    def call_logout(self, account: Account) -> R:
        source = self._auth_source()
        session = account.get_active_session()
        if session is None:
            return R(R.NOT_LOGGED)
        response = source.logout(account.get_login(), session)
        if response.code in (
            R.SUCCEED,
            R.CONNECTION_ERROR,
            R.UNDEFINED_ERROR,
            R.NOT_LOGGED,
            R.INCORRECT_SESSION,
        ):
            return response
        return R(R.INCORRECT_RESPONSE, response)

    def logout(self, account: Account | None) -> bool:
        if account is None or not account.get_login():
            self.register_exception(OperationException(R(R.NULL_ARGUMENT)))
            return False
        active = self.active_accounts.get(account.get_login())
        if active is None:
            self.register_exception(OperationException(R(R.NOT_LOGGED)))
            return False
        response = self.call_logout(active)
        if response.code == R.SUCCEED:
            del self.active_accounts[account.get_login()]
            return True
        self._record_error(
            response,
            (
                R.CONNECTION_ERROR,
                R.UNDEFINED_ERROR,
                R.NOT_LOGGED,
                R.INCORRECT_SESSION,
                R.INCORRECT_RESPONSE,
            ),
        )
        return False

    def register_exception(self, exception: OperationException) -> None:
        with self.exceptions_lock:
            self.exceptions_list.append(exception)

    def get_exceptions(self) -> list[OperationException]:
        with self.exceptions_lock:
            return list(self.exceptions_list)
