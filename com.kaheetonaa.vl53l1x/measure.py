import time
import random

from mpos import Activity, DisplayMetrics, InputManager, SharedPreferences

try:
    import lvgl as lv # pyright: ignore[reportMissingModuleSource]
except ImportError:
    pass  # lv is already available as a global in MicroPython OS

class Measure(Activity):
    def onCreate(self):
        screen = lv.obj()
        label = lv.label(screen)
        label.set_text('Hello World!')
        label.center()
        self.setContentView(screen)