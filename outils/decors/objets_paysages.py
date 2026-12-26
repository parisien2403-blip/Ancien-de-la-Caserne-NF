# Les trois paysages des tableaux de l’appartement : collines, rivière, arbres et fermes modelés (Blender), avant d’être repeints au pinceau par objets_peints.py
#   python objets_paysages.py <n° 0-2> <sortie.jpg>
import bpy, sys, math, numpy as np
k=int(sys.argv[1]); out=sys.argv[2]; bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; R=np.random.default_rng(k+4)
def mat(n,c,r=.9,m=0,noise=0,c2=None,sc_=6):
    q=bpy.data.materials.new(n); q.use_nodes=True; b=q.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=r
    if c2:
        t=q.node_tree.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=sc_; t.inputs['Detail'].default_value=6; g=q.node_tree.nodes.new('ShaderNodeTexCoord'); q.node_tree.links.new(g.outputs['Object'],t.inputs['Vector']); w=q.node_tree.nodes.new('ShaderNodeValToRGB'); w.color_ramp.elements[0].position=.38; w.color_ramp.elements[1].position=.62; w.color_ramp.elements[0].color=(*c,1); w.color_ramp.elements[1].color=(*c2,1); q.node_tree.links.new(t.outputs['Fac'],w.inputs['Fac']); q.node_tree.links.new(w.outputs['Color'],b.inputs['Base Color'])
    return q
PAL=[dict(h1=(.20,.17,.05),h2=(.36,.27,.08),f=((.10,.12,.03),(.17,.15,.04),(.22,.14,.04)),sun=(1.,.62,.30),se=8,el=11,sky=((1.,.55,.22),(.36,.42,.60)),far=(.42,.34,.36)),
     dict(h1=(.10,.22,.05),h2=(.26,.36,.10),f=((.05,.14,.03),(.09,.2,.04),(.14,.24,.06)),sun=(1.,.94,.82),se=4.5,el=42,sky=((.80,.88,.95),(.22,.42,.75)),far=(.30,.42,.50)),
     dict(h1=(.34,.18,.05),h2=(.50,.34,.10),f=((.45,.14,.03),(.55,.27,.05),(.30,.10,.03)),sun=(1.,.82,.58),se=4.5,el=24,sky=((.95,.84,.66),(.50,.56,.64)),far=(.44,.38,.42))][k]
def haut(x,y):
    h=.6*math.sin(x*.21+k)*math.cos(y*.13)+.35*math.sin(x*.47+y*.3+k*2)
    h+=max(0,(y-18)/14)**1.5*(1.0+.75*math.sin(x*.10+k*1.7)+.35*math.sin(x*.27+k))
    rv=lambda y: 1.5+2.6*math.sin(y*.16+.4)
    h=max(h,.05)+.22*math.sin(x*.9+y*.35)*math.cos(y*.7-x*.2)*.35 if y<18 else h+.5*math.sin(x*.33+1)*math.sin(y*.25)
    if k!=2:
        d=abs(x-rv(y))/(2.3 if k==1 else 1.2); h=h*min(1,max(0,d-.75))-(.75*max(0,1-d)) if y<32 else h
    else:
        d=abs(x-rv(y)*.7)/.7; h=h*(.75+.25*min(1,d))-.05*max(0,1-d)
    return h
n=230; xs=np.linspace(-34,34,n); ys=np.linspace(-3,58,n); V=[(x,y,haut(x,y)) for y in ys for x in xs]; F=[(j*n+i,j*n+i+1,(j+1)*n+i+1,(j+1)*n+i) for j in range(n-1) for i in range(n-1)]
me=bpy.data.meshes.new('t'); me.from_pydata(V,[],F); [setattr(p,'use_smooth',True) for p in me.polygons]; o=bpy.data.objects.new('t',me); sc.collection.objects.link(o); me.materials.append(mat('h',PAL['h1'],c2=PAL['h2'],sc_=.5))
if k==2:
    m=mat('ch',(.55,.42,.26)); me.materials.append(m)
    for p in me.polygons:
        c=p.center
        if abs(c.x-(1.5+2.6*math.sin(c.y*.16+.4))*.7)<.55: p.material_index=1
else:
    bpy.ops.mesh.primitive_plane_add(size=90,location=(0,20,-.32)); w=mat('eau',(.05,.09,.10),.06); bpy.context.object.data.materials.append(w); q=w.node_tree; t=q.nodes.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=60; bm=q.nodes.new('ShaderNodeBump'); bm.inputs['Strength'].default_value=.12; q.links.new(t.outputs['Fac'],bm.inputs['Height']); q.links.new(bm.outputs['Normal'],q.nodes['Principled BSDF'].inputs['Normal'])
FM=[mat(f'f{i}',c) for i,c in enumerate(PAL['f'])]; TR=mat('tr',(.10,.06,.035))
def mesh(V,F,m): e=bpy.data.meshes.new('m'); e.from_pydata(V,[],F); e.materials.append(m); o=bpy.data.objects.new('m',e); sc.collection.objects.link(o)
def arbre(x,y,h,peup=False,mi=0):
    z=haut(x,y); bpy.ops.mesh.primitive_cone_add(vertices=8,radius1=h*.035,radius2=h*.012,depth=h*.8,location=(x,y,z+h*.4)); bpy.context.object.data.materials.append(TR)
    V=[];F=[]; nb=9 if peup else 13
    for b in range(nb):
        c=(R.normal(0,h*.035),R.normal(0,h*.035),h*(.25+.72*b/nb)) if peup else (R.normal(0,h*.17),R.normal(0,h*.15),h*R.uniform(.42,.92)); r=h*(.11*(1-.6*abs(b/nb-.35)) if peup else R.uniform(.12,.2)); N=int(520)
        d=R.normal(size=(N,3)); d/=np.linalg.norm(d,axis=1)[:,None]; P=np.array([x,y,z])+np.array(c)+d*r*R.uniform(.75,1.08,N)[:,None]*np.array([1,1,.85 if not peup else 1.5]); s=h*.017
        for p in P: a=R.normal(size=(2,3))*s; i=len(V); V+=[tuple(p-a[0]),tuple(p+a[1]),tuple(p+a[0]),tuple(p-a[1])]; F.append((i,i+1,i+2,i+3))
    mesh(V,F,FM[mi])
rv=lambda y:1.5+2.6*math.sin(y*.16+.4)
if k==0: T=[(-4.6,6.5,4.6,0,0),(-6.8,9,3.6,0,1),(8.5,12,4.4,0,1),(11,16,5,0,0),(-12,19,4,0,2)]+[(7.5+i*1.5,24+i*.6,4.6+R.normal(0,.4),1,i%3) for i in range(6)]+[(R.uniform(-26,24),R.uniform(25,42),R.uniform(2,3.4),0,i%3) for i in range(26)]
elif k==1: T=[(-5.2,5.5,5.2,0,1),(-7.8,8,4.4,0,0),(8.8,9,4.8,0,2),(-3.8,13,3.2,0,2)]+[(-6-i*1.3,19+i*1.1,5.6+R.normal(0,.5),1,i%3) for i in range(7)]+[(R.uniform(-26,26),R.uniform(25,44),R.uniform(2,3.6),0,i%3) for i in range(26)]
else: T=[(-3.8,5.5,4.4,0,1),(5.4,7.5,4.8,0,0),(-7.5,11,4.2,0,2),(8.5,14,4,0,1)]+[(R.uniform(-26,26),R.uniform(18,46),R.uniform(1.8,3.6),0,i%3) for i in range(44)]
for x,y,h,p,m in T:
    if abs(x-rv(y))<1.6 and y<32: x+=3.5
    arbre(x,y,h,p,m)
mu=mat('mu',(.72,.62,.46)); to=mat('to',(.34,.14,.08)); no=mat('no',(.05,.035,.03))
def ferme(x,y,w,l,h,a):
    z=haut(x,y)-.2; c,s=math.cos(a),math.sin(a); f=lambda p:(x+p[0]*c-p[1]*s,y+p[0]*s+p[1]*c,z+p[2]); V=[f(p) for p in ((-w,-l,0),(w,-l,0),(w,l,0),(-w,l,0),(-w,-l,h),(w,-l,h),(w,l,h),(-w,l,h),(-w,0,h+l*.9),(w,0,h+l*.9))]; mesh(V,[(0,1,5,4),(1,2,6,9,5),(2,3,7,6),(3,0,4,8,7)],mu)
    q=1.09; V=[f(p) for p in ((-w*q,-l*1.15,h-.12),(w*q,-l*1.15,h-.12),(w*q,0,h+l*.95),(-w*q,0,h+l*.95),(-w*q,l*1.15,h-.12),(w*q,l*1.15,h-.12))]; mesh(V,[(0,1,2,3),(3,2,5,4)],to)
    for i in (-.55,0,.55): V=[f(p) for p in ((i*w-.12,-l-.01,.5 if i else .05),(i*w+.12,-l-.01,.5 if i else .05),(i*w+.12,-l-.01,1.),(i*w-.12,-l-.01,1.))]; mesh(V,[(0,1,2,3)],no)
    V=[f((w*.6+a_,b_,c_)) for c_ in (h+.3,h+l*1.25) for a_,b_ in ((-.13,-.13),(.13,-.13),(.13,.13),(-.13,.13))]; mesh(V,[(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)],mu)
if k==0: ferme(-5.5,17,1.6,1.,1.4,.35); ferme(-8.2,18.6,1.1,.8,1.1,-.5)
elif k==1: ferme(6.8,17,1.5,1.,1.4,-.35)
else: ferme(5.8,17.5,1.6,1.,1.4,.3); ferme(-9,27,1.6,1.,1.4,-.3); ferme(-6.4,28.5,1.2,.9,1.2,.5)
wd=bpy.data.worlds.new('w'); sc.world=wd; wd.use_nodes=True; nt=wd.node_tree; bg=nt.nodes['Background']; tc=nt.nodes.new('ShaderNodeTexCoord'); sp=nt.nodes.new('ShaderNodeSeparateXYZ'); rp=nt.nodes.new('ShaderNodeValToRGB'); nt.links.new(tc.outputs['Generated'],sp.inputs[0]); rp.color_ramp.elements[0].color=(*PAL['sky'][0],1); rp.color_ramp.elements[1].color=(*PAL['sky'][1],1); rp.color_ramp.elements[1].position=.42
mp=nt.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1.6,1.6,5.5); mp.inputs['Location'].default_value=(k*3.1,k,0); ns=nt.nodes.new('ShaderNodeTexNoise'); ns.inputs['Scale'].default_value=1.7; ns.inputs['Detail'].default_value=7; nt.links.new(tc.outputs['Generated'],mp.inputs[0]); nt.links.new(mp.outputs[0],ns.inputs['Vector']); cr=nt.nodes.new('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position=.47; cr.color_ramp.elements[1].position=.66; nt.links.new(ns.outputs['Fac'],cr.inputs['Fac']); mx=nt.nodes.new('ShaderNodeMixRGB'); mx.inputs['Color2'].default_value=((1.,.74,.50,1),(1.,1.,.98,1),(.98,.92,.82,1))[k]; nt.links.new(sp.outputs['Z'],rp.inputs['Fac']); nt.links.new(rp.outputs['Color'],mx.inputs['Color1']); nt.links.new(cr.outputs['Color'],mx.inputs['Fac']); nt.links.new(mx.outputs['Color'],bg.inputs['Color']); bg.inputs['Strength'].default_value=.85
l=bpy.data.lights.new('s','SUN'); l.energy=PAL['se']; l.color=PAL['sun']; l.angle=.03; o=bpy.data.objects.new('s',l); sc.collection.objects.link(o); o.rotation_euler=(math.radians(90-PAL['el']),0,math.radians((-62,40,62)[k]))
ca=bpy.data.cameras.new('c'); ca.lens=34; o=bpy.data.objects.new('c',ca); sc.collection.objects.link(o); o.location=(rv(0)*.4-.4,-6.5,3.2); o.rotation_euler=(math.radians(87),0,math.radians(-2)); sc.camera=o
sc.render.engine='CYCLES'; sc.cycles.samples=28; sc.cycles.use_denoising=False; sc.render.resolution_x=900; sc.render.resolution_y=628; sc.view_settings.view_transform='AgX' if k!=1 else 'Standard'; sc.render.image_settings.file_format='JPEG'; sc.render.filepath=out; bpy.ops.render.render(write_still=True)
