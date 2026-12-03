notapad v0.1 - PCB + PCBA quote package
Design rule check: clean (0 errors, 0 unconnected).

Board
- 4 layers (L1 signals, L2 solid GND, L3 signals/power, L4 signals/GND), finished thickness 1.0 mm
- Size 16.5 x 38 mm, green solder mask, white silkscreen
- Surface finish: please quote both ENIG and lead-free HASL
- Min track/space 0.10/0.10 mm, vias 0.25 mm drill / 0.45 mm pad, copper-to-edge 0.25 mm
- Quantity: 5 PCBs, 5 assembled boards (PCBA)

Assembly
- Top side only. Parts marked DNP in the BOM are not to be populated: BT1N, BT1P, BZN, BZP, M1N, M1P, TPA, TPB, J1, J2, J3, J4
- Several parts are LGA/QFN (nRF52840 module E73, accelerometer, MEMS microphones): X-ray inspection if available
- MK2 (VM3011) is a bottom-port microphone over a plated acoustic hole: please keep the hole free of paste/flux

Files
- notapad_v0.1_gerber_4strati.zip: Gerber RS-274X + Excellon drill (plated and non-plated separate)
- notapad_v0.1_BOM.xlsx / .csv: BOM with manufacturer part numbers (LCSC codes for reference only)
- notapad_v0.1_PickAndPlace.csv: centroid in mm, same origin as the Gerber files, top side only
