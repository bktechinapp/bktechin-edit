import sys,os; sys.path.insert(0,os.path.dirname(__file__)); from lib import *
what,out=sys.argv[1],sys.argv[2]; q=float(sys.argv[3]) if len(sys.argv)>3 else 1
def save(p): bpy.context.scene.render.filepath=os.path.abspath(p); bpy.ops.render.render(write_still=True)
def chair(dark):
    reset(int(1100*q),int(1300*q),int(80*q)); dental_chair(); T=(-.12,-.08,1.0)
    camera((4.6,-4.4,2.0),T,78)
    if dark: world(.004); area((-.3,1.2,4.5),(-.1,0,.6),.8,170); area((-3,2.5,2.2),(0,0,1),.5,120,2)
    else: world(.10); area((1.2,-4.5,5),(0,0,.8),1.4,420); area((-4,-1,2.5),(0,0,1),.6,150,3); area((3,3.5,3),(0,0,1.2),1,320,2)
if what=='koltuk': chair(0)
if what=='koltuk-gece': chair(1)
if what=='dis':
    reset(int(1000*q),int(1300*q),int(80*q)); world(.09); tooth(mat('e',.72,.34,0,.35,.25)).rotation_euler=(0,0,.5)
    camera((0,-13,2.6),(0,0,-.62),88); area((4,-5,5),(0,0,0),1.6,620); area((-5,-1,1),(0,0,-.5),1,420,4); area((0,5,3),(0,0,0),1,300)
if what=='implant':
    # 140 kare: patla (0-34), yavaş dön, birleş (102-124)
    a,b=int(sys.argv[4]),int(sys.argv[5]); s=reset(int(720*q),int(1280*q),int(18*q)); s.cycles.max_bounces=4; s.render.use_border=True; s.render.border_min_x,s.render.border_max_x,s.render.border_min_y,s.render.border_max_y=.30,.70,.08,.90; world(.012)
    ti=mat('ti',.62,.24,1,0,0,.06,300); im=implant(ti); ab=abutment(mat('au',.8,.16,1)); cr=tooth(mat('e',.82,.18,0,.7),False,95); cr.scale=(.86,.86,.78)
    camera((0,-15.5,1.6),(0,0,-.1),62); area((-4,-2.5,1),(0,0,0),.7,420,6); area((4,-1,1),(0,0,0),.5,560,6); area((0,-3,7),(0,0,1),2,320); area((0,-8,0),(0,0,0),3,60)
    e=lambda x:(lambda x:x*x*x*(x*(6*x-15)+10))(min(1,max(0,x)))
    os.makedirs(out,exist_ok=True)
    for f in range(a,b,4 if len(sys.argv)>6 else 1):
        k=e(f/34)-e((f-102)/22); r=.35+f*.016
        im.location.z=-.35-1.0*k; ab.location.z=-.35+.12*k; cr.location.z=.95+1.35*k
        for o in(im,ab,cr): o.rotation_euler=(0,0,r)
        save(f'{out}/{f:04d}.png')
else: save(out)
