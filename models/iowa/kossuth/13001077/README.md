---
nrhp_ref: '13001077'
name: G.A.R. Memorial Hall
state: iowa
county: Kossuth
city: Algona
address: 122 S. Dodge St.
gers_id: 8472d96a-fb13-4430-9d86-2a93adfa07b9
overture_version: 2
status: finished
held_reason: null
lon: -94.2369432
lat: 43.06801412
eave_height_m: 7.0
total_height_m: 9.7
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/13001077.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/13001077.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/13001077
sculpt: sculpt.py
anchor:
  lon: -94.2369432
  lat: 43.06801412
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_version: 2
  footprint_wkb_hex: 01030000000100000005000000153f2196288f57c0c0f8b369b688454001f6d1a92b8f57c073d13538b688454025427e912b8f57c08df161f6b2884540398bcd7d288f57c045590927b3884540153f2196288f57c0c0f8b369b6884540
  bbox: [-94.23704, 43.0679615, -94.2368464, 43.0680668]
publishable: true
footprint_problem: too-big
quality:
  verdict: HELD
  mean: 3.50
  scores: {massing_roof: 4.0, openings_bays: 3.5, features: 3.5, materials_color: 3.5, footprint_fit: 3.0}
  footprint_problem: too-big
  held_reason: null
  review_status: "independent re-judge (did not sculpt/fix), 2026-12-31 stage-5; see JUDGE.md"
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 13001077 - G.A.R. Memorial Hall

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself
(final clean script = stage 5). Rounds `rounds/stage-1.gltf` (massing),
`stage-2.gltf` (+openings/features), `stage-3.gltf` (+materials/refinement),
`stage-5.gltf` (= candidate, judge-fix round; no stage 4, judge gate). `render.png` via `pipeline/render_gltf_png.py`,
compared with nomination photos. No generic generator, no photo textures.
Status: **held** (independent judge 2026-12-31, mean 3.40, HELD; see JUDGE.md). Index/county README are the coordinator's;
not touched here. Nomination PDFs cache-first from NPS npgallery
(sequential, no 429); Section 7 read, photos viewed as noted.

## Evidence
Section 7: two-story wood-frame Italianate schoolhouse 1867, moved 1887; gable ridge E-W, narrow lap siding, paired eave brackets, running fascia, corner boards, stone/concrete foundation; east facade centered door+sidelights, pent awning, covered round window, two upper 2-over-2 windows; south most openings covered (2 small fixed east-end lower, 1 of 4 upper retained, ghosts); north 2 upper+1 lower retained, later doors/exterior stair; west 2 small closed windows, chimney west ridge end. Photos PDF not digitized (1-page placeholder); figures/photos in Text PDF viewed (white siding, brackets, brick chimney). Mapillary not needed.

## Footprint / match
MATCH CORRECTED: index top candidate 5c67b59f-f8d7-4cec-9e95-84d33af3c7d7 (20x40 m, 798 m2) is ~200 m north of the building; NRHP point (-94.23715,43.06992) is wrong. True site NW corner S. Dodge/E. Nebraska per Section 7, coords ~43.0680,-94.23694; modelled on footprint 8472d96a (15.3x11.1 m, E-W axis) at that site. Coordinator must fix index.yaml GERS/anchor for this ref.

## Stages
1 massing quad+gables+chimney; 2 east entry/awning/windows, south retained+ghost openings, north windows/doors/stair, west windows; 3 paired brackets, fascia, foundation, corner boards.

## Gaps
Heights photo-estimated (Overture 4.29 m rejected as roof average); belfry lost/not modelled; covered-opening ghost positions approximate.

## Judge
Independent judge (did not sculpt) 2026-12-31: mean 3.40 (massing 4.0, openings 3.0, features 3.5, materials 3.5, footprint 3.0), verdict HELD, status held. footprint_problem checked: CHECKED reassigned gate: index top candidate 5c67b59f-f8d7-4cec-9e95-84d33af3c7d7 (20x40 m, 798 m2) rejected, ~200 m north of building / wrong NRHP point; modelled on 8472d96a-fb13-4430-9d86-2a93adfa07b9 (15.3x11.1 m, E-W axis) at NW corner S. Dodge/E. Nebraska per Section 7. Coordinator must update index.yaml GERS/anchor before publish; footprint depth 11.1 m vs historic 30 ft (9.1 m) dimension noted. Full review in `JUDGE.md`.

## Stage 5 fix round (2026-12-31, held pending re-judge)

Covered south openings and closed west windows are now flush siding ghosts
(wall runs across, thin trim header/sill only -- no glazing panel/X read);
covered round window above the entry removed (concealed by the awning, not
shown as a disc); foundation lightened to concrete/stone trim, on-plan.
North retained count kept at Section 7 exterior 2 upper + 1 lower (interior
count discrepancy noted, unresolved); 11.1 m footprint depth vs historic
30 ft dimension retained as Overture footprint truth, flagged in
footprint_problem. Reassigned-footprint index gate unchanged -- coordinator
must still update index GERS/anchor to 8472d96a before publish. Saved
`rounds/stage-5.gltf` (= candidate), re-rendered `render.png`. Status remains
**held** pending independent re-judge; quality scores unchanged.

Coordinator note 2026-12-31: index gate resolved — county index rebuilt from sculpt.py FOOTPRINTS carrying reassigned GERS 8472d96a-fb13-4430-9d86-2a93adfa07b9 and its anchor; stage-5 re-judge mean 3.50 passes, so status finished/publishable. Footprint depth 11.1 m vs historic 30 ft recorded as too-big.
