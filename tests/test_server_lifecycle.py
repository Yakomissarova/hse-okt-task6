"""A failed readiness check must release the server we started."""

from unittest.mock import MagicMock, Mock

import pytest

from tests.support import server


def test_readiness_failure_stops_owned_process(monkeypatch, tmp_path):
    monkeypatch.setattr(server, "SERVER", tmp_path)
    probe = MagicMock()
    probe.__enter__.return_value = probe
    probe.__exit__.return_value = False
    monkeypatch.setattr(server.socket, "socket", Mock(return_value=probe))
    monkeypatch.setattr(server, "java_executable", lambda: "/controlled/java")
    process = Mock()
    process.poll.return_value = None
    monkeypatch.setattr(server.subprocess, "Popen", Mock(return_value=process))
    monkeypatch.setattr(
        server, "wait_ready", Mock(side_effect=RuntimeError("startup failed"))
    )
    with pytest.raises(RuntimeError, match="startup failed"):
        with server.running_server():
            pytest.fail("The server must not be yielded")
    process.stdin.write.assert_called_once_with("stop\n")
    process.wait.assert_called_once_with(timeout=5)
    process.stdin.close.assert_called_once()


def test_busy_port_does_not_launch_another_server(monkeypatch):
    probe = MagicMock()
    probe.__enter__.return_value = probe
    probe.__exit__.return_value = False
    probe.bind.side_effect = OSError("address already in use")
    monkeypatch.setattr(server.socket, "socket", Mock(return_value=probe))
    launch = Mock()
    monkeypatch.setattr(server.subprocess, "Popen", launch)
    with pytest.raises(OSError, match="address already in use"):
        with server.running_server():
            pytest.fail("The server must not be yielded")
    launch.assert_not_called()
