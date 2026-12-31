---
nrhp_ref: '02000507'
name: Fairview Amusement Hall
state: utah
county: sanpete
city: Fairview
address: 75 S. State St.
gers_id: 6b9a5881-db07-44da-894d-cb97428268ae
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
  iteration continues
identity_held: false
lon: -111.43870128666667
lat: 39.62706745333333
eave_height_m: 7.6
total_height_m: 8.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/02000507.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/02000507.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/02000507
anchor:
  lon: -111.43870128666667
  lat: 39.62706745333333
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000010000000497fd4cb14dc5bc05ffe542646d04340aba22e081bdc5bc059f9653046d0434034411e0b1bdc5bc08b19e1ed41d0434090453fbf14dc5bc0fc5ef9e241d04340250516c014dc5bc01b08139040d0434080e3214212dc5bc0324ae18b40d04340b583b64112dc5bc0cd22145b41d0434033a8363811dc5bc0a3a3665941d04340802e75eb10dc5bc0a3a3665941d043406ef195e510dc5bc0a7f809b144d043407469b23511dc5bc0a7f809b144d043407469b23511dc5bc0360f160445d04340dfbd480d12dc5bc0608ec30545d04340ebde2f0b12dc5bc0db7525b847d04340b4bffdca14dc5bc0c33357bc47d04340497fd4cb14dc5bc05ffe542646d04340
  bbox:
  - -111.4391506
  - 39.6269698
  - -111.4385313
  - 39.6271892
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 2.8
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 2.0
  - 4.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.8, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: fffc8151-6e5d-4f01-9f21-8fcba989f479
  judge_agent: 5b4fd159-f070-470e-8ac8-f5df4538c472
  fix_agent: 1ec3401f-aab7-4829-b2bd-5cbb413c7e31
  rejudge_agent: 008b5a20-5423-41b9-94f1-a8524009c860
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 02000507 — Fairview Amusement Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge
(stage-4 will be the judge gate).

## Evidence

One-story brick amusement/dance hall c.1927, bow-truss roof hidden behind rectangular west parapet + stepped rear parapet; west facade three bays divided by brick pilasters, center bay narrower/taller with recessed double doors + transom, flanking bays two windows each with concrete false-window frames above, Greek-cross pilaster caps; N/S sides seven bays with six pilasters, factory sash windows, front pilasters rise as chimneys; rear blank with central corbelled chimney. Photos p.1 viewed (west facade).

## Match decision

Named 'Peterson Dance Hall', score 90, point-in-footprint, 886 m2, margin 67; accepted. Trace 53.1x24.3 m includes rear pavilions; hall modelled at documented open-hall scale inset, pavilions omitted.
Anchor = footprint ring vertex-mean (-111.43870128666667, 39.62706745333333),
never the NRHP point [-111.43907987199998, 39.62712707000003]. Footprint 885.5 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name Peterson Dance Hall. Duplicate-GERS check within tranche UT-14: chosen GERS
used by this model only (asserted in tranche result).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays/porches/towers per Section 7 and photos.
3. Materials/refinement: wall texture + baseColorFactor, dark-glass accent,
   trim bands, brackets/columns/chimneys as documented; lettering not modelled.

Heights: eave 7.6 m, total 8.6 m. Parapet eave 7.6 m, center bay 8.6 m from photo proportion vs hall length; bow roof below parapet.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. No Mapillary used (NPS/SHPO text/photos
sufficient or labelled inference where PDFs not digitized).

## Stage 5 fix round (UT-14 HELD)

Applied judge largest-discrepancy fixes: desaturated brick, proud pilasters with Greek-cross caps, concrete false-window frames on west, seven N/S bays, stepped rear (east) parapet, taller center bay, smaller chimneys; hall kept inset in trace. Regression pass: regular windows/bays kept, porches open (deck+columns+thin roof), flat roofs flat, no floating/overlapping additions intended; FOOTPRINTS unchanged. Identity/footprint held status unchanged where noted — cache does not prove identity. Rounds: `rounds/stage-5.gltf` = candidate.

## Judge reviews

# Judge — 02000507 (UT-14, independent, stage-4 gate)

Independent judge; did not sculpt this model. Rendered candidate.gltf with pipeline/render_gltf_png.py plus extra azimuths (az45/135/225/315 where rendered, otherwise az45/225 opposite pair covering west/north facades), palette checked from glTF materials, compared vs cache-ut14 nomination photos (where digitized) and Section 7 / README evidence. Candidate = rounds/stage-3.gltf (hash-verified).

Final scores: 3/3/2/4/3 = 3.00
Verdict: HELD
Largest discrepancy: West parapet identity is missing at model scale: brick pilasters, Greek-cross caps, concrete false-window frames and bow-truss/stepped rear parapet do not read; N/S sides show fewer than seven bays. 40x22 m model in 886 m2 trace incl. pavilions.
footprintProblem: too-big
Fix instructions: Model west three-bay pilaster facade explicitly with false-window frames/cross caps, seven side bays, stepped rear parapet; verify hall-only dimensions against Section 7 before filling trace.
Regression check: candidate is stage-3 unchanged; no massing/opening regression vs stage-2 evident — openings are regular bays in geometry (bowtie shards in painter renders are a centroid-sort artifact, not irregular window geometry); silhouette detail checked against photo/Section 7 as above. Identity-held: no.

## Re-judge (stage 5)

Independent re-judge; did not sculpt/judge/fix this model. Rendered rounds/stage-5.gltf at az35/az215 (z-buffer, palette from glTF materials), compared vs cache-ut14 photos (where digitized) and Section 7.

Re-judge scores: 3/3/2/4/2 = 2.80
Verdict: HELD
Largest discrepancy: 40.2x22.1 m model still fills trace including pavilions; west three-bay pilaster facade, concrete false-window frames and Greek-cross caps still do not read at the end wall, bow-truss roof is a flat slab, though seven side bays/pilasters and stepped rear parapet improved.
footprintProblem: too-big
Regression check: stage-5 vs stage-3 compared; openings/bays remain regular in geometry (no bowtie/irregular-window regression; painter artifacts in earlier renders are not geometry), silhouette details checked against photo/Section 7 as above; added complexity is evidence-based except where noted in largest discrepancy.
Justification: 40.2x22.1 m model still fills trace including pavilions; west three-bay pilaster facade, concrete false-window frames and Greek-cross caps still do not read at the end wall, bow-truss roof is a flat slab, though seven side bays/pilasters and stepped rear parapet improved. Pass bar mean >=3.5, no category <3, footprint >=3; identity-held models stay HELD unless identity is proven in cache, which it is not where noted.
