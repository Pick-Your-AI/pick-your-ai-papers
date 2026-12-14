"""Exercise positive mappings and counterexamples entirely in memory."""

from copy import deepcopy
import unittest

import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "architecture_graph", Path(__file__).parent / "fixtures/paper-06-03/verify_graph.py"
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
load_fixture, read_evidence, validate_fixture = module.load_fixture, module.read_evidence, module.validate_fixture


MIX = "fixture:family:canal-mix"
STATE = "fixture:family:canal-state"
ATTENTION = "fixture:block:window-attention"
CONVOLUTION = "fixture:block:local-convolution"
STATE_MIXER = "fixture:block:state-mixer"
CANAL_A = "fixture:artifact:canal-a"
CANAL_B = "fixture:artifact:canal-b"


class ArchitectureMappings(unittest.TestCase):
    def setUp(self):
        self.graph, self.sources = load_fixture()
        self.nodes = {node["id"]: node for node in self.graph["nodes"]}

    def test_multi_component_variants_match_the_cited_change(self):
        validate_fixture(self.graph, self.sources)
        self.assertEqual(len(self.nodes), 7)
        self.assertEqual({edge["predicate"] for edge in self.graph["edges"]}, {"has_component"})
        mix_blocks = {edge["object"] for edge in self.graph["edges"] if edge["subject"] == MIX}
        state_blocks = {edge["object"] for edge in self.graph["edges"] if edge["subject"] == STATE}
        self.assertEqual(mix_blocks, {ATTENTION, CONVOLUTION})
        self.assertEqual(state_blocks, {CONVOLUTION, STATE_MIXER})
        change = read_evidence(
            self.sources, {"revision": "fixture:canal-state-design@1", "locator": "change-note"}
        )
        self.assertEqual(change["kind"], "variant_note")
        self.assertEqual(change["family"], STATE)
        self.assertEqual(change["compared_to"], self.nodes[MIX]["design"])
        self.assertEqual(mix_blocks - state_blocks, {change["removed"]})
        self.assertEqual(state_blocks - mix_blocks, {change["added"]})
        self.assertEqual(mix_blocks & state_blocks, set(change["retained"]))

    def test_variant_note_is_required_and_matches_both_compositions(self):
        for mutation in ("missing", "relation", "removed", "added", "retained", "family", "compared_to", "self"):
            with self.subTest(mutation=mutation):
                graph, sources = deepcopy(self.graph), deepcopy(self.sources)
                state = next(n for n in graph["nodes"] if n["id"] == STATE)
                note = sources["revisions"]["fixture:canal-state-design@1"]["change-note"]
                if mutation == "missing":
                    del sources["revisions"]["fixture:canal-state-design@1"]["change-note"]
                elif mutation == "relation":
                    state["variant_of"] = None
                elif mutation == "self":
                    state["variant_of"]["family"] = STATE
                elif mutation == "family":
                    note[mutation] = MIX
                elif mutation == "compared_to":
                    note[mutation] = state["design"]
                elif mutation == "retained":
                    note[mutation] = []
                else:
                    note[mutation] = CONVOLUTION
                with self.assertRaises(ValueError):
                    validate_fixture(graph, sources)

    def test_source_backed_historical_name_keeps_the_family_id(self):
        validate_fixture(self.graph, self.sources)
        mix = self.nodes[MIX]
        self.assertEqual(mix["label"], "Canal Mix")
        alias, = mix["aliases"]
        self.assertEqual(alias["label"], "Canal Pilot")
        note = read_evidence(self.sources, alias["evidence"])
        self.assertEqual(
            note["previous_design"],
            {"revision": "fixture:canal-design@1", "locator": "composition"},
        )
        previous = read_evidence(self.sources, note["previous_design"])
        self.assertEqual(previous["family"], mix["id"])
        self.assertEqual(previous["label"], alias["label"])
        self.assertEqual(self.nodes[STATE]["aliases"], [])

    def test_rename_rejects_changed_historical_composition(self):
        self.sources["revisions"]["fixture:canal-design@1"]["composition"]["components"] = [STATE_MIXER]
        with self.assertRaisesRegex(ValueError, "rename composition differs"):
            validate_fixture(self.graph, self.sources)

    def test_models_in_the_same_family_keep_separate_training_and_evaluation(self):
        validate_fixture(self.graph, self.sources)
        first, second = self.nodes[CANAL_A], self.nodes[CANAL_B]
        self.assertEqual(first["family"], MIX)
        self.assertEqual(second["family"], MIX)

        self.assertNotEqual(first["training"], second["training"])
        training_a = read_evidence(self.sources, first["training"])
        training_b = read_evidence(self.sources, second["training"])
        self.assertEqual(training_a["artifact"], CANAL_A)
        self.assertEqual(training_b["artifact"], CANAL_B)
        self.assertNotEqual(training_a["dataset"], training_b["dataset"])
        self.assertNotEqual(training_a["recipe"], training_b["recipe"])

        self.assertNotEqual(first["evaluation"], second["evaluation"])
        evaluation_a = read_evidence(self.sources, first["evaluation"])
        evaluation_b = read_evidence(self.sources, second["evaluation"])
        self.assertEqual(evaluation_a["artifact"], CANAL_A)
        self.assertEqual(evaluation_b["artifact"], CANAL_B)
        self.assertNotEqual(evaluation_a["protocol"], evaluation_b["protocol"])
        self.assertNotEqual(evaluation_a["metric"], evaluation_b["metric"])
        self.assertIsNone(evaluation_a["result"])
        self.assertIsNone(evaluation_b["result"])

    def test_similar_variant_cannot_borrow_a_historical_name(self):
        self.nodes[STATE]["aliases"] = deepcopy(self.nodes[MIX]["aliases"])
        with self.assertRaisesRegex(ValueError, "rename evidence does not match"):
            validate_fixture(self.graph, self.sources)

    def test_trained_artifact_cannot_borrow_sibling_evidence(self):
        for role in ("training", "evaluation"):
            with self.subTest(role=role):
                first, second = self.nodes[CANAL_A], self.nodes[CANAL_B]
                original_citation = first[role]
                first[role] = second[role]
                try:
                    with self.assertRaisesRegex(ValueError, f"{role} evidence does not match"):
                        validate_fixture(self.graph, self.sources)
                finally:
                    first[role] = original_citation

    def test_trained_artifact_cannot_change_family_on_overlap(self):
        self.nodes[CANAL_A]["family"] = STATE
        with self.assertRaisesRegex(ValueError, "training evidence does not match"):
            validate_fixture(self.graph, self.sources)

    def test_family_cannot_inherit_training_evidence_from_artifact(self):
        self.nodes[MIX]["training"] = self.nodes[CANAL_A]["training"]
        with self.assertRaisesRegex(ValueError, "unexpected fields for architecture_family"):
            validate_fixture(self.graph, self.sources)

    def test_similarity_cannot_be_admitted_as_identity_or_behavior(self):
        for predicate in ("same_as", "same_behavior_as"):
            with self.subTest(predicate=predicate):
                graph = deepcopy(self.graph)
                graph["edges"].append({
                    "id": "fixture:edge:inferred",
                    "predicate": predicate,
                    "subject": MIX,
                    "object": STATE,
                    "evidence": self.nodes[MIX]["design"],
                })
                with self.assertRaisesRegex(ValueError, "only has_component edges are supported"):
                    validate_fixture(graph, self.sources)

    def test_has_component_requires_family_to_component_endpoints(self):
        for field, wrong_endpoint in (("subject", CANAL_A), ("object", STATE)):
            with self.subTest(field=field):
                graph = deepcopy(self.graph)
                graph["edges"][0][field] = wrong_endpoint
                with self.assertRaisesRegex(ValueError, "requires architecture_family -> component"):
                    validate_fixture(graph, self.sources)

    def test_shared_block_does_not_supply_an_uncited_component(self):
        self.graph["edges"].append({
            "id": "fixture:edge:state-inferred-attention",
            "subject": STATE,
            "predicate": "has_component",
            "object": ATTENTION,
            "evidence": self.nodes[STATE]["design"],
        })
        with self.assertRaisesRegex(ValueError, "component is absent from cited composition"):
            validate_fixture(self.graph, self.sources)

    def test_previous_or_other_family_revision_cannot_support_current_edge(self):
        for revision in ("fixture:canal-design@1", "fixture:canal-state-design@1"):
            with self.subTest(revision=revision):
                graph = deepcopy(self.graph)
                shared_block_edge = next(
                    edge for edge in graph["edges"]
                    if edge["subject"] == MIX and edge["object"] == CONVOLUTION
                )
                shared_block_edge["evidence"]["revision"] = revision
                with self.assertRaisesRegex(ValueError, "must cite its subject's exact design"):
                    validate_fixture(graph, self.sources)

    def test_declared_composition_cannot_lose_a_block(self):
        self.graph["edges"].pop()
        with self.assertRaisesRegex(ValueError, "missing edges for cited composition"):
            validate_fixture(self.graph, self.sources)

    def test_duplicate_edge_cannot_be_reintroduced_with_another_id(self):
        duplicate = deepcopy(self.graph["edges"][0])
        duplicate["id"] = "fixture:edge:duplicate"
        self.graph["edges"].append(duplicate)
        with self.assertRaisesRegex(ValueError, "duplicate component edge"):
            validate_fixture(self.graph, self.sources)

    def test_model_evidence_locator_must_resolve(self):
        self.nodes[CANAL_A]["evaluation"]["locator"] = "missing"
        with self.assertRaisesRegex(ValueError, "unresolved fixture citation"):
            validate_fixture(self.graph, self.sources)

    def test_synthetic_marker_required_on_graph_and_source_bundle(self):
        for document in ("graph", "sources"):
            with self.subTest(document=document):
                graph, sources = deepcopy(self.graph), deepcopy(self.sources)
                selected = graph if document == "graph" else sources
                selected["synthetic"] = False
                with self.assertRaisesRegex(ValueError, "expected synthetic PAPER-06.03"):
                    validate_fixture(graph, sources)


if __name__ == "__main__":
    unittest.main()
