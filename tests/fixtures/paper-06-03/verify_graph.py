"""Check the isolated PAPER-06.03 graph against its local synthetic evidence."""

import json
from pathlib import Path
import sys


NODE_FIELDS = {
    "architecture_family": {"design", "aliases", "variant_of"},
    "component": {"category", "evidence"},
    "trained_artifact": {"family", "training", "evaluation"},
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_evidence(sources, citation):
    require(citation.keys() == {"revision", "locator"}, "expected a revision and locator")
    revision, locator = citation["revision"], citation["locator"]
    try:
        return sources["revisions"][revision][locator]
    except KeyError:
        raise ValueError(f"unresolved fixture citation: {revision}/{locator}") from None


def check_aliases(node, sources):
    for alias in node["aliases"]:
        citation = alias["evidence"]
        rename = read_evidence(sources, citation)
        matches_current_design = (
            citation["revision"] == node["design"]["revision"]
            and rename["kind"] == "rename"
            and rename["family"] == node["id"]
            and rename["old_label"] == alias["label"]
            and rename["new_label"] == node["label"]
        )
        require(matches_current_design, f"rename evidence does not match {node['id']}")
        historical_citation = rename["previous_design"]
        history = read_evidence(sources, historical_citation)
        matches_previous_design = (
            historical_citation["revision"] != citation["revision"]
            and history["kind"] == "composition"
            and history["family"] == node["id"]
            and history["label"] == alias["label"]
        )
        require(matches_previous_design, f"earlier name evidence does not match {node['id']}")
        current = read_evidence(sources, node["design"])
        require(set(history["components"]) == set(current["components"]),
                f"rename composition differs for {node['id']}")


def validate_fixture(graph, sources):
    for document in (graph, sources):
        require(
            document["fixture"] == "PAPER-06.03" and document["synthetic"] is True,
            "expected synthetic PAPER-06.03 fixture",
        )
    require(graph.keys() == {"fixture", "synthetic", "nodes", "edges"}, "unexpected graph fields")

    nodes = {}
    for node in graph["nodes"]:
        node_id, kind = node["id"], node["kind"]
        require(node_id.startswith("fixture:") and node_id not in nodes, f"invalid node ID: {node_id}")
        require(kind in NODE_FIELDS, f"unsupported node kind: {kind}")
        require(
            node.keys() == {"id", "kind", "label"} | NODE_FIELDS[kind],
            f"unexpected fields for {kind}: {node_id}",
        )
        nodes[node_id] = node

    require(sum(node["variant_of"] is not None for node in nodes.values()
                if node["kind"] == "architecture_family") == 1,
            "fixture must declare its variant relation")

    expected_edges = set()
    for node_id, node in nodes.items():
        kind = node["kind"]
        if kind == "architecture_family":
            design = read_evidence(sources, node["design"])
            require(
                (design["kind"], design["family"], design["label"])
                == ("composition", node_id, node["label"]),
                f"design evidence does not match {node_id}",
            )
            check_aliases(node, sources)
            variant = node["variant_of"]
            if variant is not None:
                require(variant.keys() == {"family", "evidence"}, "unexpected variant fields")
                other_id = variant["family"]
                other = nodes.get(other_id, {})
                require(other_id != node_id and other.get("kind") == "architecture_family",
                        f"variant must reference a distinct family: {node_id}")
                note = read_evidence(sources, variant["evidence"])
                require(variant["evidence"]["revision"] == node["design"]["revision"]
                        and note["kind"] == "variant_note" and note["family"] == node_id
                        and note["compared_to"] == other["design"],
                        f"variant evidence does not match {node_id}")
                other_design = read_evidence(sources, other["design"])
                before, after = set(other_design["components"]), set(design["components"])
                require(before - after == {note["removed"]}
                        and after - before == {note["added"]}
                        and before & after == set(note["retained"]),
                        f"variant composition differs for {node_id}")
            expected_edges.update((node_id, block) for block in design["components"])
        elif kind == "component":
            note = read_evidence(sources, node["evidence"])
            require(
                (note["kind"], note["component"], note["label"], note["category"])
                == ("component", node_id, node["label"], node["category"]),
                f"component evidence does not match {node_id}",
            )
        else:
            family = node["family"]
            require(
                nodes.get(family, {}).get("kind") == "architecture_family",
                f"trained artifact must name an architecture family: {node_id}",
            )
            for role in ("training", "evaluation"):
                record = read_evidence(sources, node[role])
                require(
                    (record["kind"], record["artifact"], record["family"], record["label"])
                    == (role, node_id, family, node["label"]),
                    f"{role} evidence does not match {node_id}",
                )

    observed_edges = set()
    edge_ids = set()
    for edge in graph["edges"]:
        require(
            edge.keys() == {"id", "predicate", "subject", "object", "evidence"},
            "unexpected component edge fields",
        )
        require(edge["predicate"] == "has_component", "only has_component edges are supported")
        edge_id = edge["id"]
        require(
            edge_id.startswith("fixture:") and edge_id not in edge_ids and edge_id not in nodes,
            f"invalid edge ID: {edge_id}",
        )
        edge_ids.add(edge_id)
        subject, component = edge["subject"], edge["object"]
        require(
            nodes.get(subject, {}).get("kind") == "architecture_family"
            and nodes.get(component, {}).get("kind") == "component",
            "has_component requires architecture_family -> component",
        )
        require(
            edge["evidence"] == nodes[subject]["design"],
            f"edge must cite its subject's exact design revision and locator: {edge_id}",
        )
        pair = (subject, component)
        require(pair in expected_edges, f"component is absent from cited composition: {edge_id}")
        require(pair not in observed_edges, f"duplicate component edge: {edge_id}")
        observed_edges.add(pair)

    missing = sorted(expected_edges - observed_edges)
    require(not missing, f"missing edges for cited composition: {missing}")


def load_fixture():
    directory = Path(__file__).resolve().parent
    graph = json.loads((directory / "graph.json").read_text(encoding="utf-8"))
    sources = json.loads((directory / "fixture-sources.json").read_text(encoding="utf-8"))
    return graph, sources


def main():
    try:
        graph, sources = load_fixture()
        validate_fixture(graph, sources)
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as error:
        print(f"Fixture rejected: {error}", file=sys.stderr)
        return 1
    print(f"PASS synthetic PAPER-06.03: {len(graph['nodes'])} nodes, "
          f"{len(graph['edges'])} source-bound has_component edges")
    return 0


if __name__ == "__main__":
    sys.exit(main())
