# Judge — 92000114 Silver King Ranch

- Sculptor agent: `daca2d77-0bf2-45e0-8194-379bd69eef83` (did not judge)
- Judge agent: `e434ac8d-275a-42c6-b403-dc3c6b850020 (independent blind judge; did not sculpt)`
- Method: independent blind critical judge. Initial scores from index evidence/materials + `iteration-3.png` + candidate bounds/footprint, recorded BEFORE reading sculptor README/improvement claims (README not read). Pass bar: footprintFit >= 3, no category < 3, mean >= 3.5.
- Evidence/bounds: Complex of 15 contributing resources; model is residence only: 61'9" x 31'8" 2-story peeled square-notched log, steep hip capped by small gable, central chimney, east shed porch on log posts with two doors + paired windows, enclosed balcony above, west 1-story gabled wing. Footprint 13.5x13.9 m; candidate 20.2x14.6x9.6 m (west wing beyond footprint); low-confidence provisional match.
- Materials: https://npgallery.nps.gov/pdfhost/docs/NRHP/Text/92000114.pdf ; https://npgallery.nps.gov/pdfhost/docs/NRHP/Photos/92000114.pdf
- Scores (massing / openings / features / materials / footprintFit, /5):
  - Initial (iteration-3): 3.0 / 3.0 / 2.5 / 2.0 / 2.0 (mean 2.50)
  - Final (iteration-4-judge): 3.0 / 3.0 / 3.5 / 3.5 / 2.0 (mean 3.00)
- Largest discrepancy: Log walls rendered beige clapboard; cornerboards and central chimney invisible; footprint covers main block/porch only while text length includes west wing, and 14 other resources are omitted.
- Fix applied: Stage 4: wall baseColorFactor (log brown) + light pattern; accent log-course bands east/sides, accent cornerboards, enlarged central chimney. Footprint/provisional/complex issues not fixable in stage 4. Implemented as `judge_stage4(s)` in `sculpt.py` (stage 4; stages 1-3 unchanged), rebuilt `candidate.gltf` with `--stage 4`, rendered `iteration-4-judge.png`. `models-by-gers/` and county `index.yaml` not overwritten.
- Common material note: iteration-3 wall material carried a coloured pattern texture but no `baseColorFactor`, so the preview renderer defaulted every wall to beige. Stage 4 sets `baseColorFactor` to the wall colour with a light pattern texture, so colour reads in preview and multiplies correctly in texture viewers.
- Verdict: **held — footprintFit 2.0 < 3, mean 3.00 < 3.5; provisional low-confidence match, west wing beyond footprint, complex incomplete (residence only)**
