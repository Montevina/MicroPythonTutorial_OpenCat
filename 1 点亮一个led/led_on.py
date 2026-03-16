from machine import Pin

# 定义 led 对象：在27号引脚，设置为“输出”模式
led = Pin(27, Pin.OUT)

# 让引脚输出高电压
led.value(1)
print("LED 已开启")