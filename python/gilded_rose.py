# -*- coding: utf-8 -*-
from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, List, Protocol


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

class SulfurasUpdater:
    """Legendary item: never changes."""
    def update(self, item: Item) -> None:
        # sell_in and quality remain unchanged
        return


class StandardItem():
    """
    Wrapper for the legacy Item class to handle daily quality and sell_in updates.

    Utilises composition over inheritance to mutate pre-instantiated item
    object in-place. This ensures we can extend behaviour safely without
    modifying the locked base Item class.
    """
    def __init__(self, item):
        self.item = item

    def update(self):
        if self.item.quality > 0:
            self.item.quality = self.item.quality - 1
        self.item.sell_in = self.item.sell_in - 1
        if self.item.sell_in < 0:
            if self.item.quality > 0:
                self.item.quality = self.item.quality - 1


class AgedBrie(StandardItem):
    """
    """
    def __init__(self, item):
        super().__init__(item)

    def update(self):
        if self.item.quality < 50:
            self.item.quality = self.item.quality + 1
        self.item.sell_in = self.item.sell_in - 1
        if self.item.sell_in < 0:
            if self.item.quality < 50:
                self.item.quality = self.item.quality + 1


class BackstagePass(StandardItem):
    def __init__(self, item):
        super().__init__(item)

    def update(self):
        if self.item.quality < 50:
            self.item.quality = self.item.quality + 1
            if self.item.sell_in < 11:
                if self.item.quality < 50:
                    self.item.quality = self.item.quality + 1
            if self.item.sell_in < 6:
                if self.item.quality < 50:
                    self.item.quality = self.item.quality + 1
        self.item.sell_in = self.item.sell_in - 1
        if self.item.sell_in < 0:
            self.item.quality = self.item.quality - self.item.quality


class Conjured(StandardItem):
    """
    """
    def __init__(self, item):
        self.item = item

    def update(self):
        # 1. Initial degradation (twice as fast as normal)
        self.item.quality = max(0, self.item.quality - 2)

        # 2. Decrement sell_in
        self.item.sell_in = self.item.sell_in - 1

        # 3. Post-expiration degradation (twice as fast as normal)
        if self.item.sell_in < 0:
            self.item.quality = max(0, self.item.quality - 2)

def create_item(item):
    if item.name == AGED_BRIE:
        return AgedBrie(item)
    if item.name == BACKSTAGE_PASS:
        return BackstagePass(item)
    if item.name == CONJURED:
        return Conjured(item)
    return StandardItem(item)


class GildedRose(object):

    def __init__(self, items):
        self.items = items
        self._rules = Rules()
        self._dispatch: Dict[str, ItemUpdater] = {
            SULFURAS: SulfurasUpdater(),
        }


    def update_quality(self):
        for item in self.items:
            if item.name == SULFURAS:
                updater = self._dispatch[SULFURAS]
                updater.update(item)
            else:
                wrapper = create_item(item)
                wrapper.update()


class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)
