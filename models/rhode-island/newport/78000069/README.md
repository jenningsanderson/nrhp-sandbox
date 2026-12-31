---
nrhp_ref: '78000069'
name: Paradise School
state: rhode-island
county: Newport
city: Middletown
address: Paradise and Prospect Aves.
gers_id: 3f55fa3f-e8ac-4f71-b314-674067d6dcb4
overture_version: 2
status: finished
lon: -71.2684905
lat: 41.5016179
eave_height_m: 3.7
total_height_m: 6.3
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000069.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000069.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000069
sculpt: sculpt.py
anchor:
  lon: -71.2684905
  lat: 41.5016179
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000005000000d5647c4e30d151c050b637ae35c04440b89388f02fd151c07550d37833c04440ddff11972dd151c0b020cd5834c04440fad005f52dd151c08b86318e36c04440d5647c4e30d151c050b637ae35c04440
  bbox:
  - -71.2685734
  - 41.5015708
  - -71.2684076
  - 41.5016649
publishable: true
held_reason: null
footprint_problem: none
quality:
  verdict: PASS
  score: 4.0
  scores_massing_openings_features_materials_footprint:
  - 4.0
  - 4.0
  - 4.0
  - 3.5
  - 4.5
  footprint_fit: 4.5
  held_reason: null
  sculptor_agent: bb6ce746-164c-435f-ad13-09af9a90c3cd
  judge_agent: 537bd097-ff0d-4c95-9a9f-4c2443c757eb
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000069 — Paradise School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1.gltf` (massing), `stage-2.gltf` (identity/openings),
`stage-3.gltf` (materials/refinement candidate; no stage-4, judge gate).
Stage-3 = candidate, verified by rerun exit 0, sha256[:16] 624188b52b0d8eed.
Rendered with `pipeline/render_gltf_png.py` and compared with nomination photos.
**Sculptor only — awaiting independent judge; no score claimed.**

## Evidence (nomination Section 7 read; photos viewed)

- 1875 one-storey diminutive about 28 by 40 feet gable-roofed balloon-frame clapboard school on rubble-stone basement; ridge east-west, small inside chimney at western end, east gable-end entrance front, three symmetrically-spaced windows each longer side, western end no openings; sawn console brackets under overhang, window hoods on stick brackets, 6/6 side sash, paired 4/4 eastern windows, two doorways flanking joined window pair with peak-roofed hoods and transom tympana, wide stoop/steps, small oculus in east gable; belfry blown off 1954 (not modelled). Photo1 from southeast confirms white clapboard, dark roof, stone basement, twin doors.

## Match decision

Chosen 3f55fa3f v2 score115.0 point-in-footprint name-sim 1.00 Paradise School area93.4m2; documented 28x40ft=104m2 plan inset in footprint. Confident.
Chosen GERS 3f55fa3f-e8ac-4f71-b314-674067d6dcb4 (Overture version 2).
Anchor = footprint ring vertex-mean (-71.26849050, 41.50161785), never the NRHP point.

## Model / stages / heights

1. Massing from the Overture footprint plan/orientation and documented form.
2. Openings/features from Section 7 + photos (see evidence).
3. Materials/refinement: explicit baseColorFactor palette in `sculpt.py`,
   panelized walls (1.1 m), openings proud; Eave 3.7m/ridge 6.3m from one-storey 28x40ft text+photo; Overture h3.92 is eave-scale only.
Gaps/inference: unseen elevations follow documented rhythm; fine ornament is
bands/blocks; jerkinhead/gambrel/mansard curvature approximated with steep
gable planes where applicable. Held, publishable false, awaiting independent judge.

## Judge reviews

# JUDGE — 78000069 Paradise School (Newport N8, independent judge, stage-3 gate)

Final scores: M/O/F/Mat/FP = 4/4/4/3.5/4.5 = 4.00
Verdict: PASS
Largest discrepancy: Stone basement rendered as pale trim band; side window hoods read as flat slabs, not bracketed hoods
footprintProblem: none

Pass bar: mean >= 3.5, no category < 3, footprint >= 3. Method: candidate sha256 verified equal to rounds/stage-3.gltf (624188b5…); README + nomination Section 7/photos (cache-newport-8) read; own facade/iso z-buffer renders (cache-newport-8/judge-renders.png) vs nomination photos. Judge did not sculpt this.

Identity: confident — point-in-footprint, name-similarity 1.00, score 115; no neighbour/successor issue.
Massing/openings/features: one-storey 12.2x8.0 m inset close to documented 28x40 ft inside 93.4 m2 footprint; east gable front twin doors flanking paired windows, oculus, peak door hoods, wide steps; three hooded windows each long side; west end blank as documented; small west chimney; brackets/cornice. Belfry correctly omitted (blown off 1954).
Materials/footprint: explicit white clapboard/dark roof matches photo; basement too pale for rubble stone (Mat 3.5). No blank/shard elevations beyond documented west end; no invented features.
