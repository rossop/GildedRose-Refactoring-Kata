# -*- coding: utf-8 -*-
from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol


AGED_BRIE : str = "Aged Brie"
BACKSTAGE_PASS : str = "Backstage passes to a TAFKAL80ETC concert"
SULFURAS : str = "Sulfuras, Hand of Ragnaros"
CONJURED : str = "Conjured Mana Cake"


class ItemUpdater(Protocol):
    def update(self, item: Item) -> None:
        ...


@dataclass(frozen=True)
class Rules:
    max_quality: int = 50
    min_quality: int = 0


def clamp_quality(item: Item, rules: Rules) -> None:
    if item.quality < rules.min_quality:
        item.quality = rules.min_quality
    elif item.quality > rules.max_quality:
        item.quality = rules.max_quality


def increase_quality(item: Item, rules: Rules, amount: int = 1) -> None:
    item.quality += amount
    clamp_quality(item, rules)


def decrease_quality(item: Item, rules: Rules, amount: int = 1) -> None:
    item.quality -= amount
    clamp_quality(item, rules)


# --- Concrete updaters ---

class AgedBrieUpdater:
    def __init__(self, rules:Rules):
        self.rules = rules

    def update(self, item: Item) -> None:
        increase_quality(item, self.rules, 1)
        item.sell_in -= 1
        if item.sell_in < 0:
            increase_quality(item, self.rules, 1)


class BackstagePassUpdater:
   def __init__(self, rules: Rules):
       self.rules = rules

   def update(self, item: Item) -> None:
       # Increase quality as concert approaches
       increase_quality(item, self.rules, 1)
       if item.sell_in < 11:
           increase_quality(item, self.rules, 1)
       if item.sell_in < 6:
           increase_quality(item, self.rules, 1)

       item.sell_in -= 1

       # After the concert, quality drops to 0
       if item.sell_in < 0:
           item.quality = 0


class SulfurasUpdater:
    """Legendary item: never changes."""
    def update(self, item: Item) -> None:
        # sell_in and quality remain unchanged
        return


class ConjuredUpdater:
    def __init__(self, rules: Rules):
        self.rules = rules

    def update(self, item: Item) -> None:
        decrease_quality(item, self.rules, 2)
        item.sell_in -= 1
        if item.sell_in < 0:
            decrease_quality(item, self.rules, 2)


class NormalUpdater:
    def __init__(self, rules: Rules):
        self.rules = rules

    def update(self, item: Item) -> None:
        decrease_quality(item, self.rules, 1)
        item.sell_in -= 1
        if item.sell_in < 0:
            decrease_quality(item, self.rules, 1)


class GildedRose(object):

    def __init__(self, items):
        self.items = items
        self._rules = Rules()
        self._default: ItemUpdater = NormalUpdater(self._rules)
        self._dispatch: dict[str, ItemUpdater] = {
            SULFURAS: SulfurasUpdater(),
            AGED_BRIE: AgedBrieUpdater(self._rules),
            BACKSTAGE_PASS: BackstagePassUpdater(self._rules),
            CONJURED: ConjuredUpdater(self._rules),
        }


    def update_quality(self):
        for item in self.items:
            updater = self._dispatch.get(item.name, self._default)
            updater.update(item)


class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)
