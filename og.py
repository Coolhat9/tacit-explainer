from PIL import Image, ImageDraw, ImageFont
W,H=1200,630
im=Image.new("RGB",(W,H),(16,16,19)); d=ImageDraw.Draw(im)
F="/usr/share/fonts/opentype/inter/"
f=lambda n,s:ImageFont.truetype(F+n,s)
bold=lambda s:f("InterDisplay-Bold.otf",s)
def serif(s):
    x=ImageFont.truetype("/usr/share/fonts/truetype/google-fonts/Lora-Variable.ttf",s); x.set_variation_by_name("SemiBold"); return x
med=lambda s:f("Inter-Medium.otf",s)
d.text((70,58),"POIDH BOUNTY #1578",font=bold(30),fill=(239,143,208))
d.text((66,120),"Tacit on one page",font=serif(90),fill=(239,237,243))
d.text((70,248),"What is hidden, what is public, and how it fits",font=med(34),fill=(169,165,179))
boxes=[("Bitcoin","Taproot envelopes",(255,163,71)),("Ethereum","Confidential pool",(163,166,255)),("Tacit chain","Private TAC rollup",(239,143,208))]
for i,(a,b,c) in enumerate(boxes):
    x=70+i*375
    d.rounded_rectangle((x,350,x+310,510),18,fill=(27,27,33),outline=c,width=3)
    d.text((x+24,382),a,font=bold(42),fill=c); d.text((x+24,448),b,font=med(25),fill=(239,237,243))
def arrow(x1,x2,y,c):
    d.line((x1+8,y,x2-8,y),fill=c,width=5)
    d.polygon([(x1,y),(x1+14,y-10),(x1+14,y+10)],fill=c); d.polygon([(x2,y),(x2-14,y-10),(x2-14,y+10)],fill=c)
arrow(386,439,430,(83,211,187)); arrow(761,814,430,(239,143,208))
d.text((70,550),"Unofficial explainer · sourced from the SPEC, whitepaper and repo",font=med(25),fill=(169,165,179))
g=Image.new("RGB",(W,12));gd=ImageDraw.Draw(g)
for x in range(W):
    t=x/W; a,b=((255,163,71),(239,143,208)) if t<.5 else ((239,143,208),(163,166,255)); u=(t*2)%1
    gd.line((x,0,x,12),fill=tuple(int(a[i]+(b[i]-a[i])*u) for i in range(3)))
im.paste(g,(0,0))
im.save("og.png",optimize=True)
