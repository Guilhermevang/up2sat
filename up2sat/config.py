APP_NAME = "up2sat"
APP_VERSION = "0.1.0"

# lista curada de satélites conhecidos exibida na tela de seleção
KNOWN_SATELLITES: list[dict[str, str]] = [
    {"name": "ISS (ZARYA)",         "label": "ISS                  Estação Espacial Internacional"},
    {"name": "CSS (TIANHE)",         "label": "Tiangong             Estação espacial chinesa"},
    {"name": "HST",                  "label": "Hubble               Telescópio espacial Hubble"},
    {"name": "AQUA",                 "label": "Aqua                 Satélite de observação da Terra (NASA)"},
    {"name": "TERRA",                "label": "Terra                Satélite de observação da Terra (NASA)"},
    {"name": "NOAA 19",              "label": "NOAA 19              Satélite meteorológico"},
    {"name": "NOAA 18",              "label": "NOAA 18              Satélite meteorológico"},
    {"name": "GOES 16",              "label": "GOES 16              Satélite geoestacionário (NOAA)"},
    {"name": "LANDSAT 9",            "label": "Landsat 9            Imageamento da superfície terrestre"},
    {"name": "SENTINEL-2A",          "label": "Sentinel-2A          Observação da Terra (ESA)"},
    {"name": "CALIPSO",              "label": "CALIPSO              Estudo de aerossóis e nuvens"},
    {"name": "STARLINK-1",           "label": "Starlink-1           Constelação de internet Starlink"},
]
