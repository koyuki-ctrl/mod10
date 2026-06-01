#!/usr/bin/env python3
def artifact_sorter(artifacts: list[dict]) -> list[dict]:
    return list(sorted(
        artifacts,
        key=lambda artifact: artifact['power'],
        reverse=True
    ))


def power_filter(mages: list[dict], min_power: int) -> list[dict]:
    return list(filter(lambda mage: mage["power"] >= min_power, mages))


def spell_transformer(spells: list[str]) -> list[str]:
    return list(map(lambda spell: "* " + spell + " *", spells))


def mage_stats(mages: list[dict]) -> dict:
    most = max(mages, key=lambda mage: mage["power"])
    least = min(mages, key=lambda mage: mage["power"])
    add = (sum(mage['power'] for mage in mages))
    average = add / len(mages)
    return {
        "max_power": most["power"],
        "min_power": least["power"],
        "avg_power": average
    }


if __name__ == "__main__":
    artifacts: list[dict] = [
        {'name': 'Fire Staff', 'power': 75, 'type': 'relic'},
        {'name': 'Earth Shield', 'power': 77, 'type': 'relic'},
        {'name': 'Water Chalice', 'power': 118, 'type': 'relic'},
        {'name': 'Ice Wand', 'power': 91, 'type': 'relic'}
    ]
    mages = [
        {'name': 'Nova', 'power': 63, 'element': 'wind'},
        {'name': 'Kai', 'power': 63, 'element': 'ice'},
        {'name': 'River', 'power': 55, 'element': 'water'},
        {'name': 'Rowan', 'power': 79, 'element': 'lightning'},
        {'name': 'River', 'power': 58, 'element': 'water'}]
    spells = ['tornado', 'meteor', 'shield', 'fireball']
    print("Testing artifact sorter...")
    sorted_artifact = artifact_sorter(artifacts)
    for i, artifact in enumerate(sorted_artifact):
        end = " comes before " if i < len(sorted_artifact) - 1 else "\n"
        print(f"{artifact['name']} ({artifact['power']} power)", end=end)
    print("")
    print("Testing spell transformer...")
    spells_elements = spell_transformer(spells)
    for spell in spells_elements:
        print(spell, end="")
    print("\n")
    print("Testing mage stats...")
    mages_stats = mage_stats(mages)
    print(
        f"max power: {mages_stats['max_power']} "
        f"min power: {mages_stats['min_power']} "
        f"avarage power: {mages_stats['avg_power']}"
    )
