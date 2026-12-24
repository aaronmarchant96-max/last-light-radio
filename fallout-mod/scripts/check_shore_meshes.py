"""Read installed exterior geometry and check texture dependencies."""
import island_models as m
from stage_shore import read,target,ORDER,shore_props,b,fields,unpack
rows=read((target/ORDER[1]).read_bytes())
for local in (0xc42,0xc58,0xc5a,*[q[0] for q in shore_props.MODELS.values()]):
 r=dict(fields(rows[b.MOD|local][2]));path=target/'meshes'/r['MODL'][:-1].decode().replace(chr(92),'/')
 mesh=m.N.Data()
 with path.open('rb') as f:mesh.read(f)
 coords=[(v.x,v.y,v.z) for block in mesh.blocks if isinstance(block,m.N.NiTriShapeData) for v in block.vertices]
 lo,hi=zip(*[(min(x),max(x)) for x in zip(*coords)])
 bounds=unpack('<6h',r['OBND'])
 assert all(x>=a and y<=bnd for x,y,a,bnd in zip(lo,hi,bounds[:3],bounds[3:])),path
 print(path.name,len(coords),"vertices in bounds")
 for block in mesh.blocks:
  if isinstance(block,m.N.BSShaderTextureSet):
   for tex in block.textures:
    if tex:assert (target/tex.decode().replace(chr(92),'/')).is_file(),tex
