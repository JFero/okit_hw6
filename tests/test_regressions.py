import subprocess
from unittest.mock import Mock, patch

import pytest
import requests

from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationResponse import OperationResponse as R
from ru.hse.client.AccountManager import AccountManager
from ru.hse.client.ApiClient import ApiClient


def test_response_with_body_is_printable():
    assert str(R(R.SUCCEED, 1.5)) == "SUCCEED[1.5]"


def test_zero_session_register_and_logout():
    auth = Mock(spec=IAuthorizationSource)
    auth.register.return_value = R(R.SUCCEED, 0)
    auth.logout.return_value = R(R.SUCCEED)
    manager = AccountManager(auth, Mock(spec=IAccountDataSource))
    account = manager.register("user", "test-value")
    assert account is not None
    assert account.active_session == 0
    assert manager.logout(account)
    auth.logout.assert_called_once_with("user", 0)


def test_deposit_incorrect_session():
    account = Account("user")
    account.active_session = 0
    storage = Mock(spec=IAccountDataSource)
    storage.deposit.return_value = R(R.INCORRECT_SESSION)
    account.init_data_storage(storage)
    assert account.deposit(10.0).code == R.INCORRECT_SESSION


@pytest.mark.parametrize(
    "method,args",
    [
        ("withdraw", ("user", 0, 1.0)),
        ("deposit", ("user", 0, 1.0)),
        ("get_balance", ("user", 0)),
        ("register", ("user", "test-value")),
        ("login", ("user", "test-value")),
        ("logout", ("user", 0)),
    ],
)
def test_http_requests_have_timeout_and_tls_verification(method, args):
    with patch("ru.hse.client.ApiClient.requests.post") as post:
        post.return_value.text = "0"
        result = getattr(ApiClient("https://example.test"), method)(*args)
        assert result.code == R.SUCCEED
        assert post.call_args.kwargs["timeout"] == 10
        assert post.call_args.kwargs.get("verify", True) is True


def test_http_connection_error():
    with patch(
        "ru.hse.client.ApiClient.requests.post",
        side_effect=requests.ConnectionError("offline"),
    ):
        assert (
            ApiClient("https://example.test").withdraw("user", 0, 1.0).code
            == R.CONNECTION_ERROR
        )


def test_ping_uses_argument_list_and_no_shell():
    with patch(
        "ru.hse.client.ApiClient.shutil.which", return_value="/usr/bin/ping"
    ), patch("ru.hse.client.ApiClient.subprocess.Popen") as popen:
        ApiClient("unused").ping_server("localhost; echo unsafe")
        assert popen.call_args.args[0][-1] == "localhost; echo unsafe"
        assert popen.call_args.kwargs["shell"] is False


def test_ping_rejects_option_injection():
    with patch("ru.hse.client.ApiClient.shutil.which", return_value="/usr/bin/ping"):
        with pytest.raises(ValueError):
            ApiClient("unused").ping_server("-f")


def test_ping_retries_after_timeout_and_reaps_process():
    client = ApiClient("unused")
    process = Mock()
    process.wait.side_effect = [subprocess.TimeoutExpired("ping", 10), 0, 0]
    context = Mock()
    context.__enter__ = Mock(return_value=process)
    context.__exit__ = Mock(return_value=False)
    with patch.object(client, "ping_server", return_value=context) as ping:
        assert client.ping("localhost", 2)
        assert ping.call_count == 2
        process.kill.assert_called_once()
