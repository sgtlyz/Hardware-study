// USB window and solder-tail exercise. All dimensions in mm are invented.
// This passive coupon is independent of any electrical design or connector spec.
revision = 1;                    // [1, 2]
part = "assembly";               // [assembly, section, base, coupon, blade, plug]
board_l = 60;
board_w = 40;
board_t = 1.6;
plug_w = 12;                     // Molded cable end, not the metal receptacle
plug_h = 6;
plug_shift = 0;                  // Positive along y
tail_depth = 2.4;
tail_shift = 0;                  // Positive along x
slot_w = 14;                     // Revision 2 only
slot_sill = 4.1;                 // Revision 2, from the bottom of the base
relief_l = 6;                    // Revision 2 only

/* [Hidden] */
floor_t = 2;
seat_z = 5;
wall_h = 13;
plug_z = seat_z + board_t + 1.5;
tail_x = 20 + tail_shift;
window_w = revision == 1 ? 10 : slot_w;
sill = revision == 1 ? 6.1 : slot_sill;
eps = 0.01;                      // Cutter overrun only
assert(revision == 1 || revision == 2);
assert(board_l >= 26 && board_w >= 24 && board_t > 0 && seat_z + board_t < wall_h);
assert(window_w > 0 && window_w < 24 && sill >= floor_t && sill < wall_h);
assert(plug_w > 0 && plug_h > 0 && abs(plug_shift) + plug_w/2 < 12);
assert(plug_z + plug_h/2 <= wall_h && plug_z - plug_h/2 > floor_t);
assert(tail_depth > 0 && tail_depth < seat_z && abs(tail_shift) <= 3 && relief_l > 0 && relief_l < 8);

module base() {
    translate([-3,-board_w/2,0]) cube([board_l+3,board_w,floor_t]);
    difference() {
        translate([-3,-board_w/2,0]) cube([2,board_w,wall_h]);
        translate([-3-eps,-window_w/2,sill]) cube([2+2*eps,window_w,wall_h]);
    }
    difference() {
        translate([3,-3,0]) cube([board_l-6,6,seat_z]);
        if (revision == 2)
            translate([20-relief_l/2,-3-eps,floor_t])
                cube([relief_l,6+2*eps,seat_z]);
    }
}

module tail() {
    translate([tail_x-2,-1,seat_z-tail_depth]) cube([4,2,tail_depth]);
}

module plug() {
    translate([-14,plug_shift-plug_w/2,plug_z-plug_h/2]) cube([14,plug_w,plug_h]);
}

module assembly() {
    color("LightSteelBlue",0.55) base();
    color("SeaGreen",0.60) translate([0,-board_w/2,seat_z]) cube([board_l,board_w,board_t]);
    color("DarkOrange") tail();
    color("MidnightBlue") plug();
    color("Crimson") intersection() { base(); union() { plug(); tail(); } }
}

if (part == "assembly") assembly();
else if (part == "section") intersection() {
    assembly();
    translate([-15,-board_w,0]) cube([board_l+16,board_w,wall_h+1]);
}
else if (part == "base") base();
else if (part == "coupon") intersection() {
    base();
    translate([-3-eps,-12,-eps]) cube([29+eps,24,wall_h+2*eps]);
}
else if (part == "blade") {
    // Print the dummy PCB upside down, with its tail pointing up.
    translate([0,0,seat_z+board_t]) mirror([0,0,1]) union() {
        translate([0,-10,seat_z]) cube([26,20,board_t]);
        tail();
    }
}
else if (part == "plug") cube([14,plug_w,plug_h]);
// Remove each gauge from a copy of the base for virtual volume checks only.
else if (part == "plug_trim") difference() { base(); plug(); }
else if (part == "tail_trim") difference() { base(); tail(); }
else assert(false,"Unknown part");
