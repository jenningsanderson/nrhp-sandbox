"""72001082 Deady and Villard Halls: DUPLICATE packet of 72001083.
Both refs share GERS 9edd8339-ccb2-4241-a01b-77e80563aee3 and identical
footprint geometry in conflation/oregon/queue.json. Modelled ONCE in
72001083/sculpt.py (Villard Hall block, held for duplicate + merged footprint);
both refs recorded in that packet's metadata. This script delegates so
re-running either ref rebuilds the single packet - do not sculpt a second
model here. Nomination text+photos for 72001082 were read/viewed: Deady
Hall is a separate building west of Villard, not in this footprint."""
# --- migrated layout: repo-root-relative paths (models/<state>/<county>/<ref>/sculpt.py) ---
import sys as _sys
from pathlib import Path as _Path
_REPO = next(q for q in _Path(__file__).resolve().parents if (q / 'pipeline/sculpt_lib.py').exists())
for _p in (_REPO / 'pipeline/manual', _REPO / 'pipeline'):
    if str(_p) not in _sys.path:
        _sys.path.insert(0, str(_p))
import runpy
from pathlib import Path
runpy.run_path(str(_REPO / "models/oregon/lane/72001083/sculpt.py"), run_name="__main__")
