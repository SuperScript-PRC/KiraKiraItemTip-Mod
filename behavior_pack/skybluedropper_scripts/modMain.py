# coding=utf-8

from .tooldelta.mod_main import ToolDeltaMod, RegisterMod
from . import entry


@RegisterMod()
class GenshinItemGettedTip(ToolDeltaMod):
    name = "GenshinItemGettedTip"
    version = (1, 0, 0)


entry.entry()
