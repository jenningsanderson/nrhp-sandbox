"""The Overture footprints a sculpt script is built on.

A script lists its footprints itself, so it needs nothing but this repository:

    import footprints
    FOOTPRINTS=[
     {'gersId':'...','version':2,
      'outline':[[lon,lat],...]},
    ]
    footprints.use(FOOTPRINTS)

`version` is Overture's own counter, which goes up when a building changes.
The shared builders ask this module for the outline instead of a file.
"""
import ast, math, re

_footprints = []
_name = None


def declared(source):
    """The FOOTPRINTS list in a script's source, without running it. None if it has none."""
    start = re.search(r"^FOOTPRINTS\s*=\s*(?=\[)", source, re.M)
    if not start: return None
    rest = source[start.end():]
    for end in re.finditer(r"\][ \t]*(?:#.*)?$", rest, re.M):  # the list ends at the first line end where it parses
        try: return ast.literal_eval(rest[:end.start() + 1])
        except SyntaxError: pass
    return None


def use(footprints, name=None):
    """Declare the running script's footprints, the main one first."""
    global _footprints, _name
    _footprints, _name = footprints, name


def get(gers=None):
    """The declared footprint with this GERS ID, or the main one."""
    if not _footprints:
        raise RuntimeError("the script must call footprints.use(FOOTPRINTS) before it builds")
    if gers is None:
        return _footprints[0]
    return next(f for f in _footprints if f["gersId"] == gers)


def ring(gers=None):
    """Outer ring as lon/lat pairs, without the repeated closing point."""
    return [tuple(p) for p in get(gers)["outline"][:-1]]


def origin(gers=None):
    """Mean of the ring's points: where the model's 0,0 sits."""
    r = ring(gers)
    return sum(p[0] for p in r) / len(r), sum(p[1] for p in r) / len(r)


def metres(gers=None):
    """Ring as [east, north] metres from origin()."""
    lon0, lat0 = origin(gers)
    return [[(lon - lon0) * 111320 * math.cos(math.radians(lat0)), (lat - lat0) * 110540] for lon, lat in ring(gers)]


class _Record(dict):
    def __missing__(self, key):
        return None


def record(ref):
    """Name and links for a register number. Older scripts read other fields too, for notes nothing uses; those are None."""
    gers = get()["gersId"]
    nps = "https://npgallery.nps.gov"
    return _Record(ref=ref, name=_name, gers=gers, match=_Record(gers=gers),
                   nominationTextUrl=f"{nps}/pdfhost/docs/NRHP/Text/{ref}.pdf",
                   nominationPhotosUrl=f"{nps}/pdfhost/docs/NRHP/Photos/{ref}.pdf",
                   nrhpUrl=f"{nps}/AssetDetail/NRIS/{ref}")
