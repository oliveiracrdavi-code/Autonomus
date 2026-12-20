# Motor ÓRBITA · blender/orbe.py: a Orbe da marca em 3D físico (Cycles), como a Brand Bible pede:
# esfera de vidro azul translúcido + estrela branca de 4 pontas brilhando no centro + anel de vidro inclinado que passa
# na frente e atrás. Saída: sprite RGBA (fundo transparente) para compor no motor.
# Método do kit do dono (FONTE-008, cap. 08): Blender como módulo Python (bpy), Cycles em CPU, sem interface.
#
# uso: BVENV/bin/python blender/orbe.py SAIDA.png [--res 1200] [--amostras 128] [--mundo claro|escuro] [--anel-rot 0]
import sys, math, argparse
import bpy, bmesh

ap = argparse.ArgumentParser()
ap.add_argument('saida'); ap.add_argument('--res', type=int, default=1200); ap.add_argument('--amostras', type=int, default=128)
ap.add_argument('--mundo', default='claro'); ap.add_argument('--anel-rot', type=float, default=0.0)
a = ap.parse_args(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:])

def srgb(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1.0,)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = a.amostras
sc.cycles.use_denoising = True
sc.cycles.max_bounces = 16; sc.cycles.transmission_bounces = 16; sc.cycles.glossy_bounces = 8
sc.render.film_transparent = True
sc.render.resolution_x = sc.render.resolution_y = a.res
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.image_settings.color_depth = '16'
try: sc.view_settings.view_transform = 'AgX'
except Exception: pass

# mundo: o vidro refrata o ambiente. Claro = estúdio gelo (para fundo claro); escuro = navy profundo.
w = bpy.data.worlds.new('mundo'); sc.world = w; w.use_nodes = True
nt = w.node_tree; bg = nt.nodes['Background']
tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); rp = nt.nodes.new('ShaderNodeValToRGB')
nt.links.new(tc.outputs['Generated'], sep.inputs[0]); nt.links.new(sep.outputs['Z'], rp.inputs['Fac'])
rp.color_ramp.elements[0].position = 0.38; rp.color_ramp.elements[1].position = 0.62
baixo, cima = (('#1B2A48', '#F1F3F8') if a.mundo == 'claro' else ('#02040A', '#3D5F9C'))
rp.color_ramp.elements[0].color = srgb(baixo); rp.color_ramp.elements[1].color = srgb(cima)
nt.links.new(rp.outputs['Color'], bg.inputs['Color'])
bg.inputs['Strength'].default_value = 1.0 if a.mundo == 'claro' else 0.7

def mat_vidro(nome, cor, rough=0.03, ior=1.45, coat=0.0):
    m = bpy.data.materials.new(nome); m.use_nodes = True
    p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = srgb(cor); p.inputs['Roughness'].default_value = rough
    p.inputs['IOR'].default_value = ior; p.inputs['Transmission Weight'].default_value = 1.0
    if coat: p.inputs['Coat Weight'].default_value = coat
    return m

def mat_nucleo(nome, cor, forca):
    # núcleo de luz suave: emissão no centro que some para a borda (Layer Weight), dentro do vidro
    m = bpy.data.materials.new(nome); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); mix = nt.nodes.new('ShaderNodeMixShader')
    tr = nt.nodes.new('ShaderNodeBsdfTransparent'); em = nt.nodes.new('ShaderNodeEmission'); lw = nt.nodes.new('ShaderNodeLayerWeight')
    em.inputs['Color'].default_value = srgb(cor); em.inputs['Strength'].default_value = forca
    lw.inputs['Blend'].default_value = 0.55
    inv = nt.nodes.new('ShaderNodeMath'); inv.operation = 'SUBTRACT'; inv.inputs[0].default_value = 1.0
    pw = nt.nodes.new('ShaderNodeMath'); pw.operation = 'POWER'; pw.inputs[1].default_value = 2.2
    nt.links.new(lw.outputs['Facing'], inv.inputs[1]); nt.links.new(inv.outputs[0], pw.inputs[0])
    nt.links.new(pw.outputs[0], mix.inputs['Fac']); nt.links.new(tr.outputs[0], mix.inputs[1]); nt.links.new(em.outputs[0], mix.inputs[2])
    nt.links.new(mix.outputs[0], out.inputs['Surface'])
    return m

def mat_emissao(nome, cor, forca):
    m = bpy.data.materials.new(nome); m.use_nodes = True
    p = m.node_tree.nodes['Principled BSDF']
    p.inputs['Base Color'].default_value = srgb(cor); p.inputs['Emission Color'].default_value = srgb(cor)
    p.inputs['Emission Strength'].default_value = forca
    return m

# orbe
bpy.ops.mesh.primitive_uv_sphere_add(segments=128, ring_count=64, radius=1.0)
orbe = bpy.context.object; bpy.ops.object.shade_smooth()
mv = mat_vidro('vidro_orbe', '#2F74E8', rough=0.015, ior=1.47)
ab = mv.node_tree.nodes.new('ShaderNodeVolumeAbsorption'); ab.inputs['Color'].default_value = srgb('#2A63D9'); ab.inputs['Density'].default_value = 0.55
mv.node_tree.links.new(ab.outputs[0], mv.node_tree.nodes['Material Output'].inputs['Volume'])
orbe.data.materials.append(mv)
# núcleo de luz
bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=0.62)
nuc = bpy.context.object; bpy.ops.object.shade_smooth()
nuc.data.materials.append(mat_nucleo('nucleo', '#7FB2FF', 4.5))

# estrela de 4 pontas (✦): astroide x = R cos³t, y = R sin³t, extrudada e com bisel
bm = bmesh.new(); R = 0.36; N = 160
vs = [bm.verts.new((R * math.cos(t) ** 3 * 1.0, 0.0, R * math.sin(t) ** 3 * 1.0)) for t in [2 * math.pi * i / N for i in range(N)]]
f = bm.faces.new(vs)
ext = bmesh.ops.extrude_face_region(bm, geom=[f]);
for v in [e for e in ext['geom'] if isinstance(e, bmesh.types.BMVert)]: v.co.y -= 0.06
bm.verts.ensure_lookup_table()
for v in bm.verts: v.co.y += 0.03
me = bpy.data.meshes.new('estrela'); bm.to_mesh(me); bm.free()
estrela = bpy.data.objects.new('estrela', me); sc.collection.objects.link(estrela)
bev = estrela.modifiers.new('bisel', 'BEVEL'); bev.width = 0.012; bev.segments = 3
estrela.data.materials.append(mat_emissao('estrela', '#FFFFFF', 16.0))

# anel orbital de vidro: inclinado, passa na frente e atrás da orbe
bpy.ops.mesh.primitive_torus_add(major_radius=1.62, minor_radius=0.042, major_segments=256, minor_segments=32)
anel = bpy.context.object; bpy.ops.object.shade_smooth()
anel.rotation_euler = (math.radians(14), math.radians(-17 + a.anel_rot), 0)
anel.data.materials.append(mat_vidro('vidro_anel', '#A4CEFC', rough=0.04, ior=1.5))

# luzes de estúdio: softbox principal (alto, esquerda), faixa de preenchimento (direita), contraluz (trás)
def luz_area(nome, loc, rot, tam, forca, cor='#FFFFFF', forma='RECTANGLE', tam_y=None):
    d = bpy.data.lights.new(nome, 'AREA'); d.energy = forca; d.color = srgb(cor)[:3]; d.shape = forma
    d.size = tam; d.size_y = tam_y or tam
    o = bpy.data.objects.new(nome, d); o.location = loc; o.rotation_euler = [math.radians(x) for x in rot]; sc.collection.objects.link(o)
    return o
luz_area('softbox', (-3.2, -4.0, 3.6), (52, 0, -38), 3.2, 700, tam_y=2.2)
luz_area('faixa', (4.2, -2.4, 0.4), (90, 0, 60), 0.5, 260, '#DCE8FF', tam_y=4.5)
luz_area('contraluz', (0.6, 4.5, 2.8), (-58, 0, 172), 2.0, 520, '#A4CEFC')

# câmera
cam_d = bpy.data.cameras.new('cam'); cam_d.lens = 85
cam = bpy.data.objects.new('cam', cam_d); sc.collection.objects.link(cam); sc.camera = cam
cam.location = (0, -10.5, 0.35); cam.rotation_euler = (math.radians(88.1), 0, 0)

sc.render.filepath = a.saida
bpy.ops.render.render(write_still=True)
print('orbe ok', a.saida)
