# coding=utf-8
from kirakiraitemtip_scripts.tooldelta.events.client import ActorAcquiredItemClientEvent
from .define import add_item_tip


@ActorAcquiredItemClientEvent.Listen()
def onGotItem(event):
    # type: (ActorAcquiredItemClientEvent) -> None
    add_item_tip(event.item)
