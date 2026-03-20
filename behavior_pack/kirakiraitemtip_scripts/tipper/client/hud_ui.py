# coding=utf-8
from collections import deque
from kirakiraitemtip_scripts.tooldelta.define import Item
from kirakiraitemtip_scripts.tooldelta.events.client import UiInitFinishedEvent
from kirakiraitemtip_scripts.tooldelta.api.client import GetItemHoverName
from kirakiraitemtip_scripts.tooldelta.ui import (
    ToolDeltaScreen,
    UBaseCtrl,
    RegistToolDeltaScreen,
)
from .define import ItemTip, item_tip_disp_queue
from .item_quality_map import get_quality, get_quality_color

CTPS = 30

CTRL_X_SIZE = 100
CTRL_Y_SIZE = 12
PANEL_Y_SIZE = 96

IMTRO_TIME = 0.3
DISAPPEAR_TIME = 4
FADE_TIME = 0.5

EXISTS = 0
DISAPPEARED = 1
OUT_OF_STAGE = 2


@RegistToolDeltaScreen("ItemGettedHudUI.main")
class ItemGettedHudUI(ToolDeltaScreen):
    _instance = None

    def __init__(self, screen_name, screen_instance, params=None):
        ToolDeltaScreen.__init__(self, screen_name, screen_instance, params)
        self.existing_tip_ctrls_deque = deque()  # type: deque[ItemTipCtrl]
        self.moveup_times = 0
        self.max_y = 0

    def OnCreate(self):
        pass

    def OnTicking(self):
        if item_tip_disp_queue:
            item_tip = item_tip_disp_queue.popleft()
            self.add_item_tip(item_tip)
        if self.moveup_times > 0:
            self.move_up(2)
            self.moveup_times -= 2
            self.max_y -= 2
        if self.existing_tip_ctrls_deque:
            tips_to_move = 0
            for tip_ctrl in self.existing_tip_ctrls_deque:
                tip_ctrl.tick()
                status = tip_ctrl.get_status()
                if status != EXISTS:
                    if status == DISAPPEARED:
                        self.moveup_times += CTRL_Y_SIZE
                    tips_to_move += 1
            while tips_to_move > 0:
                self.existing_tip_ctrls_deque.popleft()
                tips_to_move -= 1

    def add_item_tip(self, item_tip):
        # type: (ItemTip) -> None
        if len(self.existing_tip_ctrls_deque) > 40:
            return
        self.max_y += CTRL_Y_SIZE
        self.existing_tip_ctrls_deque.append(
            ItemTipCtrl(
                item_tip,
                self.max_y,
            )
        )
        if len(self.existing_tip_ctrls_deque) > PANEL_Y_SIZE // CTRL_Y_SIZE:
            self.moveup_times += CTRL_Y_SIZE

    def move_up(self, y):
        # type: (int) -> None
        for tip_ctrl in self.existing_tip_ctrls_deque:
            tip_ctrl.move_up(y)

    @classmethod
    def instance(cls):
        if cls._instance is None:
            cls._instance = cls.CreateUI({"isHud": True})
        return cls._instance


class ItemTipCtrl(object):
    def __init__(self, item_tip, y):
        # type: (ItemTip, int) -> None
        self.id = item_tip.id
        self.item = item_tip.item
        self.e = ItemGettedHudUI.instance()["/tips_panel"].AddElement(
            "ItemGettedHudUI.item_getted_tip_bar", "tip_bar_%d" % self.id
        )
        self.e["item_renderer"].asItemRenderer().SetUiItem(self.item)
        self.alpha_panel = self.e["alpha_available_panel"]
        self.alpha_panel["bar_img"].asImage().SetSpriteColor(
            get_quality_color(get_quality(self.item.id))
        )
        self.alpha_panel["item_label"].asLabel().SetText(
            "%s§r x %d" % (GetItemHoverName(self.item.id), self.item.count)
        )
        self.alpha_panel["item_label/new_item_tip"].SetVisible(item_tip.is_new)
        self.e.SetPos((0, y))
        self.x = 0
        self.y = y
        self.intro_timer = 0
        self.fade_timer = 0
        self._xsub_add = 0
        self._xsub_speed = 0
        self.alpha = 0

    def tick(self):
        if self.intro_timer < IMTRO_TIME * CTPS:
            self.intro_timer += 1
            self.alpha += 1.0 / IMTRO_TIME / CTPS
            self.alpha_panel.SetAlpha(self.alpha)
        if self.y < PANEL_Y_SIZE and self.intro_timer >= IMTRO_TIME:
            self.fade_timer += 1
        if self.fade_timer > DISAPPEAR_TIME * CTPS:
            # self._xsub_add -= 0.02
            # self._xsub_speed += self._xsub_add
            # self.x += self._xsub_speed
            # self.e.SetPos((self.x, self.y))
            self.alpha -= float(FADE_TIME) / CTPS
            self.alpha_panel.SetAlpha(self.alpha)

    def move_up(self, y):
        # type: (int) -> None
        self.y -= y
        self.e.SetPos((0, self.y))

    def get_status(self):
        # type: () -> int
        if self.alpha <= 0:
            self.e.Remove()
            return DISAPPEARED
        elif self.y <= -CTRL_Y_SIZE:
            self.e.Remove()
            return OUT_OF_STAGE
        else:
            return EXISTS

    def __hash__(self):
        return hash(self.id)

    def __eq__(self, other):
        return self.id == other.id


@UiInitFinishedEvent.Listen()
def onUiFinished(event):
    ItemGettedHudUI.instance()
