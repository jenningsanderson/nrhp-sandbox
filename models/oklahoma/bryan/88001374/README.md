---
nrhp_ref: '88001374'
name: Lee, Robert E., School
state: oklahoma
county: bryan
city: Durant
address: Ninth and Louisiana Sts.
gers_id: 85e176f6-8afc-4e0e-a950-01aff85f4f41
overture_version: 2
status: held
held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
  iteration continues
lon: -96.38586458
lat: 33.98975813
eave_height_m: 4.6
total_height_m: 6.4
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/88001374.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/88001374.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/88001374
sculpt: sculpt.py
anchor:
  lon: -96.38586458
  lat: 33.98975813
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000f000000201e2edeb41858c0c69b46a4b7fe4040f536ecadb71858c0b32a1d07b9fe4040668dd541b91858c0c4109436b0fe404072834655b81858c0f30afac1affe40405481a499b81858c0420a9e42aefe40408c05cfceb31858c0a837a3e6abfe4040aa07718ab31858c05a38ff65adfe4040ddbaf660ad1858c0fc3b365daafe40400d9e53daac1858c01244824eadfe4040171d7f58a51858c0441c469ca9fe40403b3eb555a41858c0944a7842affe4040756d14feb11858c097efcffbb5fe4040e6817e95b21858c08d953daeb2fe40408b2da97fb51858c0335ea91db4fe4040201e2edeb41858c0c69b46a4b7fe4040
  bbox:
  - -96.3863072
  - 33.9895511
  - -96.3850302
  - 33.9900216
publishable: false
footprint_problem: complex
quality:
  verdict: HELD
  score: 2.5
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 2.5
  - 2.5
  - 3.0
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 2.5, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 88001374 — Lee, Robert E., School

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds `rounds/stage-1.gltf`, `stage-2.gltf`, `stage-3.gltf` (= candidate).
Status held: awaiting independent judge; unjudged stage-3 candidate. No judge scores claimed; awaiting independent judge.

## Evidence (Section 7 read; Photos PDF viewed unless noted)

1937 WPA Robert E. Lee School single-story L-shaped 189x114 ft buff brick running bond, flat roof parapets, doors recessed in towers capped pyramidal Spanish-tile roofs, arched tower entryways, decorative cornices midway wings/towers, windows by twos/threes concrete sills, Spanish Colonial motif; photos show long low buff school, three tile-capped entry towers.

## Match decision

Chosen GERS `85e176f6-8afc-4e0e-a950-01aff85f4f41` v2, score 36.0, dist 4.0 m,
area 2949.2 m², sources OpenStreetMap, Microsoft ML Buildings.
score 36.0 dist 4.0 m but footprint 2949 m2 114x36 m = historic L merged with later school wing (double length); model historic frontage + towers, footprint complex.
Anchor = footprint ring vertex-mean (-96.38586458, 33.98975813), never the NRHP point
(-96.38609538299994, 33.98961256600006).

## Model / stages / palette / heights

1. Massing: footprint-rooted 114.0×36.3 m block (centre offset -17.97,-0.73 m from anchor), roof/tower massing per nomination.
2. Openings/features: bay rhythm, doors and windows per Section 7/photos.
3. Refinement: bands/cornices, chimneys, porch/balcony/steps, signs/crosses as documented; lettering not modelled.

Heights eave 4.6 m / total 6.4 m from nomination form and
photo proportion (see sculpt.py SPEC note). Gaps/inference are flagged in
held_reason and match decision above; unseen elevations follow the documented
rhythm. Mapillary not used — NPS text/photos were sufficient.

5. Stage-5 fix (judge largest discrepancy): enlarged Spanish-tile entry towers, arched entries, wing cornices. Saved as `rounds/stage-5.gltf`; identity/footprint flags above unchanged where judge flagged them; regression check vs stage-3: only documented features/materials strengthened, no new undocumented massing.

## Judge reviews

# Judge — 88001374 Lee, Robert E., School
Independent judge (separate from sculptor, wave4). Evidence: cache-ok4-2 nomination Text Section 7 + Photos (cache-first; not-digitized/text-only/substitute labelled in critique where applicable); candidate.gltf rendered with pipeline/render_gltf_png.py and compared vs evidence/README match decision.
Scores: 2/2/2/3/2 = 2.2
Verdict: HELD
Largest discrepancy: footprint 2949m2/114x36m merges historic L with later wing at double length; three pyramidal Spanish-tile entry towers and arched entries are tiny under huge flat slab
footprintProblem: complex
Critique (massing/roof, openings/bays, features, materials/color, footprint fit): Long low buff-brick school frontage and window groupings coded, but decorative cornices, tower hierarchy and L plan do not read. Complex footprint flagged.
Regression/detail check: Windows regular by twos/threes where visible, tower caps present tiny, no spurious dormers/chimney.

## Re-judge (stage-5 fix, separate judge)
Final scores: 2.5/2.5/2.5/3/2 = 2.50
Verdict: HELD
Largest discrepancy: footprint 2949m2/114x36m merges historic L with later wing at double length; three pyramidal Spanish-tile entry towers and arched entries are tiny under huge flat slab
footprintProblem: complex
Re-judge (separate, brief): stage-5 candidate verified byte-identical to rounds/stage-5.gltf and different from stage-3; scored massing/openings/features/materials/footprint vs initial judge evidence/critique and README/sculpt.py stage-5 fix (enlarged Spanish-tile entry towers, arched entries, wing cornices). Footprint/identity unchanged by the fix, so footprint score held. Regression vs stage-3: targeted documented additions only per README/sculpt.py, no new undocumented massing/silhouette claimed.
