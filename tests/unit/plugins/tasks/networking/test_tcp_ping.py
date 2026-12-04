"""Tests for the tcp_ping and atcp_ping tasks."""

from __future__ import annotations

import asyncio
import socket
import time
from typing import TYPE_CHECKING

import pytest
from nornir.plugins.runners import AsyncioRunner

from nornir_utils.plugins.tasks.networking import atcp_ping, tcp_ping

if TYPE_CHECKING:
    from collections.abc import Iterator

    from nornir.core import Nornir
    from nornir.core.task import Result, Task

# TEST-NET-1 (RFC 5737) is never routed, so a connection attempt gets no answer.
UNREACHABLE_HOST = "192.0.2.1"


@pytest.fixture
def open_port() -> Iterator[int]:
    """Listen on a local TCP port and return its number."""
    with socket.socket() as server:
        server.bind(("127.0.0.1", 0))
        server.listen()
        yield server.getsockname()[1]


@pytest.fixture
def closed_port() -> int:
    """Return a local TCP port that nothing listens on."""
    with socket.socket() as server:
        server.bind(("127.0.0.1", 0))
        port: int = server.getsockname()[1]
    return port


def test_tcp_ping(nr: Nornir, open_port: int, closed_port: int) -> None:
    """Report an open port as True and a closed port as False."""
    result = nr.run(tcp_ping, ports=[open_port, closed_port], host="127.0.0.1")

    assert len(result) > 0
    for r in result.values():
        assert r.result == {open_port: True, closed_port: False}


def test_atcp_ping(nr: Nornir, open_port: int, closed_port: int) -> None:
    """Report an open port as True and a closed port as False."""
    anr = nr.with_runner(AsyncioRunner())

    result = asyncio.run(anr.arun(atcp_ping, ports=[open_port, closed_port], host="127.0.0.1"))

    assert len(result) > 0
    for r in result.values():
        assert not r.failed
        assert r.result == {open_port: True, closed_port: False}


def test_atcp_ping_single_port(nr: Nornir, open_port: int) -> None:
    """Accept a single port number instead of a list, as tcp_ping does."""
    anr = nr.with_runner(AsyncioRunner())

    result = asyncio.run(anr.arun(atcp_ping, ports=open_port, host="127.0.0.1"))

    for r in result.values():
        assert r.result == {open_port: True}


@pytest.mark.parametrize("ports", ["22", [22, "443"], None])
def test_atcp_ping_invalid_ports(nr: Nornir, ports: object) -> None:
    """Fail the host when ``ports`` is not an integer or a list of integers."""
    anr = nr.with_runner(AsyncioRunner())

    result = asyncio.run(anr.arun(atcp_ping, ports=ports, host="127.0.0.1"))

    assert len(result) > 0
    for r in result.values():
        assert r.failed
        assert isinstance(r.exception, ValueError)


def test_atcp_ping_unresolvable_host(nr: Nornir) -> None:
    """Report False when the host name does not resolve."""
    anr = nr.with_runner(AsyncioRunner())

    result = asyncio.run(anr.arun(atcp_ping, ports=[22], host="does-not-exist.invalid"))

    for r in result.values():
        assert r.result == {22: False}


def test_atcp_ping_checks_ports_concurrently(nr: Nornir) -> None:
    """Wait for one timeout in total, not one timeout for each port."""
    anr = nr.with_runner(AsyncioRunner())
    ports = [1001, 1002, 1003, 1004]
    timeout = 1

    start = time.monotonic()
    result = asyncio.run(anr.arun(atcp_ping, ports=ports, timeout=timeout, host=UNREACHABLE_HOST))
    elapsed = time.monotonic() - start

    for r in result.values():
        assert r.result == dict.fromkeys(ports, False)
    assert elapsed < timeout * 2


def test_atcp_ping_without_hostname(nr: Nornir, open_port: int) -> None:
    """Fail the host instead of testing the ports of the local machine."""
    anr = nr.with_runner(AsyncioRunner())

    async def ping_without_hostname(task: Task) -> Result[dict[int, bool]]:
        task.host.hostname = None
        return await atcp_ping(task, ports=[open_port])

    result = asyncio.run(anr.arun(ping_without_hostname))

    assert len(result) > 0
    for r in result.values():
        assert r.failed
        assert isinstance(r.exception, ValueError)
