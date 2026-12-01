"""Synthetic candidate Finder policies; no real file operations or macOS evidence."""
import unittest
from dataclasses import dataclass, replace

@dataclass(frozen=True)
class Bookmark:
    id: str
    target: str

def remove_bookmark(bookmarks, identity):
    return tuple(b for b in bookmarks if b.id != identity)

def preview_order(selected):
    ids = tuple(selected)
    if len(set(ids)) != len(ids):
        raise ValueError("duplicate selection")
    return ids[-1:] + ids[:-1]

@dataclass(frozen=True)
class Preview:
    generation: int
    item: str
    revision: str
    result: object = None

def receive_preview(state, generation, item, revision, result):
    if (generation,item,revision) != (state.generation,state.item,state.revision):
        return state
    return replace(state,result=result)

def replace_allowed(*, explicit, approved_identity, current_identity, approved_revision, current_revision, backup_required, backup_ok):
    return (explicit is True and bool(approved_identity) and bool(approved_revision)
            and approved_identity == current_identity and approved_revision == current_revision
            and (backup_required is False or (backup_required is True and backup_ok is True)))

def source_removal_allowed(*, copied, verified, cancelled, source_revision, current_revision, destination_confirmed):
    return (copied is True and verified is True and cancelled is False
            and bool(source_revision) and source_revision == current_revision
            and destination_confirmed is True)

def transfer_result(states):
    states=tuple(states)
    if not states or any(s not in ("success","failed","cancelled","pending","copied-not-removed") for s in states):
        raise ValueError("invalid states")
    if all(s=="success" for s in states): return "success"
    if any(s=="pending" for s in states): return "pending"
    if any(s in ("success","copied-not-removed") for s in states): return "partial"
    return "cancelled" if all(s=="cancelled" for s in states) else "failed"

def trash_intent(supported):
    return "trash" if supported is True else "unavailable"

class FinderWorkflowPolicy(unittest.TestCase):
    def test_bookmark_removal_not_file_removal(self):
        original=(Bookmark("a","file:///one"),Bookmark("b","file:///two"))
        self.assertEqual(remove_bookmark(original,"a"),(original[1],))
        self.assertEqual(original[0].target,"file:///one")
    def test_last_selected_first(self):
        self.assertEqual(preview_order(("a","b","c")),("c","a","b"))
        self.assertEqual(preview_order(()),())
        with self.assertRaises(ValueError): preview_order(("a","a"))
    def test_stale_preview(self):
        s=Preview(3,"b","r2")
        for g,i,r in ((2,"b","r2"),(3,"a","r2"),(3,"b","r1")):
            self.assertEqual(receive_preview(s,g,i,r,"image"),s)
        self.assertEqual(receive_preview(s,3,"b","r2","image").result,"image")
    def test_replace_identity_revision_and_backup(self):
        a=dict(explicit=True,approved_identity="d",current_identity="d",approved_revision="1",current_revision="1",backup_required=True,backup_ok=True)
        self.assertTrue(replace_allowed(**a))
        for k,v in (("explicit",False),("current_identity","e"),("current_revision","2"),("backup_ok",False),("approved_revision",None),("backup_required",None)):
            self.assertFalse(replace_allowed(**(a|{k:v})))
    def test_source_removal_gates(self):
        a=dict(copied=True,verified=True,cancelled=False,source_revision="r",current_revision="r",destination_confirmed=True)
        self.assertTrue(source_removal_allowed(**a))
        for k,v in (("copied",False),("verified",False),("cancelled",True),("current_revision","changed"),("destination_confirmed",False),("source_revision",None)):
            self.assertFalse(source_removal_allowed(**(a|{k:v})))
    def test_partial_outcomes(self):
        self.assertEqual(transfer_result(("success","success")),"success")
        self.assertEqual(transfer_result(("success","failed")),"partial")
        self.assertEqual(transfer_result(("copied-not-removed",)),"partial")
        self.assertEqual(transfer_result(("cancelled",)),"cancelled")
        self.assertEqual(transfer_result(("pending","failed")),"pending")
    def test_trash_never_defaults_to_delete(self):
        self.assertEqual(trash_intent(True),"trash")
        for state in (False,None,1): self.assertEqual(trash_intent(state),"unavailable")

if __name__=="__main__": unittest.main()
