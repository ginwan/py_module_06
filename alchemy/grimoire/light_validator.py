from .light_spellbook import light_spell_allowed_ingredients


def validate_ingredients(ingredients: str) -> str:
    allowed_ingredients = light_spell_allowed_ingredients()
    text = ingredients.lower()

    for allowed_ingred in allowed_ingredients:
        if allowed_ingred in text:
            return f"{ingredients} - VALID"
    return f"{ingredients} - INVALID"
