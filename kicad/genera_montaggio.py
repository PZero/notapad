"""Assembly drawing (top side) with reference designators, for the PCBA maker.

Step 1, with KiCad's python:  "%LOCALAPPDATA%\\Programs\\KiCad\\10.0\\bin\\python.exe" genera_montaggio.py dump
Step 2, with system python (pymupdf):  python genera_montaggio.py pdf
Output: fab_out/aivon/notapad_v0.1_assembly_top.pdf
"""
import json, os, sys

QUI = os.path.dirname(os.path.abspath(__file__))
PCB = os.path.join(QUI, "notapad_v0.1.kicad_pcb")
JSON = os.path.join(QUI, "fab_out", "montaggio_dump.json")
PDF = os.path.join(QUI, "fab_out", "aivon", "notapad_v0.1_assembly_top.pdf")


def dump():
    import pcbnew
    from pcbnew import ToMM
    b = pcbnew.LoadBoard(PCB)
    bb = b.GetBoardEdgesBoundingBox()
    out = {"board": [ToMM(bb.GetX()), ToMM(bb.GetY()), ToMM(bb.GetWidth()), ToMM(bb.GetHeight())],
           "edges": [], "fps": []}
    for d in b.GetDrawings():
        if d.GetLayer() == pcbnew.Edge_Cuts and d.GetShape() == pcbnew.SHAPE_T_SEGMENT:
            s, e = d.GetStart(), d.GetEnd()
            out["edges"].append(["seg", ToMM(s.x), ToMM(s.y), ToMM(e.x), ToMM(e.y)])
        elif d.GetLayer() == pcbnew.Edge_Cuts and d.GetShape() == pcbnew.SHAPE_T_ARC:
            s, m, e = d.GetStart(), d.GetArcMid(), d.GetEnd()
            out["edges"].append(["arc", ToMM(s.x), ToMM(s.y), ToMM(m.x), ToMM(m.y), ToMM(e.x), ToMM(e.y)])
    for fp in b.GetFootprints():
        if fp.GetLayer() != pcbnew.F_Cu:
            continue
        pads = []
        for p in fp.Pads():
            pb = p.GetBoundingBox()
            pads.append([ToMM(pb.GetX()), ToMM(pb.GetY()), ToMM(pb.GetWidth()), ToMM(pb.GetHeight())])
        cy = fp.GetCourtyard(pcbnew.F_CrtYd).BBox() if fp.GetCourtyard(pcbnew.F_CrtYd).OutlineCount() else fp.GetBoundingBox(False)
        pos = fp.GetPosition()
        out["fps"].append({"ref": fp.GetReference(), "x": ToMM(pos.x), "y": ToMM(pos.y),
                           "rot": fp.GetOrientationDegrees(), "dnp": bool(fp.IsDNP()),
                           "cy": [ToMM(cy.GetX()), ToMM(cy.GetY()), ToMM(cy.GetWidth()), ToMM(cy.GetHeight())],
                           "pads": pads})
    with open(JSON, "w") as f:
        json.dump(out, f)
    print(len(out["fps"]), "footprints")


def pdf():
    import pymupdf
    d = json.load(open(JSON))
    bx, by, bw, bh = d["board"]
    S = 6.0 * 72 / 25.4          # 6:1, mm -> pt
    W, H = 595.3, 841.9          # A4 portrait
    ox = (W - bw * S) / 2 - bx * S
    oy = 70 - by * S
    P = lambda x, y: pymupdf.Point(ox + x * S, oy + y * S)
    R = lambda x, y, w, h: pymupdf.Rect(P(x, y), P(x + w, y + h))
    doc = pymupdf.open()
    pg = doc.new_page(width=W, height=H)
    grey, blue, red = (0.75, 0.75, 0.75), (0.1, 0.2, 0.7), (0.8, 0.1, 0.1)
    for e in d["edges"]:
        if e[0] == "seg":
            pg.draw_line(P(e[1], e[2]), P(e[3], e[4]), color=(0, 0, 0), width=1)
        else:  # arc through 3 points: polyline approximation
            import math
            (x1, y1), (x2, y2), (x3, y3) = (e[1], e[2]), (e[3], e[4]), (e[5], e[6])
            dd = 2 * (x1 * (y2 - y3) + x2 * (y3 - y1) + x3 * (y1 - y2))
            ux = ((x1**2 + y1**2) * (y2 - y3) + (x2**2 + y2**2) * (y3 - y1) + (x3**2 + y3**2) * (y1 - y2)) / dd
            uy = ((x1**2 + y1**2) * (x3 - x2) + (x2**2 + y2**2) * (x1 - x3) + (x3**2 + y3**2) * (x2 - x1)) / dd
            r = math.hypot(x1 - ux, y1 - uy)
            a1, a2, a3 = (math.atan2(y - uy, x - ux) for x, y in ((x1, y1), (x2, y2), (x3, y3)))
            def norm(a): return (a - a1) % (2 * math.pi)
            span = norm(a3) if norm(a2) < norm(a3) else norm(a3) - 2 * math.pi
            pts = [P(ux + r * math.cos(a1 + span * i / 24), uy + r * math.sin(a1 + span * i / 24)) for i in range(25)]
            pg.draw_polyline(pts, color=(0, 0, 0), width=1)
    for fp in d["fps"]:
        for p in fp["pads"]:
            pg.draw_rect(R(*p), color=grey, fill=(0.88, 0.88, 0.88), width=0.3)
    DNP = ("J", "BT", "BZ", "M1", "TP")   # hand-fitted parts, DNP in the BOM
    for fp in d["fps"]:
        # MK2 (VM3011, discontinued, 7 Dec): on the board but not fitted
        fp["dnp"] = fp["dnp"] or fp["ref"].startswith(DNP) or fp["ref"] == "MK2"
    placed = []
    # mounted parts first, so their labels keep the centre position
    for fp in sorted(d["fps"], key=lambda f: f["dnp"]):
        col = red if fp["dnp"] else blue
        r = R(*fp["cy"])
        pg.draw_rect(r, color=col, width=0.5, dashes="[2 2] 0" if fp["dnp"] else None)
        txt = fp["ref"]
        fs = 6 if min(r.width, r.height) < 25 else 8
        if fp["ref"] == "U1":
            fs = 14
        tw = pymupdf.get_text_length(txt, fontname="helv", fontsize=fs)
        c = P(fp["x"], fp["y"])
        vertical = r.height > r.width * 1.3 and tw > r.width
        if vertical:
            box = pymupdf.Rect(c.x - fs / 2, c.y - tw / 2, c.x + fs / 2, c.y + tw / 2)
        else:
            box = pymupdf.Rect(c.x - tw / 2, c.y - fs / 2, c.x + tw / 2, c.y + fs / 2)
        if any(box.intersects(o) for o in placed):
            vertical = False
            w2 = tw / 2
            for cx, cyy in ((c.x, r.y0 - fs * 0.7), (c.x, r.y1 + fs * 0.7),
                            (r.x0 - w2 - 1, c.y), (r.x1 + w2 + 1, c.y)):
                box = pymupdf.Rect(cx - w2, cyy - fs / 2, cx + w2, cyy + fs / 2)
                if not any(box.intersects(o) for o in placed):
                    break
        placed.append(box)
        if vertical:
            pg.insert_text(pymupdf.Point(box.x1 - fs * 0.15, box.y1), txt, fontsize=fs, fontname="helv", color=col, rotate=90)
        else:
            pg.insert_text(pymupdf.Point(box.x0, box.y1 - fs * 0.15), txt, fontsize=fs, fontname="helv", color=col)
    pg.insert_text(pymupdf.Point(40, 40), "notapad v0.1 - assembly drawing, TOP side (scale 6:1)", fontsize=13, fontname="hebo")
    note = ("Blue: parts to be mounted, reference designator at the part centre. Red dashed: DNP (do not populate).\n"
            "Grey: copper pads. Board 16.5 x 38 mm, 4 layers, components on the top side only.\n"
            "Positions and rotations: see notapad_v0.1_PickAndPlace.csv (same origin as the Gerber files).")
    pg.insert_textbox(pymupdf.Rect(40, H - 70, W - 40, H - 20), note, fontsize=8, fontname="helv")
    doc.save(PDF)
    print("saved", PDF)


if __name__ == "__main__":
    {"dump": dump, "pdf": pdf}[sys.argv[1]]()
