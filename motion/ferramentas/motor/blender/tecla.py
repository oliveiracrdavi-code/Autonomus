# Motor ÓRBITA · blender/tecla.py: tecla de teclado 3D física (Cycles), com alfa, para compor no motor 2D.
# Objeto 3D de verdade: corpo com perfil de tecla (topo menor que a base), bisel arredondado, rótulo em relevo,
# plástico com reflexo de estúdio. Nada de ícone chapado (regra da Brand Bible: 3D é físico).
#
# uso (no venv com bpy):
#   python -I tecla.py --rotulo C --saida /caminho/tecla_C.png
#   [--largura 1.0] (1 = tecla quadrada; 1.5 = Ctrl) [--cor branca|azul|grafite] [--res 900] [--amostras 96]
#   [--rot 0,0,0] (graus: inclinação extra da tecla, para variações de chuva) [--sombra 1] (shadow catcher no chão)
#   [--incl 52] (graus da câmera acima do horizonte) [--giro 18] (graus de giro da câmera em torno do eixo vertical)
#   [--fonte /usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf]
import argparse, math, sys
import bpy, bmesh

p = argparse.ArgumentParser()
p.add_argument('--rotulo', default='C'); p.add_argument('--saida', required=True)
p.add_argument('--largura', type=float, default=1.0); p.add_argument('--cor', default='branca')
p.add_argument('--res', type=int, default=900); p.add_argument('--amostras', type=int, default=96)
p.add_argument('--rot', default='0,0,0'); p.add_argument('--sombra', type=int, default=0)
p.add_argument('--incl', type=float, default=34); p.add_argument('--giro', type=float, default=18)
p.add_argument('--fonte', default='/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf')
p.add_argument('--tam_rotulo', type=float, default=0.0)
p.add_argument('--clima', default='estudio')  # estudio | escuro-vermelho | escuro-azul (luz já tingida: o objeto pertence ao mundo)
a = p.parse_args(sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:])

def srgb(h):
    h = h.lstrip('#'); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c] + [1.0]

CORES = {  # corpo, rótulo, rugosidade
    'branca': ('#E4E8EF', '#0A1A33', 0.34),
    'azul': ('#1E5FD8', '#F4F8FF', 0.26),       # entre om.royal e om.blue: lê como "azul OpenMind" depois da luz
    'grafite': ('#23262E', '#F4F8FF', 0.30),
    'vermelha': ('#D9242B', '#FFF4F2', 0.28),
}
corpo_hex, rot_hex, rug = CORES.get(a.cor, CORES['branca'])

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'CYCLES'; sc.cycles.device = 'CPU'; sc.cycles.samples = a.amostras
sc.cycles.use_denoising = True
sc.render.film_transparent = True
sc.render.resolution_x = sc.render.resolution_y = a.res
sc.render.image_settings.file_format = 'PNG'; sc.render.image_settings.color_mode = 'RGBA'; sc.render.image_settings.color_depth = '16'
sc.view_settings.view_transform = 'Standard'
sc.view_settings.look = 'None'; sc.view_settings.exposure = -0.15

# mundo: estúdio claro e neutro (é o que o plástico reflete); leve degradê vertical
w = bpy.data.worlds.new('mundo'); sc.world = w; w.use_nodes = True
nt = w.node_tree; bg = nt.nodes['Background']; bg.inputs[1].default_value = 0.32
tc = nt.nodes.new('ShaderNodeTexCoord'); sep = nt.nodes.new('ShaderNodeSeparateXYZ'); ramp = nt.nodes.new('ShaderNodeValToRGB')
nt.links.new(tc.outputs['Generated'], sep.inputs[0]); nt.links.new(sep.outputs['Z'], ramp.inputs['Fac'])
ramp.color_ramp.elements[0].position = 0.45; ramp.color_ramp.elements[0].color = srgb('#9AA0AC')
ramp.color_ramp.elements[1].position = 0.75; ramp.color_ramp.elements[1].color = srgb('#FFFFFF')
nt.links.new(ramp.outputs['Color'], bg.inputs['Color'])

# ── corpo da tecla (perfil: base maior, topo menor e levemente recuado para trás) ───────────────────────────────
L = a.largura; Wb, Db, Hh = L, 1.0, 0.56
Wt, Dt = Wb - 0.24, Db - 0.30
bm = bmesh.new()
bmesh.ops.create_cube(bm, size=1.0)
for v in bm.verts:
    x, y, z = v.co
    if z > 0:
        v.co.x = math.copysign(Wt / 2, x); v.co.y = math.copysign(Dt / 2, y) + 0.04; v.co.z = Hh
    else:
        v.co.x = math.copysign(Wb / 2, x); v.co.y = math.copysign(Db / 2, y); v.co.z = 0.0
me = bpy.data.meshes.new('tecla'); bm.to_mesh(me); bm.free()
tecla = bpy.data.objects.new('tecla', me); sc.collection.objects.link(tecla)
# bisel só nas arestas duras (faces planas + cantos arredondados = plástico injetado; subdivisão deixava "almofada")
bv = tecla.modifiers.new('bisel', 'BEVEL'); bv.width = 0.085; bv.segments = 9; bv.profile = 0.55
bv.limit_method = 'ANGLE'; bv.angle_limit = math.radians(25); bv.harden_normals = True
for f in me.polygons: f.use_smooth = True

def plastico(nome, hexcor, rugosidade, coat=0.35):
    m = bpy.data.materials.new(nome); m.use_nodes = True
    b = m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value = srgb(hexcor); b.inputs['Roughness'].default_value = rugosidade
    if 'Coat Weight' in b.inputs: b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = 0.18
    if 'Specular IOR Level' in b.inputs: b.inputs['Specular IOR Level'].default_value = 0.5
    return m
tecla.data.materials.append(plastico('corpo', corpo_hex, rug))

# ── rótulo em relevo sobre o topo ───────────────────────────────────────────────────────────────────────────────
fonte = bpy.data.fonts.load(a.fonte)
cu = bpy.data.curves.new('rotulo', 'FONT'); cu.body = a.rotulo; cu.font = fonte
cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
n = len(a.rotulo)
cu.size = a.tam_rotulo or (0.46 if n == 1 else 0.30 if n <= 3 else 0.24)
cu.extrude = 0.006; cu.bevel_depth = 0.002
rot_obj = bpy.data.objects.new('rotulo', cu); sc.collection.objects.link(rot_obj)
rot_obj.location = (0, 0.04, Hh + 0.0005)
rot_obj.data.materials.append(plastico('rotulo', rot_hex, 0.45, 0.0))
rot_obj.parent = tecla

rx, ry, rz = [math.radians(float(v)) for v in a.rot.split(',')]
tecla.rotation_euler = (rx, ry, rz)

# ── chão que só recebe sombra (fica transparente no PNG) ────────────────────────────────────────────────────────
if a.sombra:
    bpy.ops.mesh.primitive_plane_add(size=30, location=(0, 0, -0.001))
    chao = bpy.context.object; chao.is_shadow_catcher = True

# ── luz de estúdio: chave grande e macia por cima/esquerda, recorte atrás/direita, preenchimento frontal ─────────
def area(nome, loc, rot, forca, tam, cor='#FFFFFF'):
    d = bpy.data.lights.new(nome, 'AREA'); d.energy = forca; d.color = srgb(cor)[:3]; d.shape = 'DISK'; d.size = tam
    o = bpy.data.objects.new(nome, d); o.location = loc; sc.collection.objects.link(o)
    o.rotation_euler = [math.radians(v) for v in rot]
    return o
def mirar(o, alvo=(0, 0, 0.25)):
    import mathutils
    d = mathutils.Vector(alvo) - o.location; o.rotation_euler = d.to_track_quat('-Z', 'Y').to_euler()
if a.clima == 'estudio':
    k = area('chave', (-2.8, -1.2, 4.4), (0, 0, 0), 620, 2.6); mirar(k)
    r = area('recorte', (2.4, 2.6, 2.2), (0, 0, 0), 260, 2.0, '#DCE8FF'); mirar(r)
    f = area('preench', (1.6, -4.0, 0.9), (0, 0, 0), 38, 3.0); mirar(f)
else:  # mundo escuro: ambiente quase apagado, chave tingida + recorte forte (como as luzes do V11 no mundo vermelho/navy)
    tinta, rec = ('#FF2A1F', '#FF8A6B') if a.clima == 'escuro-vermelho' else ('#3E7BFF', '#9CC4FF')
    bg.inputs[1].default_value = 0.05
    ramp.color_ramp.elements[0].color = srgb('#120608' if a.clima == 'escuro-vermelho' else '#060A18')
    ramp.color_ramp.elements[1].color = srgb('#3A0E10' if a.clima == 'escuro-vermelho' else '#0E1C40')
    k = area('chave', (-2.6, -1.0, 4.0), (0, 0, 0), 700, 2.2, tinta); mirar(k)
    r = area('recorte', (2.6, 2.8, 1.6), (0, 0, 0), 900, 1.4, rec); mirar(r)
    f = area('preench', (1.6, -4.0, 0.9), (0, 0, 0), 12, 3.0, tinta); mirar(f)

# ── câmera ortográfica (sem distorção de lente: casa com o espaço 2D do motor) ──────────────────────────────────
cd = bpy.data.cameras.new('cam'); cd.type = 'ORTHO'; cd.ortho_scale = max(1.9, L + 0.75)
cam = bpy.data.objects.new('cam', cd); sc.collection.objects.link(cam); sc.camera = cam
inc, giro, dist = math.radians(a.incl), math.radians(a.giro), 8.0
cam.location = (dist * math.cos(inc) * math.sin(giro), -dist * math.cos(inc) * math.cos(giro), 0.22 + dist * math.sin(inc))
mirar(cam, (0, 0, 0.22))

sc.render.filepath = a.saida
bpy.ops.render.render(write_still=True)
print('ok', a.saida)
