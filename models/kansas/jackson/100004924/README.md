---
nrhp_ref: '100004924'
name: Delia State Bank
state: kansas
county: jackson
city: Delia
address: 501 Washington Ave.
gers_id: 69c8441c-a639-44a2-81d6-d5516788e85e
overture_version: 4
status: held
held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
  iteration continues
lon: -95.96751545
lat: 39.241045400000004
eave_height_m: 4.6
total_height_m: 5.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100004924.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100004924.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100004924
  khri_nomination: https://khri.kansasgis.org/photos_docs/085-176_9.pdf
sculpt: sculpt.py
anchor:
  lon: -95.96751545
  lat: 39.241045400000004
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000b0726891edfd57c05b8af557d99e4340f39e14f7e9fd57c0ea44dd62d99e4340479d6ffae9fd57c0904fc8cedb9e43400371c394edfd57c00195e0c3db9e4340b0726891edfd57c05b8af557d99e4340
  bbox:
  - -95.9676258
  - 39.2410078
  - -95.9674051
  - 39.241083
publishable: false
footprint_problem: too-big
quality:
  verdict: HELD
  score: 3.2
  scores_massing_openings_features_materials_footprint:
  - 3.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.2, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100004924 — Delia State Bank

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (= candidate, stage-4 judge gate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

ca.1920 one-part commercial block, 22x60ft, east main facade two bays: recessed door (south bay) with leaded transom, two large fixed storefront windows with leaded gridded upper third (north bay); tri-colored red brick east/south with white glazed brick bulkhead/beltcourse/signband; south elevation four 1/1 double-hung wood windows + wood door with transom + two small basement windows west end; north structural clay tile blank; west CMU/vertical boards; hipped asphalt roof (2011, altered), 12ft ceilings. KHRI nomination text+Photos 1-4 viewed (NPS pdfhost not digitized).
KHRI nomination (085-176) Section 7 + Photos 1-4 viewed; NPS pdfhost Text/Photos returned placeholder (not digitized), KHRI PDF cached as substitute. Mapillary not used.

## Match decision

Chosen GERS `69c8441c-a639-44a2-81d6-d5516788e85e` v4, score 90.0, dist 0.0 m,
area 155.9 m², sources ['Microsoft ML Buildings']. score 90.0 point-in-footprint, margin 56.1 over 171.8m2 neighbour north; 18.9x8.2m vs documented 18.3x6.7m (footprint ~1.5m wide N-S, flagged).
Anchor = footprint ring vertex-mean (-95.96751545, 39.241045400000004), never the NRHP point [-95.96754799999997, 39.24104200000005].

## Model / stages / palette / heights

1 massing 18.9x8.2m hipped block; 2 east two-bay storefront, south 4 windows+door; 3 white glazed beltcourse/signband/bulkhead, two chimneys. Heights eave 4.6/total 5.4m from 12ft ceilings, photo proportion and Overture height 5.38m. North blank per text.
Gaps/inference flagged in held_reason and above; unseen elevations follow documented rhythm.

5. Stage-5 fix (judge HELD 3/3/2/3/2=2.6): both invented chimneys removed; hip lowered to near-flat (total 5.4->5.0m); storefront split into two fixed windows with leaded gridded upper third; south basement lights added; invented west windows replaced by CMU/board strips, north clay-tile wall overlay, outlined signband rectangles. Footprint still ~1.5m too wide N-S (too-big, unchanged). Regression check vs stage-3: no complexity added without evidence; window regularity preserved. Verified no-arg run writes candidate.gltf = rounds/stage-5.gltf; render viewed.

## Judge reviews

# Independent judge — 100004924

Scores: 3/3/2/3/2 = 2.6
Verdict: HELD
Largest discrepancy: two invented chimneys (absent in Photos 3-8) and a too-steep/too-tall hipped roof over a footprint 1.5m wider N-S than the documented 22ft width
footprintProblem: too-big

Evidence: KHRI Section 7 + Photos 3-8 (cache-ks2-7 delia-23..26) vs candidate render.
Massing/roof 3: one-part commercial block, east facade/south elevation, low hip in kind, but model roof rise and 8.2m depth make it read taller/deeper than the near-flat hip in photos; west CMU/board elevation not distinguished.
Openings/bays 3: east recessed door+transom and large storefront, south four 1/1 windows + door, north blank - counts right; storefront is one 3.4m pane not two fixed windows with leaded gridded upper third, south basement lights omitted and west windows invented. Regular rhythm otherwise.
Features 2: white glazed beltcourse/signband/bulkhead present as slabs (photos show outlined signband rectangles), but two chimneys are inferred and contradicted by photos; no signage lettering modelled.
Materials/color 3: tri-coloured red brick + white glazed accents in palette; north clay tile / west CMU-board contrast missing in render.
Footprint fit 2: score90 point-in-footprint but 18.9x8.2m/155.9m2 vs documented 60x22ft, ~1.5m too wide N-S.
Regression/detail: chimney silhouette invention is a complexity-without-evidence regression; window regularity itself is fine.

## Independent re-judge (stage-5)
Final scores: 3.5/3.5/3.5/3.5/2 = 3.2
Verdict: HELD
Largest discrepancy: Footprint remains ~1.5 m too wide N-S (18.9x8.2 m vs documented 60x22 ft) despite score-90 point-in match; geometry fixes cannot cure footprint fit.
footprintProblem: too-big
Critique: Both invented chimneys removed, hip lowered to near-flat, storefront split into two fixed windows with leaded gridded upper third, south basement lights added, west CMU/board and north clay-tile distinguished, outlined signband rectangles present. East recessed door/transom and south four-window rhythm regular. Regression/detail: no complexity without evidence, no signage lettering/dormers invented, silhouette now matches photos. Candidate == rounds/stage-5.gltf verified.
