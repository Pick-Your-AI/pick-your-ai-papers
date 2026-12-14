"""PAPER-02.02 Directive 29 private synthetic fixture, edition 1."""

from dataclasses import dataclass
import re
import unittest
from urllib.parse import unquote


DOI_A = "10.999999/synthetic.crossref-a"
DOI_B = "10.999999/synthetic.crossref-b"

# Hand-authored Crossref-shaped message fragments.
RECORDS = (
    (
        "fixture-year",
        {"DOI": "10.999999/Synthetic.Crossref-A", "published": {"date-parts": [[2021]]}},
    ),
    (
        "fixture-month",
        {
            "DOI": "https://doi.org/10.999999%2Fsynthetic.crossref-a",
            "published": {"date-parts": [[2022, 8]]},
        },
    ),
    (
        "fixture-repeat",
        {"DOI": "10.999999/Synthetic.Crossref-A", "published": {"date-parts": [[2021]]}},
    ),
    ("fixture-undated", {"DOI": "doi: 10.999999/SYNTHETIC.CROSSREF-A"}),
    (
        "fixture-day",
        {"DOI": DOI_B, "published": {"date-parts": [[2022, 8, 12]]}},
    ),
)


@dataclass(frozen=True)
class Observation:
    fixture_id: str
    raw_doi: str
    reported_date_parts: tuple[int, ...] | None


def normalize_fixture_doi(raw_doi: str) -> str | None:
    value = raw_doi.strip()
    resolver = "https://doi.org/"
    if value.lower().startswith(resolver):
        value = unquote(value[len(resolver) :])
    elif value.lower().startswith("doi:"):
        value = value[4:].strip()

    # Lexical matching is limited to the forms exercised by this fixture.
    if re.fullmatch(r"10\.[0-9]{4,9}/[a-z0-9._/-]+", value, re.IGNORECASE | re.ASCII):
        return value.lower()
    return None


def group_observations(records):
    groups: dict[str, list[Observation]] = {}
    for fixture_id, message in records:
        raw_doi = message["DOI"]
        doi = normalize_fixture_doi(raw_doi)
        if doi is None:
            raise ValueError(f"{fixture_id} uses a DOI outside this fixture's forms")

        date_parts = None
        if "published" in message:
            (reported_parts,) = message["published"]["date-parts"]
            date_parts = tuple(reported_parts)

        groups.setdefault(doi, []).append(Observation(fixture_id, raw_doi, date_parts))
    return groups


class CrossrefFixtureTests(unittest.TestCase):
    def test_normalizes_bare_prefixed_and_resolver_doi_spellings(self):
        for raw_doi in (
            "  10.999999/Synthetic.Crossref-A  ",
            "DOI: 10.999999/synthetic.crossref-a",
            "https://DOI.ORG/10.999999%2FSYNTHETIC.CROSSREF-A",
        ):
            with self.subTest(raw_doi=raw_doi):
                self.assertEqual(normalize_fixture_doi(raw_doi), DOI_A)

    def test_out_of_fixture_spellings_have_no_normalized_doi(self):
        for raw_doi in (
            "Fictional report A",
            "10.999999/",
            "https://doi.org.invalid/10.999999/synthetic.crossref-a",
        ):
            with self.subTest(raw_doi=raw_doi):
                self.assertIsNone(normalize_fixture_doi(raw_doi))

    def test_duplicate_doi_observations_keep_ids_and_raw_spellings(self):
        groups = group_observations(RECORDS)
        self.assertEqual(set(groups), {DOI_A, DOI_B})
        self.assertEqual(
            [(item.fixture_id, item.raw_doi) for item in groups[DOI_A]],
            [
                ("fixture-year", "10.999999/Synthetic.Crossref-A"),
                ("fixture-month", "https://doi.org/10.999999%2Fsynthetic.crossref-a"),
                ("fixture-repeat", "10.999999/Synthetic.Crossref-A"),
                ("fixture-undated", "doi: 10.999999/SYNTHETIC.CROSSREF-A"),
            ],
        )

    def test_conflicting_partial_dates_keep_their_reported_components(self):
        observations = group_observations(RECORDS)[DOI_A]
        dates = {item.fixture_id: item.reported_date_parts for item in observations}
        self.assertEqual(dates["fixture-year"], (2021,))
        self.assertEqual(dates["fixture-repeat"], (2021,))
        self.assertEqual(dates["fixture-month"], (2022, 8))

    def test_missing_date_stays_unknown_and_full_date_keeps_day(self):
        groups = group_observations(RECORDS)
        dates = {item.fixture_id: item.reported_date_parts for item in groups[DOI_A]}
        self.assertIsNone(dates["fixture-undated"])
        self.assertEqual(
            groups[DOI_B],
            [Observation("fixture-day", DOI_B, (2022, 8, 12))],
        )


if __name__ == "__main__":
    unittest.main()
