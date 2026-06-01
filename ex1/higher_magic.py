#!/usr/bin/env python3
from typing import Callable


def spell(target: str, power: int) -> str:
    return f"{target} {power}"


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def new_spell(*args):
        return spell1(*args), spell2(*args)
    return new_spell


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def new_spell(*args):
        spell = base_spell(*args)
        return spell * multiplier
    return new_spell


def conditional_caster(condition: Callable, spell: Callable) -> Callable:
    def new_spell(*args):
        if condition(*args):
            return spell(*args)
        else:
            return "Spell fizzled"
    return new_spell


def spell_sequence(spells: list[Callable]) -> Callable:
    def new_spell(*args):
        result = []
        for spell in spells:
            resultat = spell(*args)
            result.append(resultat)
        return result
    return new_spell


def main() -> None:
    print("Testing power amplifier...")
    amplify = power_amplifier()


if __name__ == "__main__":
    main()
