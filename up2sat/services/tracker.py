from skyfield.api import EarthSatellite, load, wgs84

from up2sat.core import Position, Satellite, TLE


class TrackingError(Exception):
    pass


def build_satellite(tle: TLE) -> Satellite:
    """Cria um objeto Satellite a partir dos dados TLE."""
    return Satellite(tle=tle)


def compute_position(satellite: Satellite) -> Position:
    """Calcula a posição atual do satélite com base no horário do sistema."""
    ts = load.timescale()
    t = ts.now()

    earth_sat = EarthSatellite(
        satellite.tle.line1,
        satellite.tle.line2,
        satellite.tle.name,
        ts,
    )

    try:
        geocentric = earth_sat.at(t)
        subpoint = wgs84.subpoint(geocentric)

        # velocidade: norma do vetor velocidade em km/s convertida pra km/h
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
