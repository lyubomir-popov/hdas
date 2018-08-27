node = hou.pwd()
geo = node.geometry()

filename = node.evalParm('filename')
maxsize = node.evalParm('maxsize')
close_path =  node.evalParm('close_path')

box = geo.boundingBox()
minv = box.minvec()
size = box.sizevec()

if size.x() > size.z():
    width = maxsize
    height = maxsize * size.z() / size.x()
else:
    height = maxsize
    width = maxsize * size.x() / size.z()

def write_path(fp, points):
    if not points:
        return

    data = 'M{} {} '.format(points[0].x(), points[0].y())
    for p in points[1:]:
        data += 'L{} {} '.format(p.x(), p.y())
        if(close_path):
            data += ' z'
    strokewidth = node.evalParm('strokewidth')
    fp.write('<path d="{}" stroke="#000" stroke-width="{}px" fill="none"/>\n'.format(data, strokewidth))

def transform_points(points):
    for p in points:
        x = p.x()
        y = p.z()
        p_xy = hou.Vector2(
            (x - minv.x()) / size.x() * width,
            (y - minv.z()) / size.z() * height
        )
        yield p_xy
    
with open(filename, 'w') as fp:
    fp.write('<?xml version="1.0" standalone="no"?>\n')
    fp.write('<!DOCTYPE svg PUBLIC "-//W3C//DTD SVG 1.1//EN" "http://www.w3.org/Graphics/SVG/1.1/DTD/svg11.dtd">\n')
    fp.write('<svg width="{}px" height="{}px" version="1.1" '.format(width, height))
    fp.write('xmlns="http://www.w3.org/2000/svg">\n')
    for prim in geo.iterPrims():
        if prim.type() != hou.primType.Polygon:
            continue
        points = [v.point().position() for v in prim.vertices()]
        points = list(transform_points(points))
        write_path(fp, points)
    fp.write('</svg>')