"""G27-07 independent candidate checks; no rendering or reference Mac execution."""
import json
import math
import pathlib
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]

def raster_span(start, end, scale):
    if any(type(x) not in (int, float) or not math.isfinite(x) for x in (start,end,scale)) or scale <= 0 or end < start:
        raise ValueError("invalid geometry")
    if start == end:
        edge = math.floor(start*scale)
        return edge, edge
    return math.floor(start*scale), math.ceil(end*scale)

def shared_edge(x, scale):
    if any(type(v) not in (int,float) or not math.isfinite(v) for v in (x,scale)) or scale <= 0:
        raise ValueError("invalid geometry")
    return math.floor(x*scale+0.5)

def mirror(policy, rtl):
    if policy not in ("directional","invariant","localized-redraw"):
        raise ValueError("unknown policy")
    if type(rtl) is not bool:
        raise ValueError("explicit direction required")
    return "redraw" if rtl and policy=="localized-redraw" else "mirror" if rtl and policy=="directional" else "keep"

def asset_cache_key(asset, version, scale, variant, profile):
    if not all(isinstance(x,str) and x for x in (asset,version,variant,profile)):
        raise ValueError("incomplete identity")
    if type(scale) not in (int,float) or not math.isfinite(scale) or scale <= 0:
        raise ValueError("invalid scale")
    return asset, version, scale, variant, profile

class TypographyDisplayPolicy(unittest.TestCase):
    def test_published_style_register(self):
        d=json.loads((ROOT/"23_DESIGN_TOKENS/g27-published-text-styles.json").read_text())
        s=d["styles"]
        self.assertEqual(len(s),11)
        self.assertEqual(len({x["id"] for x in s}),11)
        self.assertEqual(d["status"],"PUBLISHED_GUIDANCE")
        self.assertIsNone(d["reference_build_measurement"])
        self.assertTrue(all(x["runtime_value"] is None and x["line_height_pt"]>=x["size_pt"]>0 for x in s))
        self.assertEqual(next((x["size_pt"],x["line_height_pt"]) for x in s if x["id"]=="body"),(13,16))
    def test_fractional_bounds(self):
        self.assertEqual(raster_span(1,11,1.25),(1,14))
        self.assertEqual(raster_span(-3,2,1.5),(-5,3))
        self.assertEqual(raster_span(1,1,1.5),(1,1))
    def test_shared_edges(self):
        for scale in (1,1.25,1.5,1.75,2):
            a,b,c=[shared_edge(x,scale) for x in (0,7,20)]
            self.assertEqual((b-a)+(c-b),c-a)
    def test_invalid_scale(self):
        for s in (0,-1,float("nan"),True):
            with self.assertRaises(ValueError): raster_span(0,1,s)
    def test_semantic_mirroring(self):
        self.assertEqual(mirror("directional",True),"mirror")
        self.assertEqual(mirror("invariant",True),"keep")
        self.assertEqual(mirror("localized-redraw",True),"redraw")
        self.assertEqual(mirror("directional",False),"keep")
    def test_cache_invalidation(self):
        k=asset_cache_key("a","v1",1,"dark","sRGB")
        for args in (("a","v1",1.5,"dark","sRGB"),("a","v2",1,"dark","sRGB"),("a","v1",1,"light","sRGB"),("a","v1",1,"dark","P3")):
            self.assertNotEqual(k,asset_cache_key(*args))

if __name__=="__main__":
    unittest.main()
