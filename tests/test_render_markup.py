"""Regression tests for literal user-controlled values in human-readable output."""

from io import StringIO
from unittest.mock import patch

from rich.console import Console

from unifictl.commands import list_, show
from unifictl.domain.models import DeviceSummary, PortDescription, PortRole


def test_list_devices_renders_literal_bracketed_values() -> None:
    output = StringIO()
    summary = DeviceSummary(
        name="AP [red]",
        model="M[bold]",
        type="usw[blue]",
        mac="aa[green]",
        ip="2001:db8::1[cyan]",
        wan_ip="203.0.113.7[/red]",
    )
    with patch.object(list_, "_console", Console(file=output, width=160)):
        list_._render_devices([summary], wan=True)
    values = (summary.name, summary.model, summary.type, summary.mac, summary.ip, summary.wan_ip)
    for value in values:
        assert value in output.getvalue()


def test_show_port_renders_literal_bracketed_values() -> None:
    output = StringIO()
    description = PortDescription(
        port_idx=17,
        role=PortRole.LEADER,
        leader_port=17,
        members=(17, 18),
        override={"port_idx": 17, "name": "uplink [red]", "note": "[/bold]"},
    )
    with patch.object(show, "_console", Console(file=output, width=160)):
        show._render(description)
    rendered = output.getvalue()
    assert "members [17, 18]" in rendered
    assert "name='uplink [red]'" in rendered
    assert "note='[/bold]'" in rendered
