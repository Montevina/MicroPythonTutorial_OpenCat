import time
from machine import Pin

led = Pin(27, Pin.OUT)

# 第一次闪烁
led.value(1)
time.sleep(1) # 等待1秒
led.value(0)
time.sleep(1)

# 第二次闪烁
led.value(1)
time.sleep(1)
led.value(0)
time.sleep(1)

# ... (以此类推重复写5组，引导学生感受“重复”带来的繁琐，为下节课学习循环埋下伏笔)