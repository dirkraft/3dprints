// Replacement spray face for pull-out kitchen faucet — Rev 12
// Rev 12: Rev 11 center stream seals. Straight bore chamfer->lip 1.0 -> 1.25 (#19), aiming at spray mode.
// Rev 11: collar OD 23.7 -> 24.0 (#15); Rev 10 printed at 23.4, so this targets ~23.7 as printed.
// Rev 10: collar OD 23.2 -> 23.7 (#15); straight bore chamfer->lip 1.5 -> 1.0 (#19), lip sits 0.5 higher.
// Rev 9: floor at collar 9.9 -> 10.4 (#8); rim->face held 11.9 (#9), so face at collar 2.0 -> 1.5 (#10);
//        ridge ID 41 -> 42 (#12), OD 45 -> 45.5 (#13).
// Rev 8: ridge height 2.0 -> 1.5 (#14); ridge was contacting the head first and holding off the other seals.
// Rev 7: collar OD 23.6 -> 23.2; floor at wall 7.0 -> 8.0 (collar end held 9.9); threads still run to the floor.
// Rev 6: exit flare -> 45° chamfer, 45° underside on aerator lip (both were bed-facing overhangs).
// Rev 5: fit_offset 0.2 (whole thread +0.2 dia). Full part.
// Rev 4: crest ID 50.0 (kills side play), root 52.0, groove follows chrome tooth + 0.15 side clearance,
//        tooth underside 40°, A 55.9 to match wand.
// Rev 3: FIX thread tooth shape (teeth were too fat); 45° tooth undersides for printability.
// Rev 3: FIX thread handedness. Rev 1/2 and the 1.5/16TPI test rings were LEFT-hand by mistake.
// Rev 2: thread opened up 1.0 mm on diameter (crest ID 50.5, root 52.4) after Rev 1 PLA wouldn't go on;
//        spray holes modeled at 1.5 mm (Rev 1 at 0.8 printed closed). A held at 55.5.
// Units: mm. z = 0 is the rim top (the end that screws onto the chrome head).
// Print face-down (flat_face = true) in PETG: 0.12–0.16 layers, 5+ walls, 100% infill.

/* ---------- Main parameters (measured) ---------- */
outer_d        = 55.9;   // A  overall outside diameter (matches chrome wand OD 55.9)
male_major_d   = 51.4;   // T  chrome head male thread OD
female_minor_d = 49.5;   // C  original part's thread crest ID (measured)
pitch          = 2.0;    // D  thread pitch (confirmed: RH 2.0 ring threads on)
flank_lower    = 30;     //    groove flank angles from horizontal (see thread_groove)
flank_upper    = 40;
thread_len     = 8.0;    //    threads run from rim top to the floor at the wall
root_d         = 52.0;   //    female thread root dia (clears chrome male OD 51.4)
crest_d        = 50.0;   //    female thread crest ID (original part 49.5; this sets side play)
fit_offset     = 0.20;   //    grows the whole thread (crest, root, tooth) on diameter, profile unchanged.
                         //    Rev 4 ring at 0 was just barely too snug.
ax_clear       = 0.15;   //    side (axial) clearance per flank vs the chrome tooth

floor_at_wall  = 8.0;    // F  rim top -> inside floor, next to wall
floor_at_collar= 10.4;    //    rim top -> inside floor, next to collar (M 12 - W 2.1)
face_thick     = 1.5;    //    face thickness at collar; flat face sits at rim -(floor_at_collar + face_thick) = 11.9
edge_height    = 9.0;    //    rim top -> outside face at the outer edge (dome only)
flat_face      = true;   //    true = flat outside face (prints without supports)
                         //    false = original dome (needs supports under the face)

ridge_id       = 42.0;   // G  inner sealing ridge
ridge_od       = 45.5;
ridge_h        = 1.5;

collar_od      = 24.0;   // K  (Rev 10 modeled 23.7 printed 23.4; +0.3 to compensate)
bore_d         = 21.2;   // L = P
collar_above   = 2.1;    // W  collar top above rim top
chamfer        = 1.0;    //    45° chamfer on bore side of collar top
lip_depth      = 1.25;    //    straight bore between chamfer and lip
lip_in         = 0.5;    //    lip sticks into bore by
lip_h          = 2.0;    //    lip height
flare_r        = 1.5;    //    exit 45° chamfer size (Rev 6: was an R2 flare, unprintable face-down)

hole_d         = 1.5;    // I  original holes are 1.0; modeled oversize because FDM closes small holes
ring1_d        = 35.0;   // H  inner ring
ring2_d        = 38.0;   //    outer ring
holes_per_ring = 18;     // J

$fn = 160;
part = "face";          // "face" = full part, "ring" = thread test ring only

/* ---------- Derived ---------- */
R  = outer_d/2;
r_minor = (crest_d + fit_offset)/2;                     // female thread crest radius
r_major = (root_d + fit_offset)/2;                      // female thread root radius
r_ci = bore_d/2;
r_co = collar_od/2;

// inside floor: gentle dome from collar to wall
function z_in(r) = let(t = (r*r - r_co*r_co) / (r_minor*r_minor - r_co*r_co))
                   -floor_at_collar + (floor_at_collar - floor_at_wall) * t;
function z_out(r) = flat_face ? -(floor_at_collar + face_thick)
                              : (r <= r_minor ? z_in(r) - face_thick : -edge_height);

z_face_c = z_out(r_ci + flare_r);

function body_profile() = concat(
    // collar top and bore
    [[r_co, collar_above], [r_ci + chamfer, collar_above],
     [r_ci, collar_above - chamfer],
     [r_ci, collar_above - chamfer - lip_depth],
     [r_ci - lip_in, collar_above - chamfer - lip_depth],
     [r_ci - lip_in, collar_above - chamfer - lip_depth - lip_h + lip_in],   // 45° underside on lip
     [r_ci, collar_above - chamfer - lip_depth - lip_h],
     [r_ci, z_face_c + flare_r]],
    // exit: 45° chamfer (prints face-down without support)
    [[r_ci + flare_r, z_face_c]],
    // outside face
    [for (i = [1:40]) let(r = r_ci + flare_r + (R - 0.8 - r_ci - flare_r)*i/40) [r, z_out(r)]],
    [[R, z_out(R - 0.8) + 0.8]],
    // outer wall up to rim, thread lead-in chamfer
    [[R, 0], [r_major + 0.4, 0], [r_minor, -0.6]],
    // inner wall down to floor
    [[r_minor, z_in(r_minor)]],
    // floor out to ridge, ridge, floor in to collar
    [for (i = [1:10]) let(r = r_minor - (r_minor - ridge_od/2)*i/10) [r, z_in(r)]],
    [[ridge_od/2, z_in(ridge_od/2) + ridge_h], [ridge_id/2, z_in(ridge_od/2) + ridge_h]],
    [for (i = [0:30]) let(r = ridge_id/2 - (ridge_id/2 - r_co)*i/30) [r, z_in(r)]]
);

/* ---------- Thread groove (cut into wall) ---------- */
// Swept trapezoid, 60° flanks, shape of the male thread plus clearance.
module thread_groove() {
    // Groove = space for the male tooth. Flank angles measured from horizontal (thread axis vertical).
    // lower flank 30° = standard 60° thread form; upper flank (underside of each printed tooth) 45° so it
    // prints without drooping. Rev 3 fix: slopes now carried through the inward extension (Rev 1/2 teeth
    // were ~1.6x too fat because they weren't).
    r_mc  = (male_major_d + fit_offset)/2;                      // chrome tooth tip radius
    half0 = pitch/16 + ax_clear;                   // groove half-width at the chrome tooth tip (ISO crest flat P/8)
    over  = 0.15;                                  // extend slightly inward to cut cleanly
    rr    = r_minor - over;
    lo_in = half0 + (r_mc - rr) * tan(flank_lower);
    hi_in = half0 + (r_mc - rr) * tan(flank_upper);
    lo_rt = max(0.03, half0 - (r_major - r_mc) * tan(flank_lower));
    hi_rt = max(0.03, half0 - (r_major - r_mc) * tan(flank_upper));
    prof  = [[rr, -lo_in], [r_major, -lo_rt], [r_major, hi_rt], [rr, hi_in]];
    turns = (thread_len + 2) / pitch;
    steps = ceil(turns * 90);
    n = len(prof);
    pts = [for (i = [0:steps]) let(a = 360*turns*i/steps, z = 1.0 - pitch*turns*i/steps)
             for (p = prof) [p[0]*cos(a), p[0]*sin(a), z + p[1]]];
    faces = concat(
        [for (i = [0:steps-1]) for (j = [0:n-1])
            [i*n + j, (i+1)*n + j, (i+1)*n + (j+1)%n, i*n + (j+1)%n]],
        [[for (j = [0:n-1]) j]],
        [[for (j = [n-1:-1:0]) steps*n + j]]);
    polyhedron(pts, faces, convexity = 10);
}

module spray_holes() {
    for (k = [0:holes_per_ring-1]) {
        a1 = 360*k/holes_per_ring;
        a2 = a1 + 180/holes_per_ring;   // stagger the outer ring
        rotate(a1) translate([ring1_d/2, 0, -20]) cylinder(d = hole_d, h = 30, $fn = 16);
        rotate(a2) translate([ring2_d/2, 0, -20]) cylinder(d = hole_d, h = 30, $fn = 16);
    }
}

module spray_face() {
    difference() {
        rotate_extrude(convexity = 10) polygon(body_profile());
        intersection() {
            mirror([0, 1, 0]) thread_groove();   // mirror -> right-hand thread
            translate([0, 0, z_in(r_minor) + 0.5]) cylinder(r = R + 1, h = 20);
        }
        // holes only through the face between collar and ridge
        intersection() {
            spray_holes();
            difference() { cylinder(r = ridge_id/2 - 0.3, h = 60, center = true);
                           cylinder(r = r_co + 0.3, h = 61, center = true); }
        }
    }
}

// Thread test ring: outer wall + threads only, flat bottom just above the floor
module thread_ring() {
    translate([0, 0, -(z_in(r_minor) + 0.8)])
    intersection() {
        spray_face();
        difference() {
            translate([0, 0, z_in(r_minor) + 0.8]) cylinder(r = R + 1, h = 20);
            cylinder(r = r_minor - 1.5, h = 100, center = true);
        }
    }
}

// Print orientation: outside face on the bed (ring: cut face on the bed)
if (part == "ring") thread_ring();
else if (flat_face) translate([0, 0, -z_out(0)]) spray_face();
else spray_face();
