import sys, math, subprocess, os
from PIL import Image, ImageDraw, ImageFont
P='/tmp/claude-0/-home-claude/76e6ad2c-1b2b-559a-8f71-7338301a40ea/scratchpad/p'
W,H,FPS,DUR=1080,1920,30,10.2
BG=(251,246,238); INK=(29,26,34); OR=(255,106,61)
F=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf',66)
FL=ImageFont.truetype('/usr/share/fonts/opentype/inter/InterDisplay-Medium.otf',52)
scr=Image.open(P+'/screen.png').convert('RGB')
base_s=W/scr.width  # 1.193
L1="you meet someone great\nat a party."
L2="next morning:\nno name, no number."
def ease(t): t=max(0,min(1,t)); return t*t*(3-2*t)
def typed(s,t0,t1,t):
    n=int(len(s)*max(0,min(1,(t-t0)/(t1-t0)))); return s[:n]
def scene_a(t):
    im=Image.new('RGB',(W,H),BG); d=ImageDraw.Draw(im)
    d.multiline_text((96,640),typed(L1,0.15,1.3,t),font=F,fill=INK,spacing=18)
    d.multiline_text((96,900),typed(L2,1.75,2.7,t),font=F,fill=(120,112,128),spacing=18)
    # blinking caret
    if int(t*2)%2==0 and t<3.0:
        cur = L2 if t>=1.75 else L1; txt=typed(cur,1.75 if t>=1.75 else 0.15,2.7 if t>=1.75 else 1.3,t)
        y0=900 if t>=1.75 else 640; lines=txt.split('\n'); last=lines[-1]
        x=96+d.textlength(last,font=F); y=y0+(len(lines)-1)*(66+18+14)
        d.rectangle((x+6,y+6,x+11,y+78),fill=OR)
    return im
def scene_b(tb):
    # push-in towards the QR card
    z=1.0+0.07*ease((tb-0.3)/4.2)
    s=base_s*z
    cx,cy=450,470   # focus point in crop coords
    vw,vh=W/s,H/s
    left=cx-vw/2*(1-0.0); top=0+ (cy-vh*0.33)*ease((tb-0.3)/4.2)
    left=(scr.width-vw)*0.25; top=0
    im=scr.resize((int(scr.width*s),int(scr.height*s)),Image.LANCZOS) if False else None
    box=(left,top,left+vw,top+vh)
    im=scr.transform((W,H),Image.EXTENT,box,Image.BICUBIC)
    d=ImageDraw.Draw(im,'RGBA')
    # ring around QR (crop coords 60..385 x, 355..675 y)
    if tb>2.6:
        p=(tb-2.6)
        a=int(255*min(1,p/0.25))
        def m(x,y): return ((x-left)*s,(y-top)*s)
        x0,y0=m(52,347); x1,y1=m(393,683)
        g=6+10*abs(math.sin(p*3.2))
        d.rounded_rectangle((x0-g,y0-g,x1+g,y1+g),radius=28,outline=OR+(a,),width=9)
    if tb>3.1:
        a=ease((tb-3.1)/0.35)
        txt="next time, let them scan this."
        tw=d.textlength(txt,font=FL); pw=tw+80; ph=118
        x=(W-pw)/2; y=H-185+30*(1-a)
        d.rounded_rectangle((x,y,x+pw,y+ph),radius=59,fill=INK+(int(240*a),))
        d.text((x+40,y+28),txt,font=FL,fill=(255,255,255,int(255*a)))
    return im
TA=3.4
os.makedirs(P+'/fr',exist_ok=True)
for i in range(int(DUR*FPS)):
    t=i/FPS
    if t<TA: im=scene_a(t)
    else:
        tb=t-TA; im=scene_b(tb)
        if tb<0.4:  # slide up over scene A
            a=ease(tb/0.4); bg=scene_a(TA-0.01); y=int(H*(1-a))
            bg.paste(im.crop((0,0,W,H-y)),(0,y)); im=bg
    im.save(f'{P}/fr/{i:04d}.png')
