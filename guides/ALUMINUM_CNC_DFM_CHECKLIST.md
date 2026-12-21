# Aluminum CNC Machining DFM Checklist (6061-T6 / 7075-T6 / Cold Plates / Enclosures)

> Maintained by [ApexAlu CNC](https://apexalucnc.com) — Custom Aluminum CNC Machining in Foshan, China (`ISO 2768-mK`, `±0.02 mm`, No MOQ, 3–7 day turnaround).

## 1. Internal Corner Radii
- Avoid sharp 90° internal vertical corners. Add an internal fillet radius of **R2–R3 mm** (or ≥ 1/3 of pocket depth) so rigid, larger-diameter endmills can clear material fast.

## 2. Cavity & Pocket Depth Ratios
- Keep pocket depth under **3×–4× the endmill diameter** to prevent chatter, tool deflection, and slow feed rates.

## 3. Selective Tight Tolerances
- Default general dimensions to **ISO 2768-mK**. Apply tight tolerances (`±0.015–0.02 mm` or `H7`) **only** on critical bearing bores, dowel holes, O-ring grooves, and mating datums.

## 4. Wall Thickness & Flatness
- Keep aluminum walls **≥ 0.8 mm** (0.5 mm max for short localized ribs).
- For **CNC machined aluminum liquid cooling cold plates**, specify flatness requirements (`0.02–0.05 mm`) clearly on the 2D PDF drawing and choose stress-relieved 6061-T6 or MIC-6 plate where appropriate.

## 5. Anodizing Allowance & Masking (MIL-A-8625)
- Roughly **50% penetrates inward and 50% builds outward**:
  - **Type II (12 µm)** shrinks bores by ~`0.012 mm`.
  - **Type III Hardcoat (40 µm)** shrinks bores by ~`0.040 mm`.
- Clearly call out masking on H7 bearing seats, threaded holes, and EMI electrical grounding pads (or specify **RoHS SurTec 650 chromate conversion** for conductive EMI enclosures).

## 6. Threads & Hardware Inserts
- Stick to standard metric (`M3–M12`) or UNC/UNF threads.
- Limit tapped thread depth to **1.5×–2× nominal diameter** (deeper threads add tap breakage risk with minimal strength gain). Use Helicoil or Keensert steel inserts for frequent disassembly in 6061 aluminum.

## 7. Minimize Setups & Stock Waste
- Keep machined features accessible from 1–2 primary orientations when possible.
- Match standard raw aluminum plate thicknesses (`10, 12, 15, 20, 25, 30 mm`) rather than designing a `25.5 mm` part that forces machining down a `30 mm` plate.

## 8. Cosmetic Finish & Marking
- Specify **Glass Bead Blast (#120–#180 grit) + Type II Anodize** for uniform matte satin enclosures.
- Replace 3D milled/embossed text with **post-anodize fiber laser engraving** for sharper contrast and lower cost.

---

### Interactive Web Tools
- [ISO 2768-mK Tolerance Calculator](https://apexalucnc.com/tools/iso-2768-tolerance-calculator/)
- [Aluminum Weight & Anodizing Bore Allowance Calculator](https://apexalucnc.com/tools/aluminum-weight-anodizing-calculator/)
- [Request a Free DFM Review & 12–24h Quote](https://apexalucnc.com/quote/)
