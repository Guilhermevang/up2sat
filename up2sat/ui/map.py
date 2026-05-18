from up2sat.core import Position

MAP_WIDTH = 80
MAP_HEIGHT = 24

_LAT_NORTH = 90.0
_LAT_SOUTH = -90.0
_LON_WEST = -180.0
_LON_EAST = 180.0

# Polígonos simplificados dos continentes como lista de (lat, lon).
# Fonte: aproximação manual de contornos costeiros conhecidos.
_CONTINENTS: list[list[tuple[float, float]]] = [
    # América do Norte (contínua + Alasca)
    [
        (71, -168), (71, -140), (60, -140), (58, -136), (54, -130),
        (50, -124), (46, -124), (42, -124), (37, -122), (32, -117),
        (29, -110), (25, -105), (22, -105), (20, -87), (16, -88),
        (15, -83), (10, -83), (9, -77), (8, -77), (10, -75),
        (12, -68), (15, -60), (25, -60), (30, -81), (24, -82),
        (25, -89), (30, -88), (30, -85), (35, -75), (42, -70),
        (47, -67), (47, -53), (52, -55), (57, -61), (60, -64),
        (63, -68), (68, -72), (68, -85), (63, -90), (60, -95),
        (60, -95), (56, -100), (56, -110), (60, -114), (60, -120),
        (58, -134), (60, -142), (60, -148), (58, -152), (55, -160),
        (55, -168), (60, -168), (65, -168), (71, -168),
    ],
    # Groenlândia
    [
        (83, -40), (83, -20), (76, -18), (72, -22), (70, -25),
        (66, -34), (60, -44), (65, -52), (70, -52), (76, -64),
        (83, -40),
    ],
    # América do Sul
    [
        (12, -72), (12, -60), (8, -60), (5, -52), (5, -50),
        (0, -50), (-5, -35), (-10, -37), (-15, -39), (-20, -40),
        (-24, -43), (-30, -50), (-35, -57), (-40, -62), (-45, -65),
        (-50, -68), (-55, -67), (-55, -65), (-52, -58), (-45, -57),
        (-40, -60), (-38, -60), (-35, -60), (-30, -57), (-28, -50),
        (-22, -42), (-16, -40), (-12, -38), (-8, -35), (-5, -35),
        (-2, -41), (0, -50), (2, -60), (5, -60), (8, -60),
        (10, -63), (10, -62), (12, -71), (12, -72),
    ],
    # Europa ocidental + central
    [
        (71, 28), (70, 18), (65, 14), (58, 5), (51, 2),
        (47, -2), (43, -9), (36, -9), (35, -6), (36, 3),
        (40, 0), (40, 4), (43, 5), (44, 8), (40, 15),
        (38, 15), (37, 15), (38, 16), (40, 18), (42, 18),
        (45, 14), (47, 12), (48, 14), (50, 14), (54, 18),
        (54, 18), (58, 22), (60, 25), (65, 25), (70, 20),
        (71, 28),
    ],
    # Escandinávia + Islândia
    [
        (71, 28), (71, 30), (69, 32), (65, 30), (60, 30),
        (57, 21), (55, 14), (57, 10), (58, 5), (65, 14),
        (70, 18), (71, 28),
    ],
    # Rússia (Sibéria simplificada)
    [
        (71, 32), (75, 40), (78, 60), (78, 100), (75, 120),
        (72, 140), (66, 160), (60, 162), (54, 140), (48, 135),
        (43, 132), (42, 130), (45, 140), (48, 150), (52, 158),
        (56, 160), (60, 162), (66, 175), (68, 175), (71, 168),
        (71, 28),
    ],
    # África
    [
        (37, -6), (37, 12), (32, 25), (30, 32), (22, 37),
        (12, 43), (11, 42), (11, 50), (15, 50), (22, 59),
        (22, 55), (15, 50), (12, 44), (11, 42), (4, 42),
        (0, 42), (-5, 40), (-11, 40), (-16, 36), (-25, 34),
        (-34, 27), (-34, 18), (-28, 17), (-24, 14), (-17, 12),
        (-15, 12), (-12, 14), (-4, 10), (0, 8), (5, 2),
        (5, -5), (4, -8), (6, -11), (10, -14), (12, -14),
        (15, -17), (22, -18), (30, -10), (35, -6), (37, -6),
    ],
    # Oriente Médio + Anatólia
    [
        (42, 28), (42, 44), (38, 48), (30, 50), (24, 56),
        (22, 59), (22, 50), (28, 34), (30, 32), (32, 35),
        (36, 36), (42, 36), (42, 28),
    ],
    # Subcontinente Indiano
    [
        (28, 65), (28, 72), (22, 68), (16, 72), (8, 77),
        (8, 80), (10, 80), (14, 80), (18, 84), (20, 87),
        (22, 88), (24, 88), (26, 90), (28, 97), (24, 94),
        (20, 92), (16, 82), (10, 80), (8, 78), (9, 79),
        (10, 80), (8, 80), (8, 77), (12, 74), (18, 72),
        (22, 68), (24, 66), (28, 65),
    ],
    # Sudeste Asiático (Indochina + Indonésia simplificada)
    [
        (26, 95), (26, 100), (22, 104), (18, 104), (12, 109),
        (10, 104), (5, 103), (1, 104), (-2, 110), (-6, 107),
        (-8, 115), (-8, 115), (-6, 106), (-2, 104), (2, 104),
        (5, 103), (5, 100), (8, 98), (14, 98), (18, 102),
        (22, 102), (26, 98), (26, 95),
    ],
    # China + Coreia + Japão (simplificado)
    [
        (52, 120), (48, 134), (44, 132), (38, 120), (34, 120),
        (28, 122), (24, 120), (22, 113), (22, 110), (24, 104),
        (24, 97), (28, 98), (30, 95), (36, 95), (42, 82),
        (46, 83), (52, 95), (52, 120),
    ],
    # Austrália
    [
        (-14, 128), (-16, 136), (-14, 136), (-12, 136),
        (-12, 140), (-14, 142), (-18, 146), (-24, 152),
        (-30, 153), (-36, 150), (-38, 146), (-38, 140),
        (-34, 136), (-32, 134), (-34, 118), (-28, 114),
        (-22, 114), (-18, 122), (-14, 128),
    ],
]


def _point_in_polygon(lat: float, lon: float, polygon: list[tuple[float, float]]) -> bool:
    """Ray casting: retorna True se o ponto está dentro do polígono."""
    n = len(polygon)
    inside = False
    j = n - 1
    for i in range(n):
        yi, xi = polygon[i]
        yj, xj = polygon[j]
        if ((yi > lat) != (yj > lat)) and (lon < (xj - xi) * (lat - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside


def _is_land(lat: float, lon: float) -> bool:
    return any(_point_in_polygon(lat, lon, poly) for poly in _CONTINENTS)


def _build_base_map() -> list[list[str]]:
    """Gera o grid ASCII do mapa-múndi."""
    grid: list[list[str]] = []
    for row in range(MAP_HEIGHT):
        line: list[str] = []
        lat = _LAT_NORTH - (row + 0.5) * (_LAT_NORTH - _LAT_SOUTH) / MAP_HEIGHT
        for col in range(MAP_WIDTH):
            lon = _LON_WEST + (col + 0.5) * (_LON_EAST - _LON_WEST) / MAP_WIDTH
            line.append("#" if _is_land(lat, lon) else " ")
        grid.append(line)
    return grid


_BASE_MAP: list[list[str]] | None = None


def _get_base_map() -> list[list[str]]:
    """Retorna o mapa base, gerando na primeira chamada (cache em memória)."""
    global _BASE_MAP
    if _BASE_MAP is None:
        _BASE_MAP = _build_base_map()
    return _BASE_MAP


def _latlon_to_xy(lat: float, lon: float) -> tuple[int, int]:
    col = int((lon - _LON_WEST) / (_LON_EAST - _LON_WEST) * MAP_WIDTH)
    row = int((_LAT_NORTH - lat) / (_LAT_NORTH - _LAT_SOUTH) * MAP_HEIGHT)
    col = max(0, min(MAP_WIDTH - 1, col))
    row = max(0, min(MAP_HEIGHT - 1, row))
    return col, row


def render_map(position: Position, sat_name: str) -> str:
    """Renderiza o mapa com o marcador do satélite na posição atual."""
    base = _get_base_map()
    grid = [row[:] for row in base]  # cópia rasa (shallow copy por linha)

    col, row = _latlon_to_xy(position.latitude, position.longitude)
    grid[row][col] = "+"

    label = f" {sat_name}"
    for i, ch in enumerate(label):
        c = col + 1 + i
        if c < MAP_WIDTH:
            grid[row][c] = ch

    return "\n".join("".join(r) for r in grid)
