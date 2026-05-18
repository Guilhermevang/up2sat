import requests

from up2sat.core import TLE

_CELESTRAK_URL = "https://celestrak.org/NORAD/elements/gp.php"

_ALIASES: dict[str, str] = {
    "ISS": "ISS (ZARYA)",
    "HUBBLE": "HST",
    "TIANGONG": "CSS (TIANHE)",
}


class SatelliteNotFoundError(Exception):
    pass


class FetchError(Exception):
    pass


def _parse_tle_text(text: str) -> list[TLE]:
    """Converte texto TLE em lista de objetos TLE."""
    lines = [l.strip() for l in text.strip().splitlines() if l.strip()]
    result = []
    for i in range(0, len(lines) - 2, 3):
        if lines[i + 1].startswith("1 ") and lines[i + 2].startswith("2 "):
            result.append(TLE(name=lines[i], line1=lines[i + 1], line2=lines[i + 2]))
    return result


def fetch_tle(name: str) -> TLE:
    """Busca os dados TLE de um satélite pelo nome no CelesTrak."""
    resolved = _ALIASES.get(name.upper(), name)

    try:
        response = requests.get(
            _CELESTRAK_URL,
            params={"NAME": resolved, "FORMAT": "TLE"},
            timeout=10,
        )
        response.raise_for_status()
    except requests.RequestException as e:
        raise FetchError(f"Falha ao conectar no CelesTrak: {e}") from e

    if "No GP data found" in response.text:
        raise SatelliteNotFoundError(f"Satélite '{name}' não encontrado no CelesTrak.")

    tles = _parse_tle_text(response.text)
    if not tles:
        raise SatelliteNotFoundError(f"Satélite '{name}' não encontrado no CelesTrak.")

    return tles[0]


def fetch_group(group: str) -> list[TLE]:
    """Busca todos os satélites de um grupo do CelesTrak (ex: 'stations', 'weather')."""
    try:
        response = requests.get(
            _CELESTRAK_URL,
            params={"GROUP": group, "FORMAT": "TLE"},
            timeout=15,
        )
        if response.status_code == 403:
            raise FetchError(
                "acesso negado pelo CelesTrak (403). "
                "Use 'buscar por nome' para encontrar satélites desse grupo."
            )
        response.raise_for_status()
    except requests.RequestException as e:
        raise FetchError(f"Falha ao buscar grupo '{group}': {e}") from e

    if "No GP data found" in response.text:
        return []

    return _parse_tle_text(response.text)
