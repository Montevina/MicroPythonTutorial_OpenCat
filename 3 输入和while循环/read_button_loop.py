import time
from machine import Pin

button = Pin(0, Pin.IN)

while True:  # 开启死循环模式
    val = button.value()
    print("当前按键状态:", val)
    time.sleep(0.1) # 别跑太快，给芯片喘口气