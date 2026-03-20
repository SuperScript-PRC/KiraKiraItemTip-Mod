# coding=utf-8
import time
from kirakiraitemtip_scripts.tooldelta.api.client import GetConfigData, SetConfigData
from kirakiraitemtip_scripts.tooldelta.events.client import ActorAcquiredItemClientEvent
from .define import add_item_tip


def is_new_item(item_id):
    # type: (str) -> bool
    old_data = GetConfigData("kirakiraitemtip_newitems") or {}
    is_new = old_data.get(item_id) is None
    if is_new:
        old_data[item_id] = int(time.time())
        SetConfigData("kirakiraitemtip_newitems", old_data)
    return is_new


@ActorAcquiredItemClientEvent.Listen()
def onGotItem(event):
    # type: (ActorAcquiredItemClientEvent) -> None
    add_item_tip(event.item, is_new_item(event.item.id))
