from skyfield.api import EarthSatellite, load, wgs84

from up2sat.core import Position, Satellite, TLE

# passo e duração da trajetória: 2 min × 95 pontos ≈ uma órbita completa de LEO
_TRAJECTORY_STEP_MIN = 2
_TRAJECTORY_POINTS = 95


class TrackingError(Exception):
    pass


def build_satellite(tle: TLE) -> Satellite:
    """Cria um objeto Satellite a partir dos dados TLE."""
    return Satellite(tle=tle)


def _make_earth_sat(satellite: Satellite, ts) -> EarthSatellite:
    return EarthSatellite(satellite.tle.line1, satellite.tle.line2, satellite.tle.name, ts)


def compute_position(satellite: Satellite) -> Position:
    """Calcula a posição atual do satélite com base no horário do sistema."""
    ts = load.timescale()
    t = ts.now()
    earth_sat = _make_earth_sat(satellite, ts)

    try:
        geocentric = earth_sat.at(t)
        subpoint = wgs84.subpoint(geocentric)

        velocity = geocentric.velocity.km_per_s
        speed_kmh = float((velocity[0] ** 2 + velocity[1] ** 2 + velocity[2] ** 2) ** 0.5) * 3600

        return Position(
            latitude=float(subpoint.latitude.degrees),
            longitude=float(subpoint.longitude.degrees),
            altitude_km=float(subpoint.elevation.km),
            speed_kmh=speed_kmh,
        )
    except Exception as e:
        raise TrackingError(f"Erro ao calcular posição: {e}") from e


def compute_trajectory(satellite: Satellite) -> list[tuple[float, float]]:
    """
    Calcula as posições futuras do satélite para desenhar a trajetória.
    Retorna uma lista de (lat, lon) cobrindo aproximadamente uma órbita.
    """
    ts = load.timescale()
    t0 = ts.now()
    earth_sat = _make_earth_sat(satellite, ts)

    # gera os instantes futuros de uma vez (skyfield aceita array, é eficiente)
    minutes_ahead = [i * _TRAJECTORY_STEP_MIN for i in range(1, _TRAJECTORY_POINTS + 1)]
    times = ts.tt_jd([t0.tt + m / 1440.0 for m in minutes_ahead])

    subpoints = wgs84.subpoint(earth_sat.at(times))

    return list(zip(
        subpoints.latitude.degrees.tolist(),
        subpoints.longitude.degrees.tolist(),
    ))
