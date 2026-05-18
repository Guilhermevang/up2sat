import questionary
from questionary import Style

from up2sat.config import KNOWN_SATELLITES

_CUSTOM_OPTION = "[ buscar por nome... ]"

_STYLE = Style([
    ("qmark",        "fg:#00ffff bold"),
    ("question",     "bold"),
    ("answer",       "fg:#ffff00 bold"),
    ("pointer",      "fg:#00ffff bold"),
    ("highlighted",  "fg:#00ffff bold"),
    ("selected",     "fg:#ffffff"),
    ("separator",    "fg:#444444"),
    ("instruction",  "fg:#444444"),
])


def prompt_satellite() -> str | None:
    """
    Exibe a tela de seleção de satélite e retorna o nome para busca no CelesTrak.
    Retorna None se o usuário cancelar (Ctrl+C).
    """
    choices = [sat["label"] for sat in KNOWN_SATELLITES] + [_CUSTOM_OPTION]

    answer = questionary.select(
        "qual satélite você quer rastrear?",
        choices=choices,
        style=_STYLE,
        use_shortcuts=False,
        use_arrow_keys=True,
        instruction="(↑↓ para navegar, Enter para selecionar)",
    ).ask()

    if answer is None:
        return None

    if answer == _CUSTOM_OPTION:
        name = questionary.text(
            "nome do satélite:",
            style=_STYLE,
        ).ask()
        return name.strip() if name else None

    # recupera o nome real (chave de busca) a partir do label selecionado
    for sat in KNOWN_SATELLITES:
        if sat["label"] == answer:
            return sat["name"]

    return None
