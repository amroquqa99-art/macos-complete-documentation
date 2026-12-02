"""G27-24 security and privacy source, scope, fixture and component contracts."""
import csv
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "21_EVIDENCE_LIBRARY"

def load(path):
    return json.loads((ROOT / path).read_text(encoding="utf-8"))

def read_csv(path):
    with (ROOT / path).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))

class SecurityPrivacyContracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contract = load("23_DESIGN_TOKENS/g27-24-security-privacy-contracts.json")
        cls.registry = load("SOURCES.json")
        cls.directory = load("21_EVIDENCE_LIBRARY/g27-source-directory.json")
        cls.routes = load("21_EVIDENCE_LIBRARY/g27-component-evidence.json")
        cls.typed = load("21_EVIDENCE_LIBRARY/g27-typed-evidence.json")
        cls.catalog = {x["id"]: x for x in read_csv("28_COVERAGE_MATRIX/components.csv")}
        cls.queue = {x["component_id"]: x for x in read_csv("G27_EXPERIENCE_QUEUE.csv")}
        cls.relations = {(x["source_component"], x["target_claim"], x["target_family"])
                         for x in read_csv("28_COVERAGE_MATRIX/relations.csv")}

    def test_counts_and_unique_ids(self):
        d = self.contract
        self.assertEqual(d["stats"]["sources"], 33)
        self.assertEqual(d["stats"]["claims"], 32)
        self.assertEqual(d["stats"]["components"], 3)
        self.assertEqual(d["stats"]["fixtures"], 53)
        self.assertEqual(len(d["sources"]), 33)
        self.assertEqual(len({x["id"] for x in d["sources"]}), 33)
        self.assertEqual(len({x["id"] for x in d["claims"]}), 32)
        self.assertEqual(len({x["id"] for x in d["components"]}), 3)
        self.assertEqual(len({x["id"] for x in d["fixtures"]}), 53)
        self.assertEqual(d["stats"]["executed"], 0)
        self.assertEqual(d["stats"]["accepted"], 0)

    def test_source_registry_joins(self):
        global_sources = {x["id"]: x for x in self.registry["sources"]}
        global_claims = {x["id"]: x for x in self.registry["claims"]}
        federated = {x["id"]: x for x in self.directory["sources"]}
        self.assertEqual(len(global_sources), len(self.registry["sources"]))
        self.assertEqual(len(global_claims), len(self.registry["claims"]))
        self.assertEqual(len(federated), len(self.directory["sources"]))
        for source in self.contract["sources"]:
            self.assertIn(source["id"], global_sources)
            self.assertIn(source["id"], federated)
            self.assertEqual(global_sources[source["id"]]["url"], source["url"])
            self.assertEqual(federated[source["id"]]["url"], source["url"])
            self.assertEqual(global_sources[source["id"]]["version_scope"], source["scope"])
            self.assertTrue(source["url"].startswith("https://"))
        for claim in self.contract["claims"]:
            self.assertIn(claim["id"], global_claims)
            self.assertEqual(global_claims[claim["id"]]["sources"], claim["sources"])
            self.assertTrue(set(claim["sources"]) <= set(global_sources))
            self.assertTrue(claim["locator"])
            self.assertTrue(claim["statement"])

    def test_components_catalog_queue_and_routes(self):
        route_map = {x["component_id"]: x for x in self.routes["components"]}
        typed_map = {x["component_id"]: x for x in self.typed["components"]}
        self.assertEqual(len(self.catalog), 393)
        self.assertEqual(len(self.queue), 393)
        self.assertEqual(set(self.catalog), set(self.queue))
        self.assertEqual(len(route_map), 393)
        self.assertEqual(len(typed_map), 393)
        for component in self.contract["components"]:
            cid = component["id"]
            self.assertIn(cid, self.catalog)
            self.assertIn(cid, self.queue)
            self.assertEqual(self.catalog[cid]["record"], component["record"])
            self.assertEqual(self.queue[cid]["record"], component["record"])
            self.assertEqual(self.queue[cid]["priority"], component["priority"])
            self.assertEqual(self.queue[cid]["acceptance_state"], "OPEN")
            self.assertTrue((ROOT / component["record"]).is_file())
            route = route_map[cid]
            typed = typed_map[cid]
            self.assertEqual(route["visual_ids"], [])
            self.assertEqual(route["visual_audit_status"], "MISSING")
            self.assertEqual(route["implementation_acceptance"], "OPEN")
            self.assertEqual(route["behavior_measurement"], "OPEN")
            self.assertEqual(typed["required_evidence"], component["required_evidence"])
            self.assertEqual(typed["acceptance"], "OPEN")
            self.assertEqual(typed["visual_requirement"], "MISSING")
            self.assertTrue(set(typed["claim_ids"]) == {c["id"] for c in self.contract["claims"] if cid in c["components"]})

    def test_claims_join_routes_typed_graph_and_relations(self):
        route_claims = {x["id"]: x for x in self.routes["claims"]}
        typed_claims = {x["id"]: x for x in self.typed["claims"]}
        self.assertEqual(len(route_claims), len(self.routes["claims"]))
        self.assertEqual(len(typed_claims), len(self.typed["claims"]))
        for claim in self.contract["claims"]:
            self.assertIn(claim["id"], route_claims)
            self.assertIn(claim["id"], typed_claims)
            for component in claim["components"]:
                self.assertIn((component, claim["id"], "g27-24"), self.relations)
                self.assertIn(claim["sources"][0], next(x for x in self.routes["components"] if x["component_id"] == component)["discovery_sources"])
                self.assertIn(claim["id"], next(x for x in self.typed["components"] if x["component_id"] == component)["claim_ids"])
        self.assertEqual(self.routes["stats"]["sources"], len(self.directory["sources"]))
        self.assertEqual(self.typed["stats"]["component_count"], len(self.typed["components"]))
        self.assertEqual(self.typed["stats"]["claims"], len(self.typed["claims"]))
        self.assertEqual(sum(self.typed["stats"]["visual_evidence_status_counts"].values()), 393)

    def test_beta_scope_is_not_stable(self):
        beta_source_ids = {x["id"] for x in self.contract["sources"] if "beta" in x["scope"].lower()}
        beta_claim_ids = {x["id"] for x in self.contract["claims"] if set(x["sources"]) & beta_source_ids}
        self.assertEqual(beta_claim_ids, {
            "g27-24.full-disk-access-risk",
            "g27-24.future-granular-access",
            "g27-24.future-preserved-grants",
        })
        route_claims = {x["id"]: x for x in self.routes["claims"]}
        typed_claims = {x["id"]: x for x in self.typed["claims"]}
        for claim_id in beta_claim_ids:
            self.assertIn("27.3 beta 2 only", route_claims[claim_id]["scope"])
            self.assertIn("27.3 beta 2 only", typed_claims[claim_id]["scope"])
            self.assertTrue(route_claims[claim_id]["scope"].startswith("macOS 27.3 beta 2 only"))
            self.assertNotIn("26B131 stable", route_claims[claim_id]["scope"])

    def test_fixture_scopes_and_no_false_execution(self):
        fixtures = self.contract["fixtures"]
        counts = {}
        for fixture in fixtures:
            counts[fixture["release_scope"]] = counts.get(fixture["release_scope"], 0) + 1
            self.assertEqual(fixture["execution_status"], "NOT_RUN")
            self.assertIsNone(fixture["reference_result"])
            self.assertIsNone(fixture["target_result"])
            self.assertEqual(fixture["acceptance"], "OPEN")
            self.assertIn(fixture["component_id"], self.catalog)
            self.assertTrue(fixture["action"])
            self.assertTrue(fixture["oracle"])
        self.assertEqual(counts, {
            "STABLE_26B131": 47,
            "SYNTHETIC_ONLY": 1,
            "BETA_27_3_ONLY": 4,
            "POLICY_REVIEW_ONLY": 1,
        })
        self.assertEqual(self.contract["stats"]["executed"], 0)
        self.assertEqual(self.contract["stats"]["accepted"], 0)

    def test_linux_translation_and_readme_link_new_components(self):
        linux = (ROOT / "19_LINUX_IMPLEMENTATION/security-and-privacy.md").read_text(encoding="utf-8")
        readme = (ROOT / "14_SECURITY_AND_PRIVACY/README.md").read_text(encoding="utf-8")
        for term in ("Full Disk Access", "Lockdown Mode", "Application Firewall"):
            self.assertIn(term, linux)
            self.assertIn(term, readme)
        linked_records = [line for line in readme.splitlines() if line.startswith("- [")]
        self.assertEqual(len(linked_records), 20)
        self.assertIn("has not been probed", linux)
        self.assertIn("G27_24_SECURITY_AND_PRIVACY.md", readme)

if __name__ == "__main__":
    unittest.main()
