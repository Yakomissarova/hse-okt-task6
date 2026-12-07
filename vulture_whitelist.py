"""Public API entries retained for external users; see report V1.

This file is static input to Vulture; it is not executed.
"""

from ru.hse.OperationResponse import OperationResponse as R
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.client.ApiClient import ApiClient
from ru.hse.client.Client import Client

Client
Client.get_account_manager
ApiClient.ping
IAuthorizationSource.ping
R.ACCOUNT_MANAGER_RESPONSE
R.NO_USER_INCORRECT_PASSWORD_RESPONSE
R.UNDEFINED_ERROR_RESPONSE
R.SUCCEED_RESPONSE
R.NO_MONEY_RESPONSE
R.ENCODING_ERROR_RESPONSE
R.ALREADY_INITIATED_RESPONSE
R.NULL_ARGUMENT_EXCEPTION
