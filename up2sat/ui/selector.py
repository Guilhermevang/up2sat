import questionary
from questionary import Style
from rich.console import Console

from up2sat.config import SATELLITE_GROUPS
from up2sat.services.fetcher import FetchError, fetch_group

_SEARCH_OPTION = "[ buscar por nome... ]"
_BACK_OPTION = "[ voltar ]"

# acima desse número usa autocomplete em vez de lista scrollável
_LIST_LIMIT = 150

_STYLE = Style([
    ("qmark",       "fg:#00ffff bold"),
    ("question",    "bold"),
    ("answer",      "fg:#ffff00 bold"),
    ("pointer",     "fg:#00ffff bold"),
    ("highlighted", "fg:#00ffff bold"),
    ("selected",    "fg:#ffffff"),
    ("instruction", "fg:#555555"),
])

console = Console()


def _pick_group() -> str | None:
    """Exibe a lista de categorias e retorna o group id selecionado."""
    choices = [g["label"] for g in SATELLITE_GROUPS] + [_SEARCH_OPTION]

    answer = questionary.select(
        "categoria:",
        choices=choices,
        style=_STYLE,
        instruction="(↑↓ navegar, Enter selecionar)",
    ).ask()

    if answer is None:
        return None
    if answer == _SEARCH_OPTION:
        return _SEARCH_OPTION

    for g in SATELLITE_GROUPS:
        if g["label"] == answer:
            return g["group"]

    return None


def _pick_satellite_from_group(group: str, label: str) -> str | None:
    """Busca os satélites de um grupo e exibe a lista pra seleção."""
    with console.status(f"[cyan]carregando {label}...[/cyan]"):
        try:
            tles = fetch_group(group)
        except FetchError as e:
            console.print(f"[red]erro:[/red] {e}")
            questionary.press_any_key_to_continue("pressione qualquer tecla para voltar...").ask()
            return None

    if not tles:
        console.print("[yellow]nenhum satélite encontrado nessa categoria.[/yellow]")
        return None

    names = sorted(tle.name for tle in tles)

    if len(names) > _LIST_LIMIT:
        # grupo grande demais pra listar: usa autocomplete com filtragem por digitação
        answer = questionary.autocomplete(
            f"{label} ({len(names)} satélites — digite para filtrar):",
            choices=names,
            style=_STYLE,
            validate=lambda v: v in names or "selecione um satélite da lista",
        ).ask()
    else:
        choices = names + [_BACK_OPTION]
        answer = questionary.select(
            f"{label} ({len(names)} satélites):",
            choices=choices,
            style=_STYLE,
            instruction="(↑↓ navegar, Enter selecionar)",
        ).ask()

    if answer is None or answer == _BACK_OPTION:
        return None

    return answer


def _pick_by_name() -> str | None:
    """Solicita um nome livre para busca."""
    name = questionary.text(
        "nome do satélite:",
        style=_STYLE,
    ).ask()
    return name.strip() if name else None


def prompt_satellite() -> str | None:
    """
    Exibe a seleção em dois passos (categoria → satélite) e retorna
    o nome do satélite para busca. Retorna None se o usuário cancelar.
    """
    while True:
        group = _pick_group()

        if group is None:
            return None

        if group == _SEARCH_OPTION:
            return _pick_by_name()

        group_label = next(g["label"] for g in SATELLITE_GROUPS if g["group"] == group)
        name = _pick_satellite_from_group(group, group_label)

        if name is not None:
            return name
        # se voltou (None), o loop repete mostrando a lista de categorias
