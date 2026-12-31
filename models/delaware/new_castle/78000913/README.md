---
nrhp_ref: '78000913'
name: Garrett Snuff Mill
state: delaware
county: new_castle
city: Yorklyn
address: Jct. DE 82 and Yorklyn Rd.
gers_id: 5c0ccb18-2b38-461d-b36f-e8ad2b6fff25
overture_version: 4
status: held
lon: -75.673375575
lat: 39.81047185
eave_height_m: 6.2
total_height_m: 8.8
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/78000913.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/78000913.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/78000913
anchor:
  lon: -75.673375575
  lat: 39.81047185
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 0103000000010000000500000012047e4317eb52c076a49f15bde743405f56725f18eb52c062a30799bfe7434040f273e819eb52c0ab6faaffbde74340294014cc18eb52c0be70427cbbe7434012047e4317eb52c076a49f15bde74340
  bbox:
  - -75.6734563
  - 39.8104091
  - -75.6732949
  - 39.8105346
publishable: false
held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
  iteration continues
footprint_problem: too-small
quality:
  verdict: HELD
  score: 3.0
  scores_massing_openings_features_materials_footprint:
  - 2.5
  - 3.5
  - 3.5
  - 3.5
  - 2.0
  footprint_fit: 2.0
  held_reason: below judge pass bar (mean 3.0, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: null
  judge_agent: null
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt) + fix round + independent re-judge
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 78000913 — Garrett Snuff Mill

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3.gltf`; stage-3 = candidate, pending judge.
Status: held (not yet judged).

## Evidence

Nomination Sec.7: 'Fourteen structures still exist at the Upper Mills... Except for the two oldest extant mill structures, all of the buildings are of brick with similar detailing. Decorative elements are almost exclusively created by the use of brick'; Mill No.3 (1884) four-story brick, segmentally-arched windows between pilasters, gambrel slate roof; shipping/packing houses E and C 'very similar gable-roofed structures... similar detail to Mill No.3, but they do not have the elaborate cornice work'; Mill No.5 (1901) five-story brick, 125x85 ft. HAER text in nomination: Mills 1/2/4 were 60x60 ft stone. Photos 1-7 viewed (Mills 3, 1-2, 5, machine/carpenter shop).

## Match decision

Top candidate accepted with major flag: score 64.7, dist 5.3 m, area 100.4 m2, polygon-overlap 1.00. NO candidate matches a major mill (60x60 ft stone Mills 1/2/4 = 335 m2, Mill 5 = 987 m2, four-story Mill 3): the major mills were largely demolished in 1986 (Marshall Steam Museum demolition exhibit) and are absent from Overture candidates. The four small candidates in a row are surviving small brick warehouse/shop buildings; this footprint is modelled as one such contributing gable-roofed brick warehouse/shop, NOT as Mill 1/2/3/5. Exact building letter/identity is unverified.
Chosen GERS 5c0ccb18-2b38-461d-b36f-e8ad2b6fff25 v4, score 64.7, dist 5.3 m,
area 100.4 m2, Overture height 4.0848708152771, name None,
evidence ['dist 5.3m', 'polygon-overlap 1.00 of footprint']. NRHP point [-75.67333212888853, 39.810576316505525] (never the anchor).
Anchor = footprint ring vertex-mean (-75.673375575, 39.81047185), unverified.
No Mapillary used (no panoramas returned near Garrett/Pyle; NPS photos
sufficient for form).

## Model / stages / heights

Form modelled: Small two-story brick gable-roofed warehouse/shop of the Garrett type: segmentally-arched windows between shallow brick pilasters, saw-tooth/cornice band, slate gable roof, large loading door in gable end.

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (brick), trim bands,
   cornices/chimneys/porches as documented; lettering not modelled.

Heights: eave 6.2 m, total 8.8 m. Two-story brick warehouse/shop eave 6.2 m, gable ridge 8.8 m (machine/carpenter shop Photo 3 type; Overture height 4.1 m is below eave).

## Uncertainties

Which named warehouse/shop this is (E/C/machine shop type) is unverified; form follows nomination description of the small brick buildings and Photo 3; major mills demolished/absent, flagged not modelled.
Unseen elevations follow the documented bay rhythm; inferred splits are
labelled in the sculpt.py docstring.

Note: rounds/stage-3.gltf re-saved as an exact copy of candidate.gltf (same geometry; slug bytes) after render check.

Stage 5 fix (judge NJ15 largest discrepancy): generic two-story warehouse
replaced by the identifiable named mills, compressed within the 10.2x9.6 m
footprint as evidence allows -- west stone Mills 1/2/4 range (trim/stone,
3 rows of arched bays, Gothic dormers, race arch, slate gable to 12.6 m),
centre four-story brick Mill 3 (gambrel slate roof to 15.3 m, pilasters,
saw-tooth cornice, dormers), east five-story brick Mill 5 (5 rows of arched
bays between pilasters, stepped cornice, gable ridge 17.6 m), plus the tall
brick stack (19.5 m, excluded from total). Honest caveat: the major mills
are far larger in plan (60x60 ft stone; Mill 5 125x85 ft), largely
demolished and absent from Overture; this footprint is a small surviving
warehouse/shop, so the ensemble is plan-compressed/not to scale and
footprint fit remains the known problem -- story counts, roof forms and
materials are as documented. candidate.gltf == rounds/stage-5.gltf
(cmp verified).

## Judge reviews

# Judge NJ15 (separate critical judge, did not sculpt) — 78000913 Garrett Snuff Mill
Final scores: 3.0/3.0/3.0/4.0/2.0 = 3.0
Verdict: HELD
Largest discrepancy: The model is a generic two-story brick warehouse/shop; none of the named major mills (stone Mills 1/2/4, gambrel Mill 3, five-story Mill 5) is modelled or identifiable.
footprintProblem: unsure-match

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: As a Garrett-type small brick building it is coherent — segmentally-arched windows between shallow pilasters, saw-tooth cornice band, slate gable roof, gable-end loading door, regular bays with no regression — and brick/slate palette (WALL 0.52/0.30/0.24, roof 0.32/0.34/0.38; renderer beige not penalised) matches the nomination's brick detailing. But it does not match any photographed building: the machine/carpenter shop (Photo 3) has a different bay/door arrangement and attached elements, and Mills 1/2/3/5 in Photos 1,2,4,6 are far larger and differently roofed. Height (eave 6.2 m) also exceeds the Overture height (4.1 m) without photographic support for this specific footprint.
Identity: Unverified — no candidate matches a major mill (largely demolished 1986, absent from Overture); this 100 m2 footprint is one of four small surviving warehouse/shop buildings and which named structure it is (E/C/machine shop) is unknown, so it cannot pass as the Garrett Snuff Mill.

# Re-judge NR15 (separate judge, did not sculpt/fix) — 78000913 Garrett Snuff Mill, stage-5
Re-judge scores: 2.5/3.5/3.5/3.5/2.0 = 3.0
Verdict: HELD
Largest discrepancy: Named major mills are plan-compressed into a 10.2x9.6 m small-warehouse footprint, so the ensemble is not to scale and does not occupy its real site.
footprintProblem: too-small

Scores are massing/roof, openings/bays, features, materials/color, footprint fit.
Justification: Stage-5 makes Mills 1/2/4, gambrel Mill 3 and five-story Mill 5 identifiable by story count, roof form, pilasters, cornices, dormers, race arch and stack, with regular arched bays and no window-regularity regression — an improvement in features over the generic warehouse. But the render is dominated by a five-story slab on a footprint far smaller than Mill 5's documented 125x85 ft (stone mills 60x60 ft), the major mills are largely demolished and absent from Overture, and heights (to 17.6 m) have no support for this specific surviving warehouse/shop footprint. Materials from palette/baseColor (brick WALL 0.52/0.30/0.24, slate roof; renderer beige not penalised) suit the brick mills.
Identity: Unverified — this 100 m2 footprint is one of four small surviving warehouse/shop buildings, which named structure it is remains unknown, and it cannot pass as the Garrett Snuff Mill complex.
