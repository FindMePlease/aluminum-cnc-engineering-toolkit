#!/usr/bin/env node
/**
 * Aluminum CNC Engineering Toolkit (Node.js ESM)
 * Maintained by ApexAlu CNC — https://apexalucnc.com
 */
import fs from 'node:fs';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const isoData = JSON.parse(fs.readFileSync(path.join(__dirname, '../data/iso-2768-tolerances.json'), 'utf8'));
const alloyData = JSON.parse(fs.readFileSync(path.join(__dirname, '../data/aluminum-alloys-cnc.json'), 'utf8'));

export function lookupIso2768(nominalMm, linearClass = 'm', geoClass = 'K') {
  const lin = isoData.linear_iso_2768_1.find(r => nominalMm <= r.max) || isoData.linear_iso_2768_1.at(-1);
  const flat = isoData.flatness_straightness_iso_2768_2.find(r => nominalMm <= r.max) || isoData.flatness_straightness_iso_2768_2.at(-1);
  const perp = isoData.perpendicularity_iso_2768_2.find(r => nominalMm <= r.max) || isoData.perpendicularity_iso_2768_2.at(-1);
  const tol = lin[linearClass];
  return {
    standard: `ISO 2768-${linearClass}${geoClass}`,
    nominalMm,
    linearToleranceMm: tol,
    minAllowedMm: tol === null ? null : Number((nominalMm - tol).toFixed(3)),
    maxAllowedMm: tol === null ? null : Number((nominalMm + tol).toFixed(3)),
    flatnessStraightnessMm: flat[geoClass],
    perpendicularityMm: perp[geoClass]
  };
}

export function calcAnodizingBoreAllowance(targetBoreMm, coatingThicknessUm = 35) {
  const perSurfaceBuildupMm = (coatingThicknessUm * 0.5) / 1000;
  const diameterShrinkageMm = perSurfaceBuildupMm * 2;
  return {
    targetBoreMm,
    coatingThicknessUm,
    perSurfaceBuildupMm: Number(perSurfaceBuildupMm.toFixed(4)),
    diameterShrinkageMm: Number(diameterShrinkageMm.toFixed(4)),
    recommendedPreAnodizeBoreMm: Number((targetBoreMm + diameterShrinkageMm).toFixed(4))
  };
}

export function calcAluminumWeight(grade, lengthMm, widthMm, heightMm, removalPct = 55, qty = 1) {
  const alloy = alloyData.alloys.find(a => a.grade.toLowerCase().includes(grade.toLowerCase())) || alloyData.alloys[0];
  const volumeCm3 = (lengthMm * widthMm * heightMm) / 1000;
  const billetKg = (volumeCm3 * alloy.density_g_cm3) / 1000;
  const finishedKg = billetKg * (1 - removalPct / 100);
  return {
    grade: alloy.grade,
    density_g_cm3: alloy.density_g_cm3,
    billetKg: Number(billetKg.toFixed(3)),
    finishedPartKg: Number(finishedKg.toFixed(3)),
    batchNetKg: Number((finishedKg * qty).toFixed(3))
  };
}

if (process.argv[1] && path.resolve(process.argv[1]) === path.resolve(fileURLToPath(import.meta.url))) {
  console.log('=== Sample ISO 2768-mK Lookup (45 mm) ===');
  console.log(lookupIso2768(45, 'm', 'K'));
  console.log('\n=== Sample Type III Hardcoat Anodizing Bore Allowance (20.00 mm bore, 40 µm) ===');
  console.log(calcAnodizingBoreAllowance(20.0, 40));
  console.log('\n=== Sample 6061-T6 Weight (120x80x25 mm, 55% removed, 20 pcs) ===');
  console.log(calcAluminumWeight('6061-T6', 120, 80, 25, 55, 20));
}
