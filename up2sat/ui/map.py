import shutil
from pathlib import Path

from PIL import Image

from up2sat.core import Position

_ASSET_PATH = Path(__file__).parent.parent / "assets" / "world_map.png"

_LAT_NORTH = 90.0
_LAT_SOUTH = -90.0
_LON_WEST = -180.0
_LON_EAST = 180.0

# pixels abaixo desse valor são terra (a imagem tem 192=terra, 255=mar)
_LAND_THRESHOLD = 220

_SOURCE_IMAGE: Image.Image | None = None


def _load_source() -> Image.Image:
    global _SOURCE_IMAGE
    if _SOURCE_IMAGE is None:
        _SOURCE_IMAGE = Image.open(_ASSET_PATH).convert("L")
    return _SOURCE_IMAGE


def map_dimensions() -> tuple[int, int]:
    """
    Calcula (largura, altura) em chars para o mapa.
    O mapa ocupa 3/4 da largura do terminal. A altura é width/4 para compensar
    que chars são ~2x mais altos que largos e a imagem tem proporção 2:1.
    """
    term = shutil.get_terminal_size((120, 30))
    width = max(40, (term.columns * 3 // 4) - 4)
    height = max(10, width // 4)
    return width, height


def _rasterize(width: int, height: int) -> list[list[bool]]:
    """Redimensiona o mapa para (width, height) e retorna grade booleana (True = terra)."""
    img = _load_source().resize((width, height), Image.LANCZOS)
    return [
        [img.getpixel((x, y)) < _LAND_THRESHOLD for x in range(width)]
        for y in range(height)
    ]


def _latlon_to_xy(lat: float, lon: float, width: int, height: int) -> tuple[int, int]:
    col = int((lon - _LON_WEST) / (_LON_EAST - _LON_WEST) * width)
    row = int((_LAT_NORTH - lat) / (_LAT_NORTH - _LAT_SOUTH) * height)
    return max(0, min(width - 1, col)), max(0, min(height - 1, row))


def render_map(
    position: Position,
    trajectory: list[tuple[float, float]] | None = None,
) -> tuple[list[list[bool]], int, int, set[tuple[int, int]]]:
    """
    Retorna a grade booleana do mapa, a posição (col, row) do satélite
    e um conjunto de (col, row) com os pontos da trajetória futura.
    O dashboard é responsável por colorir e formatar.
    """
    width, height = map_dimensions()
    grid = _rasterize(width, height)
    sat_col, sat_row = _latlon_to_xy(position.latitude, position.longitude, width, height)

    track: set[tuple[int, int]] = set()
    if trajectory:
        for lat, lon in trajectory:
            track.add(_latlon_to_xy(lat, lon, width, height))

    return grid, sat_col, sat_row, track
