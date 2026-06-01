#!/usr/bin/env python3
from collections.abc import Callable


def spell(target: str, power: int) -> str:
    return f"Fireball hits {target} for {power} damage"


def heal(target: str, power: int) -> str:
    return f"Heal restores {target} for {power} HP"


def spell_combiner(spell1: Callable, spell2: Callable) -> Callable:
    def new_spell(*args):
        return spell1(*args), spell2(*args)
    return new_spell


def power_amplifier(base_spell: Callable, multiplier: int) -> Callable:
    def new_spell(target: str, power: int) -> str:
        return base_spell(target, power * multiplier)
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
        for s in spells:
            result.append(s(*args))
        return result
    return new_spell


def main() -> None:
    print("Testing spell combiner...")
    combined = spell_combiner(spell, heal)
    result1, result2 = combined("Dragon", 50)
    print(f"Combined spell result: {result1}, {result2}")
    print("")

    print("Testing power amplifier...")
    mega_fireball = power_amplifier(spell, 3)
    original = spell("Dragon", 10)
    amplified = mega_fireball("Dragon", 10)
    print(f"Original: {original}")
    print(f"Amplified: {amplified}")
    print("")

    print("Testing conditional caster...")
    is_powerful = lambda target, power: power >= 50
    guarded_spell = conditional_caster(is_powerful, spell)
    print(guarded_spell("Dragon", 60))
    print(guarded_spell("Dragon", 10))
    print("")

    print("Testing spell sequence...")
    sequence = spell_sequence([spell, heal])
    results = sequence("Dragon", 40)
    for r in results:
        print(r)

    print("")
    print("callable() checks:")
    print(f"spell is callable: {callable(spell)}")
    print(f"42 is callable: {callable(42)}")


if __name__ == "__main__":
    main()
