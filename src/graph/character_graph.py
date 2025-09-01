# src/graph/character_graph.py

_character_traits: dict[str,str] = {}

def register_characters(characters: dict[str,str]) -> None:
    """Register each character’s name and trait string."""
    _character_traits.clear()
    for name, traits in characters.items():
        _character_traits[name] = traits

def get_traits(name: str) -> str:
    """Retrieve the trait string for a given character name."""
    try:
        return _character_traits[name]
    except KeyError:
        raise ValueError(f"Character '{name}' not registered") from None
