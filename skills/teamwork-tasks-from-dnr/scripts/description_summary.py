#!/usr/bin/env python3
"""
description_summary — tasklist description helper.

Since 1.9.0 a tasklist description is only a short summary written by the
extraction step (a few sentences or a handful of `•` bullets, no `** … **`
markers, at most 4000 characters). Acceptance criteria live in the tasks, so
nothing is appended any more. The function is kept so `json_to_md.py` and
`json_to_xlsx.py` still share one code path and stay byte-identical.
"""
from __future__ import annotations


def append_summary_to_description(tasklist: dict, language: str = "sk") -> str:
    """Return the tasklist description unchanged (trailing whitespace trimmed).

    `language` is accepted for backwards compatibility and ignored.
    """
    return (tasklist.get("description") or "").rstrip()
