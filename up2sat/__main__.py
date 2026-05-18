import argparse
import sys

from rich.console import Console

from up2sat.config import APP_NAME, APP_VERSION
from up2sat.services.fetcher import FetchError, SatelliteNotFoundError, fetch_tle
from up2sat.services.tracker import build_satellite
from up2sat.ui.dashboard import run_dashboard

console = Console()


def _parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        prog=APP_NAME,
        description="Rastreador de satélites no terminal.",
    )
    parser.add_argument("satellite", help="nome do satélite (ex: ISS, Hubble, NOAA 19)")
    parser.add_argument("--version", action="version", version=f"{APP_NAME} {APP_VERSION}")
    return parser.parse_args()


def main() -> None:
    args = _parse_args()

    console.print(f"\n[cyan]buscando TLE para[/cyan] [bold]{args.satellite}[/bold]...")

    try:
        tle = fetch_tle(args.satellite)
    except SatelliteNotFoundError as e:
        console.print(f"[red]erro:[/red] {e}")
        sys.exit(1)
    except FetchError as e:
        console.print(f"[red]erro de conexão:[/red] {e}")
        sys.exit(1)

    satellite = build_satellite(tle)
    console.print(f"[green]satélite encontrado:[/green] {tle.name}\n")

    run_dashboard(satellite)
    console.print("\n[dim]até mais.[/dim]\n")


if __name__ == "__main__":
    main()
