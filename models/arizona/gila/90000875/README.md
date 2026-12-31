---
nrhp_ref: '90000875'
name: Globe Mine Rescue Station
state: arizona
county: gila
city: Globe
address: 1330 N. Broad St.
gers_id: 05bc5dcc-e6c1-43bb-bb09-f87256780cf6
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues; identity reassigned museum footprint over shed nearest
lon: -110.79536911
lat: 33.40965594
eave_height_m: 4.2
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/90000875.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/90000875.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/90000875
sculpt: sculpt.py
anchor:
  lon: -110.79536911
  lat: 33.40965594
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000c000000781673c6e6b25bc03733fad170b4404095f837c3e8b25bc0a10b8fa273b44040ff04172beab25bc05badb8dd70b44040d62ce11ae9b25bc0802daf5c6fb44040ca501553e9b25bc0c164f4ed6eb440402b099ae0e5b25bc07c540d0c6ab44040a919adfee3b25bc009bbcdc06db4404007d4f60ae6b25bc0fc485ba670b44040310bed9ce6b25bc0265877876fb44040d74cbed9e6b25bc0086ddedd6fb440407e8e8f16e7b25bc0ea81453470b44040781673c6e6b25bc03733fad170b44040
  bbox:
  - -110.7955425
  - 33.4094863
  - -110.7951657
  - 33.4097789
publishable: false
footprint_problem: merged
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
    iteration continues; identity reassigned museum footprint over shed nearest
  sculptor_agent: bd86b984-7925-448f-acd4-6307c451df4f
  judge_agent: e324324a-a598-434a-af2a-85ab17254fb1
  fix_agent: 96663fce-a392-4e88-b8de-0dc9732a97be
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 90000875 — Globe Mine Rescue Station

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate).
Status held: stage-5 fix applied after HELD verdict; awaiting independent re-judge.

## Evidence

1922 one-story Mission Revival brick/stucco (white) rescue station, hipped mission-tile roof, administration wing formal entry porch with three round arches front + arch/narrow openings side, gablet dormer centered on porch, garage wing two folding-door bays under side hip, double-hung windows, tile awning side entry. Photos viewed.

## Match decision

Chosen GERS `05bc5dcc-e6c1-43bb-bb09-f87256780cf6` v2, score 28.1, dist 11.9 m,
area 484.0 m², name Gila County Historical Museum, sources ['OpenStreetMap', 'Microsoft ML Buildings'].
Rejected 18.6m2 shed nearest; Gila County Historical Museum footprint 11.9m area 484.0m2 is station complex incl additions.
Anchor = footprint ring vertex-mean (-110.79536911, 33.40965594), never the NRHP point [-110.79503878199995, 33.40958203800005].
Identity flag: identity_held: name/use + size reassignment, additions included.

## Model / stages / palette / heights

1. Massing: footprint-rooted 33.5×16.4 m block on footprint axes (u at 139.9°, front at +v), hip roof.
2. Openings/features: 1 floor(s), 5 front bays, 4 side bays, arch openings per Section 7/photos.
3. Refinement: arcade, dormer1, steps as documented; lettering not modelled.

Heights eave 4.2 m / total 6.0 m from nomination form and photo proportion.
Palette wall [0.9, 0.87, 0.8, 1], roof [0.65, 0.38, 0.28, 1], texture stucco. Gaps/inference flagged above;
unseen elevations follow documented rhythm. Mapillary not used.

## Stage-5 fix

Administration wing (three-arch porch, gablet dormer centred on porch) differentiated from garage wing (two folding-door bays under its own side hip); blocks stepped inside merged footprint, arcade deepened with piers, tile awning at side entry. Regression: arched openings confined to porch, double-hung windows elsewhere.
Saved `rounds/stage-5.gltf` (= candidate.gltf); no-arg run verified. JUDGE.md untouched, awaiting re-judge.

## Judge reviews

# Judge — 90000875 Globe Mine Rescue Station

Independent judge (did not sculpt), tranche az1-2 Gila. Evidence: cached nomination Text/Photos in cache-az1-2 (Section 7/photos where digitized; text-only/not-digitized labelled in critique), README/sculpt.py, and render of candidate.gltf via pipeline/render_gltf_png.py compared with first nomination photo. Scores are massing/roof, openings/bays, features, materials/color, footprint fit (0-5 each); pass bar mean>=3.5, none<3, footprint>=3.

Scores: 3/3/2/4/2 = 2.80
Verdict: HELD
Largest discrepancy: Single hipped block over merged/additions footprint does not differentiate administration wing three-arch porch from garage wing folding doors; arcade is a small slab on columns and gablet dormer is misplaced/weak.
footprintProblem: merged

## Critique
- Massing/roof 3/5, openings/bays 3/5, features 2/5, materials/color 4/5, footprint fit 2/5.
- Single hipped block over merged/additions footprint does not differentiate administration wing three-arch porch from garage wing folding doors; arcade is a small slab on columns and gablet dormer is misplaced/weak.

## Regression / detail check
White stucco and mission-tile hip palette good; arched openings regular. Garage-door panel generic; dormer detail not centered on porch as documented. Window regularity, silhouette details (cross/tower/dormer/chimney/signage as applicable) checked against nomination text/photos; complexity without evidence counted against features/openings above.

## Re-judge (stage-5, independent)
Evidence: BRIEF.md, prior JUDGE.md, README stage-5 fix, cache-az1-2 nomination text/photos (not-digitized/text-only where noted above), and renders of rounds/stage-3.gltf vs rounds/stage-5.gltf (candidate.gltf identical to stage-5) via pipeline/render_gltf_png.py. Scores are massing/roof, openings/bays, features, materials/color, footprint fit; pass bar mean>=3.5, none<3, footprint>=3.
Final scores: 3/3/3/4/2 = 3.00
Verdict: HELD
Largest discrepancy: Administration and garage wings are differentiated, but the three-arch porch/gablet dormer and garage folding doors remain weakly legible over the merged/additions footprint.
footprintProblem: merged
Regression: single hipped block removed; arched openings confined to porch, double-hung windows elsewhere, tile awning retained.
