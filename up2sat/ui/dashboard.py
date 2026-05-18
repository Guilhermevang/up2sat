import time
from datetime import datetime, timezone

from rich.console import Console
from rich.layout import Layout
from rich.live import Live
from rich.panel import Panel
from rich.table import Table
from rich.text import Text

from up2sat.core import Satellite
from up2sat.services.tracker import compute_position, compute_trajectory
from up2sat.ui.map import render_map

console = Console()

_REFRESH_RATE = 2

# trajetória recalculada a cada N ciclos (não precisa atualizar todo segundo)
_TRAJECTORY_REFRESH_CYCLES = 30


def _colored_map(satellite: Satellite, trajectory: list[tuple[float, float]]) -> Text:
    if not satellite.position:
        return Text("calculando...", style="dim")

    grid, sat_col, sat_row, track = render_map(satellite.position, trajectory)
    text = Text()

    for r, row in enumerate(grid):
        for c, is_land in enumerate(row):
            if r == sat_row and c == sat_col:
                text.append("⊕", style="bold yellow")
            elif (c, r) in track:
                text.append("·", style="bold white")
            elif is_land:
                text.append("#", style="dark_sea_green4")
            else:
                text.append(" ", style="dim")
        text.append("\n")

    return text


def _make_map_panel(satellite: Satellite, trajectory: list[tuple[float, float]]) -> Panel:
    return Panel(
        _colored_map(satellite, trajectory),
        title="[bold cyan]mapa[/bold cyan]",
        border_style="cyan",
        padding=(0, 1),
    )


def _make_info_panel(satellite: Satellite) -> Panel:
    pos = satellite.position

    table = Table.grid(padding=(0, 2))
    table.add_column(style="bold cyan", no_wrap=True)
    table.add_column(style="white")

    if pos:
        lat_dir = "N" if pos.latitude >= 0 else "S"
        lon_dir = "E" if pos.longitude >= 0 else "W"
        table.add_row("LAT", f"{abs(pos.latitude):.4f}° {lat_dir}")
        table.add_row("LON", f"{abs(pos.longitude):.4f}° {lon_dir}")
        table.add_row("ALT", f"{pos.altitude_km:.1f} km")
        table.add_row("VEL", f"{pos.speed_kmh:,.0f} km/h")
        table.add_row("", "")
        now = datetime.now(timezone.utc)
        table.add_row("UTC", now.strftime("%H:%M:%S"))
    else:
        table.add_row("—", "aguardando...")

    return Panel(
        table,
        title="[bold cyan]dados[/bold cyan]",
        border_style="cyan",
        padding=(1, 2),
    )


def _make_header(name: str) -> Text:
    t = Text(justify="center")
    t.append("up2sat", style="bold cyan")
    t.append("  ·  ", style="dim")
    t.append(name, style="bold white")
    t.append("  ·  ", style="dim")
    t.append("ctrl+c para sair", style="dim")
    return t


def run_dashboard(satellite: Satellite) -> None:
    """Inicia o painel TUI em tempo real."""
    layout = Layout()
    layout.split_column(
        Layout(name="header", size=3),
        Layout(name="body"),
    )
    layout["body"].split_row(
        Layout(name="map", ratio=3),
        Layout(name="info", ratio=1),
    )

    trajectory: list[tuple[float, float]] = []
    cycle = 0

    with Live(layout, console=console, refresh_per_second=1, screen=True):
        try:
            while True:
                satellite.position = compute_position(satellite)

                # recalcula a trajetória periodicamente (é mais pesado que a posição)
                if cycle % _TRAJECTORY_REFRESH_CYCLES == 0:
                    trajectory = compute_trajectory(satellite)

                layout["header"].update(
                    Panel(_make_header(satellite.tle.name), border_style="dim")
                )
                layout["map"].update(_make_map_panel(satellite, trajectory))
                layout["info"].update(_make_info_panel(satellite))

                cycle += 1
                time.sleep(_REFRESH_RATE)
        except KeyboardInterrupt:
            pass
