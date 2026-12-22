#!/usr/bin/env python3
"""Ashen Requiem: the protagonists' ALTERNATE LOOK (the GO-GOGGLES key item toggles it).

FLAG_ASHEN_ALT_LOOK set = he wears sunglasses instead of his goggles / she wears goggles pushed up on her hair.
The art is a second copy of every player sheet (<name>_alt.png beside <name>.png, same palette).  This script
writes the matching data: an alternate pic, pic table and graphics info for each player state, plus
AshenAltLookGraphicsInfo(), which GetObjectEventGraphicsInfo() consults for the player's own gender.
Re-runnable: everything it writes sits between BEGIN/END markers.  Run from the repo root.
"""
import re
D = "src/data/object_events/"
BEGIN = "// Ashen Requiem: alternate look BEGIN (tools/ashen/gen_alt_look.py)\n"
END = "// Ashen Requiem: alternate look END\n"
STATES = ["Normal", "MachBike", "AcroBike", "Surfing", "FieldMove", "Fishing", "Watering", "Decorating"]
GFX = {"Normal": "NORMAL", "MachBike": "MACH_BIKE", "AcroBike": "ACRO_BIKE", "Surfing": "SURFING",
       "FieldMove": "FIELD_MOVE", "Fishing": "FISHING", "Watering": "WATERING", "Decorating": "DECORATING"}

def strip(text):
    if BEGIN in text: text = text[:text.index(BEGIN)].rstrip("\n") + "\n" + text[text.index(END) + len(END):]
    return text.rstrip("\n") + "\n"

def block(text, head):
    i = text.index(head); j = text.index("};", i) + 2
    return text[i:j]

def main():
    # 1) pics
    p = D + "object_event_graphics.h"; t = strip(open(p).read()); out = []
    for who in ("Brendan", "May"):
        for m in re.finditer(r"^const u32 gObjectEventPic_%s(NormalRunning|%s)\[\] = .*$" % (who, "|".join(STATES[1:])), t, re.M):
            line = m.group(0).replace("gObjectEventPic_" + who, "gObjectEventPic_%sAlt" % who)
            line = line.replace('.png"', '_alt.png"').replace("walking.4bpp", "walking_alt.4bpp").replace("running.4bpp", "running_alt.4bpp")
            out.append(line)
    assert len(out) == 16, len(out)
    open(p, "w").write(t + "\n" + BEGIN + "\n".join(out) + "\n" + END)
    # 2) pic tables
    p = D + "object_event_pic_tables.h"; t = strip(open(p).read()); out = []
    for who in ("Brendan", "May"):
        for s in STATES:
            b = block(t, "static const struct SpriteFrameImage sPicTable_%s%s[] = {" % (who, s))
            b = b.replace("sPicTable_%s%s" % (who, s), "sPicTable_%sAlt%s" % (who, s)).replace("gObjectEventPic_" + who, "gObjectEventPic_%sAlt" % who)
            out.append(b)
    open(p, "w").write(t + "\n" + BEGIN + "\n\n".join(out) + "\n" + END)
    # 3) graphics info + lookup
    p = D + "object_event_graphics_info.h"; t = strip(open(p).read()); out = []
    for who in ("Brendan", "May"):
        for s in STATES:
            b = block(t, "const struct ObjectEventGraphicsInfo gObjectEventGraphicsInfo_%s%s = {" % (who, s))
            b = b.replace("gObjectEventGraphicsInfo_%s%s" % (who, s), "gObjectEventGraphicsInfo_%sAlt%s" % (who, s))
            b = re.sub(r"\.images = sPicTable_%s(\w+)," % who, r".images = sPicTable_%sAlt\1," % who, b)
            assert "sPicTable_%sAlt%s" % (who, s) in b, (who, s)
            out.append("static " + b)
    fn = ["// The player's own sprite set while FLAG_ASHEN_ALT_LOOK is set (NULL = use the normal one).",
          "static const struct ObjectEventGraphicsInfo *AshenAltLookGraphicsInfo(u16 graphicsId)", "{",
          "    if (!FlagGet(FLAG_ASHEN_ALT_LOOK))", "        return NULL;",
          "    if (gSaveBlock2Ptr->playerGender == MALE)", "    {", "        switch (graphicsId)", "        {"]
    fn += ["        case OBJ_EVENT_GFX_BRENDAN_%s: return &gObjectEventGraphicsInfo_BrendanAlt%s;" % (GFX[s], s) for s in STATES]
    fn += ["        }", "    }", "    else", "    {", "        switch (graphicsId)", "        {"]
    fn += ["        case OBJ_EVENT_GFX_MAY_%s: return &gObjectEventGraphicsInfo_MayAlt%s;" % (GFX[s], s) for s in STATES]
    fn += ["        }", "    }", "    return NULL;", "}"]
    open(p, "w").write(t + "\n" + BEGIN + "\n\n".join(out) + "\n\n" + "\n".join(fn) + "\n" + END)
    print("alternate look: 16 pics, 16 pic tables, 16 graphics infos")

if __name__ == "__main__":
    main()
