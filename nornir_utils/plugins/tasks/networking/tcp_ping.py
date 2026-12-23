from __future__ import annotations

import asyncio
import contextlib
import socket

from nornir.core.task import Result, Task


def _validate_ports(ports: list[int] | int) -> list[int]:
    if isinstance(ports, int):
        ports = [ports]

    if isinstance(ports, list):
        if not all(isinstance(port, int) for port in ports):
            raise ValueError("Invalid value for 'ports'")

    else:
        raise ValueError("Invalid value for 'ports'")

    return ports


def tcp_ping(
    task: Task, ports: list[int], timeout: int = 2, host: str | None = None
) -> Result[dict[int, bool]]:
    """Test connectivity to tcp ports by trying to establish a three way handshake.

    To be used for network discovery or testing.

    Arguments:
        task: Nornir task object, provided automatically when the task is run
        ports (list of int): tcp ports to ping
        timeout (int, optional): defaults to 2
        host (string, optional): defaults to ``hostname``

    Returns:
        Result object with the following attributes set:
          * result (``dict``): Contains port numbers as keys with True/False as values

    """
    ports = _validate_ports(ports)

    host = host or task.host.hostname

    result: dict[int, bool] = {}
    for port in ports:
        s = socket.socket()
        s.settimeout(timeout)
        try:
            status = s.connect_ex((host, port))
            if status == 0:
                connection = True
            else:
                connection = False
        except (socket.gaierror, socket.timeout, socket.error):
            connection = False
        finally:
            s.close()
        result[port] = connection

    return Result(host=task.host, result=result)


async def _atcp_connect(host: str, port: int, connect_timeout: float) -> bool:
    try:
        _, writer = await asyncio.wait_for(asyncio.open_connection(host, port), connect_timeout)
    except (OSError, asyncio.TimeoutError):
        return False

    writer.close()
    # The handshake succeeded; a peer that resets the connection while it is being
    # closed doesn't change the answer.
    with contextlib.suppress(OSError):
        await writer.wait_closed()
    return True


async def atcp_ping(
    task: Task,
    ports: list[int],
    timeout: int = 2,  # noqa: ASYNC109 - Match tcp_ping's per-connection timeout.
    host: str | None = None,
) -> Result[dict[int, bool]]:
    """Test connectivity to tcp ports by trying to establish a three way handshake.

    Asynchronous counterpart of :func:`tcp_ping`, to be run with ``nr.arun`` or
    ``task.arun`` (nornir 3.7 or later). The ports are tested concurrently, so the task
    takes at most ``timeout`` seconds for a host, whatever the number of ports.

    Arguments:
        task: Nornir task object, provided automatically when the task is run
        ports (list of int): tcp ports to ping
        timeout (int, optional): defaults to 2
        host (string, optional): defaults to ``hostname``

    Examples:
        Simple example::

            > await nr.arun(task=atcp_ping,
                            ports=[22, 443])

    Returns:
        Result object with the following attributes set:
          * result (``dict``): Contains port numbers as keys with True/False as values

    """
    ports = _validate_ports(ports)

    host = host or task.host.hostname
    if not host:
        # asyncio would connect to the local machine and report its ports
        raise ValueError("No 'host' given and the host has no hostname")

    connections = await asyncio.gather(*(_atcp_connect(host, port, timeout) for port in ports))

    return Result(host=task.host, result=dict(zip(ports, connections, strict=True)))
