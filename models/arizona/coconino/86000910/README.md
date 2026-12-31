---
nrhp_ref: '86000910'
name: Campbell, H. E., House
state: arizona
county: coconino
city: Flagstaff
address: 215 Leroux
gers_id: 8953f6a0-c764-4602-ac32-217833f70add
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
lon: -111.64830886153847
lat: 35.200046353846155
eave_height_m: 4.6
total_height_m: 7.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/86000910.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/86000910.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/86000910
sculpt: sculpt.py
anchor:
  lon: -111.64830886153847
  lat: 35.200046353846155
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000e0000007ee200fa7de95bc09831056b9c994140e38dcc237fe95bc0390f27309d994140d7c8096e7fe95bc01525d7039c994140b3c178bc7fe95bc0e0c95d3a9c994140a758da4e80e95bc070a422049a9941404f4af7297de95bc0dc323be69799414090af4edf7ce95bc0115a6a189999414037da160a7de95bc0d5cbef349999414049a4c8b57ce95bc0583442e499994140ea11595a7ce95bc051fb08579b9941404f33ee177de95bc0873cddd49b994140ba4505f37ce95bc06eb257699c994140543541d47de95bc0aa262d019d9941407ee200fa7de95bc09831056b9c994140
  bbox:
  - -111.6484563
  - 35.1999481
  - -111.6482149
  - 35.2001095
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 86000910 — Campbell, H. E., House

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (judged), `rounds/stage-5.gltf` (= candidate, fix round).
Status held: awaiting independent re-judge after stage-5 fix; stage-3 judge mean 3.00 (see JUDGE.md).

## Evidence

Text+Photos not digitized; inventory form via NPS asset OCR: H.E. Campbell House 1890, Queen Anne/Neo-Colonial transitional double-ell house, 1 story (tall), 40x50 ft, hip roof asphalt shingles, box cornice, 1/1 double-hung wood windows (some infilled multi-light), central recessed wood entry, central entry porch. Mapillary 1401545944888906 by mapillary01730 (CC BY-SA) viewed: hip-roof house behind stone wall, brick chimney, porch. No dormer evidenced, none modelled.

## Match decision

Chosen GERS `8953f6a0-c764-4602-ac32-217833f70add` v2, score 36.9, dist 3.1 m,
area 233.4 m², margin 14.3 over next candidate, sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-111.64830886153847, 35.200046353846155), never the NRHP point (-111.64818292899997, 35.20004327800007).
Identity/held flags: awaiting independent judge; NPS text/photos not digitized, inventory OCR + Mapillary evidence; double-ell plan simplified

## Model / stages / palette / heights

1. Massing: footprint-rooted 12.2×12.5 m main block + ells centred
   (OU,OV)=(-1.0,1.0) in footprint frame, front (+v) azimuth 270°,
   roof form per evidence (cross-gable kept legible where documented).
2. Openings/features: bay rhythm, doors/windows on modelled walls only
   (never bbox), porches attached to modelled front wall.
3. Refinement: documented bands/brackets/chimneys/dormers/signage only;
   no unevidenced chimneys/dormers; lettering not modelled.

5. Fix round (az6-1, stage-5 = candidate): oversize 15x17m rectangle replaced by documented-scale main block 12.2x12.5m centred plus legible west and east ell wings (own hip roofs, box-cornice bands, regular panes) for double-ell plan; central porch retained attached, chimney lowered; no dormer (none evidenced). Dark-glass accent, regular panes, panelized walls/gable roofs vs painter shards, attached porches, no detached/black bands or unevidenced chimneys/dormers/signage. Regression vs stage-3: opening regularity/bay rhythm retained or regularised, silhouette features checked against evidence; render-checked stage-3 vs stage-5. Awaiting independent re-judge.

Heights eave 4.6 m / total 7.6 m from documented stories/form
and photo proportion. Wall/roof/accent palette and clapboard texture from
evidence materials (not generic tan). Gaps/inference flagged in held_reason;
unseen elevations follow documented rhythm.

## Judge reviews

# Judge — 86000910 (az6-1, separate critical judge, never sculptor)

Scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: double-ell plan simplified to an oversized 15x17 m rectangle plus ell (255 m2 main block vs documented 40x50 ft / 186 m2; footprint 233.4 m2 also too-big)
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 / inventory form + photos from cache-az6-1 (Mapillary crops where NPS not digitized, as noted), candidate.gltf render via pipeline/render_gltf_png.py. Renderer is tan/texture-blind; materials judged from sculpt.py palette/TEXTURE and README.

Critique: Inventory OCR + Mapillary: tall 1-story Queen Anne/Neo-Colonial transitional house, hip roof, central entry porch, brick chimney, no dormer. Porch, chimney, clapboard palette and correct absence of dormer are strengths, but massing is a generic hip block rather than a legible double-ell and openings are generic rhythm.

Regression/detail check: Windows regular, no invented dormer (explicitly correct per evidence); silhouette chimney present. Complexity not regressive, plan legibility is the gap.

## Re-judge after stage-5 fix (az6-1, separate critical judge, never sculptor/fixer)

Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: footprint 233.4 m2 remains too-big vs documented 40x50 ft (186 m2) and double-ell wings are generic hip-roofed ells rather than a verified plan; NPS evidence not digitized
footprintProblem: too-big

Order: massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each; pass mean>=3.5, none<3, footprint>=3).
Evidence: nomination Section 7 / inventory form + photos from cache-az6-1 (Mapillary crops where NPS not digitized, as noted), candidate.gltf and rounds/stage-3.gltf renders via pipeline/render_gltf_png.py. Renderer is texture-blind/painter-sharded; materials judged from sculpt.py palette/TEXTURE and README.

Critique: Oversize 15x17 m rectangle replaced by documented-scale 12.2x12.5 m main block plus west/east ell wings with own hip roofs and box-cornice bands, central porch retained, chimney lowered, no dormer (correct per evidence). Clapboard palette matches inventory OCR/Mapillary; plan legibility improved but footprint placement within oversize polygon unverified.

Regression/detail check: No regression vs stage-3: panes regular, explicitly no invented dormer, chimney silhouette present; ell complexity is documented plan form, not unevidenced ornament.
