from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.OperationResponse import OperationResponse as R


class Account:
    def __init__(self, login: str):
        self.storage: IAccountDataSource | None = None
        self.login = login
        self.active_session: int | None = None

    def get_login(self) -> str:
        return self.login

    def get_active_session(self) -> int | None:
        return self.active_session

    @staticmethod
    def _normalize(response: R, numeric_codes: tuple[int, ...]) -> R:
        if response.code == R.CONNECTION_ERROR:
            return R.CONNECTION_ERROR_RESPONSE
        if response.code == R.NOT_LOGGED:
            return R.NOT_LOGGED_RESPONSE
        if response.code == R.UNDEFINED_ERROR:
            return response
        if response.code in numeric_codes and isinstance(response.body, float):
            return R(response.code, response.body)
        return R(R.INCORRECT_RESPONSE, response)

    def withdraw(self, amount: float) -> R:
        if self.storage is None:
            return R.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return R.NOT_LOGGED_RESPONSE
        response = self.storage.withdraw(self.login, self.active_session, amount)
        if response.code == R.INCORRECT_SESSION:
            return R.INCORRECT_SESSION_RESPONSE
        return self._normalize(response, (R.SUCCEED, R.NO_MONEY))

    def deposit(self, amount: float) -> R:
        if self.storage is None:
            return R.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return R.NOT_LOGGED_RESPONSE
        response = self.storage.deposit(self.login, self.active_session, amount)
        return self._normalize(response, (R.SUCCEED,))

    def get_balance(self) -> R:
        if self.storage is None:
            return R.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return R.NOT_LOGGED_RESPONSE
        response = self.storage.get_balance(self.login, self.active_session)
        if response.code == R.INCORRECT_SESSION:
            return R(R.INCORRECT_SESSION)
        return self._normalize(response, (R.SUCCEED,))

    def init_data_storage(self, accounts_data: IAccountDataSource | None) -> None:
        self.storage = accounts_data
