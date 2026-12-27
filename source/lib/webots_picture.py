"""webots_picture.py world out.png [steps] [viewpoint] : one picture of the 3D view of a world. The same as: wb.py shot world out.png --steps ... --vp ..."""

import os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wb

world, out = sys.argv[1], sys.argv[2]
wb.cam(world, 1, int(sys.argv[3]) if len(sys.argv) > 3 else 20, None, sys.argv[4] if len(sys.argv) > 4 else None, single=out)
print(out, os.path.exists(out) and os.path.getsize(out))
