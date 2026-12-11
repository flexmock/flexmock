"""Regression coverage for partial argument expectations."""

import re

from flexmock import flexmock


class NameLookup:
    """An example of a callable that accepts independent argument groups."""

    def find(self, *_parts: str | int, last_name: str, **_metadata: str) -> str:
        """Return the last name from the lookup."""
        return last_name


def test_with_args_covering_matches_a_subset_of_the_call() -> None:
    """Require distinct positional matches as well as named keyword matches."""
    lookup = NameLookup()
    mock = flexmock(lookup)
    mock.should_receive("find").and_return("unmatched")
    expectation = mock.should_receive("find")
    # Compare against exact matching on versions without the covering matcher.
    match = getattr(expectation, "with_args_covering", expectation.with_args)
    match(str, re.compile("^marker$"), last_name="Ford").and_return("matched")

    assert lookup.find(0, "marker", "first", last_name="Ford", region="north") == "matched"
    assert lookup.find("marker", 0, last_name="Ford", region="north") == "unmatched"
    assert lookup.find("first", "marker", last_name="Dent") == "unmatched"
