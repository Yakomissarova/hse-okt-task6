import ipaddress
from pathlib import Path
import re
import shutil

# Only the validated argv-based ping below uses subprocess. See report S2.
import subprocess  # nosec B404

import requests

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationResponse import OperationResponse as R


class ApiClient(IAccountDataSource, IAuthorizationSource):
    def __init__(self, url: str):
        self.connection_uri = url.rstrip("/")

    def _post(self, endpoint: str, data: dict[str, str | int | float]) -> R:
        try:
            response = requests.post(
                f"{self.connection_uri}{endpoint}",
                json=data,
                headers={"Content-Type": "application/json"},
                timeout=(3.05, 10.0),
                verify=True,
            )
            response.raise_for_status()
            return R.from_string(response.text)
        except requests.ConnectionError as error:
            return R(R.CONNECTION_ERROR, str(error))
        except requests.RequestException as error:
            return R(R.UNDEFINED_ERROR, str(error))

    def withdraw(self, login: str, session: int, balance: float) -> R:
        return self._post(
            "/account/withdraw", {"login": login, "session": session, "amount": balance}
        )

    def deposit(self, login: str, session: int, balance: float) -> R:
        return self._post(
            "/account/deposit", {"login": login, "session": session, "amount": balance}
        )

    def get_balance(self, login: str, session: int) -> R:
        return self._post("/account/balance", {"login": login, "session": session})

    def register(self, login: str, password: str) -> R:
        return self._post("/register", {"login": login, "password": password})

    def login(self, login: str, password: str) -> R:
        return self._post("/login", {"login": login, "password": password})

    def logout(self, login: str, active_session: int) -> R:
        return self._post(
            "/account/logout", {"login": login, "session": active_session}
        )

    @staticmethod
    def _validate_host(host: str) -> None:
        try:
            ipaddress.ip_address(host)
            return
        except ValueError:
            labels = host.rstrip(".").split(".")
        if len(host) > 253 or not all(
            re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,61}[A-Za-z0-9])?", label)
            for label in labels
        ):
            raise ValueError("Expected an IP address or DNS hostname")

    def ping(self, host: str, retry_count: int) -> bool:
        self._validate_host(host)
        if retry_count < 1:
            raise ValueError("retry_count must be positive")
        executable = shutil.which("ping")
        if executable is None:
            raise FileNotFoundError("ping executable was not found")
        command = [str(Path(executable).resolve()), "-c", str(retry_count), host]
        # B603: validated hostname; absolute executable; argv, no shell. See report S2.
        result = subprocess.run(  # nosec B603
            command, check=False, capture_output=True, timeout=retry_count * 5 + 5
        )
        return result.returncode == 0
