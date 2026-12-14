"""Check a fictional source chronology; this does not verify historical facts."""
import json
from pathlib import Path


def check(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if data.get("mode") != "fictional":
        raise ValueError("fixture must be fictional")
    sources = data["sources"]
    by_id = {source["id"]: source for source in sources}
    if len(by_id) != len(sources):
        raise ValueError("duplicate source")
    expected = {"publication": "archival_record", "interpretation": "later_interpretation"}
    for event in data["events"]:
        source = by_id[event["source"]]
        if source["type"] != expected[event["kind"]]:
            raise ValueError("event and source type differ")
        if not source["locator"] or not source["statement"] or event["date"] != source["date"]:
            raise ValueError("event needs a dated, locatable source")
        if event["kind"] == "publication" and not event.get("doi") and not event.get("alternate_locator"):
            raise ValueError("a work without a DOI needs an alternate lead")
    return data


if __name__ == "__main__":
    import sys
    check(sys.argv[1])
    print("fictional chronology passed")
