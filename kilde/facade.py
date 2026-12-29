# Facade tiles (cairo). RGBA: alpha = how much the drawn detail overrides the building's wall tint.
# Styles: 0 pudset (plaster), 1 mursten (brick), 2 bindingsværk (half-timbered). Separate glass masks.
import cairocffi as cairo, random
random.seed(4)
PXM=98.5   # ≈ pixels per metre (bay 2.6 m = 256 px)
def mk(w,h,black=False):
    s=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h); c=cairo.Context(s)
    if black: c.set_source_rgb(0,0,0); c.paint()
    return s,c
def base(c,w,h,style):
    if style in (1,2):   # brick courses: thin light mortar lines + faint per-brick variation
        ch=6.6; row=0; y=0
        while y<h:
            x=-(row%2)*11
            while x<w:
                v=random.random(); c.set_source_rgba(0,0,0,0.10*v) if v>0.5 else c.set_source_rgba(1,0.9,0.8,0.10*(0.5-v)*2)
                c.rectangle(x,y,22,ch); c.fill(); x+=22
            c.set_source_rgba(0.80,0.78,0.72,0.42); c.rectangle(0,y+ch-1.1,w,1.1); c.fill()
            x=-(row%2)*11
            while x<w: c.rectangle(x,y,1.0,ch); x+=22
            c.fill(); y+=ch; row+=1
    elif style==0: # plaster: very faint mottling
        for _ in range(int(w*h/900)):
            c.set_source_rgba(0,0,0,random.uniform(0.004,0.018)); c.arc(random.uniform(0,w),random.uniform(0,h),random.uniform(6,26),0,7); c.fill()
def timber(c,x,y,w,h):
    c.set_source_rgba(0.045,0.04,0.035,1); c.rectangle(x,y,w,h); c.fill()
def window(c,m,x,y,w,h,style,bars=(2,3)):
    frame=(0.93,0.92,0.88) if style!=2 else (0.90,0.88,0.80)
    if style==1:   # brick: flat arch / lintel band and sill in sandstone colour
        c.set_source_rgba(0.80,0.74,0.62,1); c.rectangle(x-10,y-20,w+20,14); c.fill(); c.rectangle(x-12,y+h+5,w+24,9); c.fill()
    elif style==0: # plaster: moulded surround
        c.set_source_rgba(0.95,0.94,0.90,1); c.rectangle(x-13,y-15,w+26,h+30); c.fill()
        c.set_source_rgba(0.70,0.68,0.64,1); c.rectangle(x-16,y+h+13,w+32,7); c.fill(); c.rectangle(x-16,y-21,w+32,7); c.fill()
    c.set_source_rgba(*frame,1); c.rectangle(x-5,y-5,w+10,h+10); c.fill()
    g=cairo.LinearGradient(0,y,0,y+h); g.add_color_stop_rgba(0,0.13,0.16,0.20,1); g.add_color_stop_rgba(1,0.05,0.06,0.08,1)
    c.set_source(g); c.rectangle(x,y,w,h); c.fill()
    # hint of curtains
    c.set_source_rgba(0.85,0.83,0.78,0.35); c.rectangle(x,y,w*0.16,h); c.fill(); c.rectangle(x+w*0.84,y,w*0.16,h); c.fill()
    m.set_source_rgb(1,1,1); m.rectangle(x,y,w,h); m.fill()
    c.set_source_rgba(*frame,1); m.set_source_rgb(0,0,0)
    for i in range(1,bars[0]):
        for q in (c,m): q.rectangle(x+w*i/bars[0]-2.5,y,5,h); q.fill()
    for j in range(1,bars[1]):
        for q in (c,m): q.rectangle(x,y+h*j/bars[1]-1.8,w,3.6); q.fill()
def frame2(c,w,h,bays,wy0,wy1):     # half-timbering for `bays` bays
    bw=w/bays
    timber(c,0,0,w,13); timber(c,0,h-13,w,13); timber(c,0,wy1+16,w,10)
    for b in range(bays):
        x0=b*bw
        timber(c,x0-6,0,12,h); timber(c,x0+bw-6,0,12,h); timber(c,x0+bw*0.25-5,0,10,h); timber(c,x0+bw*0.75-5,0,10,h)
        if b%2==0:
            c.set_source_rgba(0.045,0.04,0.035,1); c.set_line_width(10); c.move_to(x0+6,h-13); c.line_to(x0+bw*0.25-5,wy1+26); c.stroke()
# ---------- upper floor tiles (1 bay)
W,H=256,288
gs,gm=mk(W,H,True); gs3,gm3=mk(W,H,True)
def modern(c,m,x,y,w,h):
    c.set_source_rgba(0.16,0.17,0.19,1); c.rectangle(x-4,y-4,w+8,h+8); c.fill()
    g=cairo.LinearGradient(0,y,0,y+h); g.add_color_stop_rgba(0,0.22,0.27,0.33,1); g.add_color_stop_rgba(1,0.09,0.11,0.14,1)
    c.set_source(g); c.rectangle(x,y,w,h); c.fill(); m.set_source_rgb(1,1,1); m.rectangle(x,y,w,h); m.fill()
    c.set_source_rgba(0.85,0.86,0.86,1); m.set_source_rgb(0,0,0)
    for q in (c,m): q.rectangle(x+w/2-2,y,4,h); q.fill(); q.rectangle(x,y+h*0.3-1.5,w,3); q.fill()
for st in (0,1,2,3):
    s,c=mk(W,H); ms,m=(gs,gm) if st==0 else mk(W,H,True)
    base(c,W,H,st)
    if st==3:
        modern(c,gm3,W*0.10,H*0.20,W*0.80,H*0.52); c.set_source_rgba(0,0,0,0.10); c.rectangle(0,0,W,3); c.fill(); c.rectangle(0,0,2,H); c.fill()
    elif st==2: frame2(c,W,H,1,H*0.24,H*0.70); window(c,m,W*0.27+5,H*0.24,W*0.46-10,H*0.46,st,bars=(2,2))
    else:
        window(c,m,W*0.29,H*0.22,W*0.42,H*0.50,st)
        if st==0: c.set_source_rgba(0.93,0.92,0.88,1); c.rectangle(0,0,W,9); c.fill(); c.set_source_rgba(0.6,0.58,0.55,1); c.rectangle(0,9,W,2); c.fill()
        else: c.set_source_rgba(0.30,0.11,0.07,0.9); c.rectangle(0,0,W,6.6); c.fill()      # soldier course band
    s.write_to_png(f'tex_upper_{st}.png')
gs.write_to_png('tex_upper_glass.png'); gs3.write_to_png('tex_upper_glass_3.png')
# ---------- ground floor, residential (4 bays: window, door, window, window)
W,H=1024,336
gs,gm=mk(W,H,True); gr3,gmr3=mk(W,H,True)
for st in (0,1,2,3):
    s,c=mk(W,H); ms,m=(gs,gm) if st==0 else mk(W,H,True)
    base(c,W,H,st)
    if st==2: frame2(c,W,H,4,80,210)
    c.set_source_rgba(0.20,0.19,0.18,1) if st!=2 else c.set_source_rgba(0.10,0.09,0.08,1); c.rectangle(0,H-44,W,44); c.fill()     # plinth
    for b in (0,2,3):
        x0=b*256
        if st==3: modern(c,gmr3,x0+256*0.10,70,256*0.80,170); continue
        if st==2: window(c,m,x0+256*0.27+5,84,256*0.46-10,124,st,bars=(2,2))
        else: window(c,m,x0+256*0.29,78,256*0.42,150,st)
    x0=256; dw=104; dx=x0+128-dw/2                                   # door bay
    if st==3: m=gmr3
    if st in (0,1): c.set_source_rgba(0.93,0.92,0.88,1); c.rectangle(dx-12,54,dw+24,H-54-18); c.fill()
    elif st==3: c.set_source_rgba(0.16,0.17,0.19,1); c.rectangle(dx-8,58,dw+16,H-58-18); c.fill()
    else: timber(c,dx-11,60,dw+22,H-60-13)
    col=[(0.10,0.22,0.17),(0.16,0.10,0.07),(0.30,0.16,0.08),(0.10,0.11,0.13)][st]
    c.set_source_rgba(*col,1); c.rectangle(dx,66,dw,H-66-18); c.fill()
    c.set_source_rgba(0,0,0,0.25); c.set_line_width(3)
    for (px,py,pw,ph) in ((dx+12,150,dw-24,64),(dx+12,226,dw-24,70)): c.rectangle(px,py,pw,ph); c.stroke()
    c.set_source_rgba(0.07,0.09,0.11,1); c.rectangle(dx+12,78,dw-24,56); c.fill(); m.set_source_rgb(1,1,1); m.rectangle(dx+12,78,dw-24,56); m.fill()
    c.set_source_rgba(0.55,0.53,0.50,1); c.rectangle(dx-22,H-18,dw+44,18); c.fill()   # step
    if st==0: c.set_source_rgba(0.93,0.92,0.88,1); c.rectangle(0,0,W,9); c.fill()
    s.write_to_png(f'tex_ground_res_{st}.png')
gs.write_to_png('tex_ground_res_glass.png'); gr3.write_to_png('tex_ground_res_glass_3.png')
# ---------- ground floor, shop front (4 bays ≈ 10.4 m): two display windows + recessed glass door
s,c=mk(W,H); ms,m=mk(W,H,True)
c.set_source_rgba(0.13,0.14,0.15,1); c.rectangle(0,18,W,H-18); c.fill()                # dark shopfront surround
c.set_source_rgba(0.20,0.21,0.22,1); c.rectangle(0,18,W,50); c.fill()                  # fascia (real name signs are mounted here)
c.set_source_rgba(0.24,0.23,0.22,1); c.rectangle(0,H-30,W,30); c.fill()                # stall riser
def display(x,w):
    y,h=82,H-82-34
    g=cairo.LinearGradient(0,y,0,y+h); g.add_color_stop_rgba(0,0.46,0.38,0.26,1); g.add_color_stop_rgba(0.55,0.30,0.25,0.18,1); g.add_color_stop_rgba(1,0.16,0.14,0.11,1)
    c.set_source(g); c.rectangle(x,y,w,h); c.fill()
    for k in range(3):                                                # ceiling spots
        gx=x+w*(k+0.5)/3; rg=cairo.RadialGradient(gx,y+8,2,gx,y+8,46); rg.add_color_stop_rgba(0,1,0.92,0.75,0.9); rg.add_color_stop_rgba(1,1,0.9,0.7,0)
        c.set_source(rg); c.rectangle(x,y,w,70); c.fill()
    n=random.randint(4,7)                                             # display goods / mannequin-ish shapes
    for k in range(n):
        gx=x+14+k*(w-28)/n; gw=(w-40)/n; gh=random.uniform(40,120)
        v=random.uniform(.25,.6); c.set_source_rgba(v+random.uniform(-.06,.12),v+random.uniform(-.06,.06),v+random.uniform(-.1,.04),1); c.rectangle(gx,y+h-gh,gw,gh); c.fill()
    c.set_source_rgba(0.10,0.10,0.10,1); c.rectangle(x,y+h-12,w,12); c.fill()
    m.set_source_rgb(1,1,1); m.rectangle(x,y,w,h); m.fill()
    c.set_source_rgba(0.08,0.08,0.09,1); c.rectangle(x+w/2-3,y,6,h); c.fill(); m.set_source_rgb(0,0,0); m.rectangle(x+w/2-3,y,6,h); m.fill()
display(34,372); display(618,372)
c.set_source_rgba(0.07,0.07,0.08,1); c.rectangle(440,74,144,H-74); c.fill()
g=cairo.LinearGradient(0,82,0,H); g.add_color_stop_rgba(0,0.36,0.30,0.21,1); g.add_color_stop_rgba(1,0.14,0.12,0.10,1)
c.set_source(g); c.rectangle(462,88,100,H-88-14); c.fill(); m.set_source_rgb(1,1,1); m.rectangle(462,88,100,H-88-14); m.fill()
c.set_source_rgba(0.75,0.75,0.72,1); c.rectangle(548,200,5,34); c.fill()
c.set_source_rgba(0.80,0.78,0.74,1); c.rectangle(0,0,W,18); c.fill()                   # cornice above the shop
s.write_to_png('tex_ground_shop.png'); ms.write_to_png('tex_ground_shop_glass.png')

# ---------- shop fronts with photo displays (AI-generated interiors, one per shop type) -> one atlas, row k = kind k
from PIL import Image, ImageEnhance, ImageOps
import os
import json
KINDS=json.load(open('scene.json'))['disp']
base_im=Image.open('tex_ground_shop.png').convert('RGB')
atlas=Image.new('RGB',(1024,336*len(KINDS)))
for k,name in enumerate(KINDS):
    im=base_im.copy(); p=f'shopphotos/{name}.jpg'
    if k and os.path.exists(p):
        ph=Image.open(p).convert('RGB')
        for j,(x,w) in enumerate(((34,372),(618,372))):
            y,h=82,336-82-34
            t=ImageOps.fit(ph if j==0 else ImageOps.mirror(ph),(w,h),Image.LANCZOS,centering=(0.5,0.55))
            t=ImageEnhance.Brightness(t).enhance(0.88); im.paste(t,(x,y))
            im.paste((20,20,22),(x+w//2-3,y,x+w//2+3,y+h))                      # mullion
        d=ImageOps.fit(ph,(100,336-88-14),Image.LANCZOS,centering=(0.5,0.5)); im.paste(ImageEnhance.Brightness(d).enhance(0.6),(462,88))
    atlas.paste(im,(0,336*(len(KINDS)-1-k)))
atlas.save('tex_shop_atlas.jpg',quality=88)
