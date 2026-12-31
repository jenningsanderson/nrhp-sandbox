---
nrhp_ref: '99000253'
name: Idaho National Guard Armory
state: idaho
county: ada
city: Boise
address: 801 Reserve St.
gers_id: 96f6a38a-c5e9-4000-88a5-e4ec0c3f3b34
overture_version: 2
status: held
held_reason: held pending review
lon: -116.1846731
lat: 43.614042966666666
eave_height_m: 8.6
total_height_m: 11.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/99000253.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/99000253.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/99000253
sculpt: sculpt.py
anchor:
  lon: -116.1846731
  lat: 43.614042966666666
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000007000000eab12d03ce0b5dc072a59e05a1ce45408be07f2bd90b5dc072778ce1a0ce454085ad7e11d90b5dc0225a86938fce45401a1fc1e8cd0b5dc0228898b78fce45407f5afbf1cd0b5dc0307f85cc95ce454097b3d2ffcd0b5dc0de05a5c39ece4540eab12d03ce0b5dc072a59e05a1ce4540
  bbox:
  - -116.18513
  - 43.6137566
  - -116.1844427
  - 43.614289
publishable: false
footprint_problem: none
quality:
  verdict: null
  score: null
  scores_massing_openings_features_materials_footprint: null
  footprint_fit: null
  held_reason: held pending review
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 99000253 — Idaho National Guard Armory

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf` (massing), `stage-2.gltf` (openings),
`stage-3.gltf` (materials/details, = candidate byte-identical, hash-verified).
Status held: awaiting independent judge. No judge scores claimed.

## Evidence (Section 7 read; Photos PDF viewed)

Large rectangular form-poured concrete armory in three sections: two-story front (north, 17 bays, pilasters, stepped bands with art-deco zig-zag, central entry), central drill hall under a high arch on metal trusses, one-story rear stable/garage section with small guard house at east end; east/west sides identical (5-bay front, 7-bay arched section with central garage doors and five narrow windows above, 6-bay rear); flat roll-asphalt roofs front/rear. Photos: north front, arched side, entry and zig-zag detail.
Quoted: "three distinct sections: front (containing office space), center (containing the drill hall), and rear" / "roof is flat on both the front and rear of the building and has a high arch in the central section" / "main elevation ... is two stories in height and is 17 bays across" / "east and west side elevations are identical" with central garage doors and five narrow openings above.

## Match decision

Point-in named Reserve Street Armory outline, near-rectangle 55x59 m converging with three-section plan. Distant outlines rejected.
Chosen GERS 96f6a38a-c5e9-4000-88a5-e4ec0c3f3b34 v2 score 115.0 dist 0.0 m, area 3204 m2.
Anchor = footprint ring vertex-mean (-116.1846731, 43.614042966666666), never the NRHP point [-116.18478398899998, 43.61397981600004].
footprintProblem: none

## Model / stages / palette / heights

1. Massing: footprint-rooted blocks/roofs per nomination (frame u at 0 deg from east);
   documented size inset with demoted 0.35 m plinth where the outline overstates it.
2. Openings/features: documented bay rhythm, doors and windows (plain flat sash,
   dark glazing accent [0.10, 0.14, 0.18], pale frames, proud of the wall; no X/star mullions).
3. Refinement: bands/cornices, chimneys, porch/steps, dormers as documented;
   lettering not modelled. Two-tone split kept where documented materials change.

Heights eave 8.6 m / total 11.0 m. Front eave/parapet 8.6-9.1 m, arch crown/total 11.0 m, from bay rhythm and photo proportion; no documented height.
Wall [0.72, 0.68, 0.6, 1], roof [0.45, 0.44, 0.42, 1], accent [0.10, 0.14, 0.18, 1], texture ashlar;
wall baseColorFactor left white/absent so the texture carries the colour.
Gaps: Section depths split evenly within the outline (front/drill/rear); no documented heights, arch crown from photo proportion. WPA plaque lettering not modelled. Extant as named Reserve Street Armory footprint. Mapillary not used.

## Judge reviews

# Judge — 99000253 Idaho National Guard Armory (stage-3)
Scores: M4/O4/F3.5/Mat3.5/FP4.5 = 3.90
Verdict: PASS
Largest discrepancy: Art-deco detail is token at building scale: pilasters and zig-zag stepped bands barely read on the 17-bay front, entry surround is minimal, and ashlar texture makes form-poured concrete read as masonry block; arch roof overshoots the end walls slightly.
footprintProblem: none
Evidence
- Candidate byte-identical to rounds/stage-3.gltf (sha256 5204e8bf0152, 25,064 tris, 3.6 MB); rendered efficiently with a compiled z-buffered texture-aware rasterizer — front/back/left/right/plan/iso all viewed, no caveat needed.
- NPS Section 7 + Photos: three sections (two-story north front 17 bays, central drill hall under high arch, one-story rear stable/garage with guard house at east end), flat roofs front/rear, identical east/west sides (5-bay front, 7-bay arched section with central garage doors + five narrow windows above, 6-bay rear). Render section split eyeballed in plan/side: front ~15 m / arch ~24 m / rear ~19.5 m of 58.5 m — proportional to the 5/7/6 bay counts, not the even split the README claims; arch crown 11.0 m over 8.6 m front parapet matches photo proportion.
- Openings: 17 upper + 17 lower front bays with centre/periodic doors and flanking fixed windows, side garage doors with five narrow windows above, rear garage doors/windows and guard-house block all present; no blank walls, no invented grids.
- Match: point-in named Reserve Street Armory outline, near-rectangle 55x59 m fills footprint with no plinth; rendered tan-grey concrete and dark roll-asphalt roofs plausible. No cap applies.
