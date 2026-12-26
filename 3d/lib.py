"""BKTECHIN 3D obje kütüphanesi (Blender/bpy). Hepsi sıfırdan modellenir, lisans derdi yoktur."""
import bpy, math, numpy as np
from mathutils import Vector
def reset(w,h,samples=48):
    bpy.ops.wm.read_factory_settings(use_empty=True); s=bpy.context.scene
    s.render.engine='CYCLES'; s.cycles.samples=samples; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'
    s.render.film_transparent=True; s.render.resolution_x=w; s.render.resolution_y=h; s.render.image_settings.color_mode='RGBA'
    s.view_settings.view_transform='AgX'; s.view_settings.look='AgX - Medium High Contrast'
    s.cycles.max_bounces=5; s.render.use_persistent_data=True
    s.world=bpy.data.worlds.new('w'); s.world.use_nodes=True; return s
def world(v): bpy.context.scene.world.node_tree.nodes['Background'].inputs[0].default_value=(v,v,v,1)
def mat(name,c,rough=.4,metal=0,coat=0,sss=0,bump=0,scale=60):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(c,c,c,1) if not isinstance(c,tuple) else (*c,1)
    b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Coat Weight'].default_value=coat
    if sss: b.inputs['Subsurface Weight'].default_value=sss; b.inputs['Subsurface Radius'].default_value=(.1,.1,.1); b.inputs['Subsurface Scale'].default_value=.3
    if bump:
        n=nt.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=6
        u=nt.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value=bump; u.inputs['Distance'].default_value=.01
        nt.links.new(n.outputs[0],u.inputs['Height']); nt.links.new(u.outputs[0],b.inputs['Normal'])
    return m
def mesh(name,v,f,m,smooth=True):
    me=bpy.data.meshes.new(name); me.from_pydata([tuple(map(float,p)) for p in v],[],[tuple(map(int,q)) for q in f]); me.update()
    o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); me.materials.append(m)
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    return o
def area(loc,to,size,power,sy=None):
    l=bpy.data.lights.new('a','AREA'); l.energy=power; l.size=size
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    o=bpy.data.objects.new('a',l); bpy.context.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); return o
def camera(loc,to,lens=70):
    c=bpy.data.cameras.new('c'); c.lens=lens; o=bpy.data.objects.new('c',c); bpy.context.collection.objects.link(o); o.location=loc
    o.rotation_euler=(Vector(to)-Vector(loc)).to_track_quat('-Z','Y').to_euler(); bpy.context.scene.camera=o; return o
def grid_faces(nu,nv,wrap_v=True):
    return [(i*nv+j,i*nv+(j+1)%nv,(i+1)*nv+(j+1)%nv,(i+1)*nv+j) for i in range(nu-1) for j in range(nv if wrap_v else nv-1)]
def lathe(name,prof,m,n=96,fn=None):
    """prof: [(r,z)], fn(theta,z,r)->r"""
    v=[]
    for r,z in prof:
        for j in range(n):
            t=2*math.pi*j/n; R=fn(t,z,r) if fn else r; v.append((R*math.cos(t),R*math.sin(t),z))
    f=grid_faces(len(prof),n)+[tuple(range(n))[::-1],tuple(range((len(prof)-1)*n,len(prof)*n))]
    return mesh(name,v,f,m)
def tube(pts,r,m,res=10):
    c=bpy.data.curves.new('t','CURVE'); c.dimensions='3D'; c.bevel_depth=r; c.bevel_resolution=8; c.use_fill_caps=True; c.resolution_u=res
    s=c.splines.new('NURBS'); s.points.add(len(pts)-1)
    for p,q in zip(s.points,pts): p.co=(*q,1)
    s.use_endpoint_u=True; s.order_u=min(4,len(pts)); c.materials.append(m)
    o=bpy.data.objects.new('t',c); bpy.context.collection.objects.link(o); return o
def box(loc,dim,m,bev=.02,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.scale=dim
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True)
    b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=6; o.data.materials.append(m); o.data.polygons.foreach_set('use_smooth',[True]*6); return o
def cyl(loc,r,h,m,bev=.01,rot=(0,0,0)):
    bpy.ops.mesh.primitive_cylinder_add(radius=r,depth=h,location=loc,rotation=rot,vertices=96); o=bpy.context.object
    b=o.modifiers.new('b','BEVEL'); b.width=bev; b.segments=5; b.limit_method='ANGLE'; o.data.materials.append(m)
    o.data.polygons.foreach_set('use_smooth',[True]*len(o.data.polygons)); return o
def smin(a,b,k): h=np.clip(.5+.5*(b-a)/k,0,1); return b*(1-h)+a*h-k*h*(1-h)
def tooth(m,roots=True,res=130):
    from skimage.measure import marching_cubes
    L=np.array([-1.35,-1.35,-2.6]); H=np.array([1.35,1.35,1.35]); st=(H[0]-L[0])/res
    x,y,z=np.meshgrid(*[np.arange(L[i],H[i],st) for i in range(3)],indexing='ij')
    sp=lambda a:np.log1p(np.exp(a*5))/5; taper=1.03-.17*np.minimum(sp(-z-.1),1)-.12*np.minimum(sp(z-.1),1)
    X,Y=x/(1.02*taper),y/(.92*taper)
    d=((np.abs(X)**2.7+np.abs(Y)**2.7+(np.abs(z)/.86)**3.4)**(1/2.9)-1)*.8
    for sx in(-1,1):
        for sy in(-1,1):
            d=smin(d,np.sqrt((x-sx*.46)**2+(y-sy*.40)**2+((z-.62)/1.05)**2)-.37,.16)
    g=lambda a,w:np.exp(-(a/w)**2)
    top=np.clip((z-.35)/.4,0,1)
    d+=top*(.17*g(x+.12*np.sin(y*3),.13)+.17*g(y+.10*np.sin(x*4),.12))
    
    if roots:
        for sx in(-1,1):
            t=np.clip((-z-.45)/1.95,0,1); cx=sx*(.40+.22*np.sin(t*2.4)); r=.47*(1-t)**.62+.07
            q=np.sqrt(((x-cx)/1)**2+(y/1.18)**2)-r; q=np.maximum(q,-(z+2.42)); q=np.maximum(q,z+.2)
            d=smin(d,q*.85,.24)
    v,f,_,_=marching_cubes(d,0); o=mesh('tooth',v*st+L,f[:,::-1],m)
    s=o.modifiers.new('s','SMOOTH'); s.iterations=14; s.factor=.5; return o
def implant(m):
    P=.21; prof=[(1,z) for z in np.linspace(-2.6,0,330)]
    def fn(t,z,_):
        u=(z+2.6)/2.6; core=.30+.13*min(1,u*1.6); tip=min(1,(u/.10)**.5) if u<.10 else 1
        ph=(z/P-t/(2*math.pi))%1; tri=max(0,1-abs(ph-.5)/.36)**.8
        amp=.12*min(1,u/.12)*min(1,max(0,(.93-u)/.05)); return core*max(.02,tip)+amp*tri
    return lathe('implant',prof,m,96,fn)
def abutment(m):
    p=[(.20,-.35),(.22,-.33),(.22,0),(.30,.02),(.43,.05),(.52,.24),(.55,.34),(.53,.37),(.42,.40),(.36,.95),(.34,1.0),(.20,1.01),(.18,.98),(.17,.8),(.02,.8)]
    q=[]
    for a,b in zip(p,p[1:]): q+= [(a[0]+(b[0]-a[0])*k/4,a[1]+(b[1]-a[1])*k/4) for k in range(4)]
    return lathe('abut',q+[p[-1]],m,96,lambda t,z,r:r*(1-.05*max(0,math.cos(6*t))) if z<0 else r)
def pad(path,w,th,m):
    """yan profil boyunca süpürülmüş döşeme minderi. path:(y,z) listesi"""
    P=np.array(path,float); n=40; t=np.linspace(0,len(P)-1,n); Q=np.stack([np.interp(t,range(len(P)),P[:,k]) for k in(0,1)],1)
    for _ in range(12): Q[1:-1]=(Q[:-2]+2*Q[1:-1]+Q[2:])/4
    T=np.gradient(Q,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; N=np.stack([-T[:,1],T[:,0]],1); v=[];K=48
    for i in range(n):
        u=i/(n-1); e=(1-abs(2*u-1)**9)**(1/2.6) if 0<u<1 else .02
        for j in range(K):
            a=2*math.pi*j/K; c,s=math.cos(a),math.sin(a); cx=math.copysign(abs(c)**.32,c); sz=math.copysign(abs(s)**.62,s)
            crown=1-.0*cx; X=w/2*cx*(.90+.10*e); h=th/2*sz*e*(1+.18*(1-cx*cx))
            v.append((X,Q[i,0]+N[i,0]*h,Q[i,1]+N[i,1]*h))
    f=grid_faces(n,K)+[tuple(range(K))[::-1],tuple(range((n-1)*K,n*K))]; return mesh('pad',v,f,m)
def dental_chair():
    lea=mat('lea',.045,.42,0,.15,0,.25,220); sh=mat('shell',.62,.28,0,.5); st=mat('steel',.75,.18,1); dk=mat('dk',.03,.35)
    pad([(-1.02,.50),(-.62,.60),(-.36,.645)],.50,.12,lea); pad([(-.34,.64),(-.05,.615),(.22,.66)],.58,.14,lea)
    pad([(.24,.70),(.42,.95),(.60,1.25),(.70,1.42)],.56,.13,lea); pad([(.735,1.47),(.80,1.58),(.85,1.67)],.27,.10,lea)
    pad([(-.98,.43),(-.36,.555),(.18,.56),(.33,.72)],.42,.07,sh); pad([(.32,.70),(.50,.96),(.72,1.33)],.44,.05,sh)
    tube([(0,.69,1.33),(0,.76,1.44),(0,.82,1.60)],.018,st)
    box((0,.02,.40),(.26,.42,.26),sh,.06); box((0,.05,.19),(.20,.26,.30),sh,.05); box((0,-.02,.035),(.62,1.05,.07),sh,.03)
    for s in(-1,1): tube([(s*.31,.30,.70),(s*.36,.26,.86),(s*.36,.05,.88),(s*.36,-.20,.86)],.030,lea); tube([(s*.22,.28,.58),(s*.33,.29,.64),(s*.33,.28,.80)],.02,st)
    # ünit gövdesi, tepsi, lamba
    box((-.62,.30,.48),(.24,.34,.92),sh,.06); cyl((-.62,.30,.97),.12,.05,st,.015)
    tube([(-.62,.42,.9),(-.62,.42,1.6),(-.62,.42,2.05),(-.62,.36,2.12)],.026,st); tube([(-.62,.38,2.1),(-.40,.15,2.16),(-.10,-.02,2.02)],.022,st); tube([(-.10,-.02,2.02),(-.06,-.04,1.96),(-.04,-.05,1.90)],.018,st)
    box((-.03,-.06,1.86),(.36,.17,.08),sh,.035,(.25,0,.1)); box((-.03,-.07,1.815),(.29,.12,.02),mat('lens',.9,.05,0,1),.008,(.25,0,.1))
    tube([(-.62,.2,.9),(-.62,-.05,1.05),(-.60,-.35,.98)],.022,st); box((-.52,-.45,.98),(.42,.30,.035),sh,.015)
    for i in range(5): cyl((-.68+i*.08,-.60,1.03),.011,.17,st,.004,(.5,0,0)); tube([(-.68+i*.08,-.55,.96),(-.68+i*.08,-.45,.72+.02*i),(-.64+i*.04,-.1,.70),(-.62,.14,.62)],.007,dk)
