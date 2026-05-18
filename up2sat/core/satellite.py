from dataclasses import dataclass, field


@dataclass
class TLE:
    name: str
    line1: str
    line2: str


@dataclass
class Position:
    latitude: float
    longitude: float
    altitude_km: float
    speed_kmh: float


@dataclass
class Satellite:
    tle: TLE
    position: Position | None = field(default=None)
