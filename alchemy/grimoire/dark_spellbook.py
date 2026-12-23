from .dark_validator import validate_ingredients


def dark_spell_allowed_ingredients() -> list[str]:
    dark_magic = ["bats", "frogs", "arsenic", "eyeball"]
    return dark_magic


def dark_spell_record(spell_name: str, ingredients: str) -> str:
    result = validate_ingredients(ingredients)

    if result.endswith("INVALID"):
        return f"Spell rejected: {spell_name} ({result})"
    else:
        return f"Spell recorded: {spell_name} ({result})"
