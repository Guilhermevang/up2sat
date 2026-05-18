APP_NAME = "up2sat"
APP_VERSION = "0.1.0"

# grupos disponíveis no CelesTrak e seus nomes amigáveis
SATELLITE_GROUPS: list[dict[str, str]] = [
    {"group": "stations",   "label": "Estações espaciais"},
    {"group": "weather",    "label": "Meteorologia"},
    {"group": "noaa",       "label": "NOAA"},
    {"group": "goes",       "label": "GOES"},
    {"group": "resource",   "label": "Observação da Terra"},
    {"group": "amateur",    "label": "Rádio amador"},
    {"group": "cubesat",    "label": "CubeSats"},
    {"group": "starlink",   "label": "Starlink"},
    {"group": "gps-ops",    "label": "GPS"},
    {"group": "galileo",    "label": "Galileo"},
    {"group": "iridium",    "label": "Iridium"},
    {"group": "science",    "label": "Ciência"},
    {"group": "military",   "label": "Militar"},
]
