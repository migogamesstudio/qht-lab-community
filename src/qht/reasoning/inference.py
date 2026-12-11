
"""
QHT Lab - Grounded Inference Engine.

Module: qht.reasoning.inference
Version: 0.1.0
Architecture: QHT-AR-002
Target profile: QHT-MC005-RP002
Status: CANDIDATE_UNAPPROVED

Research basis:
    QHT-M-003
    QHT-M-004
    QHT-M-007
    QHT-M-008
    QHT-M-009
    QHT-M-010
    QHT-SR-002
    QHT-SR-005
    QHT-AR-002, Section 21

Methodological inspiration:
    Verification before judgment.
    Evidence before conclusions.
    Recognition of uncertainty.
    Objective treatment of opposing evidence.
    Preservation of historical accountability.

Inference model:
    Finite conjunction of explicit signed premises
    implies one explicit signed conclusion.

Restrictions:
    No circular inference.
    No implicit negation.
    No contraposition.
    No inference from conflicted premises.
    No unsupported assumptions.
    No invented independent origins.
    No executable rule content.
    No financial or operational authority.

Trust boundary:
    Rules, policies, manifests and expected input bindings
    must originate from independently governed authorities.

    Fingerprint matching does not authenticate authorities.

Resource boundary:
    This module implements a candidate logical work counter.
    It does not establish hard CPU, memory or OS isolation.
"""

from hashlib import sha256
from heapq import heappop, heappush
from typing import Final

from ..core.contracts import build_restricted_boundary

from ..core.context import (
    validate_context,
    parse_explicit_utc,
)

from ..evidence.identity import (
    build_comparison_representation,
    build_evidence_reference,
    parse_evidence_reference,
    is_valid_identifier,
)

from ..evidence.admission import (
    PROPOSITION_REQUIRED_FIELDS,
    has_exact_fields,
    is_identifier_list,
    is_limitations_list,
)

from .propositions import (
    determine_proposition_state,
    evaluate_proposition,
    is_valid_binding,
)


# ============================================================
# 01. MODULE IDENTITY
# ============================================================

MODULE_ID: Final[str] = "QHT-REASONING-INFERENCE"
MODULE_VERSION: Final[str] = "0.1.0"
ARCHITECTURE_ID: Final[str] = "QHT-AR-002"
READINESS_PROFILE: Final[str] = "QHT-MC005-RP002"
CONTRACT_STATUS: Final[str] = "CANDIDATE_UNAPPROVED"

SIGNS: Final[tuple[str, ...]] = (
    "TRUE",
    "FALSE",
)

BINDING_VERSION: Final[str] = (
    "QHT-INFERENCE-INPUT-0.1"
)


# ============================================================
# 02. INHERITED SR002 INFERENCE RULE CONTRACT
# ============================================================

RULE_REQUIRED_FIELDS: Final[tuple[str, ...]] = (
    "rule_id",
    "rule_version",
    "signed_premise_keys",
    "signed_conclusion_key",
    "allowed_purpose",
    "scope_id",
    "valid_from",
    "valid_until",
    "assumption_ids",
    "limitations",
)


# ============================================================
# 03. CANDIDATE IMPLEMENTATION CONTRACTS
# ============================================================

SIGNED_KEY_FIELDS: Final[tuple[str, ...]] = (
    "proposition_id",
    "sign",
)

RULE_MANIFEST_FIELDS: Final[tuple[str, ...]] = (
    "context_ref",
    "rule_set_id",
    "rule_set_version",
    "fixture_authority_reference",
    "rules",
)


# ============================================================
# 04. DIAGNOSTIC INVENTORY
# ============================================================

INFERENCE_REASON_CODES: Final[tuple[str, ...]] = (
    "INFERENCE_CONTEXT_INVALID",
    "INFERENCE_AUTHORITY_MISMATCH",
    "INFERENCE_INPUT_INVALID",
    "INFERENCE_INPUT_BINDING_INVALID",
    "INFERENCE_INPUT_BINDING_MISMATCH",
    "INFERENCE_BUDGET_INVALID",
    "INFERENCE_WORK_BUDGET_EXHAUSTED",
    "INFERENCE_CATALOG_INVALID",
    "INFERENCE_SUPPORT_POLICY_INVALID",
    "INFERENCE_SUPPORT_POLICY_MISSING",
    "INFERENCE_SUPPORT_POLICY_DUPLICATE",
    "INFERENCE_RULE_MANIFEST_INVALID",
    "INFERENCE_RULE_SET_MISMATCH",
    "INFERENCE_RULE_INVALID",
    "INFERENCE_RULE_ID_DUPLICATE",
    "INFERENCE_PREMISE_EMPTY",
    "INFERENCE_PREMISE_DUPLICATE",
    "INFERENCE_PROPOSITION_UNKNOWN",
    "INFERENCE_RULE_CYCLE",
    "INFERENCE_RULE_PURPOSE_MISMATCH",
    "INFERENCE_RULE_SCOPE_MISMATCH",
    "INFERENCE_RULE_NOT_YET_VALID",
    "INFERENCE_RULE_EXPIRED",
    "INFERENCE_ASSUMPTION_UNRESOLVED",
    "INFERENCE_DIRECT_CONTEXT_INVALID",
    "INFERENCE_DIRECT_RESULT_INVALID",
    "INFERENCE_PREMISE_UNSUPPORTED",
    "INFERENCE_PREMISE_CONFLICTED",
    "INFERENCE_PREMISE_MATERIAL_BLOCKER",
    "INFERENCE_PREMISE_ORIGINS_UNRESOLVED",
    "INFERENCE_DERIVED_OPPOSITION_UNRESOLVED",
    "MATERIAL_CONFLICT",
    "MATERIALITY_UNRESOLVED",
    "OPPOSING_ELIGIBLE_SUPPORT",
)

STANDARD_LIMITATIONS: Final[tuple[str, ...]] = (
    "Restricted synthetic inference only.",
    "Trusted authority authentication remains external.",
    "Input fingerprints do not establish authenticity.",
    "Rules require independent semantic review.",
    "Signed support does not establish absolute truth.",
    "Independent support counts are conservative.",
    "Assumption-dependent rules remain unresolved.",
    "Materiality of derived opposition requires review.",
    "Logical work limits do not establish OS isolation.",
    "No religious or financial eligibility is established.",
    "No operational or financial authority is granted.",
)


# ============================================================
# 05. BASIC HELPERS
# ============================================================

def unique_codes(codes: list[str]) -> list[str]:
    """Preserve distinct diagnostic codes."""

    return list(dict.fromkeys(codes))


def same_representation(
    left: object,
    right: object,
) -> bool:
    """Compare candidate documentary representations."""

    try:
        return (
            build_comparison_representation(left)
            == build_comparison_representation(right)
        )

    except (
        TypeError,
        ValueError,
        OverflowError,
        RecursionError,
    ):
        return False


def build_digest(value: object) -> str:
    """Create a candidate content-binding fingerprint."""

    representation = build_comparison_representation(
        value
    )

    return sha256(
        representation.encode("utf-8")
    ).hexdigest()


def parse_signed_key(
    key: object,
) -> tuple[str, str]:
    """Resolve an explicit signed proposition reference."""

    if not has_exact_fields(
        key,
        SIGNED_KEY_FIELDS,
    ):
        raise ValueError(
            "Invalid signed proposition key."
        )

    proposition_id = key["proposition_id"]
    sign = key["sign"]

    if not is_valid_identifier(proposition_id):
        raise ValueError(
            "Invalid proposition identity."
        )

    if type(sign) is not str or sign not in SIGNS:
        raise ValueError(
            "Invalid explicit proposition sign."
        )

    return proposition_id, sign


def build_signed_key(
    proposition_id: str,
    sign: str,
) -> dict[str, str]:

    return {
        "proposition_id": proposition_id,
        "sign": sign,
    }


def build_rule_reference(
    rule: dict,
) -> dict[str, str]:

    return {
        "rule_id": rule["rule_id"],
        "rule_version": rule["rule_version"],
    }


# ============================================================
# 06. CANDIDATE LOGICAL WORK BUDGET
#
# No default unlimited budget.
# No automatic expansion.
# ============================================================

def build_work_budget(
    maximum_work_units: object,
) -> dict[str, int]:

    if (
        type(maximum_work_units) is not int
        or maximum_work_units <= 0
    ):
        raise ValueError(
            "A positive work budget is required."
        )

    return {
        "maximum_work_units": maximum_work_units,
        "consumed_work_units": 0,
    }


def charge_work(
    budget: dict[str, int],
    units: int = 1,
) -> None:

    if type(units) is not int or units <= 0:
        raise ValueError(
            "Invalid logical work charge."
        )

    proposed = (
        budget["consumed_work_units"] + units
    )

    if proposed > budget["maximum_work_units"]:
        raise TimeoutError(
            "INFERENCE_WORK_BUDGET_EXHAUSTED"
        )

    budget["consumed_work_units"] = proposed


def describe_budget(
    budget: dict[str, int] | None,
) -> dict | None:

    if budget is None:
        return None

    return {
        **budget,

        "remaining_work_units": (
            budget["maximum_work_units"]
            - budget["consumed_work_units"]
        ),

        "automatic_expansion_allowed": False,

        "hard_resource_enforcement_established": False,
    }


# ============================================================
# 07. COMMON INPUT BINDING
#
# Expected binding must be established independently.
#
# The binding includes rule and support policies so
# changes cannot silently retain the same evaluation
# identity.
# ============================================================

def build_inference_input_binding(
    *,
    context: dict,
    trusted_configuration: dict,
    source_manifest: list,
    verification_profile: dict,
    support_policies: list,
    evidence_records: list,
    response_bundles: list,
    rule_manifest: dict,
    maximum_work_units: int,
) -> str:

    return build_digest({
        "binding_version": BINDING_VERSION,
        "context": context,
        "trusted_configuration": (
            trusted_configuration
        ),
        "source_manifest": source_manifest,
        "verification_profile": verification_profile,
        "support_policies": support_policies,
        "evidence_records": evidence_records,
        "response_bundles": response_bundles,
        "rule_manifest": rule_manifest,
        "maximum_work_units": maximum_work_units,
    })


# ============================================================
# 08. PROPOSITION CATALOG INDEX
# ============================================================

def index_proposition_catalog(
    catalog: object,
) -> tuple[dict, list[str]]:

    if type(catalog) is not list or not catalog:
        return {}, ["INFERENCE_CATALOG_INVALID"]

    indexed = {}
    semantic_keys = set()

    for proposition in catalog:

        if not has_exact_fields(
            proposition,
            PROPOSITION_REQUIRED_FIELDS,
        ):
            return {}, ["INFERENCE_CATALOG_INVALID"]

        if not all(
            is_valid_identifier(value)
            for value in proposition.values()
        ):
            return {}, ["INFERENCE_CATALOG_INVALID"]

        proposition_id = proposition[
            "proposition_id"
        ]

        semantic_key = tuple(
            proposition[field]
            for field in PROPOSITION_REQUIRED_FIELDS
            if field != "proposition_id"
        )

        if (
            proposition_id in indexed
            or semantic_key in semantic_keys
        ):
            return {}, ["INFERENCE_CATALOG_INVALID"]

        indexed[proposition_id] = proposition.copy()

        semantic_keys.add(semantic_key)

    return indexed, []


# ============================================================
# 09. SUPPORT POLICY INVENTORY
#
# Every declared proposition receives an independently
# supplied support policy in this candidate implementation.
#
# Missing thresholds are not automatically replaced.
# ============================================================

def index_support_policies(
    policies: object,
    catalog: dict,
    authority_ref: str,
) -> tuple[dict, list[str]]:

    if type(policies) is not list:
        return {}, [
            "INFERENCE_SUPPORT_POLICY_INVALID"
        ]

    indexed = {}
    reasons = []

    for policy in policies:

        if type(policy) is not dict:

            reasons.append(
                "INFERENCE_SUPPORT_POLICY_INVALID"
            )

            continue

        proposition_id = policy.get(
            "proposition_id"
        )

        if (
            not is_valid_identifier(proposition_id)
            or proposition_id not in catalog
        ):

            reasons.append(
                "INFERENCE_SUPPORT_POLICY_INVALID"
            )

            continue

        if proposition_id in indexed:

            reasons.append(
                "INFERENCE_SUPPORT_POLICY_DUPLICATE"
            )

            continue

        if policy.get(
            "fixture_authority_reference"
        ) != authority_ref:

            reasons.append(
                "INFERENCE_AUTHORITY_MISMATCH"
            )

            continue

        indexed[proposition_id] = policy

    if set(indexed) != set(catalog):

        reasons.append(
            "INFERENCE_SUPPORT_POLICY_MISSING"
        )

    return indexed, unique_codes(reasons)


# ============================================================
# 10. RULE STRUCTURE VALIDATION
# ============================================================

def validate_rule_structure(
    rule: object,
    catalog: dict,
) -> list[str]:

    if not has_exact_fields(
        rule,
        RULE_REQUIRED_FIELDS,
    ):
        return ["INFERENCE_RULE_INVALID"]

    reasons = []

    for field in (
        "rule_id",
        "rule_version",
        "allowed_purpose",
        "scope_id",
    ):

        if not is_valid_identifier(rule[field]):

            reasons.append(
                "INFERENCE_RULE_INVALID"
            )

    if not is_identifier_list(
        rule["assumption_ids"],
        allow_empty=True,
    ):

        reasons.append(
            "INFERENCE_RULE_INVALID"
        )

    if not is_limitations_list(
        rule["limitations"]
    ):

        reasons.append(
            "INFERENCE_RULE_INVALID"
        )

    try:

        valid_from = parse_explicit_utc(
            rule["valid_from"]
        )

        valid_until = parse_explicit_utc(
            rule["valid_until"]
        )

        if valid_from >= valid_until:

            reasons.append(
                "INFERENCE_RULE_INVALID"
            )

    except (
        TypeError,
        ValueError,
        OverflowError,
    ):

        reasons.append(
            "INFERENCE_RULE_INVALID"
        )

    premises = rule["signed_premise_keys"]

    if type(premises) is not list:

        reasons.append(
            "INFERENCE_RULE_INVALID"
        )

        return unique_codes(reasons)

    if not premises:

        reasons.append(
            "INFERENCE_PREMISE_EMPTY"
        )

    seen_premises = set()

    for premise in premises:

        try:
            key = parse_signed_key(premise)

        except (TypeError, ValueError):

            reasons.append(
                "INFERENCE_RULE_INVALID"
            )

            continue

        if key in seen_premises:

            reasons.append(
                "INFERENCE_PREMISE_DUPLICATE"
            )

        seen_premises.add(key)

        if key[0] not in catalog:

            reasons.append(
                "INFERENCE_PROPOSITION_UNKNOWN"
            )

    try:

        conclusion_id, _ = parse_signed_key(
            rule["signed_conclusion_key"]
        )

        if conclusion_id not in catalog:

            reasons.append(
                "INFERENCE_PROPOSITION_UNKNOWN"
            )

    except (TypeError, ValueError):

        reasons.append(
            "INFERENCE_RULE_INVALID"
        )

    return unique_codes(reasons)


# ============================================================
# 11. RULE MANIFEST VALIDATION
# ============================================================

def validate_rule_manifest(
    rule_manifest: object,
    context: dict,
    catalog: dict,
    authority_ref: str,
) -> list[str]:

    if not has_exact_fields(
        rule_manifest,
        RULE_MANIFEST_FIELDS,
    ):
        return [
            "INFERENCE_RULE_MANIFEST_INVALID"
        ]

    reasons = []

    if not same_representation(
        rule_manifest["context_ref"],
        context,
    ):

        reasons.append(
            "INFERENCE_CONTEXT_INVALID"
        )

    if (
        rule_manifest["rule_set_id"]
        != context["rule_set_id"]
        or rule_manifest["rule_set_version"]
        != context["rule_set_version"]
    ):

        reasons.append(
            "INFERENCE_RULE_SET_MISMATCH"
        )

    if (
        rule_manifest["fixture_authority_reference"]
        != authority_ref
    ):

        reasons.append(
            "INFERENCE_AUTHORITY_MISMATCH"
        )

    rules = rule_manifest["rules"]

    if type(rules) is not list:

        reasons.append(
            "INFERENCE_RULE_MANIFEST_INVALID"
        )

        return unique_codes(reasons)

    seen_ids = set()

    for rule in rules:

        rule_reasons = validate_rule_structure(
            rule,
            catalog,
        )

        reasons.extend(rule_reasons)

        if rule_reasons:
            continue

        rule_id = rule["rule_id"]

        # Exactly one active version per rule identity.

        if rule_id in seen_ids:

            reasons.append(
                "INFERENCE_RULE_ID_DUPLICATE"
            )

        seen_ids.add(rule_id)

    return unique_codes(reasons)


# ============================================================
# 12. DEPENDENCY GRAPH
#
# Graph nodes represent complete proposition identities.
#
# Positive and negative signs share the same graph node.
# This prevents cycles hidden through opposite signs.
# ============================================================

def construct_dependency_graph(
    rule_manifest: dict,
    catalog: dict,
) -> dict[str, set[str]]:

    graph = {
        proposition_id: set()
        for proposition_id in catalog
    }

    for rule in rule_manifest["rules"]:

        conclusion_id, _ = parse_signed_key(
            rule["signed_conclusion_key"]
        )

        for premise in rule["signed_premise_keys"]:

            premise_id, _ = parse_signed_key(
                premise
            )

            graph[premise_id].add(
                conclusion_id
            )

    return graph


# ============================================================
# 13. DETERMINISTIC TOPOLOGICAL ORDER
#
# Kahn's algorithm with deterministic ordering.
#
# A circular dependency prevents current inference.
# ============================================================

def topological_order(
    dependency_graph: dict[str, set[str]],
) -> list[str] | None:

    incoming = {
        node: 0
        for node in dependency_graph
    }

    for children in dependency_graph.values():

        for child in children:

            incoming[child] += 1

    ready = []

    for node in sorted(incoming):

        if incoming[node] == 0:

            heappush(ready, node)

    ordered = []

    while ready:

        node = heappop(ready)

        ordered.append(node)

        for child in sorted(
            dependency_graph[node]
        ):

            incoming[child] -= 1

            if incoming[child] == 0:

                heappush(ready, child)

    if len(ordered) != len(dependency_graph):
        return None

    return ordered


def detect_rule_cycles(
    dependency_graph: dict[str, set[str]],
) -> bool:

    return (
        topological_order(dependency_graph)
        is None
    )


# ============================================================
# 14. RULE APPLICABILITY
#
# The first candidate supports same-scope rules.
#
# Rules with assumptions are retained but blocked until
# an independent assumption evaluation model exists.
# ============================================================

def evaluate_rule_applicability(
    rule: dict,
    context: dict,
    catalog: dict,
) -> list[str]:

    reasons = []

    if (
        rule["allowed_purpose"]
        != context["purpose_id"]
    ):

        reasons.append(
            "INFERENCE_RULE_PURPOSE_MISMATCH"
        )

    signed_keys = [
        *rule["signed_premise_keys"],
        rule["signed_conclusion_key"],
    ]

    for signed_key in signed_keys:

        proposition_id, _ = parse_signed_key(
            signed_key
        )

        if (
            catalog[proposition_id]["scope_id"]
            != rule["scope_id"]
        ):

            reasons.append(
                "INFERENCE_RULE_SCOPE_MISMATCH"
            )

    evaluation_at = parse_explicit_utc(
        context["evaluation_at"]
    )

    valid_from = parse_explicit_utc(
        rule["valid_from"]
    )

    valid_until = parse_explicit_utc(
        rule["valid_until"]
    )

    if evaluation_at < valid_from:

        reasons.append(
            "INFERENCE_RULE_NOT_YET_VALID"
        )

    if evaluation_at >= valid_until:

        reasons.append(
            "INFERENCE_RULE_EXPIRED"
        )

    if rule["assumption_ids"]:

        reasons.append(
            "INFERENCE_ASSUMPTION_UNRESOLVED"
        )

    return unique_codes(reasons)


# ============================================================
# 15. PROOF CONSTRUCTION
#
# Proof identities are documentary fingerprints.
#
# A derived proof is not an independent observation.
# ============================================================

def build_direct_proof(
    proposition_id: str,
    observation: dict,
    context_id: str,
    input_binding: str,
) -> dict:

    payload = {
        "proof_type": "DIRECT",

        "context_id": context_id,

        "input_binding": input_binding,

        "signed_key": build_signed_key(
            proposition_id,
            observation["eligible_support_sign"],
        ),

        "root_origin_ids": sorted(
            set(observation["origin_ids"])
        ),

        "evidence_refs": [
            observation["evidence_ref"].copy()
        ],

        "rule_refs": [],

        "premise_results": [],

        "premise_proof_ids": [],

        "assumption_ids": [],

        "verification_refs": list(
            observation["check_references"]
        ),
    }

    return {
        "proof_id": build_digest(payload),
        **payload,
    }


def extract_direct_proofs(
    direct_result: dict,
    input_binding: str,
) -> list[dict]:

    proofs = []

    for observation in direct_result["observations"]:

        if observation["eligible_for_support"] is not True:
            continue

        proofs.append(
            build_direct_proof(
                direct_result["proposition_id"],
                observation,
                direct_result["context_id"],
                input_binding,
            )
        )

    return proofs


# ============================================================
# 16. CONSERVATIVE ROOT INDEPENDENCE
#
# Proofs that share any root cannot be counted as
# independent corroboration.
#
# This is a conservative disjoint-set selection,
# not an optimization proof of the maximum count.
# ============================================================

def select_disjoint_proofs(
    proofs: list[dict],
    budget: dict[str, int],
) -> list[dict]:

    ordered = sorted(
        proofs,
        key=lambda proof: (
            len(proof["root_origin_ids"]),
            tuple(proof["root_origin_ids"]),
            proof["proof_id"],
        ),
    )

    used_origins = set()
    selected = []

    for proof in ordered:

        charge_work(budget)

        roots = proof["root_origin_ids"]

        if not is_identifier_list(roots):
            continue

        root_set = set(roots)

        if root_set.intersection(used_origins):
            continue

        selected.append(proof)

        used_origins.update(root_set)

    return selected


def evaluate_signed_support(
    proofs: list[dict],
    sign: str,
    budget: dict[str, int],
) -> dict:

    candidates = [
        proof
        for proof in proofs
        if proof["signed_key"]["sign"] == sign
    ]

    direct_candidates = [
        proof
        for proof in candidates
        if proof["proof_type"] == "DIRECT"
    ]

    combined_selection = select_disjoint_proofs(
        candidates,
        budget,
    )

    direct_selection = select_disjoint_proofs(
        direct_candidates,
        budget,
    )

    # Adding derived support must not reduce the
    # conservative count established by direct evidence.

    if len(direct_selection) > len(combined_selection):

        selected = direct_selection

    else:

        selected = combined_selection

    selected_ids = {
        proof["proof_id"]
        for proof in selected
    }

    root_origins = set()
    evidence_keys = set()

    for proof in selected:

        root_origins.update(
            proof["root_origin_ids"]
        )

        for reference in proof["evidence_refs"]:

            evidence_keys.add(
                parse_evidence_reference(reference)
            )

    return {
        "sign": sign,

        "eligible_proof_count": len(candidates),

        "conservative_independent_support_count": (
            len(selected)
        ),

        "selected_proof_ids": sorted(selected_ids),

        "selected_origin_ids": sorted(root_origins),

        "selected_evidence_refs": [
            build_evidence_reference(key)
            for key in sorted(evidence_keys)
        ],

        "unselected_proof_ids": sorted(
            proof["proof_id"]
            for proof in candidates
            if proof["proof_id"] not in selected_ids
        ),

        "support_count_is_lower_bound": True,

        "maximum_independent_count_established": False,

        "independence_established_outside_fixture": False,
    }


# ============================================================
# 17. MATERIAL OPPOSITION AFTER INFERENCE
#
# New derived support may introduce opposition that was
# not visible during direct proposition evaluation.
#
# Quarantined direct claims remain separate from support.
# ============================================================

def evaluate_combined_opposition(
    observations: list[dict],
    proofs: list[dict],
    positive_support: bool,
    negative_support: bool,
) -> dict:

    claimed_signs = {
        observation["claimed_sign"]
        for observation in observations
        if observation["claimed_sign"] in SIGNS
    }

    claimed_signs.update(
        proof["signed_key"]["sign"]
        for proof in proofs
    )

    opposition_present = (
        "TRUE" in claimed_signs
        and "FALSE" in claimed_signs
    )

    material_refs = []
    unresolved_refs = []
    unresolved_derived_ids = []

    if opposition_present:

        if positive_support and not negative_support:

            opposing_signs = {"FALSE"}

        elif negative_support and not positive_support:

            opposing_signs = {"TRUE"}

        else:

            opposing_signs = {
                "TRUE",
                "FALSE",
            }

        for observation in observations:

            if (
                observation["claimed_sign"]
                not in opposing_signs
            ):
                continue

            materiality = observation["materiality"]

            if materiality == "MATERIAL":

                material_refs.append(
                    observation["evidence_ref"].copy()
                )

            elif materiality == "UNKNOWN":

                unresolved_refs.append(
                    observation["evidence_ref"].copy()
                )

        # Derived opposition does not yet have an
        # independently approved materiality contract.

        for proof in proofs:

            if (
                proof["proof_type"] == "DERIVED"
                and proof["signed_key"]["sign"]
                in opposing_signs
            ):

                unresolved_derived_ids.append(
                    proof["proof_id"]
                )

    reasons = []

    if positive_support and negative_support:

        reasons.append(
            "OPPOSING_ELIGIBLE_SUPPORT"
        )

    if material_refs:

        reasons.append(
            "MATERIAL_CONFLICT"
        )

    if unresolved_refs:

        reasons.append(
            "MATERIALITY_UNRESOLVED"
        )

    if unresolved_derived_ids:

        reasons.append(
            "INFERENCE_DERIVED_OPPOSITION_UNRESOLVED"
        )

    return {
        "opposing_claims_present": opposition_present,

        "material_conflict_present": bool(
            material_refs
        ),

        "unresolved_opposition_materiality": bool(
            unresolved_refs
            or unresolved_derived_ids
        ),

        "material_opposition_refs": material_refs,

        "unresolved_materiality_refs": unresolved_refs,

        "unresolved_derived_opposition_ids": sorted(
            unresolved_derived_ids
        ),

        "blocking_reason_codes": unique_codes(
            reasons
        ),
    }


# ============================================================
# 18. COMBINED PROPOSITION RESULT
#
# Evaluate direct and derived support together before
# allowing downstream rules to use the proposition.
# ============================================================

def build_combined_proposition_result(
    direct_result: dict,
    proofs: list[dict],
    budget: dict[str, int],
) -> dict:

    positive = evaluate_signed_support(
        proofs,
        "TRUE",
        budget,
    )

    negative = evaluate_signed_support(
        proofs,
        "FALSE",
        budget,
    )

    threshold = direct_result[
        "minimum_independent_origins_per_sign"
    ]

    positive_support = (
        positive[
            "conservative_independent_support_count"
        ] >= threshold
    )

    negative_support = (
        negative[
            "conservative_independent_support_count"
        ] >= threshold
    )

    state = determine_proposition_state(
        positive_support,
        negative_support,
    )

    opposition = evaluate_combined_opposition(
        direct_result["observations"],
        proofs,
        positive_support,
        negative_support,
    )

    return {
        "proposition_id": (
            direct_result["proposition_id"]
        ),

        "proposition_key": (
            direct_result["proposition_key"].copy()
        ),

        "context_id": direct_result["context_id"],

        "purpose_id": direct_result["purpose_id"],

        "direct_proposition_state": (
            direct_result["proposition_state"]
        ),

        "proposition_state": state,

        "positive_support": positive_support,

        "negative_support": negative_support,

        "minimum_independent_origins_per_sign": (
            threshold
        ),

        "positive_support_details": positive,

        "negative_support_details": negative,

        "opposition": opposition,

        "blocking_reason_codes": (
            opposition["blocking_reason_codes"]
        ),

        "direct_diagnostic_reason_codes": list(
            direct_result["diagnostic_reason_codes"]
        ),

        "direct_input_binding": (
            direct_result["input_binding"]
        ),

        "observations": (
            direct_result["observations"]
        ),

        "proof_ids": sorted(
            proof["proof_id"]
            for proof in proofs
        ),

        "current_context_valid": True,

        "fresh_determination_issued": True,

        "knowledge_sufficiency_established": False,

        **build_restricted_boundary(),
    }


# ============================================================
# 19. PREMISE EVALUATION
#
# A premise must have sufficient support for the
# explicitly required sign.
#
# Conflict and unresolved material blockers prevent
# its use in a grounded derivation.
# ============================================================

def evaluate_premise(
    premise: dict,
    proposition_results: dict,
) -> tuple[dict | None, list[str]]:

    proposition_id, sign = parse_signed_key(
        premise
    )

    result = proposition_results.get(
        proposition_id
    )

    if result is None:

        return None, [
            "INFERENCE_PREMISE_UNSUPPORTED"
        ]

    reasons = []

    if result["current_context_valid"] is not True:

        reasons.append(
            "INFERENCE_CONTEXT_INVALID"
        )

    state = result["proposition_state"]

    if state == "CONFLICTED":

        reasons.append(
            "INFERENCE_PREMISE_CONFLICTED"
        )

    if result["blocking_reason_codes"]:

        reasons.append(
            "INFERENCE_PREMISE_MATERIAL_BLOCKER"
        )

    expected_state = (
        "SUPPORTED_TRUE"
        if sign == "TRUE"
        else "SUPPORTED_FALSE"
    )

    if state != expected_state:

        reasons.append(
            "INFERENCE_PREMISE_UNSUPPORTED"
        )

    details = (
        result["positive_support_details"]
        if sign == "TRUE"
        else result["negative_support_details"]
    )

    if not details["selected_proof_ids"]:

        reasons.append(
            "INFERENCE_PREMISE_ORIGINS_UNRESOLVED"
        )

    if not details["selected_origin_ids"]:

        reasons.append(
            "INFERENCE_PREMISE_ORIGINS_UNRESOLVED"
        )

    if reasons:

        return None, unique_codes(reasons)

    return {
        "signed_key": premise.copy(),

        "proposition_state": state,

        "selected_proof_ids": list(
            details["selected_proof_ids"]
        ),

        "independent_support_count": (
            details[
                "conservative_independent_support_count"
            ]
        ),

        "root_origin_ids": list(
            details["selected_origin_ids"]
        ),

        "blocking_reason_codes": [],
    }, []


# ============================================================
# 20. GROUNDED DERIVATION
#
# Preserve all selected premise proof references.
# Preserve transitive evidence and rule references.
#
# Never create new origin identities for a conclusion.
# ============================================================

def build_derived_proof(
    rule: dict,
    premise_results: list[dict],
    proof_index: dict,
    context: dict,
    input_binding: str,
    budget: dict[str, int],
) -> dict:

    root_origins = set()
    evidence_keys = set()

    rule_keys = {
        (
            rule["rule_id"],
            rule["rule_version"],
        )
    }

    premise_proof_ids = set()
    verification_refs = set()

    for premise in premise_results:

        for proof_id in premise["selected_proof_ids"]:

            charge_work(budget)

            proof = proof_index[proof_id]

            premise_proof_ids.add(proof_id)

            root_origins.update(
                proof["root_origin_ids"]
            )

            verification_refs.update(
                proof["verification_refs"]
            )

            for reference in proof["evidence_refs"]:

                evidence_keys.add(
                    parse_evidence_reference(
                        reference
                    )
                )

            for reference in proof["rule_refs"]:

                rule_keys.add((
                    reference["rule_id"],
                    reference["rule_version"],
                ))

    if not root_origins or not evidence_keys:

        raise ValueError(
            "Derived support requires grounded roots."
        )

    payload = {
        "proof_type": "DERIVED",

        "context_id": context["context_id"],

        "input_binding": input_binding,

        "signed_key": (
            rule["signed_conclusion_key"].copy()
        ),

        "rule_ref": build_rule_reference(rule),

        "premise_results": premise_results,

        "premise_proof_ids": sorted(
            premise_proof_ids
        ),

        "root_origin_ids": sorted(root_origins),

        "evidence_refs": [
            build_evidence_reference(key)
            for key in sorted(evidence_keys)
        ],

        "rule_refs": [
            {
                "rule_id": rule_id,
                "rule_version": version,
            }
            for rule_id, version
            in sorted(rule_keys)
        ],

        "verification_refs": sorted(
            verification_refs
        ),

        "assumption_ids": list(
            rule["assumption_ids"]
        ),

        "rule_limitations": list(
            rule["limitations"]
        ),

        "new_independent_observation_created": False,
    }

    return {
        "proof_id": build_digest(payload),
        **payload,
    }


# ============================================================
# 21. INDIVIDUAL RULE EVALUATION
# ============================================================

def evaluate_grounded_rule(
    rule: dict,
    proposition_results: dict,
    proof_index: dict,
    context: dict,
    catalog: dict,
    input_binding: str,
    budget: dict[str, int],
) -> dict:

    charge_work(budget)

    reasons = evaluate_rule_applicability(
        rule,
        context,
        catalog,
    )

    premise_results = []
    premise_diagnostics = []

    for premise in rule["signed_premise_keys"]:

        charge_work(budget)

        result, premise_reasons = evaluate_premise(
            premise,
            proposition_results,
        )

        reasons.extend(premise_reasons)

        if result is None:

            premise_diagnostics.append({
                "signed_key": premise.copy(),

                "blocking_reason_codes": (
                    premise_reasons
                ),
            })

        else:

            premise_results.append(result)

    reasons = unique_codes(reasons)

    if reasons:

        return {
            "rule_ref": build_rule_reference(rule),

            "conclusion_key": (
                rule["signed_conclusion_key"].copy()
            ),

            "derivation_established": False,

            "derived_proof": None,

            "premise_results": premise_results,

            "premise_diagnostics": (
                premise_diagnostics
            ),

            "blocking_reason_codes": reasons,

            "execution_authorized": False,
        }

    proof = build_derived_proof(
        rule,
        premise_results,
        proof_index,
        context,
        input_binding,
        budget,
    )

    return {
        "rule_ref": build_rule_reference(rule),

        "conclusion_key": (
            rule["signed_conclusion_key"].copy()
        ),

        "derivation_established": True,

        "derived_proof": proof,

        "premise_results": premise_results,

        "premise_diagnostics": [],

        "blocking_reason_codes": [],

        "execution_authorized": False,
    }


# ============================================================
# 22. INCOMPLETE OR INVALID RESULT
#
# Never expose partially evaluated favorable results
# as a completed inference evaluation.
# ============================================================

def build_incomplete_inference_result(
    reasons: list[str],
    *,
    budget: dict | None = None,
    context: dict | None = None,
    context_valid: bool = False,
) -> dict:

    return {
        "module_id": MODULE_ID,

        "module_version": MODULE_VERSION,

        "contract_status": CONTRACT_STATUS,

        "context_id": (
            context["context_id"]
            if context is not None
            else None
        ),

        "current_context_valid": context_valid,

        "evaluation_complete": False,

        "fresh_determination_issued": False,

        "proposition_results": [],

        "rule_results": [],

        "proof_inventory": [],

        "blocking_reason_codes": (
            unique_codes(reasons)
        ),

        "resource_budget": describe_budget(
            budget
        ),

        "knowledge_sufficiency_established": False,

        "limitations": list(
            STANDARD_LIMITATIONS
        ),

        **build_restricted_boundary(),
    }


# ============================================================
# 23. MAIN INFERENCE PIPELINE
#
# This function reevaluates direct propositions.
#
# It does not accept arbitrary externally generated
# proposition results as established facts.
# ============================================================

def evaluate_inference(
    *,
    context: object,
    trusted_configuration: object,
    source_manifest: object,
    verification_profile: object,
    support_policies: object,
    evidence_records: object,
    response_bundles: object,
    rule_manifest: object,
    expected_input_binding: object,
    maximum_work_units: object,
    material_integrity_status: object = "UNKNOWN",
) -> dict:

    # --------------------------------------------------------
    # Stage 1: Require an explicit work budget.
    # --------------------------------------------------------

    try:

        budget = build_work_budget(
            maximum_work_units
        )

    except (TypeError, ValueError):

        return build_incomplete_inference_result([
            "INFERENCE_BUDGET_INVALID",
        ])

    # --------------------------------------------------------
    # Stage 2: Validate common context.
    # --------------------------------------------------------

    context_result = validate_context(
        context,
        trusted_configuration,
        material_integrity_status=(
            material_integrity_status
        ),
    )

    if context_result["current_context_valid"] is not True:

        return build_incomplete_inference_result(
            [
                "INFERENCE_CONTEXT_INVALID",
                *context_result["blocking_reason_codes"],
            ],
            budget=budget,
        )

    current_context = context_result["context_ref"]

    authority_ref = context_result[
        "fixture_authority_reference"
    ]

    def incomplete(
        reasons: list[str],
        *,
        context_valid: bool = False,
    ) -> dict:

        return build_incomplete_inference_result(
            reasons,
            budget=budget,
            context=current_context,
            context_valid=context_valid,
        )

    # --------------------------------------------------------
    # Stage 3: Validate common input shapes.
    # --------------------------------------------------------

    if type(verification_profile) is not dict:

        return incomplete([
            "INFERENCE_INPUT_INVALID"
        ])

    if type(rule_manifest) is not dict:

        return incomplete([
            "INFERENCE_RULE_MANIFEST_INVALID"
        ])

    collections = (
        source_manifest,
        support_policies,
        evidence_records,
        response_bundles,
    )

    if any(
        type(collection) is not list
        for collection in collections
    ):

        return incomplete([
            "INFERENCE_INPUT_INVALID"
        ])

    # --------------------------------------------------------
    # Stage 4: Verify independent input binding.
    # --------------------------------------------------------

    if not is_valid_binding(
        expected_input_binding
    ):

        return incomplete([
            "INFERENCE_INPUT_BINDING_INVALID"
        ])

    common_validated = False

    try:

        charge_work(
            budget,
            1 + sum(
                len(collection)
                for collection in collections
            ),
        )

        try:

            input_binding = (
                build_inference_input_binding(
                    context=current_context,
                    trusted_configuration=(
                        trusted_configuration
                    ),
                    source_manifest=source_manifest,
                    verification_profile=(
                        verification_profile
                    ),
                    support_policies=support_policies,
                    evidence_records=evidence_records,
                    response_bundles=response_bundles,
                    rule_manifest=rule_manifest,
                    maximum_work_units=maximum_work_units,
                )
            )

        except (
            TypeError,
            ValueError,
            OverflowError,
            RecursionError,
        ):

            return incomplete([
                "INFERENCE_INPUT_BINDING_INVALID"
            ])

        if input_binding != expected_input_binding:

            return incomplete([
                "INFERENCE_INPUT_BINDING_MISMATCH"
            ])

        # ----------------------------------------------------
        # Stage 5: Establish proposition and policy inventories.
        # ----------------------------------------------------

        catalog, catalog_reasons = (
            index_proposition_catalog(
                verification_profile.get(
                    "proposition_catalog"
                )
            )
        )

        if catalog_reasons:

            return incomplete(catalog_reasons)

        charge_work(
            budget,
            len(catalog),
        )

        policy_index, policy_reasons = (
            index_support_policies(
                support_policies,
                catalog,
                authority_ref,
            )
        )

        if policy_reasons:

            return incomplete(policy_reasons)

        # ----------------------------------------------------
        # Stage 6: Validate independent rule manifest.
        # ----------------------------------------------------

        raw_rules = rule_manifest.get("rules")

        if type(raw_rules) is not list:

            return incomplete([
                "INFERENCE_RULE_MANIFEST_INVALID"
            ])

        charge_work(
            budget,
            1 + len(raw_rules),
        )

        for rule in raw_rules:

            if type(rule) is dict:

                premises = rule.get(
                    "signed_premise_keys"
                )

                if type(premises) is list:

                    charge_work(
                        budget,
                        1 + len(premises),
                    )

        rule_reasons = validate_rule_manifest(
            rule_manifest,
            current_context,
            catalog,
            authority_ref,
        )

        if rule_reasons:

            return incomplete(rule_reasons)

        # ----------------------------------------------------
        # Stage 7: Reject circular rule dependencies.
        # ----------------------------------------------------

        graph = construct_dependency_graph(
            rule_manifest,
            catalog,
        )

        order = topological_order(graph)

        if order is None:

            return incomplete([
                "INFERENCE_RULE_CYCLE"
            ])

        # ----------------------------------------------------
        # Stage 8: Reevaluate every direct proposition.
        # ----------------------------------------------------

        direct_results = {}
        proofs_by_proposition = {}
        proof_index = {}

        for proposition_id in sorted(catalog):

            charge_work(budget)

            direct = evaluate_proposition(
                context=current_context,

                trusted_configuration=(
                    trusted_configuration
                ),

                source_manifest=source_manifest,

                verification_profile=(
                    verification_profile
                ),

                support_policy=(
                    policy_index[proposition_id]
                ),

                evidence_records=evidence_records,

                response_bundles=response_bundles,

                material_integrity_status=(
                    material_integrity_status
                ),
            )

            if direct["current_context_valid"] is not True:

                return incomplete([
                    "INFERENCE_DIRECT_CONTEXT_INVALID",
                    *direct["blocking_reason_codes"],
                ])

            if (
                direct.get("execution_authorized")
                is not False
                or direct.get("synthetic_only")
                is not True
                or direct.get("fresh_determination_issued")
                is not True
                or direct.get("proposition_id")
                != proposition_id
                or not same_representation(
                    direct.get("context_ref"),
                    current_context,
                )
            ):

                return incomplete([
                    "INFERENCE_DIRECT_RESULT_INVALID"
                ])

            direct_results[proposition_id] = direct

            proofs = extract_direct_proofs(
                direct,
                input_binding,
            )

            proofs_by_proposition[
                proposition_id
            ] = proofs

            for proof in proofs:

                charge_work(budget)

                proof_index[
                    proof["proof_id"]
                ] = proof

        common_validated = True

        # ----------------------------------------------------
        # Stage 9: Index rules by conclusion.
        # ----------------------------------------------------

        rules_by_conclusion = {
            proposition_id: []
            for proposition_id in catalog
        }

        for rule in rule_manifest["rules"]:

            conclusion_id, _ = parse_signed_key(
                rule["signed_conclusion_key"]
            )

            rules_by_conclusion[
                conclusion_id
            ].append(rule)

        # ----------------------------------------------------
        # Stage 10: Evaluate grounded rules in topological order.
        # ----------------------------------------------------

        proposition_results = {}
        rule_results = []

        for proposition_id in order:

            charge_work(budget)

            rules = sorted(
                rules_by_conclusion[
                    proposition_id
                ],
                key=lambda rule: (
                    rule["rule_id"],
                    rule["rule_version"],
                ),
            )

            for rule in rules:

                result = evaluate_grounded_rule(
                    rule,
                    proposition_results,
                    proof_index,
                    current_context,
                    catalog,
                    input_binding,
                    budget,
                )

                rule_results.append(result)

                if result[
                    "derivation_established"
                ] is not True:

                    continue

                proof = result["derived_proof"]

                proof_index[
                    proof["proof_id"]
                ] = proof

                proofs_by_proposition[
                    proposition_id
                ].append(proof)

            # All incoming rules are evaluated before
            # this proposition can support downstream
            # derivations.

            combined = (
                build_combined_proposition_result(
                    direct_results[proposition_id],
                    proofs_by_proposition[
                        proposition_id
                    ],
                    budget,
                )
            )

            proposition_results[
                proposition_id
            ] = combined

        # ----------------------------------------------------
        # Stage 11: Preserve all derivation outcomes.
        # ----------------------------------------------------

        diagnostic_codes = []

        for result in rule_results:

            diagnostic_codes.extend(
                result["blocking_reason_codes"]
            )

        for result in proposition_results.values():

            diagnostic_codes.extend(
                result["blocking_reason_codes"]
            )

        successful_derivations = sum(
            result["derivation_established"] is True
            for result in rule_results
        )

        # ----------------------------------------------------
        # Stage 12: Return complete non-operational result.
        # ----------------------------------------------------

        return {
            "module_id": MODULE_ID,

            "module_version": MODULE_VERSION,

            "contract_status": CONTRACT_STATUS,

            "context_id": (
                current_context["context_id"]
            ),

            "context_ref": current_context.copy(),

            "purpose_id": (
                current_context["purpose_id"]
            ),

            "rule_set_ref": {
                "rule_set_id": (
                    current_context["rule_set_id"]
                ),

                "rule_set_version": (
                    current_context["rule_set_version"]
                ),
            },

            "input_binding": input_binding,

            "current_context_valid": True,

            "evaluation_complete": True,

            "fresh_determination_issued": True,

            "dependency_graph_acyclic": True,

            "evaluation_order": order,

            "proposition_count": len(
                proposition_results
            ),

            "evaluated_rule_count": len(
                rule_results
            ),

            "successful_derivation_count": (
                successful_derivations
            ),

            "blocked_derivation_count": (
                len(rule_results)
                - successful_derivations
            ),

            "proposition_results": [
                proposition_results[key]
                for key in sorted(
                    proposition_results
                )
            ],

            "rule_results": rule_results,

            "proof_inventory": [
                proof_index[key]
                for key in sorted(proof_index)
            ],

            "diagnostic_reason_codes": (
                unique_codes(diagnostic_codes)
            ),

            # Rule-local blockers must not automatically
            # become global purpose-level contradictions.
            #
            # Applicable knowledge requirements are
            # evaluated by the sufficiency engine.

            "blocking_reason_codes": [],

            "knowledge_sufficiency_established": False,

            "resource_budget": describe_budget(
                budget
            ),

            "limitations": list(
                STANDARD_LIMITATIONS
            ),

            **build_restricted_boundary(),
        }

    except TimeoutError as error:

        if str(error) != (
            "INFERENCE_WORK_BUDGET_EXHAUSTED"
        ):

            raise

        return incomplete(
            [
                "INFERENCE_WORK_BUDGET_EXHAUSTED"
            ],

            context_valid=common_validated,
        )


# ============================================================
# 24. MODULE METADATA
# ============================================================

def get_inference_metadata() -> dict[str, object]:

    return {
        "module_id": MODULE_ID,

        "module_version": MODULE_VERSION,

        "architecture_id": ARCHITECTURE_ID,

        "readiness_profile": READINESS_PROFILE,

        "contract_status": CONTRACT_STATUS,

        "rule_required_fields": list(
            RULE_REQUIRED_FIELDS
        ),

        "signed_key_fields": list(
            SIGNED_KEY_FIELDS
        ),

        "rule_manifest_fields": list(
            RULE_MANIFEST_FIELDS
        ),

        "reason_codes": list(
            INFERENCE_REASON_CODES
        ),

        "supports_explicit_conjunction": True,

        "supports_grounded_derivation": True,

        "supports_transitive_provenance": True,

        "supports_circular_inference": False,

        "supports_implicit_negation": False,

        "supports_contraposition": False,

        "supports_assumption_based_inference": False,

        "requires_explicit_work_budget": True,

        "hard_resource_enforcement_established": False,

        "requires_external_dependencies": False,

        "uses_system_clock": False,

        "authority_authentication_established": False,

        "runtime_security_established": False,

        "research_approval_implied": False,

        **build_restricted_boundary(),
    }


# ============================================================
# END OF QHT GROUNDED INFERENCE ENGINE
# ============================================================
