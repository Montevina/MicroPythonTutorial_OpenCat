import time
from machine import Pin

led = Pin(27, Pin.OUT)

print("开始执行 10 次闪烁任务...")

t = 0.2  # 闪烁间隔

for i in range(20):
    led.value(1)
    time.sleep(t) # 引用变量
    led.value(0)
    time.sleep(t)

print("任务圆满完成！")