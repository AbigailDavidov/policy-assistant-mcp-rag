"""Lexical retrieval and optional expansion through explicit policy references."""

import json
import re
from pathlib import Path

POLICIES = {
    row["id"]: row
    for row in json.loads(Path(__file__).with_name("policies.json").read_text(encoding="utf-8"))
}
STOP_WORDS = set("a an and are can do for from how i in is it of on or the to what when where who with".split())


def tokenize(text):
    return set(re.findall(r"\b[a-z0-9]+\b", text.lower())) - STOP_WORDS


def search(query: str, limit: int = 2, expand_graph: bool = False) -> list[dict]:
    if not 1 <= limit <= 5:
        raise ValueError("limit must be between 1 and 5")
    query_tokens = tokenize(query)
    ranked = []
    for policy in POLICIES.values():
        title_matches = query_tokens & tokenize(policy["title"])
        body_matches = query_tokens & tokenize(policy["text"])
        score = 2 * len(title_matches) + len(body_matches)
        if score:
            ranked.append((score, policy["id"]))
    ranked.sort(key=lambda entry: (-entry[0], entry[1]))
    seed_ids = [policy_id for _, policy_id in ranked[:limit]]
    results = [{**POLICIES[policy_id], "retrieval": "lexical"} for policy_id in seed_ids]

    if expand_graph:
        seen = set(seed_ids)
        for seed_id in seed_ids:
            for target_id in POLICIES[seed_id]["references"]:
                if target_id not in seen:
                    results.append({
                        **POLICIES[target_id],
                        "retrieval": "graph",
                        "linked_from": seed_id,
                    })
                    seen.add(target_id)
    return results
