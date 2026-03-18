from machine import Pin
button = Pin(0, Pin.IN)
led = Pin(27, Pin.OUT)

print("程序开始：灯灭，等待按键...")
led.value(0)

# 条件循环：只要按键的值是 1 (松开状态)，就一直在这里打转
while button.value() == 1:
    pass # pass 代表“什么也不做”，仅仅是等待

# 一旦按键变成 0 (按下)，跳出循环，执行下面代码
print("按键已按下，执行点灯任务！")
led.value(1)