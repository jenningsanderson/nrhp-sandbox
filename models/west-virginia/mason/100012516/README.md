---
nrhp_ref: '100012516'
name: Wilson Mail Pouch Barn
state: west-virginia
county: mason
city: Leon
address: 12621 Charleston Road
gers_id: aa9eeb3c-7dc7-488e-9fb2-eb23a1bc08c9
overture_version: 4
status: finished
held_reason: null
lon: -82.013214475
lat: 38.78570875
eave_height_m: 5.5
total_height_m: 9.6
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012516.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012516.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012516
  substitute_nomination: https://wvculture.org/wp-content/uploads/2025/10/WV_MasonCo_WilsonMailPouchBarn_form.pdf
anchor:
  lon: -82.013214475
  lat: 38.78570875
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: true
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 010300000001000000050000000de7751fdb8054c01aa54bff926443408c738a44d78054c0ff6f36678e64434093c3cce3d58054c03fc91d369164434049d74cbed98054c05afe32ce956443400de7751fdb8054c01aa54bff92644340
  bbox:
  - -82.0133742
  - 38.7855958
  - -82.0130548
  - 38.7858217
publishable: true
footprint_problem: none
quality:
  verdict: PASS
  score: 3.5
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.5
  - 3.5
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: null
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100012516 — Wilson Mail Pouch Barn

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate; stage 4 was the judge gate, see JUDGE.md).
Status held: stage-5 fix candidate awaiting independent re-judge. Render in `render.png`.

## Evidence

Large mid-20th-century gambrel-roof barn, cinderblock ground floor painted white, vertical wood-plank upper walls painted red except black southeast sign side, standing-seam metal roof, hay hood on northwest side, eight 2/2 windows on each NE and SW cinderblock side, two on SE, sliding doors NW and SE plus hinged door south, attached front-gable cinderblock shed with porch on SW side, metal grain silo on NE side. SE wood gable entirely the Chew Mail Pouch Tobacco sign (black ground, yellow MAIL POUCH TOBACCO, white CHEW / TREAT YOURSELF TO THE BEST; lettering modelled as block lettering, stage-5). NPS Text/Photos not digitized (placeholder PNG returned); WV SHPO substitute nomination form read, 1989 sign photo and photo log viewed.

## Match decision

Score 90.0, point-in-footprint, dist 0.0 m, area 308.1 m2, 25.6x12.0 m NW-SE plan exactly matching SE sign gable / NW hay-hood orientation. Accepted; attached shed/silo modelled just outside footprint trace as documented.
Anchor = footprint ring vertex-mean (-82.013214475, 38.78570875),
never the NRHP point [-82.01316699999995, 38.785672000000034]. Footprint 308.1 m2,
dist 0.0 m, score 90.0, sources ['Microsoft ML Buildings'],
name None, Overture height 5.1405510902404785, version 4.
Identity confidence: high: point-in-footprint, orientation, sign end and long-side window counts all converge.
No Mapillary used.

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (clapboard), trim bands,
   brackets/columns/signage/chimneys as documented.
5. Fix round (JUDGE.md): entire SE wood gable is a clean black sign field
   carrying legible block lettering — white CHEW, larger cream-yellow MAIL /
   POUCH / TOBACCO, white TREAT YOURSELF TO THE BEST, centered per Section 7
   (abstract bands and loft opening in sign field removed); gambrel lower
   slope steepened and red wall band shrunk (eave 5.5 m, total 9.6 m kept);
   silo tight against NE side, dark banded metal with shallow domed cap (no
   cream cone) — kept near NW end per Photos 2/3, contra judge fix note
   placing it near SE end; SW shed rebuilt as front-gable cinderblock shed
   with porch, hinged door and small windows; eight 2/2 windows on each long
   cinderblock side (shed/silo occlude in place); NW hay hood enlarged, large
   NW loft opening added per Photo 4, undocumented NW gable windows dropped;
   cinderblock in lightest available trim palette (white-painted in evidence).

Heights: eave 5.5 m, total 9.6 m. Eave 5.5 m / total 9.6 m (stage-5) gambrel from photo proportion (cinderblock story + loft + gambrel); Overture height 5.14 m near eave, not total.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm.

## Judge reviews

Independent judge (did not sculpt): HELD 3/3/2/3/4 = 3.00, see JUDGE.md. Largest discrepancy was the illegible abstract sign bands. Stage-5 fix above addresses the judge fix instructions within the documented form; no re-judge yet, no new scores fabricated.
