import time
import machine
from machine import Pin, SPI, UART
import st7789py as st7789
import vga1_16x32_large_font as font

#pin setup ----
spi = SPI(0, baudrate=40000000, polarity=0, phase=0, sck=Pin(18), mosi=Pin(19))
res = Pin(20, Pin.OUT)
dc  = Pin(21, Pin.OUT)
cs  = Pin(17, Pin.OUT)
blk = Pin(22, Pin.OUT)

#button setup
button1 = Pin(0, Pin.IN, Pin.PULL_UP)
button2 = Pin(1, Pin.IN, Pin.PULL_UP)
button3 = Pin(2, Pin.IN, Pin.PULL_UP)
button4 = Pin(3, Pin.IN, Pin.PULL_UP)
button5 = Pin(10,Pin.IN, Pin.PULL_UP)

#ui states
state_welcome = 0
state_menu = 1
state_playing = 2

#initialize screen
display = st7789.ST7789(
    spi, 240, 240,
    reset=res,
    cs=cs,
    dc=dc,
    backlight=blk,
    rotation=0
)

display.fill(st7789.BLUE)
display.text(font, "Test", 80, 80, st7789.CYAN)