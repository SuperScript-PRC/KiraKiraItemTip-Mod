# coding=utf-8
from collections import deque
from kirakiraitemtip_scripts.tooldelta.define import Item

item_tip_disp_queue = deque()  # type: deque[ItemTip]
item_tip_counter = 0


class ItemTip(object):
    def __init__(self, item):
        # type: (Item) -> None
        global item_tip_counter
        item_tip_counter += 1
        self.item = item
        self.id = item_tip_counter


def add_item_tip(item):
    # type: (Item) -> None
    global item_tip_disp_queue
    item_tip_disp_queue.append(ItemTip(item))
    if len(item_tip_disp_queue) > 30:
        item_tip_disp_queue.popleft()
