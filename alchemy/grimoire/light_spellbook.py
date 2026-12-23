
def light_spell_allowed_ingredients() -> list[str]:
    light_magic = ["earth", "air", "fire", "water"]
    return light_magic


def light_spell_record(spell_name: str, ingredients: str) -> str:
    from .light_validator import validate_ingredients
    result = validate_ingredients(ingredients)

    if result.endswith("INVALID"):
        return f"Spell rejected: {spell_name} ({result})"
    else:
        return f"Spell recorded: {spell_name} ({result})"
