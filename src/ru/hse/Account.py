from typing import Optional

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.OperationResponse import OperationResponse


class Account:
    def __init__(self, login: str):
        self.storage: Optional[IAccountDataSource] = None
        self.login = login
        self.active_session: Optional[int] = None

    def get_login(self) -> str:
        return self.login

    def get_active_session(self) -> Optional[int]:
        return self.active_session

    @staticmethod
    def _checked_response(
        response: OperationResponse, balance_codes: tuple[int, ...]
    ) -> OperationResponse:
        errors = {
            OperationResponse.CONNECTION_ERROR: (
                OperationResponse.CONNECTION_ERROR_RESPONSE
            ),
            OperationResponse.INCORRECT_SESSION: (
                OperationResponse.INCORRECT_SESSION_RESPONSE
            ),
            OperationResponse.NOT_LOGGED: OperationResponse.NOT_LOGGED_RESPONSE,
        }
        if response.code in errors:
            return errors[response.code]
        if response.code == OperationResponse.UNDEFINED_ERROR:
            return response
        if response.code in balance_codes and isinstance(response.body, float):
            return OperationResponse(response.code, response.body)
        return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)

    def withdraw(self, amount: float) -> OperationResponse:
        if self.storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE
        return self._checked_response(
            self.storage.withdraw(self.login, self.active_session, amount),
            (OperationResponse.SUCCEED, OperationResponse.NO_MONEY),
        )

    def deposit(self, amount: float) -> OperationResponse:
        if self.storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE
        return self._checked_response(
            self.storage.deposit(self.login, self.active_session, amount),
            (OperationResponse.SUCCEED,),
        )

    def get_balance(self) -> OperationResponse:
        if self.storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE
        return self._checked_response(
            self.storage.get_balance(self.login, self.active_session),
            (OperationResponse.SUCCEED,),
        )

    def init_data_storage(self, accounts_data: Optional[IAccountDataSource]) -> None:
        self.storage = accounts_data
