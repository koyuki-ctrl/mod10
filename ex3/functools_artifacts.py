#!/usr/bin/env python3
import functools
import operator
from collections.abc import Callable
from typing import Any


def spell_reducer(spells: list[int], operation: str) -> int:
    if not spells:
        return 0
    ops = {
        "add": operator.add,
        "multiply": operator.mul,
        "max": lambda a, b: a if a > b else b,
        "min": lambda a, b: a if a < b else b,
    }
    if operation not in ops:
        raise ValueError(f"Unknown operation: {operation}")
    return functools.reduce(ops[operation], spells)


def partial_enchanter(base_enchantment: Callable) -> dict[str, Callable]:
    fire_enchant = functools.partial(base_enchantment, power=50, element="fire")
    ice_enchant = functools.partial(base_enchantment, power=50, element="ice")
    lightning_enchant = functools.partial(
        base_enchantment, power=50, element="lightning"
    )
    return {
        "fire": fire_enchant,
        "ice": ice_enchant,
        "lightning": lightning_enchant,
    }


@functools.lru_cache(maxsize=None)
def memoized_fibonacci(n: int) -> int:
    if n <= 0:
        return 0
    if n == 1:
        return 1
    return memoized_fibonacci(n - 1) + memoized_fibonacci(n - 2)


def spell_dispatcher() -> Callable[[Any], str]:
    @functools.singledispatch
    def dispatch(spell_input: Any) -> str:
        return "Unknown spell type"

    @dispatch.register(int)
    def _(spell_input: int) -> str:
        return f"Damage spell: {spell_input} damage"

    @dispatch.register(str)
    def _(spell_input: str) -> str:
        return f"Enchantment: {spell_input}"

    @dispatch.register(list)
    def _(spell_input: list) -> str:
        return f"Multi-cast: {len(spell_input)} spells"

    return dispatch


if __name__ == "__main__":
    print("Testing spell reducer...")
    powers = [10, 20, 30, 40]
    print(f"Sum: {spell_reducer(powers, 'add')}")
    print(f"Product: {spell_reducer(powers, 'multiply')}")
    print(f"Max: {spell_reducer(powers, 'max')}")
    print(f"Min: {spell_reducer(powers, 'min')}")
    print(f"Empty list: {spell_reducer([], 'add')}")
    print("")

    print("Testing partial enchanter...")

    def base_enchantment(power: int, element: str, target: str) -> str:
        return f"{element.capitalize()} enchantment on {target} with {power} power"

    enchanters = partial_enchanter(base_enchantment)
    print(enchanters["fire"](target="Sword"))
    print(enchanters["ice"](target="Shield"))
    print(enchanters["lightning"](target="Staff"))
    print("")

    print("Testing memoized fibonacci...")
    for n in [0, 1, 10, 15]:
        print(f"Fib({n}): {memoized_fibonacci(n)}")
    print(f"Cache info: {memoized_fibonacci.cache_info()}")
    print("")

    print("Testing spell dispatcher...")
    dispatch = spell_dispatcher()
    print(dispatch(42))
    print(dispatch("fireball"))
    print(dispatch(["fire", "ice", "lightning"]))
    print(dispatch(3.14))
