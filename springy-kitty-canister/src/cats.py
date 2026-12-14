"""Cat silhouettes for the canister lid: six original poses, placed with paws toward the rim. Units: mm."""
import numpy as np
from shapely import affinity
from shapely.geometry import Point, Polygon
from shapely.ops import unary_union

def circ(x,y,r): return Point(x,y).buffer(r,48)
def ell(x,y,a,b,ang=0): return affinity.rotate(affinity.scale(circ(x,y,1),a,b),ang,origin=(x,y))
def limb(pts):  # [(x,y,radius)] tapered chain
    return unary_union([circ(*p).union(circ(*q)).convex_hull for p,q in zip(pts,pts[1:])])
def bez(p0,p1,p2,p3,r0,r1,n=40):
    t=np.linspace(0,1,n)[:,None]
    P=(1-t)**3*p0+3*(1-t)**2*t*np.array(p1)+3*(1-t)*t**2*np.array(p2)+t**3*np.array(p3)
    return limb([(x,y,r0+(r1-r0)*i/(n-1)) for i,(x,y) in enumerate(P)])
A=np.array
def tail(a,b,c,d,r0=1.35,r1=0.9): return bez(A(a),b,c,d,r0,r1)
def head(x,y,r,tilt=0):
    h=[ell(x,y,r*1.08,r*0.95)]
    for s,base in ((-1,((-1.0,0.15),(-0.12,0.9))),(1,((0.12,0.9),(1.0,0.15)))):
        tip=(x+s*0.82*r,y+1.6*r)
        ear=Polygon([(x+base[0][0]*r,y+base[0][1]*r),tip,(x+base[1][0]*r,y+base[1][1]*r)])
        h.append(ear.buffer(-0.25).buffer(0.25))
    return affinity.rotate(unary_union(h),tilt,origin=(x,y))
def leg(*p,r=(1.9,1.25,1.05)):
    pts=[(x,y,r[min(i,len(r)-1)]) for i,(x,y) in enumerate(p)]
    x,y=p[-1]
    return limb(pts).union(ell(x+0.7,y-0.15,1.7,0.95))
# every cat faces right, paws on y=0, about 30 mm long
def walk():
    return [ell(14,10,8.6,5), circ(19.5,10.5,4.8), circ(8.5,10.5,5),
      head(24.5,15.5,4.3), limb([(20,11,3.6),(24,14,3.2)]),
      leg((8,9),(5.5,5),(4,1.2)), leg((10,9),(11.5,5),(10.5,1.2)),
      leg((19,9),(18,5),(17,1.2)), leg((21,9),(23.5,5),(25,1.2)),
      tail((6,12),(-1,14),(0,23),(5,23))]
def trot():
    return [ell(14,10.5,8.4,4.7,6), circ(19.5,11.5,4.6), circ(8.5,10,4.8),
      head(25,16,4.3,-8), limb([(20,12,3.4),(24.5,15,3)]),
      leg((8,9),(5.5,5),(4,1.2)), leg((10.5,9),(12.5,5),(12,1.2)),
      leg((19,10),(20.5,5),(20.5,1.2)),
      limb([(21,11,1.9),(25.5,8.5,1.3),(28,6.5,1.15)]), ell(28.8,6,1.7,0.95,-35),   # raised paw
      tail((5,11),(0,11),(4,20),(-1,23))]
def stretch():
    return [limb([(8,11.5,5),(14,9,4),(19,6,4.2)]), head(24,8,4.3,-12),
      leg((8,10),(6,5.5),(6,1.2)), leg((10,10),(11,5),(10.5,1.2)),
      limb([(19,5,2.2),(24,1.8,1.3),(29,1.1,1.15)]), limb([(17,5,2.2),(21,1.6,1.3),(25,1,1.1)]),
      tail((5,13),(1,17),(2,23),(8,21))]
def pounce():
    return [ell(14,7.8,9,4.6,-6), circ(8,9.5,5.2), head(24,9.5,4.3,-6), limb([(19,7,3.6),(23,8.5,3)]),
      limb([(8,8,2.6),(11,3,1.5),(8,1.3,1.2),(12,1,1.1)]),
      limb([(19,6,2),(21,1.6,1.3),(26,1,1.15)]),
      tail((4,10),(-2,9),(-3,16),(2,17))]
def sit():
    return [limb([(12,6.2,6),(16.5,13,3.8)]), head(18,19.5,4.5,-5), limb([(16.5,13,3.6),(17.5,17,3)]),
      ell(11,3.2,6,3.2), leg((17,12),(18,6),(18,1.2)), leg((19,11),(21,6),(21,1.2)),
      tail((8,2),(2,-0.5),(0,6),(4,9),1.4,1.0)]
def bat():  # paw up, swatting
    return [limb([(11,7,6),(17,13,4.2)]), head(20,19,4.5,-15), ell(11,3.2,6,3.2),
      leg((17,12),(19,6),(19,1.2)), limb([(19,13,2),(24,13.5,1.4),(27,17,1.4)]),
      tail((7,4),(-1,2),(1,12),(-2,15),1.4,1.0)]
POSES=[("walk",walk),("sit",sit),("stretch",stretch),("trot",trot),("pounce",pounce),("swat",bat)]

PAW_R = 50.0        # radius the paws stand on
SCALE = 1.02


def outline(pose):
    g = unary_union(pose()).buffer(0.8).buffer(-0.8)
    return unary_union([Polygon(p.exterior) for p in getattr(g, "geoms", [g])])  # no pinholes


def ring():
    """The six cats as seen looking down on the closed lid: paws out, heads toward the center."""
    cats = []
    for i, (_, pose) in enumerate(POSES):
        g = outline(pose)
        x0, y0, x1, _ = g.bounds
        g = affinity.translate(g, -(x0 + x1) / 2, -y0)
        g = affinity.scale(g, SCALE, SCALE, origin=(0, 0))
        g = affinity.rotate(g, 180, origin=(0, 0))
        g = affinity.translate(g, 0, PAW_R)
        cats.append(affinity.rotate(g, -60 * i, origin=(0, 0)))
    return cats
