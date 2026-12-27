import time
import machine
from machine import Pin, SPI, UART
import st7789py as st7789
import vga1_16x32_large_font as font

LIGHT_PURPLE = st7789.color565(200, 160, 255)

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

#playlist data
playlists = ["christmas", "pop", "senior year"]

menu_index = 0

#displays playlist and highlights selected playlist
def draw_menu():
    display.fill(st7789.BLACK)
    display.text(font, "playlists:", 10, 0, st7789.WHITE)

    for i, playlist in enumerate(playlists):
        y = 65 + (i * 45)

        if i == menu_index:
            display.fill_rect(10, y, 220, 35, LIGHT_PURPLE)
            display.text(font, playlist, 20, y, st7789.WHITE)
            
        else:
            display.text(font, playlist, 20, y, st7789.WHITE)

def draw_playing():
    display.fill(st7789.BLACK)
    
    if menu_index == 0:
        display.text(font, "christmas", 10, 0, st7789.RED)
        display.text(font, "Last Christmas", 10, 60, st7789.WHITE)
    elif menu_index == 1:
        display.text(font, "pop", 10, 0, LIGHT_PURPLE)
        display.text(font, "I've Seen It", 10, 60, st7789.WHITE)
    elif menu_index == 2:
        display.text(font, "senior year", 10, 0, LIGHT_PURPLE) 
        display.text(font, "Sign of The Times", 10, 60, st7789.WHITE) # need to make title in smaller font
    

current_state = state_menu
draw_menu() #draws menu when pico turns on

while True:
    if current_state == state_menu:
        #check if up button is pressed (button 1)
        if button1.value() == 0:
            if menu_index > 0:
                menu_index -= 1
                draw_menu()
                time.sleep(0.2)
        
        if button3.value() == 0:
            if menu_index < 2: #change number later based on number of playlists
                menu_index += 1
                draw_menu()
                time.sleep(0.2)

        if button2.value() == 0:
            current_state = state_playing
            draw_playing()
            time.sleep(0.2)
            

    elif current_state == state_playing:
        if button1.value() == 0:
            current_state = state_menu
            draw_menu()
            time.sleep(0.2)