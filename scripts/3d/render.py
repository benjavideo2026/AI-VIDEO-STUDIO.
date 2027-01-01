# python render.py escena.glb salida.png [ancho=540] [muestras=40] [foco=distancia] [luz=calida|noche|dia]
import bpy,sys,time,os,json
from math import radians as R
from mathutils import Vector as V
a=sys.argv[1:];glb,out=a[:2];k=dict(x.split('=') for x in a[2:]);w=int(k.get('ancho',540));cam=json.load(open(glb[:-4]+'.json'))
conv=lambda p:V((p[0],-p[2],p[1]));ojo=conv(cam['pos']);d=conv(cam['dir']).normalized();foco=float(k.get('foco',11));m=ojo+d*foco
bpy.ops.wm.read_factory_settings(use_empty=True);s=bpy.context.scene;bpy.ops.import_scene.gltf(filepath=glb)
for q in bpy.data.materials:
    b=next((n for n in (q.node_tree.nodes if q.node_tree else []) if n.type=='BSDF_PRINCIPLED'),None)
    if not b:continue
    c=b.inputs['Base Color'];v=c.default_value
    if not c.is_linked and v[0]>.5 and .25<v[1]/v[0]<.85 and .2<v[2]/v[0] and v[2]<v[1] and b.inputs['Metallic'].default_value==0: # tonos de piel
        b.inputs['Subsurface Weight'].default_value=.18;b.inputs['Subsurface Scale'].default_value=.12
L={'calida':((1,.86,.68),(.66,.76,1),1,.55),'dia':((1,.95,.85),(.8,.88,1),1.1,.9),'noche':((1,.62,.3),(.3,.42,1),.45,.06)}[k.get('luz','calida')]
W=bpy.data.worlds.new('w');s.world=W;f=W.node_tree.nodes['Background'] if W.node_tree else None
if not f:W.use_nodes=True;f=W.node_tree.nodes['Background']
f.inputs[0].default_value=(.75,.85,1,1);f.inputs[1].default_value=L[3]
if k.get('luz')=='dia': # cielo visible solo para la camara + sol
    N=W.node_tree.nodes;K=W.node_tree.links;tc=N.new('ShaderNodeTexCoord');sp=N.new('ShaderNodeSeparateXYZ');rp=N.new('ShaderNodeValToRGB');bg=N.new('ShaderNodeBackground');lp=N.new('ShaderNodeLightPath');mx=N.new('ShaderNodeMixShader')
    rp.color_ramp.elements[0].position=.55;rp.color_ramp.elements[0].color=(.5,.78,1,1);rp.color_ramp.elements[1].color=(.03,.2,.72,1);bg.inputs[1].default_value=1.1
    K.new(tc.outputs['Window'],sp.inputs[0]);K.new(sp.outputs['Y'],rp.inputs[0]);K.new(rp.outputs[0],bg.inputs[0]);K.new(lp.outputs['Is Camera Ray'],mx.inputs[0]);K.new(f.outputs[0],mx.inputs[1]);K.new(bg.outputs[0],mx.inputs[2]);K.new(mx.outputs[0],next(n for n in N if n.type=='OUTPUT_WORLD').inputs[0])
    f.inputs[1].default_value=.55;l=bpy.data.lights.new('sol','SUN');l.energy=3.6;l.angle=.02;l.color=(1,.9,.74);o=bpy.data.objects.new('sol',l);o.rotation_euler=V((34,-42,56)).to_track_quat('Z','Y').to_euler();s.collection.objects.link(o);L=(L[0],L[1],.35,L[3])
lado=d.cross(V((0,0,1))).normalized();arr=V((0,0,1))
def area(x,y,z,e,t,c): # relativo al foco: x derecha, y hacia la camara, z arriba
    l=bpy.data.lights.new('a','AREA');l.energy=e*L[2];l.size=t;l.color=c;o=bpy.data.objects.new('a',l);o.location=m+lado*x-d*y+arr*z;o.rotation_euler=(m-o.location).to_track_quat('-Z','Y').to_euler();s.collection.objects.link(o)
area(-7,8,5.4,1500,4,L[0]);area(7,7,2.4,420,5,L[1]);area(3,-7,5.9,1300,3,(1,.93,1))
c=bpy.data.cameras.new('c');co=bpy.data.objects.new('c',c);s.collection.objects.link(co);s.camera=co;co.location=ojo;co.rotation_euler=d.to_track_quat('-Z','Y').to_euler();c.sensor_fit='VERTICAL';c.angle_y=R(cam['fov']);c.dof.use_dof=True;c.dof.focus_distance=foco;c.dof.aperture_fstop=.35
s.render.engine='CYCLES';s.cycles.samples=int(k.get('muestras',40));s.cycles.use_denoising=True;s.cycles.max_bounces=5;s.render.resolution_x=w;s.render.resolution_y=w*16//9;s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
s.render.filepath=os.path.abspath(out);t=time.time();bpy.ops.render.render(write_still=True);print('SEG',round(time.time()-t,1),out)
