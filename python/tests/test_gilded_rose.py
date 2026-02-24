# -*- coding: utf-8 -*-
import unittest
import pytest

from gilded_rose import Item, GildedRose, CONJURED


@pytest.mark.parametrize("sell_in, initial_quality, expected_sell_in, expected_quality",[
    (3, 6, 2, 4),   # Normal degradation (-2)
    (0, 6, -1, 2),  # Expired degradation (-4)
    (5, 1, 4, 0),   # Quality never drops below 0 (clamped from -2)
    (-1, 3, -2, 0), # Expired boundary (clamped from -4)
])
def test_conjured_item_degradation(sell_in, initial_quality, expected_sell_in, expected_quality):
    items = [Item(CONJURED, sell_in, initial_quality)]
    gilded_rose = GildedRose(items)
    gilded_rose.update_quality()

    assert items[0].sell_in == expected_sell_in
    assert items[0].quality == expected_quality


class GildedRoseTest(unittest.TestCase):
    def test_foo(self):
        items = [Item("foo", 0, 0)]
        gilded_rose = GildedRose(items)
        gilded_rose.update_quality()
        self.assertEqual("foo", items[0].name)


if __name__ == '__main__':
    unittest.main()
