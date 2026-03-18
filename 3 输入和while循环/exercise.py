import time
from machine import Pin

# 初始化硬件
led = Pin(27, Pin.OUT)
button = Pin(0, Pin.IN)

# 1. 初始状态：灯常亮
led.value(1)
print("系统就绪：灯已点亮，请按下按键开始倒计时...")

# 2. 条件循环：只要按键没按下(值为1)，就一直在这里等待
while button.value() == 1:
    pass  # 空转，等待按键动作

# 3. 跳出循环后，代表按键已按下
print("收到指令，开始10秒倒计时：")

# 4. 执行10秒闪烁倒计时
for i in range(10):
    remaining = 10 - i
    print("剩余时间:", remaining, "秒")
    
    # LED 闪烁逻辑（亮0.5秒 + 灭0.5秒 = 1秒）
    led.value(1)
    time.sleep(0.5)
    led.value(0)
    time.sleep(0.5)

# 5. 任务结束
print("时间到，关闭所有灯光。")
led.value(0)