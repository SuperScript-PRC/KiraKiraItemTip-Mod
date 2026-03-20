# coding=utf-8
from collections import deque
from kirakiraitemtip_scripts.tooldelta.define import Item

item_tip_disp_queue = deque()  # type: deque[ItemTip]
item_tip_counter = 0


class ItemTip(object):
    def __init__(self, item, is_new):
        # type: (Item, bool) -> None
        global item_tip_counter
        item_tip_counter += 1
        self.item = item
        self.id = item_tip_counter
        self.is_new = is_new


def add_item_tip(item, is_new):
    # type: (Item, bool) -> None
    global item_tip_disp_queue
    item_tip_disp_queue.append(ItemTip(item, is_new))
    if len(item_tip_disp_queue) > 30:
        item_tip_disp_queue.popleft()
