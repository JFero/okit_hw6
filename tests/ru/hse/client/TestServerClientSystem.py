import os
import time
import socket
import pytest
from subprocess import Popen, PIPE, TimeoutExpired
import shutil
from pathlib import Path
from secrets import randbelow

from ru.hse.client.Client import Client


def _wait_port(host: str, port: int, timeout_s: float = 10.0) -> None:
    deadline = time.time() + timeout_s
    while time.time() < deadline:
        try:
            with socket.create_connection((host, port), timeout=0.3):
                return
        except OSError:
            time.sleep(0.1)
    raise RuntimeError(f"Server did not start on {host}:{port} within {timeout_s}s")


class TestServerClientSystem:
    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self, tmp_path_factory):
        if os.getenv("SERVER_URL"):
            yield "external-server"
            return

        server_dir = Path(__file__).resolve().parents[4] / "server"
        java = shutil.which("java")
        if java is None:
            raise RuntimeError("JDK is required for system tests")
        log_path = tmp_path_factory.mktemp("java-server") / "server.log"
        with log_path.open("w", encoding="utf-8") as log:
            process = Popen(
                [java, "-jar", "HomeTask04Java.jar"],
                cwd=str(server_dir),
                stdin=PIPE,
                stdout=log,
                stderr=log,
                text=True,
                shell=False,
            )
            try:
                _wait_port("127.0.0.1", 7000, timeout_s=12)
                yield "local-server"
            finally:
                try:
                    process.communicate(input="stop\n", timeout=5)
                except TimeoutExpired:
                    process.kill()
                    process.communicate()

    def setup_method(self):
        self.client = Client(os.getenv("SERVER_URL", "http://localhost:7000"), None)

    def test_client_register_success(self):
        # arrange
        rand_value = randbelow(2**64)
        login = f"loginRegisterCorrect_{rand_value}"

        # act
        account = self.client.register(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session

        self.client.logout(account)

    def test_client_login_success(self):
        # arrange
        rand_value = randbelow(2**64)
        login = f"loginCorrectForRelogin_{rand_value}"
        account = self.client.register(login, "somePassword")
        self.client.logout(account)

        # act
        account = self.client.login(login, "somePassword")

        # assert
        assert account is not None
        assert account.active_session

        self.client.logout(account)
