# Aluminum CNC Engineering Toolkit (`ISO 2768-mK` · `6061/7075` · `MIL-A-8625 Anodizing` · `DFM`)

Open-source machine-readable datasets, zero-dependency Python & Node.js engineering calculators, and practical DFM checklists for **custom aluminum CNC machining** (6061-T6, 7075-T6, EN AW-6082, 5052, 2024, liquid cooling cold plates, and anodized enclosures).

> **Interactive Browser Calculators:**
> - [ISO 2768-mK Tolerance Calculator & Chart](https://apexalucnc.com/tools/iso-2768-tolerance-calculator/)
> - [Aluminum CNC Weight & Anodizing Bore Allowance Calculator](https://apexalucnc.com/tools/aluminum-weight-anodizing-calculator/)
> - Maintained by **[ApexAlu CNC](https://apexalucnc.com)** — Direct Custom Aluminum CNC Machining in Foshan, China (`±0.02 mm`, No MOQ, 3–7 day global DHL/FedEx turnaround).

---

## What's Included

| File | Description |
| :--- | :--- |
| [`data/iso-2768-tolerances.json`](data/iso-2768-tolerances.json) | Complete machine-readable ISO 2768-1 / DIN 2768 (`f, m, c, v`) & ISO 2768-2 (`H, K, L`) tolerance tables |
| [`data/aluminum-alloys-cnc.json`](data/aluminum-alloys-cnc.json) | Mechanical, thermal, machinability, and anodizing comparison for 6061-T6, 7075-T6, 6082-T6, 5052, 2024, MIC-6 |
| [`data/global-aluminum-alloy-cross-reference.json`](data/global-aluminum-alloy-cross-reference.json) | US (AA) / EU (EN AW) / Japan (JIS) / China (GB) aluminum alloy cross-reference dataset |
| [`data/china-cnc-clusters-cost-benchmark-2026.json`](data/china-cnc-clusters-cost-benchmark-2026.json) | China CNC manufacturing clusters (Foshan, Dongguan, Shenzhen, Suzhou, Ningbo), hourly cost & 2026 tariff benchmark |
| [`reports/LIQUID_COOLING_PLATE_AND_HEATSINK_CNC_GUIDE.md`](reports/LIQUID_COOLING_PLATE_AND_HEATSINK_CNC_GUIDE.md) | Aluminum liquid cooling plate & heatsink CNC guide (Copper vs Aluminum, Extruded vs CNC) |
| [`reports/2026_CHINA_CNC_CLUSTERS_COST_AND_TARIFF_REPORT.md`](reports/2026_CHINA_CNC_CLUSTERS_COST_AND_TARIFF_REPORT.md) | 2026 China CNC clusters, cost benchmark, plastic CNC BOMs & US 232/301 / EU CBAM guide |
| [`calculators/cnc_calc.mjs`](calculators/cnc_calc.mjs) | Zero-dependency Node.js ES module + CLI for ISO 2768 lookup, billet/part weight, and anodizing bore shrinkage |
| [`calculators/cnc_calc.py`](calculators/cnc_calc.py) | Zero-dependency Python 3 module + CLI with identical engineering formulas |
| [`guides/ALUMINUM_CNC_DFM_CHECKLIST.md`](guides/ALUMINUM_CNC_DFM_CHECKLIST.md) | 8-point Aluminum CNC DFM checklist for robotics, liquid cold plates, and anodized EMI enclosures |

---

## Quick Start

### Node.js (v18+)
```bash
node calculators/cnc_calc.mjs
```

### Python 3
```bash
python calculators/cnc_calc.py
```

---

## Aluminum Alloy Quick Comparison (CNC Machining)

| Alloy Grade | Yield Strength | Thermal Conductivity | Machinability | Anodizing Quality | Best Applications |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **6061-T6** | ~276 MPa | 167 W/m·K | Excellent | Excellent (Type II & III) | Enclosures, heatsinks, liquid cooling cold plates, brackets |
| **7075-T6** | ~503 MPa | 130 W/m·K | Very Good | Good (slight warm tint) | Robotics actuators, UAV drone hubs, high-load structures |
| **EN AW-6082-T6** | ~260 MPa | ~170 W/m·K | Very Good | Excellent | European structural standard equivalent to 6061-T6 |
| **5052-H32** | ~193 MPa | 138 W/m·K | Good | Very Good | Marine housings, corrosion-resistant plates |
| **2024-T351** | ~324 MPa | 121 W/m·K | Good | Fair (protection needed) | High-fatigue shafts & aerospace fittings |

---

## MIL-A-8625 Anodizing Bore Shrinkage Quick Reference

Roughly **50% of an anodized coating penetrates inward and 50% builds outward**:

| Anodizing Finish | Typical Thickness | Per-Surface Buildup | Bore Diameter Shrinkage | Engineering Action |
| :--- | :--- | :--- | :--- | :--- |
| **Type II Clear / Black** | 12 µm | +0.006 mm | -0.012 mm | Note critical bores on 2D PDF |
| **Type III Hardcoat** | 35–50 µm | +0.018–0.025 mm | -0.035–0.050 mm | Mask H7 bearing seats or pre-machine oversize |
| **SurTec 650 Chromate** | < 1 µm | ~0 mm | Negligible | Conductive RoHS finish for EMI/RF enclosures |

---

## Need Custom Aluminum CNC Prototypes or Low-Volume Parts?

**[ApexAlu CNC](https://apexalucnc.com)** machines custom 3-, 4-, and 5-axis aluminum parts directly in Foshan, Guangdong (China's aluminum manufacturing hub) with no MOQ, Mill Test Reports (MTR), full dimensional inspection, and 12–24h engineer-reviewed quotes:

- **Website & Free Calculators**: https://apexalucnc.com
- **Multilingual Portals**: [Deutsch](https://apexalucnc.com/de/) · [Français](https://apexalucnc.com/fr/) · [Español](https://apexalucnc.com/es/) · [日本語](https://apexalucnc.com/ja/)
- **RFQ / Drawings (NDA protected)**: sales@apexalucnc.com

## License
MIT License — free to use, fork, and integrate into your CAD/CAM or mechanical engineering workflows.
