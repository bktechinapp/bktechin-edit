"""Küp dünyası: 1000 pahlı küp + stüdyo fonu. sahne.py her kare için konum/dönüş/ölçek/renk verir."""
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib import *
from mathutils import Matrix,Euler
N=1000
def build(w,h,spp):
    s=reset(w,h,spp); s.render.film_transparent=False; s.cycles.max_bounces=2; s.cycles.diffuse_bounces=1; s.cycles.glossy_bounces=1
    s.cycles.use_adaptive_sampling=False; s.cycles.use_light_tree=False; s.cycles.seed=3; s.cycles.denoising_prefilter='FAST'; s.cycles.denoising_quality='BALANCED'
    s.cycles.caustics_reflective=False; s.cycles.caustics_refractive=False; s.render.image_settings.file_format='JPEG'; s.render.image_settings.quality=95; s.render.image_settings.color_mode='RGB'
    s.view_settings.view_transform='Standard'; s.view_settings.look='None'
    m=bpy.data.materials.new('kup'); m.use_nodes=True; nt=m.node_tree; b=nt.nodes['Principled BSDF']; o=nt.nodes.new('ShaderNodeObjectInfo')
    nt.links.new(o.outputs['Color'],b.inputs['Base Color']); nt.links.new(o.outputs['Color'],b.inputs['Emission Color'])
    ma=nt.nodes.new('ShaderNodeMath'); ma.operation='SUBTRACT'; ma.inputs[0].default_value=1; nt.links.new(o.outputs['Alpha'],ma.inputs[1]); nt.links.new(ma.outputs[0],b.inputs['Emission Strength'])
    b.inputs['Roughness'].default_value=.38; b.inputs['Specular IOR Level'].default_value=.3; b.inputs['Coat Weight'].default_value=.12; b.inputs['Coat Roughness'].default_value=.08
    bpy.ops.mesh.primitive_cube_add(size=1); c=bpy.context.object; c.data.materials.append(m)
    mo=c.modifiers.new('b','BEVEL'); mo.width=.07; mo.segments=3; bpy.ops.object.modifier_apply(modifier='b'); c.data.polygons.foreach_set('use_smooth',[True]*len(c.data.polygons)); c.data.materials[0]=m
    obs=[c]
    for i in range(N-1): q=bpy.data.objects.new(f'k{i}',c.data); bpy.context.collection.objects.link(q); obs.append(q)
    f=bpy.data.materials.new('fon'); f.use_nodes=True; fb=f.node_tree.nodes['Principled BSDF']; fb.inputs['Roughness'].default_value=.8; fb.inputs['Specular IOR Level'].default_value=.08
    # sonsuz fon: duvar y=D, zemin z=F, arada geniş kavis
    pr=[]; D,F,R=7,-7.2,6
    pr+=[(-40,F),(-10,F),(D-R,F)]+[(D-R+R*math.sin(a),F+R-R*math.cos(a)) for a in np.linspace(.05,math.pi/2,24)]+[(D,8),(D,60)]
    v=[(x,y,z) for y,z in pr for x in(-60,60)]; mesh('fon',v,[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pr)-1)],f)
    key=area((-7,-11,13),(0,0,0),5,1); fil=area((11,-9,3),(0,0,0),6,1); rim=area((6,3.5,8),(0,-1,-1),3,1); rim.data.spread=1.1; key.data.spread=2.2
    cam=camera((0,-26,1),(0,0,0),70); cam.data.sensor_fit='HORIZONTAL'; cam.data.sensor_width=36
    return dict(s=s,obs=obs,fon=fb,key=key,fil=fil,rim=rim,cam=cam)
def frame(W,F,path):
    """F: dict(p Nx3, r Nx3, s N|Nx3, c Nx4, fon rgb, isik(3), cam(loc,to,genislik), amb)"""
    s=F['s'] if F['s'].ndim==2 else np.repeat(F['s'][:,None],3,1)
    for i,o in enumerate(W['obs']):
        v=s[i].max()>.004; 
        if o.hide_render==v: o.hide_render=not v
        if v: o.matrix_world=Matrix.LocRotScale(Vector(F['p'][i]),Euler(F['r'][i]),Vector(s[i])); o.color=F['c'][i]
    W['fon'].inputs['Base Color'].default_value=(*F['fon'],1)
    for k,l in zip(('key','fil','rim'),F['isik']): W[k].data.energy=l
    world(F.get('amb',.3)); loc,to,gw=F['cam']; c=W['cam']; c.location=loc; d=Vector(to)-Vector(loc); c.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); c.data.lens=36*d.length/gw
    W['s'].render.filepath=os.path.abspath(path); bpy.ops.render.render(write_still=True)
