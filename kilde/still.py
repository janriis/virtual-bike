import bpy, os, math
from mathutils import Vector
HERE=os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.open_mainfile(filepath=os.path.join(HERE,'torvet.blend')); sc=bpy.context.scene
cam=bpy.data.cameras.new('Postkort'); cam.lens=26; o=bpy.data.objects.new('Postkort',cam); bpy.context.collection.objects.link(o)
o.location=(-5,24,1.1); tgt=Vector((30,-12,3.0)); o.rotation_euler=(tgt-o.location).to_track_quat('-Z','Y').to_euler(); sc.camera=o
sc.render.resolution_x=1600; sc.render.resolution_y=900; sc.cycles.samples=72; sc.cycles.adaptive_threshold=0.03
sc.render.filepath=os.path.join(HERE,'out/Torvet-Blender-render.jpg'); bpy.ops.render.render(write_still=True)
