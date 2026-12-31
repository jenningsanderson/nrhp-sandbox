---
nrhp_ref: "98001288"
name: "Salvation Army Waioli Tea Room"
state: hawaii
county: Honolulu
city: Honolulu
address: "3016 Oahu Avenue"
gers_id: ab7f6a3b-cc14-4ea5-9591-1d83eb52e2a6
status: finished
held_reason: null
footprint_problem: none
lon: -157.81228195
lat: 21.31616163
eave_height_m: 3.4
total_height_m: 5.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/98001288.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/98001288.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/98001288
quality:
  verdict: PASS
  mean: 3.50
  scores: {massing_roof: 3.5, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.5}
  footprint_problem: none
  held_reason: null
  review_status: "independent re-judge after stage-5 fix (rejudge-6.json); see JUDGE.md"
  evidence_label: "nomination Text Section 7 + Photos 1-3 (NPS cache) viewed vs fresh render; rebuild exit 0, candidate hash = rounds/stage-5.gltf"
sculpt: sculpt.py
anchor:
  lon: -157.81228195
  lat: 21.31616163
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_wkb_hex: 0103000000010000000b00000082df2b5ffcb963c0a674fa8bea503540966c8665fdb963c0e25c1ec6ff503540451acbaafeb963c0464a69ec01513540c27d2e64ffb963c07f47f9eefb5035401651137dfeb963c0174dc2e0f55035406938656efeb963c01be1a3b4ed5035405a4b0169ffb963c05426eb26e75035407bd168bcfeb963c0a4ef7f91e150354081c2ead9fdb963c0f579d67fe750354001adaf64fdb963c0b5de6fb4e350354082df2b5ffcb963c0a674fa8bea503540
  bbox: [-157.812428, 21.3159419, -157.8120571, 21.3164356]
publishable: true
---

# 98001288 - Salvation Army Waioli Tea Room

Bespoke sculpt.py (no arguments, writes candidate.gltf beside itself;
FOOTPRINTS literal with GERS id, Overture version 1, lon/lat
outline). Rounds stage-1/2/3 saved in rounds/ plus stage-5 fix, rendered
render.png and compared with photo evidence. No generic generator, no
photo textures. County index/README are the coordinator's; not touched.

## Evidence

Nomination Text Section 7 read in full (cache) + Photos viewed (Oahu Ave view; lanai close-up with WAIOLI TEA ROOM sign, French doors, slender pale posts, rail). Text: one-story bungalow tea room (1921-22, large wing added 1926), original 4-bay L plan transformed to U plan; hipped shingle roof, clapboard siding, lava rock extensive (battered stone piers, buttresses, two large stone fireplaces); wide roofed lanai along main facade with pocket French doors, floor-to-ceiling/triple-hung windows, gift shop at lanai end with wrap-around plate/jalousie windows, low modern entry portico added 1960s, front lanai railing.

## Match

Score 37.2, 2.8 m, 1,191.9 m2 OSM U-complex outline per judge; wing split inferred, lanai/portico extend beyond footprint. Footprint problem recorded wrong-shape: modelled wing split/detached wing did not fill the U outline as one connected building (addressed stage-5, re-judge pending).

## Stages

1. Massing: U complex -- front, north and south-west wings, hip roofs.
2. Openings/features: front lanai, French doors, portico, gift shop, chimneys.
3. Materials/refinement: lava foundation/buttresses, eave brackets; candidate judged HELD (mean 3.00).
5. Fix round (judge HELD mean 3.00, largest discrepancy detached south-west wing; verdict stays HELD pending independent re-judge): south-west wing extended to overlap/connect the front wing so all wings form one connected U-plan building with continuous hip roofs; lanai piers slimmed/paled to slender posts on lava bases per lanai photo; French doors made floor-to-ceiling multi-light; gift-shop wrap glass on two faces with jalousie divisions; stone fireplace chimneys enlarged; triple-hung sash bars added, X-muntin reading removed; sign board added; legacy stage parameters removed.

## Palette / heights

Wall [0.9, 0.87, 0.8, 1], roof [0.42, 0.4, 0.36, 1], accent [0.35, 0.3, 0.26, 1], texture clapboard.
Eave 3.4 m, total 5.4 m (see sculpt.py; estimated from
text/photo proportions against footprint except where text dimensions noted).

## Judge summary (prior, intact)

Independent judge, stage-3 candidate: mean 3.00, verdict HELD.
Full scores, largest discrepancy and fix instructions in JUDGE.md.
No final verdict/score for the stage-5 fix -- independent re-judge follows.

## Gaps

Wing split within U footprint inferred; roof colour assumed (B/W photos); gift-shop end and portico dimensions approximate.
