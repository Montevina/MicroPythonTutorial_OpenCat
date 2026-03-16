import time
from machine import Pin

# 初始化 LED
led = Pin(27, Pin.OUT)

# 定义摩尔斯电码的时间单位（秒）
dot_time = 0.2    # 短信号：点
dash_time = 0.6   # 长信号：划
gap_time = 0.2    # 同一个字母内信号的间隔

print("正在发送 SOS 信号...")

# 1. 发送 'S' (三个短点: · · ·)
for i in range(3):
    led.value(1)
    time.sleep(dot_time)
    led.value(0)
    time.sleep(gap_time)

time.sleep(0.4) # 字母 O 与 S 之间的停顿

# 2. 发送 'O' (三个长划: - - -)
for i in range(3):
    led.value(1)
    time.sleep(dash_time)
    led.value(0)
    time.sleep(gap_time)

time.sleep(0.4) # 字母 O 与 S 之间的停顿

# 3. 发送 'S' (三个短点: · · ·)
for i in range(3):
    led.value(1)
    time.sleep(dot_time)
    led.value(0)
    time.sleep(gap_time)

print("信号发送完毕。")