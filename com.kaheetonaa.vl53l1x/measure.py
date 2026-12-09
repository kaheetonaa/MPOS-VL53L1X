from machine import Pin, I2C
from VL53L1X.VL53L1X import VL53L1X

from mpos import Activity, DisplayMetrics, InputManager, SharedPreferences

try:
    import lvgl as lv # pyright: ignore[reportMissingModuleSource]
except ImportError:
    pass  # lv is already available as a global in MicroPython OS
sensor = VL53L1X(scl_pin=48,sda_pin=47)
class Measure(Activity):
	def onCreate(self):
		self.i=0
		screen = lv.obj()
		self.chart = lv.chart(screen)
		self.chart.set_size(250, 200)
		self.chart.center()
		self.chart.set_axis_range(lv.chart.AXIS.PRIMARY_Y, 0, 4000)
		self.chart.set_type(lv.chart.TYPE.LINE)   # Show lines and points too
		self.chart.set_point_count(10)
		self.chart.set_update_mode(lv.chart.UPDATE_MODE.CIRCULAR)
		self.ser1 = self.chart.add_series(lv.palette_main(lv.PALETTE.RED), lv.chart.AXIS.PRIMARY_Y)
		self.label = lv.label(screen)
		self.label.set_text("Loading ...")
		self.label.set_pos(60,50)
		self.setContentView(screen)
		
			
	def onResume(self, screen):
		super().onResume(screen)
		self.timer = lv.timer_create(self.update, 30, None)
	def update(self,timer):
		self.chart.set_next_value(self.ser1,sensor.distance())
		self.chart.refresh()      #  Required after direct set
		self.label.set_text("The distance is "+str(sensor.distance())+" mm")
