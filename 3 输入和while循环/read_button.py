from machine import Pin
button = Pin(0, Pin.IN) # 这里的 0 是板载 BOOT 键

# 手动运行观察：在 Shell 里多次输入并回车
print(button.value())