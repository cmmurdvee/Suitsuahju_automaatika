"""Small original ILI9341 RGB565 / XPT2046 adapter, SPI shared safely.
No external Python libraries. Uses MicroPython's built-in 8x8 font.
"""
import time
class TFT:
    def __init__(self, spi, cs, dc, rst, touch_cs, rotation=90):
        self.spi,self.cs,self.dc,self.rst,self.tcs=spi,cs,dc,rst,touch_cs
        self.cs.value(1);self.tcs.value(1)
        rst.value(0);time.sleep_ms(20);rst.value(1);time.sleep_ms(120)
        self.command(0x01);time.sleep_ms(150)
        for cmd,data in [(0x28,b''),(0xCF,b'\x00\xC1\x30'),(0xED,b'\x64\x03\x12\x81'),
            (0xE8,b'\x85\x00\x78'),(0xCB,b'\x39\x2c\x00\x34\x02'),(0xF7,b'\x20'),
            (0xEA,b'\x00\x00'),(0xC0,b'\x23'),(0xC1,b'\x10'),(0xC5,b'\x3e\x28'),
            (0xC7,b'\x86'),(0x3A,b'\x55'),(0xB1,b'\x00\x18'),(0xB6,b'\x08\x82\x27'),
            (0xF2,b'\x00'),(0x26,b'\x01')]:
            self.command(cmd,data)
        self.command(0x36,bytes([0x28 if rotation==90 else 0xE8]))
        self.command(0x11);time.sleep_ms(120);self.command(0x29);time.sleep_ms(20)
    def command(self, cmd, data=None):
        self.cs.value(0)
        try:
            self.dc.value(0);self.spi.write(bytes([cmd]))
            if data:
                self.dc.value(1);self.spi.write(data)
        finally:self.cs.value(1)
    def window(self,x,y,w,h):
        self.command(0x2A,bytes([x>>8,x&255,(x+w-1)>>8,(x+w-1)&255]))
        self.command(0x2B,bytes([y>>8,y&255,(y+h-1)>>8,(y+h-1)&255]))
        self.command(0x2C)
    def fill_rect(self,x,y,w,h,color):
        if w<=0 or h<=0:return
        self.window(x,y,w,h);row=bytes([color>>8,color&255])*w
        self.cs.value(0);self.dc.value(1)
        try:
            for _ in range(h):self.spi.write(row)
        finally:self.cs.value(1)
    def text(self,text,x,y,color=0xffff,bg=0x1082,scale=1):
        import framebuf
        replacements={'õ':'o','ä':'a','ö':'o','ü':'u','Õ':'O','Ä':'A','Ö':'O','Ü':'U','°':' '}
        text=''.join(replacements.get(ch,ch) for ch in str(text))
        maxchars=(320-x)//(8*scale)
        text=text[:maxchars]
        if not text:return
        width=len(text)*8
        fb=framebuf.FrameBuffer(bytearray(width),width,8,framebuf.MONO_HLSB)
        fb.text(text,0,0,1)
        self.window(x,y,width*scale,8*scale)
        row=bytearray(width*scale*2)
        self.cs.value(0);self.dc.value(1)
        try:
            for yy in range(8):
                k=0
                for xx in range(width):
                    c=color if fb.pixel(xx,yy) else bg
                    for _ in range(scale):row[k]=c>>8;row[k+1]=c&255;k+=2
                for _ in range(scale):self.spi.write(row)
        finally:self.cs.value(1)
    def touch_adc(self,command):
        tx=bytes([command,0,0]);rx=bytearray(3)
        self.tcs.value(0)
        try:self.spi.write_readinto(tx,rx)
        finally:self.tcs.value(1)
        return ((rx[1]<<8)|rx[2])>>3 & 4095
    def touched(self):
        self.cs.value(1)
        self.spi.init(baudrate=1000000,polarity=0,phase=0)
        try:
            z=self.touch_adc(0xB0)
            if not 100<z<4000:return False
            x=self.touch_adc(0xD0);y=self.touch_adc(0x90)
            return 100<x<4000 and 100<y<4000
        finally:
            self.tcs.value(1);self.spi.init(baudrate=20000000,polarity=0,phase=0)
