"""72001082 Deady and Villard Halls: DUPLICATE packet of 72001083.
Both refs share GERS 9edd8339-ccb2-4241-a01b-77e80563aee3 and identical
footprint geometry in conflation/oregon/queue.json. Modelled ONCE in
72001083.py (Villard Hall block, held for duplicate + merged footprint);
both refs recorded in that packet's metadata. This script delegates so
re-running either ref rebuilds the single packet - do not sculpt a second
model here. Nomination text+photos for 72001082 were read/viewed: Deady
Hall is a separate building west of Villard, not in this footprint."""
import runpy
from pathlib import Path
runpy.run_path(str(Path(__file__).parent / "72001083.py"), run_name="__main__")
