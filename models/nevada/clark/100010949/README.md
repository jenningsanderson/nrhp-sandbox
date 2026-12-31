---
nrhp_ref: 100010949
name: LULAC Multi-Purpose Senior Center
state: nevada
county: clark
city: Las Vegas
address: 330 N. 13th Street
gers_id: 80e77dc0-015c-4ac1-93e1-0e244793a61a
overture_version: 2
status: held
held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
  iteration continues
lon: -115.129556
lat: 36.168658375
eave_height_m: 4.2
total_height_m: 6.0
materials:
  nomination_text: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/100010949.pdf
  nomination_photos: https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/100010949.pdf
  nrhp_asset: https://npgallery.nps.gov/AssetDetail/NRIS/100010949
  substitute_source_1: https://dcnr.nv.gov/blogs/lulac-multi-purpose-senior-center-added-to-national-historic-register
  substitute_source_2: https://nvmuseums.org/wp-content/uploads/2024/05/BMH-Board-Packet_062024-FINAL-1.pdf
anchor:
  lon: -115.129556
  lat: 36.168658375
  method: footprint-ring-vertex-mean (sculpt origin)
  verified: false
  footprint_source: overture 2026-12-16.0
  footprint_wkb_hex: 01030000000100000009000000999a046f48c85cc03ffd67cd8f1542407c8159a148c85cc0e179a9d8981542408124ecdb49c85cc04182e2c798154240395e81e849c85cc01096b1a19b1542403ecdc98b4cc85cc0cea623809b154240cd599f724cc85cc066c0594a96154240cd7344be4bc85cc0363cbd5296154240a4c684984bc85cc05d16139b8f154240999a046f48c85cc03ffd67cd8f154240
  bbox:
  - -115.129672
  - 36.168445
  - -115.129421
  - 36.168812
publishable: false
footprint_problem: none
quality:
  verdict: HELD
  score: 3.3
  scores_massing_openings_features_materials_footprint:
  - 3.0
  - 3.0
  - 3.0
  - 3.5
  - 4.0
  footprint_fit: 4.0
  held_reason: below judge pass bar (mean 3.3, verdict HELD); ships with quality noted,
    iteration continues
  sculptor_agent: 808a2be1-2c0c-4130-9719-e91c2f1bf4d4
  judge_agent: 9c3c5c5a-2683-4053-b497-26cedc4ba7f1
  fix_agent: null
  rejudge_agent: null
  review_status: independent judge (did not sculpt)
  note: ship everything, quality noted; iterate up to 10 while improving
---

# 100010949 — LULAC Multi-Purpose Senior Center

Bespoke `sculpt.py`, no arguments, writes `candidate.gltf` beside itself.
Rounds in `rounds/stage-1/2/3/5.gltf`; stage-5 = candidate, pending independent re-judge (HELD retained).

## Evidence

LULAC Multi-Purpose Senior Center (1985-86), 330 N 13th St. NPS Text/Photos PDFs not yet digitized (placeholder PDFs); substitute source: Nevada SHPO release + nomination summary in Board packet (URLs in README); Mapillary panorama search found no coverage within 300 m. Single-story Spanish Colonial Revival, original 1985-86 massing at core despite 2015 addition. Modelled as long stucco block with red-tile hipped roof, arched openings and projecting entry pavilion; bay rhythm inferred from footprint (40x21 m) and labelled inference. NOT NPS-photo-reviewed.

## Match decision

ACCEPT top: score 90.0, point-in-footprint, 704.2 m2, margin 90.0 (all other candidates 0).
Anchor = footprint ring vertex-mean (-115.129556, 36.168658375),
never the NRHP point [-115.12952578499994, 36.16862437900005]. Footprint 704.2 m2,
dist 0.0 m, score 90.0, sources ['OpenStreetMap', 'Microsoft ML Buildings'],
name None. Duplicate-GERS check within tranche: chosen GERS
used by this model only (district/structure candidates not sculpted;
78003379 grouped under 72000764).

## Model / stages / heights

1. Massing: footprint-rooted volumes and roof forms per evidence above.
2. Openings/features: doors/windows/bays per Section 7 and photos.
3. Materials/refinement: palette/texture (stucco), trim bands,
   brackets/columns/signage/chimneys as documented; lettering not modelled.

Heights: eave 4.2 m, total 6.0 m. Eave 4.2 m, tile hip ridge 6.0 m (single story, tall ceilings); Overture height 5.37 m consistent.
Gaps/inference are labelled in the sculpt.py docstring; unseen elevations
follow the documented bay rhythm. Mapillary panorama search used only
where NPS PDFs were not digitized (no coverage found; see Evidence).

Stage 5 fix round (independent re-judge pending; HELD verdict and footprint flags unchanged, no new scores claimed): triple-arch entry pavilion with columns/steps, regular trim pilasters between the front arches, tile ridge cap, and a recessed joint strip + contrasting band distinguishing the cross-wing/2015 addition from the original block without inventing a documented height change. Substitute-source/inferred bay rhythm retained; NOT NPS-photo-reviewed, no nomination photos exist in cache-tranche2-3 (placeholder PDFs). Regression vs stage 3: existing massing/footprint/anchor unchanged except as stated above; openings remain regular rectangles/arches in even bays with no overlapping or irregular shapes introduced, and silhouette details were checked against the nomination text/photos (or substitute source where so labelled) -- no statue/spire, disc-cap, or unevidenced-complexity regressions. Stage-5 candidate saved as `rounds/stage-5.gltf` (= `candidate.gltf`); package rebuilt and verified.

## Judge reviews

# Judge review — 100010949 LULAC Multi-Purpose Senior Center

Independent judge (did not sculpt this model). Compared candidate.gltf render
(pipeline/render_gltf_png.py) and sculpt palette/dimensions against README
evidence, nomination Section 7 text and nomination photos in the
nevada-2026-12-30 cache-tranche2-3 cache (text-only/substitute-source where README so
states; NPS PDFs not digitized there), and tranche match data in README.
Category order: massing/roof, openings/bays, features, materials/color,
footprint fit (0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Final scores: 3/2.5/2.5/3.5/4 = 3.10
Verdict: HELD
Largest discrepancy: Substitute-source/inferred bay rhythm: long stucco/red-tile hip block with arched openings is generic, entry pavilion and 2015 addition distinction weak, no NPS photos.
footprintProblem: none

## Assessment
Single-story Spanish Colonial Revival scale and point-in 704 m2 footprint (40x21 m) correct.

## Regression / detail checks
Stage-3 is first independently judged round. Window regularity: openings are
regular rectangles/arches in render except X-textured/sparse panels noted
above; no overlapping irregular bays. Silhouette checked vs Section 7/photos
(or substitute text): roof/tower/porch/chimney discrepancies are in Largest
discrepancy. Unseen elevations follow documented rhythm and remain inferred.

## Fix instructions
Get nomination photos, model actual entry pavilion/arch rhythm and original vs 2015 massing; keep inference label.

## Stage-5 fix (sculptor; independent re-judge pending)

Fix applied to the largest discrepancy above: triple-arch entry pavilion with columns/steps, regular trim pilasters between the front arches, tile ridge cap, and a recessed joint strip + contrasting band distinguishing the cross-wing/2015 addition from the original block without inventing a documented height change. Substitute-source/inferred bay rhythm retained; NOT NPS-photo-reviewed, no nomination photos exist in cache-tranche2-3 (placeholder PDFs).

Regression/detail check vs stage 3 (sculptor self-check, not a re-judge): massing, footprint, GERS and anchor unchanged except as stated; window/opening regularity preserved (regular rectangles/arches, even bay rhythm, no overlapping bays); silhouette checked against Section 7/photos or the labelled substitute source. Verdict remains HELD with the stage-3 scores above until an independent re-judge scores `rounds/stage-5.gltf`.

## Re-Judge (stage 5, independent)

Independent re-judge (did not sculpt, judge stage 3, or fix this model).
Scored `rounds/stage-5.gltf` (= `candidate.gltf`, verified identical)
rendered with `pipeline/render_gltf_png.py` against README evidence and
nomination Section 7/photos in cache-tranche2-3 (text-only/substitute
where so labelled; placeholder PDFs there). Category order:
massing/roof, openings/bays, features, materials/color, footprint fit
(0-5 each). Pass bar: mean>=3.5, no category<3, footprint>=3.

Re-Judge scores: 3/3/3/3.5/4 = 3.30
Verdict: HELD
Largest discrepancy: Triple-arch entry pavilion/2015-addition distinction still do not read in the stage-5 render and bay rhythm remains substitute-source inference with no NPS photos in cache-tranche2-3 (placeholder PDFs).
footprintProblem: none

Assessment: Long stucco/red-tile hip block, arched openings, pilasters and ridge cap improved regularity; footprint/massing unchanged.
Regression/detail check vs stage 3: window/opening regularity and bay
rhythm checked in render (regular rectangles/arches, no new overlapping
or irregular bays); silhouette details (tower/spire, parapet, porch,
chimney, cupola) checked against Section 7/photos or labelled substitute
source; no statue/spire, disc-cap or unevidenced-complexity regression
beyond the largest discrepancy above.
