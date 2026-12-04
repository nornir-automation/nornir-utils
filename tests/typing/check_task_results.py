"""Types that callers of the nornir-utils tasks get from Nornir.run and Task.run.

mypy checks this file (``make mypy``); it is never run. Each ``assert_type`` fails the
check if a task's return annotation stops giving the expected result type.
"""

from __future__ import annotations

from typing import TYPE_CHECKING, Any

from nornir.core.task import AggregatedResult, MultiResult
from typing_extensions import assert_type

from nornir_utils.plugins.tasks.data import echo_data, load_json, load_yaml
from nornir_utils.plugins.tasks.files import write_file
from nornir_utils.plugins.tasks.networking import atcp_ping, tcp_ping

if TYPE_CHECKING:
    from nornir.core import Nornir
    from nornir.core.task import Task


def check_nornir_run(nr: Nornir) -> None:
    """Check the results of the tasks run across the inventory."""
    ping = nr.run(task=tcp_ping, ports=[22, 443])
    assert_type(ping, AggregatedResult[dict[int, bool]])
    assert_type(ping["r1"].result, dict[int, bool])

    # echo_data takes ``**kwargs: Any``. When a task's signature contains Any, several
    # overloads of Nornir.run match and mypy gives Any. Pyright gives dict[str, Any].
    assert_type(nr.run(task=echo_data, x=1)["r1"].result, Any)
    assert_type(nr.run(task=load_json, file="data.json")["r1"].result, Any)
    assert_type(nr.run(task=load_yaml, file="data.yaml")["r1"].result, Any)
    assert_type(nr.run(task=write_file, filename="out.txt", content="")["r1"].result, None)


def check_task_run(task: Task) -> None:
    """Check the results of the tasks run as subtasks."""
    ping = task.run(task=tcp_ping, ports=[22])
    assert_type(ping, MultiResult[dict[int, bool]])
    assert_type(ping.result, dict[int, bool])


async def check_nornir_arun(nr: Nornir) -> None:
    """Check the results of the asynchronous tasks run across the inventory."""
    ping = await nr.arun(task=atcp_ping, ports=[22, 443])
    assert_type(ping, AggregatedResult[dict[int, bool]])
    assert_type(ping["r1"].result, dict[int, bool])


async def check_task_arun(task: Task) -> None:
    """Check the results of the asynchronous tasks run as subtasks."""
    ping = await task.arun(task=atcp_ping, ports=[22])
    assert_type(ping, MultiResult[dict[int, bool]])
    assert_type(ping.result, dict[int, bool])
