# -*- coding: utf-8 -*-
AGED_BRIE : str = "Aged Brie"
BACKSTAGE_PASS : str = "Backstage passes to a TAFKAL80ETC concert"
SULFURAS : str = "Sulfuras, Hand of Ragnaros"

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
        if self.item.name != AGED_BRIE and self.item.name != BACKSTAGE_PASS:
            if self.item.quality > 0:
                if self.item.name != SULFURAS:
                    self.item.quality = self.item.quality - 1
        else:
            if self.item.quality < 50:
                self.item.quality = self.item.quality + 1
                if self.item.name == BACKSTAGE_PASS:
                    if self.item.sell_in < 11:
                        if self.item.quality < 50:
                            self.item.quality = self.item.quality + 1
                    if self.item.sell_in < 6:
                        if self.item.quality < 50:
                            self.item.quality = self.item.quality + 1
        if self.item.name != SULFURAS:
            self.item.sell_in = self.item.sell_in - 1
        if self.item.sell_in < 0:
            if self.item.name != AGED_BRIE:
                if self.item.name != BACKSTAGE_PASS:
                    if self.item.quality > 0:
                        if self.item.name != SULFURAS:
                            self.item.quality = self.item.quality - 1
                else:
                    self.item.quality = self.item.quality - self.item.quality
            else:
                if self.item.quality < 50:
                    self.item.quality = self.item.quality + 1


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


class Sulfuras(StandardItem):
    def __init__(self, item):
        super().__init__(item)

    def update(self):
        pass

def create_item(item):
    if item.name == AGED_BRIE:
        return AgedBrie(item)
    if item.name == BACKSTAGE_PASS:
        return BackstagePass(item)
    if item.name == SULFURAS:
        return Sulfuras(item)
    return StandardItem(item)


class GildedRose(object):

    def __init__(self, items):
        self.items = items


    def update_quality(self):
        for item in self.items:
            wrapper = create_item(item)
            wrapper.update()


class Item:
    def __init__(self, name, sell_in, quality):
        self.name = name
        self.sell_in = sell_in
        self.quality = quality

    def __repr__(self):
        return "%s, %s, %s" % (self.name, self.sell_in, self.quality)
