# up2sat

Rastreador de satélites no terminal. Você passa o nome de qualquer satélite e ele mostra a posição em tempo real num mapa ASCII colorido.

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)

---

## como funciona

Os dados orbitais (TLE) são buscados direto do [CelesTrak](https://celestrak.org), que mantém uma base atualizada com milhares de satélites. A partir disso, a posição é calculada localmente usando o modelo SGP4 via [skyfield](https://rhodesmill.org/skyfield/).

## requisitos

- Python 3.10 ou superior

## instalação

```bash
git clone https://github.com/guilhermlou/up2sat.git
cd up2sat
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

No Windows, troque `source .venv/bin/activate` por `.venv\Scripts\activate`.

## uso

Com o ambiente virtual ativo:

```bash
python -m up2sat ISS
python -m up2sat "NOAA 19"
python -m up2sat Hubble
```

O app abre um painel no terminal com o mapa-múndi e as informações do satélite atualizando em tempo real. Para sair, pressione `Ctrl+C`.

## satélites conhecidos

Qualquer satélite catalogado no CelesTrak funciona. Alguns exemplos:

| nome                | o que é                        |
|---------------------|-------------------------------|
| `ISS`               | Estação Espacial Internacional |
| `Hubble`            | Telescópio Hubble              |
| `NOAA 19`           | Satélite meteorológico         |
| `Tiangong`          | Estação espacial chinesa       |
| `Starlink-1`        | Constelação Starlink           |

## estrutura

```
up2sat/
├── core/        # entidades do domínio (TLE, Position, Satellite)
├── services/    # regras de negócio (busca de TLE, cálculo orbital)
└── ui/          # apresentação (mapa ASCII, dashboard Rich)
```

## licença

MIT
