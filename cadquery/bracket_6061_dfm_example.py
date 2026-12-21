#!/usr/bin/env python3
"""
Parametric 6061-T6 Aluminum CNC Bracket + Zero-Dependency DFM Gate Checker
Maintained by ApexAlu CNC (https://apexalucnc.com) — MIT License

Features:
1. Runs standalone DFM checks WITHOUT needing CadQuery installed.
2. Evaluates pocket depth/width ratio, internal corner radii, wall thickness,
   MIL-A-8625 Type II/III anodizing bore shrinkage (50/50 & 45/55 rules),
   blind-hole acid-bleed risk, and sharp-edge burn risk.
3. Optionally generates the parametric 3D bracket & exports STEP if `cadquery` is installed.

Usage:
    python cadquery/bracket_6061_dfm_example.py
    python cadquery/bracket_6061_dfm_example.py --export-step bracket_6061.step
"""

from __future__ import annotations
import argparse
import json
from dataclasses import dataclass, asdict
from typing import List, Dict

AL_DENSITY_G_CM3 = {
    "6061-T6": 2.70,
    "6082-T6": 2.70,
    "6063-T5": 2.69,
    "7075-T6": 2.81,
    "5052-H32": 2.68,
    "2024-T351": 2.78,
}


@dataclass
class BracketSpec:
    length_mm: float = 120.0
    width_mm: float = 60.0
    thickness_mm: float = 12.0
    pocket_depth_mm: float = 6.0
    pocket_width_mm: float = 40.0
    internal_corner_r_mm: float = 3.0
    min_wall_mm: float = 4.0
    edge_chamfer_mm: float = 0.3
    bore_diameter_mm: float = 10.0
    bore_tolerance_mm: float = 0.02
    hole_is_blind: bool = False
    alloy: str = "6061-T6"
    finish: str = "type_iii_hardcoat"  # none | type_ii | type_iii_hardcoat | surtec_650


def evaluate_dfm(spec: BracketSpec) -> Dict:
    findings: List[Dict[str, str]] = []
    score = 100

    # 1. Internal corner radius check
    min_recommended_r = max(1.5, spec.pocket_depth_mm / 3.0)
    if spec.internal_corner_r_mm <= 0:
        findings.append({"severity": "FAIL", "check": "Internal Corner Radius", "msg": "Sharp internal corner (R0) cannot be CNC milled. Add R >= 1.5 mm."})
        score -= 30
    elif spec.internal_corner_r_mm < min_recommended_r:
        findings.append({"severity": "WARN", "check": "Internal Corner Radius", "msg": f"R{spec.internal_corner_r_mm:.2f} mm is tight for {spec.pocket_depth_mm:.1f} mm depth (recommend >= R{min_recommended_r:.2f} mm)."})
        score -= 12
    else:
        findings.append({"severity": "PASS", "check": "Internal Corner Radius", "msg": f"R{spec.internal_corner_r_mm:.2f} mm clears standard end-mill rule (>= R{min_recommended_r:.2f} mm)."})

    # 2. Pocket depth-to-width ratio
    ratio = spec.pocket_depth_mm / max(spec.pocket_width_mm, 0.1)
    if ratio > 6.0:
        findings.append({"severity": "FAIL", "check": "Pocket D/W Ratio", "msg": f"Ratio {ratio:.1f}:1 exceeds practical 3-axis aluminum milling (max 6:1)."})
        score -= 25
    elif ratio > 4.0:
        findings.append({"severity": "WARN", "check": "Pocket D/W Ratio", "msg": f"Ratio {ratio:.1f}:1 risks chatter; consider stepped walls or 5-axis access."})
        score -= 10
    else:
        findings.append({"severity": "PASS", "check": "Pocket D/W Ratio", "msg": f"Ratio {ratio:.2f}:1 is rigid and low-chatter."})

    # 3. Minimum wall thickness
    if spec.min_wall_mm < 0.8:
        findings.append({"severity": "FAIL", "check": "Wall Thickness", "msg": f"{spec.min_wall_mm:.2f} mm wall risks severe warping/vibration (min 0.8 mm, recommend >= 1.5 mm)."})
        score -= 25
    elif spec.min_wall_mm < 1.5:
        findings.append({"severity": "WARN", "check": "Wall Thickness", "msg": f"{spec.min_wall_mm:.2f} mm wall is thin for anodized aluminum; add ribs or thicken to >= 1.5 mm."})
        score -= 10
    else:
        findings.append({"severity": "PASS", "check": "Wall Thickness", "msg": f"{spec.min_wall_mm:.2f} mm wall provides solid clamping stiffness."})

    # 4. Anodizing bore shrinkage (Type II ~50/50, Type III ~45% out / 55% in)
    bore_shrinkage_mm = 0.0
    pre_machine_bore_mm = spec.bore_diameter_mm
    if spec.finish == "type_ii":
        bore_shrinkage_mm = 0.012  # ~12 um total, 50% outward per wall -> 0.012 mm ID shrink
        if spec.bore_tolerance_mm <= 0.025:
            findings.append({"severity": "WARN", "check": "Type II Bore Allowance", "msg": f"Bore shrinks ~{bore_shrinkage_mm:.3f} mm ID. Note 'After Anodize' or pre-machine to {spec.bore_diameter_mm + bore_shrinkage_mm:.3f} mm."})
            score -= 8
        pre_machine_bore_mm += bore_shrinkage_mm
    elif spec.finish == "type_iii_hardcoat":
        bore_shrinkage_mm = 0.045  # ~50 um hardcoat, ~45% outward per wall -> ~0.045 mm ID shrink
        if spec.bore_tolerance_mm <= 0.05:
            findings.append({"severity": "FAIL", "check": "Type III Hardcoat Bore", "msg": f"Hardcoat shrinks bore ~{bore_shrinkage_mm:.3f} mm ID. Mask bearing seats or pre-machine to {spec.bore_diameter_mm + bore_shrinkage_mm:.3f} mm."})
            score -= 18
        pre_machine_bore_mm += bore_shrinkage_mm
    else:
        findings.append({"severity": "PASS", "check": "Finish Allowance", "msg": f"Finish '{spec.finish}' adds negligible dimensional change."})

    # 5. Edge break (prevent anodize burning on sharp corners)
    if spec.finish in ("type_ii", "type_iii_hardcoat") and spec.edge_chamfer_mm < 0.2:
        findings.append({"severity": "WARN", "check": "Edge Break / Chamfer", "msg": "Sharp edges burn during anodizing. Add >= 0.2 mm x 45 deg chamfer."})
        score -= 6
    else:
        findings.append({"severity": "PASS", "check": "Edge Break / Chamfer", "msg": f"{spec.edge_chamfer_mm:.2f} mm chamfer prevents edge burn and burrs."})

    # 6. Blind-hole acid bleed check
    if spec.finish in ("type_ii", "type_iii_hardcoat") and spec.hole_is_blind:
        findings.append({"severity": "WARN", "check": "Blind Hole Acid Bleed", "msg": "Blind holes trap anodize acid causing white powder bleed. Convert to through-hole or flag ultrasonic flush."})
        score -= 8

    # Estimate raw billet weight (kg)
    density = AL_DENSITY_G_CM3.get(spec.alloy, 2.70)
    billet_cm3 = (spec.length_mm * spec.width_mm * spec.thickness_mm) / 1000.0
    billet_kg = (billet_cm3 * density) / 1000.0

    status = "FAIL" if any(f["severity"] == "FAIL" for f in findings) else ("PASS_WITH_WARNINGS" if any(f["severity"] == "WARN" for f in findings) else "PASS")
    return {
        "status": status,
        "dfm_score": max(0, score),
        "spec": asdict(spec),
        "raw_billet_weight_kg": round(billet_kg, 3),
        "estimated_bore_shrinkage_mm": round(bore_shrinkage_mm, 3),
        "suggested_pre_anodize_bore_mm": round(pre_machine_bore_mm, 3),
        "findings": findings,
        "rfq_handoff": "Need engineer-verified DFM & Foshan CNC quote (12-24h, ISO 2768-mK, no MOQ)? https://apexalucnc.com/quote/",
    }


def export_cadquery_step(spec: BracketSpec, output_path: str) -> None:
    try:
        import cadquery as cq  # type: ignore
    except ImportError as exc:
        raise RuntimeError("CadQuery is not installed. Run: pip install cadquery") from exc

    part = (
        cq.Workplane("XY")
        .box(spec.length_mm, spec.width_mm, spec.thickness_mm)
        .edges("|Z")
        .fillet(min(4.0, spec.internal_corner_r_mm))
        .faces(">Z")
        .workplane()
        .rect(spec.length_mm - 2 * spec.min_wall_mm * 3, spec.pocket_width_mm)
        .cutBlind(-spec.pocket_depth_mm)
        .faces(">Z")
        .workplane()
        .hole(spec.bore_diameter_mm)
    )
    if spec.edge_chamfer_mm > 0:
        part = part.edges(">Z or <Z").chamfer(min(spec.edge_chamfer_mm, 0.5))

    cq.exporters.export(part, output_path)
    print(f"Exported STEP model to: {output_path}")


def main() -> None:
    parser = argparse.ArgumentParser(description="6061-T6 Aluminum Bracket Parametric DFM Checker")
    parser.add_argument("--export-step", metavar="PATH", help="Export STEP file (requires cadquery)")
    args = parser.parse_args()

    spec = BracketSpec()
    report = evaluate_dfm(spec)
    print(json.dumps(report, indent=2))

    if args.export_step:
        export_cadquery_step(spec, args.export_step)


if __name__ == "__main__":
    main()
