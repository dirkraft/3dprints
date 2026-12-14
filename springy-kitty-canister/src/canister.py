#!/usr/bin/env python3
"""Thin-walled screw-cap canister with a two-color cat lid. Units: mm.

Needs: pip install numpy trimesh manifold3d shapely
Writes out/canister_body.stl, out/canister_cap.stl and out/canister_cap_cats.stl. The last two are the two
colors of one lid: load them together as a single object.
"""
import zipfile
from pathlib import Path

import manifold3d as m
import numpy as np
import trimesh
from shapely.geometry.polygon import orient

import cats

N = 360             # segments per circle
RI = 50.0           # inner radius (100 mm ID)
WALL = 1.2          # body wall (3 perimeters)
FLOOR = 1.2
LENGTH = 42.0       # interior depth
CORE = RI + WALL    # outer radius of the body
PITCH = 4.0
DEPTH = 1.2         # thread depth, 45 deg flanks
CL = 0.4            # radial thread clearance: raise if the cap binds
SKIRT = 1.0         # cap wall outside the thread groove
TOP = FLOOR + LENGTH
S = TOP - 8.0       # start of the body thread
RCAP = CORE + DEPTH + CL + SKIRT
ROOF = TOP + 0.2    # underside of the cap top
INLAY = 0.6         # depth of the cat inlay (3 layers at 0.2)
H = ROOF + 1.6      # top of cap


def cyl(r, z0, z1):
    return m.Manifold.cylinder(z1 - z0, r, r, N).translate([0, 0, z0])


def rev(pts):
    return m.Manifold.revolve(m.CrossSection([pts]), N)


def thread(core, z0, z1, fade=True):
    zs = np.linspace(z0, z1, int((z1 - z0) / 0.15) + 1)
    th = np.linspace(0, 2 * np.pi, N, endpoint=False)
    T, Z = np.meshgrid(th, zs)
    u = ((Z / PITCH - T / (2 * np.pi)) % 1) * PITCH
    h = DEPTH * np.clip(np.minimum(u - 0.4, PITCH - 0.4 - u) / DEPTH, 0, 1)
    if fade:
        h = np.minimum(h, np.maximum(0, np.minimum(Z - z0, z1 - Z)))
    R = core + h
    V = np.c_[(R * np.cos(T)).ravel(), (R * np.sin(T)).ravel(), Z.ravel()]
    F = []
    for i in range(len(zs) - 1):
        for j in range(N):
            a, b = i * N + j, i * N + (j + 1) % N
            F += [[a, b, b + N], [a, b + N, a + N]]
    c0 = len(V)
    V = np.vstack([V, [0, 0, z0], [0, 0, z1]])
    top = (len(zs) - 1) * N
    for j in range(N):
        k = (j + 1) % N
        F += [[c0, k, j], [c0 + 1, top + j, top + k]]
    return m.Manifold(m.Mesh(np.array(V, np.float32), np.array(F, np.uint32)))


def make_body():
    body = rev([(0, 0), (CORE - 0.4, 0), (CORE, 0.4), (CORE, TOP), (0, TOP)])
    body += thread(CORE - 0.01, S, TOP)
    body -= cyl(RI, FLOOR, TOP + 1)
    return body - rev([(0, TOP - 0.5), (RI, TOP - 0.5), (RI + 0.6, TOP + 0.1), (0, TOP + 0.1)])


def make_cap():
    """Plain cap, in its screwed-on position."""
    z0 = S - 0.5
    cap = rev([(0, z0), (RCAP - 0.4, z0), (RCAP, z0 + 0.4), (RCAP, H - 0.4), (RCAP - 0.4, H), (0, H)])
    cap -= thread(CORE + CL, z0 - 4, ROOF, fade=False)
    # lead-in chamfer at the mouth
    mouth = CORE + DEPTH + CL
    return cap - rev([(0, z0 - 1), (mouth + 0.4, z0 - 1), (mouth + 0.4, z0), (CORE + CL, z0 + 1.4), (0, z0 + 1.4)])


def make_cats():
    """Cat inlay, flush with the top of the screwed-on cap."""
    rings = [np.array(orient(p).exterior.coords)[:-1] for g in cats.ring() for p in getattr(g, "geoms", [g])]
    flat = m.CrossSection(rings)  # counter-clockwise outlines, no holes
    return flat.extrude(INLAY).translate([0, 0, H - INLAY])


def save_3mf(parts, path):
    """One object with one part per solid, each preset to its own filament slot (Bambu Studio)."""
    objects, settings = [], []
    for i, (name, solid) in enumerate(parts, 1):
        g = solid.to_mesh()
        v = "".join(f'<vertex x="{x:.5f}" y="{y:.5f}" z="{z:.5f}"/>' for x, y, z in g.vert_properties[:, :3])
        t = "".join(f'<triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in g.tri_verts)
        objects.append(f'<object id="{i}" type="model"><mesh><vertices>{v}</vertices>'
                       f'<triangles>{t}</triangles></mesh></object>')
        settings.append(f'<part id="{i}" subtype="normal_part"><metadata key="name" value="{name}"/>'
                        f'<metadata key="extruder" value="{i}"/></part>')
    top = len(parts) + 1
    refs = "".join(f'<component objectid="{i}"/>' for i in range(1, top))
    head = '<?xml version="1.0" encoding="UTF-8"?>\n'
    files = {
        "[Content_Types].xml": head + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
            '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
            '<Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>',
        "_rels/.rels": head + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
            '<Relationship Id="rel0" Target="/3D/3dmodel.model" '
            'Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>',
        "3D/3dmodel.model": head + '<model unit="millimeter" '
            'xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02">'
            '<metadata name="Application">BambuStudio-02.09.02.65</metadata>'  # so part settings are read
            f'<resources>{"".join(objects)}<object id="{top}" type="model"><components>{refs}</components></object>'
            f'</resources><build><item objectid="{top}" transform="1 0 0 0 1 0 0 0 1 128 128 0"/></build></model>',
        "Metadata/model_settings.config": head + f'<config><object id="{top}">'
            '<metadata key="name" value="canister_cap"/><metadata key="extruder" value="1"/>'
            f'{"".join(settings)}</object></config>',
    }
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        for name, text in files.items():
            z.writestr(name, text)


def save(solid, path):
    g = solid.to_mesh()
    t = trimesh.Trimesh(g.vert_properties[:, :3], g.tri_verts)
    assert t.is_watertight
    t.export(path)
    print(path.name, t.bounds.round(2).tolist(), "solid cm3", round(t.volume / 1000, 1),
          "pieces", len(t.split(only_watertight=False)))


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "out"
    out.mkdir(exist_ok=True)
    body, cap = make_body(), make_cap()
    assert (body ^ cap).volume() < 0.01, "cap and body collide"
    inlay = make_cats()
    cap -= inlay
    save(body, out / "canister_body.stl")
    for solid, name in ((cap, "canister_cap.stl"), (inlay, "canister_cap_cats.stl")):
        save(solid.rotate([180, 0, 0]).translate([0, 0, H]), out / name)  # print top down
    save_3mf([(name, solid.rotate([180, 0, 0]).translate([0, 0, H])) for name, solid in
              (("cap", cap), ("cats", inlay))], out / "canister_cap.3mf")
