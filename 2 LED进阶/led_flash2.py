import time
from machine import Pin

led = Pin(27, Pin.OUT)

print("开始执行 10 次闪烁任务...")

for i in range(10):
    led.value(1)
    time.sleep(0.5)
    led.value(0)
    time.sleep(0.5)
    print("进度：", i + 1, "/10") # 实时反馈进度

print("任务圆满完成！")