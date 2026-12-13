#!/usr/bin/env python3
"""Screw-cap storage tube with a tethered cap. Units: mm.

Needs: pip install numpy trimesh manifold3d
Writes out/tube_body.stl and out/tube_cap.stl.
"""
from pathlib import Path

import manifold3d as m
import numpy as np
import trimesh

N = 180             # segments per circle
RI = 20.0           # inner radius (40 mm ID)
FLOOR = 2.0
LENGTH = 202.0      # interior depth
CORE = 22.0         # outer radius of wall and thread root
PITCH = 4.0
DEPTH = 1.2         # thread depth, 45 deg flanks
CL = 0.3            # radial thread clearance: raise if the cap binds
TOP = FLOOR + LENGTH
S = TOP - 12.0      # shoulder (12 mm neck)
RCAP = CORE + DEPTH + CL + 1.8
ROOF = TOP + 0.6
H = ROOF + 6.5      # top of cap


def cyl(r, z0, z1):
    return m.Manifold.cylinder(z1 - z0, r, r, N).translate([0, 0, z0])


def rev(pts):
    return m.Manifold.revolve(m.CrossSection([pts]), N)


def box(x0, x1, y, z0, z1):
    return m.Manifold.cube([x1 - x0, 2 * y, z1 - z0]).translate([x0, -y, z0])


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
    flare = RCAP - CORE
    body = rev([(0, 0), (RCAP - 0.6, 0), (RCAP, 0.6), (RCAP, 8), (CORE, 8 + flare),
                (CORE, S - flare), (RCAP, S), (0, S)])
    body += thread(CORE, S - 0.01, TOP)
    body -= cyl(RI, FLOOR, TOP + 1)
    body -= rev([(0, TOP - 0.6), (RI, TOP - 0.6), (RI + 0.7, TOP + 0.1), (0, TOP + 0.1)])
    # flush band under the cap, with a window and a bar for the cord
    band = rev([(21, S - 14), (21.9, S - 14), (RCAP, S - 10.55), (RCAP, S), (21, S)])
    body += band - cyl(21, 0, H)
    body -= box(21.1, 30, 5, S - 8.5, S - 2) - box(23.55, 30, 1.25, S - 9, S - 1)
    return body - cyl(RI, FLOOR, TOP + 1)


def make_cap():
    """Smooth cap, in its screwed-on position."""
    cap = rev([(0, S + 0.2), (RCAP - 0.5, S + 0.2), (RCAP, S + 0.7),
               (RCAP, H - 1), (RCAP - 1, H), (0, H)])
    cap -= thread(CORE + CL, S - 4, ROOF, fade=False)
    cap -= rev([(0, S), (CORE + DEPTH + CL + 0.4, S), (CORE + CL, S + 1.6), (0, S + 1.6)])
    # recessed cord bar on the axis, flush with the top
    return cap - (cyl(7, H - 5, H + 1) - m.Manifold.cube([3, 16, 2.2], True).translate([0, 0, H - 1.1]))


def save(solid, path):
    g = solid.to_mesh()
    t = trimesh.Trimesh(g.vert_properties[:, :3], g.tri_verts)
    assert t.is_watertight
    t.export(path)
    print(path.name, t.bounds.round(2).tolist())


if __name__ == "__main__":
    out = Path(__file__).resolve().parent.parent / "out"
    out.mkdir(exist_ok=True)
    body, cap = make_body(), make_cap()
    assert (body ^ cap).volume() < 0.01, "cap and body collide"
    save(body, out / "tube_body.stl")
    save(cap.rotate([180, 0, 0]).translate([0, 0, H]), out / "tube_cap.stl")  # print top down
