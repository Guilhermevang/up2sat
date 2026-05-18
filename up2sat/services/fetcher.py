import requests

from up2sat.core import TLE

_CELESTRAK_URL = "https://celestrak.org/NORAD/elements/gp.php"

# apelidos para nomes que o CelesTrak não resolve bem sozinho
_ALIASES: dict[str, str] = {
    "ISS": "ISS (ZARYA)",
    "HUBBLE": "HST",
    "TIANGONG": "CSS (TIANHE)",
}


class SatelliteNotFoundError(Exception):
    pass


class FetchError(Exception):
    pass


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

    lines = [line.strip() for line in response.text.strip().splitlines() if line.strip()]

    if not lines or "No GP data found" in response.text:
        raise SatelliteNotFoundError(f"Satélite '{name}' não encontrado no CelesTrak.")

    # TLE vem em blocos de 3 linhas: nome, linha1, linha2
    return TLE(name=lines[0], line1=lines[1], line2=lines[2])
