import os
import time
import pytest
from subprocess import Popen, PIPE, TimeoutExpired
import shutil
from pathlib import Path
from secrets import randbelow

from ru.hse.client.Client import Client


def _wait_server(process, log_path: Path, timeout_s: float = 12.0) -> None:
    deadline = time.monotonic() + timeout_s
    while time.monotonic() < deadline:
        log = log_path.read_text(encoding="utf-8", errors="replace")
        if process.poll() is not None:
            raise RuntimeError(f"Java server exited during startup:\n{log}")
        # Server.main prints this only after every HTTP route is registered.
        if "Enter stop to stop a server:" in log:
            return
        time.sleep(0.1)
    raise RuntimeError(f"Server did not become ready within {timeout_s}s:\n{log}")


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
        data_dir = tmp_path_factory.mktemp("java-data")
        with log_path.open("w", encoding="utf-8") as log:
            process = Popen(
                [java, "-jar", str(server_dir / "HomeTask04Java.jar")],
                cwd=str(data_dir),
                stdin=PIPE,
                stdout=log,
                stderr=log,
                text=True,
                shell=False,
            )
            try:
                _wait_server(process, log_path)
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
        assert account.active_session is not None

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
