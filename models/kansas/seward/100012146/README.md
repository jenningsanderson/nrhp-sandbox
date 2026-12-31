---
nrhp_ref: '100012146'
name: J E George Building
state: kansas
county: seward
city: Liberal
address: 202 and 204 North Kansas Avenue
gers_id: a7b3fa91-b331-43df-8572-a3d88d1e0a83
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
  iteration continues; nomination not digitized; facade inference flagged
lon: -100.922641725
lat: 37.03983915
eave_height_m: 6.3
total_height_m: 6.9
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100012146.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100012146.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100012146
sculpt: sculpt.py
anchor:
  lon: -100.922641725
  lat: 37.03983915
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000078149d1b093b59c0f2930fe61b8542406fdd280d103b59c0b0a481c41b8542400aa2ee03103b59c0c5c5f6ff16854240de38ce12093b59c006b584211785424078149d1b093b59c0f2930fe61b854240
  bbox:
  - -100.9228547
  - 37.0397644
  - -100.9224288
  - 37.0399139
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 2.9
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 2.5
  - 2.0
  - 2.5
  - 4.5
  footprint_fit: 4.5
  held_reason: below judge pass bar (mean 2.9, verdict HELD); ships with quality noted,
    iteration continues; nomination not digitized; facade inference flagged
  sculptor_agent: 80b655de-7ee1-4fe1-b6f0-89ac61886bfc
  judge_agent: 070a3a21-6d33-4451-ae3c-0c96046edb16
  fix_agent: 76c236b9-0b45-455f-90d6-1c51a6a038bd
  rejudge_agent: eaa83a2a-5d5a-4113-9574-86edc5d6f978
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100012146 — J E George Building

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf`, `stage-5.gltf` (fix round, = candidate).
Status held: judged HELD; fix round stage-5 awaiting re-judge; unjudged stage-3 candidate. No judge scores claimed.

## Evidence

NPS Text/Photos PDFs not digitized (1965-byte placeholder PNG returned for both; listed 2025-08-21). Substitute evidence: Humanities Kansas / Seward Co. history - J.E. George dry-goods/gents furnishing store completed 1907 for $40,000 at 204 N Kansas Ave, later small hotel above; Kansas Supreme Court Bushart v. West (1974) - large department-store building on lots 11-12, partitioned into three storefront operations (butcher/grocery/dry goods) with alley doors on north side, fire 1936, also known as Wharton Building / Perrydice Events. Mapillary search 250 m: no panoramas. Facade bay count, brick color and cornice detail are INFERENCE for a 1907 two-story commercial block, flagged held.

## Match decision

Chosen GERS score 90.0 point-in-footprint, dist 0.0 m, area 608.8 m2, height 6.27 m, sources OSM+Microsoft ML; margin 62.5 over 2598.9 m2 neighbour north. Rectangle 37.8 m (E-W depth) x 16.5 m (N-S frontage on Kansas Ave) fits corner department store at Kansas Ave/Second St. Identity confident.
Chosen GERS `a7b3fa91-b331-43df-8572-a3d88d1e0a83` v2, score 90.0, dist 0.0 m,
area 608.8 m², sources OpenStreetMap, Microsoft ML Buildings.
Anchor = footprint ring vertex-mean (-100.922641725, 37.03983915), never the NRHP point
(-100.92264299999994, 37.039841000000024).

## Model / stages / palette / heights

Footprint-rooted 37.8x16.5 m block, u=east/v=north, east storefront facade at u=18.92, flat roof behind parapet. Stage1 massing; stage2 three storefront bays east (documented partition), eight upper windows east, north alley doors/windows; stage5 separated storefront doors, invented cornice/sign band removed. Eave 6.3 m = Overture height, total 6.9 with parapet. All facade detail inferred - see held_reason.

1. Massing: footprint-rooted block/roof per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys/signage/steps as documented; lettering not modelled.

Gaps/inference are flagged in held_reason and above; unseen elevations follow the
documented rhythm. Mapillary: checked only where NPS evidence was insufficient
(see Evidence); no Mapillary imagery used in this model.

## Fix round (stage 5)

Storefront doors separated from glazing in all three partitions (3.0 m window + 1.1 m door, clear gap, no overlap). Invented cornice and sign band removed; wall colour neutralised to unevidenced masonry tone. Facade rhythm/material remain flagged inference - nomination still not digitized and no Mapillary coverage, so this remains an honest placeholder pending evidence (Kansas SHPO copy / street imagery). Footprint fit unchanged.
Regression check vs stage-3: no complexity added without evidence; changes above only.

## Judge reviews

# Judge — 100012146 J E George Building (independent judge, did not sculpt)

Evidence viewed: cache-ks1-0 holds only 1965-byte placeholder PNGs for both NPS
Text and Photos PDFs (verified: PNG image data, not PDFs) — nomination not
digitized, no Mapillary coverage per README. Judged from the substitute history
summarised in README/sculpt.py (1907 dry-goods/department store, three
storefront partitions, north alley doors, Overture height 6.27 m), the
candidate.gltf render, and the footprint/match data. Wall colour in the render
is the renderer's default for the textured wall material; materials judged
from palette/texture code.
Category order: massing/roof, openings/bays, features, materials/color, footprint fit.

Scores: 3.0/2.0/2.0/2.0/4.5 = 2.70
Verdict: HELD
Largest discrepancy: the entire facade — eight upper windows, red-brick material, cornice and sign band — is invented with no nomination text, photo, or Mapillary evidence to judge it against
footprintProblem: none

## Critique

- Massing/roof (3.0): a two-story flat-roofed block behind a parapet at the
  Overture height (eave 6.3 m) is a plausible department-store massing and is
  honestly flagged as inference, but no evidence confirms the parapet form,
  roof, or even the story count of the present building.
- Openings/bays (2.0): the three storefront partitions are documented, but
  each modelled door (t+0.09, 1.1 m wide) overlaps its 3.6 m storefront window
  on the 16.5 m east facade, so doors and glazing intersect. The eight upper
  east windows, north/west window rows and the completely blank south (corner)
  facade are invented rhythm; only the north alley doors have a source.
- Features (2.0): cornice band, sign band (no lettering) and base band are
  generic commercial-block dressing with no documentary basis; nothing
  identifies this building specifically.
- Materials/color (2.0): red brick is a guess — no source in the dossier
  states the wall material or colour.
- Footprint fit (4.5): the strongest element. Point-in-footprint, score 90.0,
  37.8x16.5 m rectangle, 608.8 m2, large margin over neighbours; identity
  confident and the model exactly fills the outline. footprintProblem: none.

## Regression / detail check

Window regularity: upper windows are regular, but the ground floor has a real
overlap defect (door centred 1.5 m from a 3.6 m-wide storefront window centre).
Silhouette details: no signage lettering, chimneys, or dormers are modelled —
appropriate given no evidence, but the invented cornice/sign band is complexity
without evidence and should be labelled as such wherever scores are recorded.
This model cannot pass until the nomination is digitized or street-level
imagery is obtained; it ships as an honest placeholder, not a verified model.

Fix priority: obtain evidence (Kansas SHPO nomination copy or street imagery)
before any geometry fix; meanwhile separate the overlapping storefront
doors/windows.

## Re-judge after stage-5 fix (independent, did not sculpt/fix)

Final scores: 3/2.5/2/2.5/4.5 = 2.90
Verdict: HELD
Largest discrepancy: Entire facade rhythm/material remains invented inference: nomination not digitized and no Mapillary coverage, so there is no evidence to verify it against.
footprintProblem: none

Re-judge (independent, did not sculpt/fix): stage-5 render, placeholder NPS PDFs cache-ks1-0, substitute history in README. Storefront doors separated from glazing in all three documented partitions (no overlap), invented cornice/sign band removed, wall neutralised — honest placeholder improvements, but upper fenestration/material/story form unverified. Footprint/identity excellent. Regression/detail: windows regular, ground-floor overlap cured, no invented signage/chimneys/dormers; complexity reduced, not added.
