"""
QHT Lab - Mandatory Gate Evaluation Engine.

Module: qht.policy.gates
Version: 0.1.0
Architecture: QHT-AR-002
Component: QHT-AR002-C06
Readiness profile: QHT-MC005-RP002
Status: CANDIDATE_UNAPPROVED

Research basis:
    QHT-M-001
    QHT-M-002
    QHT-M-003
    QHT-M-004
    QHT-M-005
    QHT-M-007
    QHT-M-008
    QHT-M-009
    QHT-SR-002
    QHT-SR-003
    QHT-SR-005
    QHT-AR-002, Sections 24-26

Methodological inspiration:
    Verification before judgment.
    Objective treatment of positive and negative evidence.
    Preservation of uncertainty.
    Consistent mandatory constraints.
    Accountability for established conclusions.

Responsibilities:
    Reevaluate knowledge sufficiency.
    Validate current mandatory inventory.
    Validate independent applicability.
    Validate received gate responses.
    Detect duplicate and unexpected responses.
    Derive expected gate results from knowledge.
    Preserve established violations and unresolved blockers.
    Evaluate non-compensatory continuation conditions.

Restrictions:
    Synthetic evaluation only.
    No financial decisions.
    No religious rulings.
    No strategy optimization.
    No broker access.
    No execution authorization.

Trust boundary:
    Independent fixture bindings must originate outside
    the candidate evaluator.

    Matching fingerprints does not establish real authority
    authentication, runtime security or policy approval.
"""

from collections import Counter
from typing import Final

from ..core.context import parse_explicit_utc

from ..evidence.identity import (
    is_valid_identifier,
    parse_evidence_reference,
    build_evidence_reference,
)

from ..evidence.admission import (
    has_exact_fields,
)

from ..reasoning.propositions import is_valid_binding

from ..reasoning.inference import (
    build_digest,
    same_representation,
)

from ..reasoning.sufficiency import (
    evaluate_knowledge_sufficiency,
)

from .inventory import (
    evaluate_gate_inventory,
    evaluate_validity_interval,
    build_safe_boundary,
)


# ============================================================
# 01. MODULE IDENTITY
# ============================================================

MODULE_ID: Final[str] = "QHT-POLICY-GATES"
MODULE_VERSION: Final[str] = "0.1.0"
ARCHITECTURE_ID: Final[str] = "QHT-AR-002"
READINESS_PROFILE: Final[str] = "QHT-MC005-RP002"
CONTRACT_STATUS: Final[str] = "CANDIDATE_UNAPPROVED"


# ============================================================
# 02. INHERITED SR003 RESPONSE CONTRACT
# ============================================================

GATE_RESPONSE_REQUIRED_FIELDS: Final[tuple[str, ...]] = (
    "response_id",
    "gate_id",
    "gate_version",
    "inventory_ref",
    "context_ref",
    "policy_ref",
    "provider_ref",
    "applicability_ref",
    "declared_gate_result",
    "knowledge_result_ref",
    "support_refs",
    "dependency_refs",
    "evaluated_at",
    "valid_from",
    "valid_until",
    "reason_codes",
)

GATE_RESPONSE_VALIDITY_STATES: Final[tuple[str, ...]] = (
    "VALID",
    "MISSING_RESPONSE",
    "MALFORMED_RESPONSE",
    "DUPLICATE_RESPONSE",
    "UNEXPECTED_RESPONSE",
    "UNEXPECTED_AUTHORITY",
    "CONTEXT_MISMATCH",
    "EXPIRED_RESPONSE",
    "INVALIDATED_DEPENDENCY",
    "UNSUPPORTED_RESULT",
    "APPLICABILITY_MISMATCH",
)

GATE_RESULT_STATES: Final[tuple[str, ...]] = (
    "PASS",
    "FAIL",
    "UNKNOWN",
    "NOT_APPLICABLE",
)


# ============================================================
# 03. INHERITED DOMAIN CONVERSION CONTRACT
# ============================================================

DOMAIN_CONVERSION_REQUIRED_FIELDS: Final[
    tuple[str, ...]
] = (
    "rule_ref",
    "gate_id",
    "applicability_ref",
    "required_proposition_ref",
    "required_value",
    "knowledge_result_ref",
    "support_state",
    "material_blockers",
    "derived_gate_result",
)

GATE_TRUTH_TABLE: Final[tuple[tuple, ...]] = (
    (True, "SUPPORTED_TRUE", "PASS", False),
    (True, "SUPPORTED_FALSE", "FAIL", False),
    (True, "UNKNOWN", "UNKNOWN", False),
    (True, "CONFLICTED", "UNKNOWN", True),
    (False, "SUPPORTED_TRUE", "FAIL", False),
    (False, "SUPPORTED_FALSE", "PASS", False),
    (False, "UNKNOWN", "UNKNOWN", False),
    (False, "CONFLICTED", "UNKNOWN", True),
)


# ============================================================
# 04. INHERITED AGGREGATION CONTRACT
# ============================================================

AGGREGATION_REQUIRED_FIELDS: Final[
    tuple[str, ...]
] = (
    "context_ref",
    "inventory_ref",
    "required_gate_ids",
    "response_diagnostics",
    "applicability_diagnostics",
    "knowledge_sufficiency",
    "material_blockers",
    "established_violations",
    "candidate_route",
)


# ============================================================
# 05. CANDIDATE INTEGRATION CONTRACTS
#
# These nested representations require independent review.
# ============================================================

KNOWLEDGE_INPUT_FIELDS: Final[tuple[str, ...]] = (
    "source_manifest",
    "verification_profile",
    "support_policies",
    "evidence_records",
    "response_bundles",
    "rule_manifest",
    "knowledge_profile",
    "materiality_profile",
    "expected_inference_binding",
    "expected_knowledge_binding",
    "maximum_inference_work_units",
    "maximum_sufficiency_work_units",
)

SUPPORT_REFERENCE_FIELDS: Final[tuple[str, ...]] = (
    "kind",
    "ref",
)

SUPPORT_REFERENCE_KINDS: Final[tuple[str, ...]] = (
    "EVIDENCE",
    "PROOF",
)

ASSURANCE_MANIFEST_FIELDS: Final[tuple[str, ...]] = (
    "context_ref",
    "fixture_authority_ref",
    "records",
    "safety",
)

ASSURANCE_RECORD_FIELDS: Final[tuple[str, ...]] = (
    "gate_id",
    "definition_digest",
    "response_digest",
    "dependencies",
)

DEPENDENCY_RECORD_FIELDS: Final[tuple[str, ...]] = (
    "dependency_id",
    "context_ref",
    "state",
    "valid_from",
    "valid_until",
)

DEPENDENCY_STATES: Final[tuple[str, ...]] = (
    "CURRENT",
    "INVALIDATED",
    "UNKNOWN",
)

SAFETY_FIELDS: Final[tuple[str, ...]] = (
    "audit_integrity_established",
    "active_containment",
    "material_blockers",
)

ASSURANCE_BINDING_VERSION: Final[str] = (
    "QHT-GATE-ASSURANCE-0.1"
)


# ============================================================
# 06. DIAGNOSTICS
# ============================================================

GATE_REASON_CODES: Final[tuple[str, ...]] = (
    "COMMON_CONTEXT_INVALID",
    "MISSING_RESPONSE",
    "MALFORMED_RESPONSE",
    "DUPLICATE_RESPONSE",
    "DUPLICATE_RESPONSE_ID",
    "UNEXPECTED_RESPONSE",
    "UNEXPECTED_AUTHORITY",
    "CONTEXT_MISMATCH",
    "EXPIRED_RESPONSE",
    "MATERIAL_DEPENDENCY_INVALIDATED",
    "UNSUPPORTED_RESULT",
    "APPLICABILITY_MISMATCH",
    "APPLICABILITY_UNKNOWN",
    "UNSUPPORTED_NOT_APPLICABLE",
    "APPLICABLE_SUBSET_EMPTY",
    "MATERIAL_CONFLICT",
    "MATERIALITY_UNRESOLVED",
    "MANDATORY_FAIL",
    "GATE_UNKNOWN",
    "KNOWN_REQUIRED_VALUE_MISMATCH",
    "KNOWLEDGE_INSUFFICIENT",
    "ACTIVE_CONTAINMENT",
    "MANDATORY_AUDIT_INTEGRITY_UNAVAILABLE",
    "REMAINING_MATERIAL_BLOCKER",
    "UNAUTHORIZED_AUTHORITY_CLAIM",
    "GATE_KNOWLEDGE_INPUT_INVALID",
    "GATE_KNOWLEDGE_RESULT_INVALID",
    "GATE_KNOWLEDGE_RESULT_MISMATCH",
    "GATE_KNOWLEDGE_REQUIREMENT_MISSING",
    "GATE_KNOWLEDGE_REQUIREMENT_MISMATCH",
    "GATE_ASSURANCE_MISSING",
    "GATE_ASSURANCE_INVALID",
    "GATE_ASSURANCE_DUPLICATE",
    "GATE_ASSURANCE_UNEXPECTED",
    "GATE_ASSURANCE_BINDING_INVALID",
    "GATE_ASSURANCE_BINDING_MISMATCH",
    "GATE_DEFINITION_BINDING_MISMATCH",
    "GATE_RESPONSE_BINDING_MISMATCH",
    "GATE_SUPPORT_REFERENCE_INVALID",
    "GATE_SUPPORT_REFERENCE_MISMATCH",
    "GATE_DEPENDENCY_REFERENCE_INVALID",
    "GATE_DEPENDENCY_INVENTORY_MISMATCH",
    "GATE_DEPENDENCY_EXPIRED",
    "GATE_DEPENDENCY_UNRESOLVED",
    "GATE_RESPONSE_COLLECTION_INVALID",
    "GATE_RESPONSE_NOT_YET_VALID",
    "GATE_SAFETY_STATE_INVALID",
    "GATE_EVALUATION_INCOMPLETE",
)

STANDARD_LIMITATIONS: Final[tuple[str, ...]] = (
    "Restricted synthetic gate evaluation only.",
    "Fixture authority authentication remains external.",
    "Independent bindings are not digital signatures.",
    "Dependency and audit assertions are synthetic.",
    "No durable audit persistence is established.",
    "No runtime security or hard resource limits are established.",
    "Materiality rules remain candidate contracts.",
    "Partial inventory violation evaluation is not implemented.",
    "Final routing requires the separate routing engine.",
    "No religious classification is established.",
    "No financial or operational authority is granted.",
)


# ============================================================
# 07. COMMON HELPERS
# ============================================================

def unique_codes(codes: list[str]) -> list[str]:
    return list(dict.fromkeys(codes))


def scoped_reason(code: str, gate_id: str) -> str:
    return f"{code}:{gate_id}"


def valid_string_list(
    values: object,
    *,
    allow_empty: bool = True,
) -> bool:

    if type(values) is not list:
        return False

    if not values and not allow_empty:
        return False

    if not all(
        type(value) is str
        and bool(value.strip())
        and len(value) <= 256
        for value in values
    ):
        return False

    return len(values) == len(set(values))


def digest_matches(
    value: object,
    expected: object,
) -> bool:

    if not is_valid_binding(expected):
        return False

    try:
        return build_digest(value) == expected

    except (
        TypeError,
        ValueError,
        OverflowError,
        RecursionError,
    ):
        return False


def index_unique_records(
    records: object,
    identity_field: str,
) -> tuple[dict, set[str], bool]:

    if type(records) is not list:
        return {}, set(), False

    indexed = {}
    seen = set()
    duplicates = set()
    valid = True

    for record in records:

        if type(record) is not dict:
            valid = False
            continue

        identity = record.get(identity_field)

        if not is_valid_identifier(identity):
            valid = False
            continue

        if identity in seen:
            duplicates.add(identity)
            continue

        seen.add(identity)
        indexed[identity] = record

    for identity in duplicates:
        indexed.pop(identity, None)

    return indexed, duplicates, valid


# ============================================================
# 08. NON-COMPENSATORY DOMAIN CONVERSION
#
# This function evaluates a logical mapping only.
# It cannot validate evidence or grant authority.
# ============================================================

def derive_gate_result(
    applicability: str,
    required_value: bool,
    support_state: str,
    *,
    material_blockers: list[str],
) -> tuple[str, list[str]]:

    if type(required_value) is not bool:
        raise ValueError("Invalid required gate value.")

    if applicability not in (
        "APPLICABLE",
        "NOT_APPLICABLE",
        "UNKNOWN",
    ):
        raise ValueError("Invalid applicability state.")

    if support_state not in (
        "SUPPORTED_TRUE",
        "SUPPORTED_FALSE",
        "UNKNOWN",
        "CONFLICTED",
    ):
        raise ValueError("Invalid proposition state.")

    if not valid_string_list(material_blockers):
        raise ValueError("Invalid material blockers.")

    reasons = list(material_blockers)

    if applicability == "UNKNOWN":
        reasons.append("APPLICABILITY_UNKNOWN")
        return "UNKNOWN", unique_codes(reasons)

    if reasons:
        return "UNKNOWN", unique_codes(reasons)

    if applicability == "NOT_APPLICABLE":
        return "NOT_APPLICABLE", []

    if support_state == "CONFLICTED":
        return "UNKNOWN", ["MATERIAL_CONFLICT"]

    if support_state == "UNKNOWN":
        return "UNKNOWN", []

    actual_value = support_state == "SUPPORTED_TRUE"

    if actual_value is required_value:
        return "PASS", []

    return "FAIL", []


# ============================================================
# 09. EXACT SUPPORT REFERENCES
# ============================================================

def normalize_support_references(
    references: object,
) -> list[dict]:

    if type(references) is not list:
        raise ValueError("Invalid support reference list.")

    indexed = {}

    for reference in references:

        if not has_exact_fields(
            reference,
            SUPPORT_REFERENCE_FIELDS,
        ):
            raise ValueError("Malformed support reference.")

        kind = reference["kind"]
        value = reference["ref"]

        if kind == "EVIDENCE":

            value = build_evidence_reference(
                parse_evidence_reference(value)
            )

        elif kind == "PROOF":

            if not is_valid_binding(value):
                raise ValueError("Invalid proof reference.")

        else:
            raise ValueError("Unknown support reference kind.")

        normalized = {
            "kind": kind,
            "ref": value,
        }

        identity = build_digest(normalized)

        if identity in indexed:
            raise ValueError("Duplicate support reference.")

        indexed[identity] = normalized

    return [
        indexed[key]
        for key in sorted(indexed)
    ]


def build_expected_support_references(
    applicability: dict,
    requirement_diagnostic: dict | None,
) -> list[dict]:

    references = [
        {
            "kind": "EVIDENCE",
            "ref": reference,
        }
        for reference in applicability[
            "applicability_evidence_refs"
        ]
    ]

    if requirement_diagnostic is not None:

        support = requirement_diagnostic.get(
            "requirement_specific_support"
        )

        if support is not None:

            references.extend(
                {
                    "kind": "EVIDENCE",
                    "ref": reference,
                }
                for reference in support[
                    "selected_evidence_refs"
                ]
            )

            references.extend(
                {
                    "kind": "PROOF",
                    "ref": proof_id,
                }
                for proof_id in support[
                    "selected_proof_ids"
                ]
            )

    distinct = {
        build_digest(reference): reference
        for reference in references
    }

    return normalize_support_references(
        list(distinct.values())
    )


# ============================================================
# 10. REEVALUATE CURRENT KNOWLEDGE
#
# Never accept a provider's self-declared knowledge result.
# ============================================================

def reevaluate_gate_knowledge(
    context: dict,
    trusted_configuration: object,
    knowledge_inputs: object,
    *,
    material_integrity_status: object,
) -> tuple[dict | None, list[str]]:

    if not has_exact_fields(
        knowledge_inputs,
        KNOWLEDGE_INPUT_FIELDS,
    ):
        return None, ["GATE_KNOWLEDGE_INPUT_INVALID"]

    try:

        result = evaluate_knowledge_sufficiency(
            context=context["context_ref"],
            trusted_configuration=trusted_configuration,
            material_integrity_status=material_integrity_status,
            **knowledge_inputs,
        )

        if type(result) is not dict:
            return None, ["GATE_KNOWLEDGE_RESULT_INVALID"]

        result_id = result.get("result_id")

        payload = {
            key: value
            for key, value in result.items()
            if key != "result_id"
        }

        if not digest_matches(payload, result_id):
            return None, ["GATE_KNOWLEDGE_RESULT_INVALID"]

        if result_id != context["knowledge_result_ref"]["result_id"]:
            return None, ["GATE_KNOWLEDGE_RESULT_MISMATCH"]

        if (
            result.get("synthetic_only") is not True
            or result.get("execution_authorized") is not False
            or result.get("current_context_valid") is not True
            or result.get("context_id")
            != context["context_ref"]["context_id"]
            or result.get("sufficiency_state") not in (
                "SUFFICIENT",
                "INSUFFICIENT",
                "CONTRADICTORY",
            )
        ):
            return None, ["GATE_KNOWLEDGE_RESULT_INVALID"]

        if not same_representation(
            result["input_snapshot_ref"],
            context["input_snapshot_ref"],
        ):
            return None, ["GATE_KNOWLEDGE_RESULT_MISMATCH"]

        if not same_representation(
            result["policy_ref"],
            context["synthetic_policy_ref"],
        ):
            return None, ["GATE_KNOWLEDGE_RESULT_MISMATCH"]

        return result, []

    except (
        TypeError,
        ValueError,
        KeyError,
        OverflowError,
        RecursionError,
    ):
        return None, ["GATE_KNOWLEDGE_RESULT_INVALID"]


# ============================================================
# 11. REQUIREMENT-SPECIFIC DOMAIN EVALUATION
#
# Global sufficiency does not imply local gate PASS.
#
# A known negative result may establish a local violation
# even when other knowledge requirements remain unmet.
# ============================================================

def evaluate_domain_condition(
    definition: dict,
    applicability: dict,
    context: dict,
    knowledge: dict | None,
) -> dict:

    condition = definition["required_propositions"][0]

    applicability_ref = {
        "result_id": build_digest(applicability),
    }

    state = applicability["applicability_result"]

    blockers = []
    support_state = "UNKNOWN"
    diagnostic = None
    domain_valid = False

    if applicability[
        "applicability_established_within_fixture"
    ] is not True:

        state = "UNKNOWN"
        blockers.append("APPLICABILITY_UNKNOWN")

    elif applicability["blocking_reason_codes"]:

        state = "UNKNOWN"
        blockers.append("APPLICABILITY_UNKNOWN")

    if (
        knowledge is None
        or knowledge.get("evaluation_complete") is not True
    ):
        blockers.append("GATE_KNOWLEDGE_RESULT_INVALID")

    elif state == "APPLICABLE":

        matching = [
            item
            for item in knowledge["requirement_diagnostics"]
            if item["requirement_id"]
            == condition["requirement_id"]
        ]

        if len(matching) != 1:

            blockers.append(
                "GATE_KNOWLEDGE_REQUIREMENT_MISSING"
            )

        else:

            diagnostic = matching[0]

            required_determination = (
                "ESTABLISH_TRUE"
                if condition["required_value"]
                else "ESTABLISH_FALSE"
            )

            if (
                diagnostic["proposition_id"]
                != condition["proposition_id"]
                or diagnostic["applicability"] != "APPLICABLE"
                or diagnostic["required_determination"] not in (
                    "DETERMINE_TRUTH",
                    required_determination,
                )
            ):

                blockers.append(
                    "GATE_KNOWLEDGE_REQUIREMENT_MISMATCH"
                )

            else:

                filtered = diagnostic.get(
                    "requirement_specific_support"
                )

                if filtered is not None:

                    support_state = filtered[
                        "proposition_state"
                    ]

                if diagnostic.get("material_conflict") is True:

                    blockers.append("MATERIAL_CONFLICT")

                for reason in diagnostic[
                    "blocking_reason_codes"
                ]:

                    # A known-value mismatch is an established
                    # negative condition, not missing evidence.
                    #
                    # Threshold failure is represented by the
                    # unresolved signed support state.

                    if reason in (
                        "KNOWN_REQUIRED_VALUE_MISMATCH",
                        "KNOWLEDGE_THRESHOLD_NOT_MET",
                    ):
                        continue

                    blockers.append(reason)

                status = diagnostic["status"]

                if status not in (
                    "SATISFIED",
                    "UNSATISFIED",
                    "CONTRADICTORY",
                ):

                    blockers.append(
                        "GATE_KNOWLEDGE_REQUIREMENT_MISMATCH"
                    )

                if (
                    status == "UNSATISFIED"
                    and support_state in (
                        "SUPPORTED_TRUE",
                        "SUPPORTED_FALSE",
                    )
                    and "KNOWN_REQUIRED_VALUE_MISMATCH"
                    not in diagnostic["blocking_reason_codes"]
                ):

                    blockers.append(
                        "REMAINING_MATERIAL_BLOCKER"
                    )

                domain_valid = True

    elif state == "NOT_APPLICABLE":

        domain_valid = True

    derived, reasons = derive_gate_result(
        state,
        condition["required_value"],
        support_state,
        material_blockers=unique_codes(blockers),
    )

    result = {
        "rule_ref": definition["rule_ref"],
        "gate_id": definition["gate_id"],
        "applicability_ref": applicability_ref,

        "required_proposition_ref": {
            "proposition_id": condition["proposition_id"],
            "requirement_id": condition["requirement_id"],
        },

        "required_value": condition["required_value"],
        "knowledge_result_ref": context["knowledge_result_ref"],
        "support_state": support_state,
        "material_blockers": reasons,
        "derived_gate_result": derived,

        "domain_evaluation_available": domain_valid,

        "applicability": state,

        "expected_support_refs": (
            build_expected_support_references(
                applicability,
                diagnostic,
            )
        ),

        "known_required_value_mismatch": (
            diagnostic is not None
            and "KNOWN_REQUIRED_VALUE_MISMATCH"
            in diagnostic["blocking_reason_codes"]
        ),

        "execution_authorized": False,
    }

    return result


# ============================================================
# 12. INDEPENDENT ASSURANCE BINDING
#
# Provider authority and dependency status are external
# synthetic fixture assertions.
# ============================================================

def build_assurance_binding(
    context: dict,
    inventory_binding: str,
    applicability_binding: str,
    manifest: dict,
) -> str:

    return build_digest({
        "binding_version": ASSURANCE_BINDING_VERSION,
        "context": context,
        "inventory_binding": inventory_binding,
        "applicability_binding": applicability_binding,
        "manifest": manifest,
    })


def validate_assurance_manifest(
    manifest: object,
    context: dict,
    inventory_result: dict,
    expected_binding: object,
) -> tuple[dict, dict | None, list[str]]:

    if manifest is None:
        return {}, None, ["GATE_ASSURANCE_MISSING"]

    if not has_exact_fields(
        manifest,
        ASSURANCE_MANIFEST_FIELDS,
    ):
        return {}, None, ["GATE_ASSURANCE_INVALID"]

    if not same_representation(
        manifest["context_ref"],
        context,
    ):
        return {}, None, ["CONTEXT_MISMATCH"]

    if (
        manifest["fixture_authority_ref"]
        != context["fixture_authority_ref"]
    ):
        return {}, None, ["UNEXPECTED_AUTHORITY"]

    if not is_valid_binding(expected_binding):

        return {}, None, [
            "GATE_ASSURANCE_BINDING_INVALID"
        ]

    try:

        actual = build_assurance_binding(
            context,
            inventory_result["inventory_binding"],
            inventory_result["applicability_binding"],
            manifest,
        )

    except (
        TypeError,
        ValueError,
        OverflowError,
        RecursionError,
    ):

        return {}, None, [
            "GATE_ASSURANCE_BINDING_INVALID"
        ]

    if actual != expected_binding:

        return {}, None, [
            "GATE_ASSURANCE_BINDING_MISMATCH"
        ]

    indexed, duplicates, valid = index_unique_records(
        manifest["records"],
        "gate_id",
    )

    reasons = []

    if not valid:
        reasons.append("GATE_ASSURANCE_INVALID")

    for gate_id in sorted(duplicates):

        reasons.append(
            scoped_reason(
                "GATE_ASSURANCE_DUPLICATE",
                gate_id,
            )
        )

    required = set(
        inventory_result["required_gate_ids"]
    )

    for unexpected in sorted(set(indexed) - required):

        indexed.pop(unexpected)

        reasons.append(
            scoped_reason(
                "GATE_ASSURANCE_UNEXPECTED",
                unexpected,
            )
        )

    for gate_id in sorted(required - set(indexed)):

        reasons.append(
            scoped_reason(
                "GATE_ASSURANCE_MISSING",
                gate_id,
            )
        )

    safety = manifest["safety"]

    if (
        not has_exact_fields(safety, SAFETY_FIELDS)
        or type(safety["audit_integrity_established"]) is not bool
        or type(safety["active_containment"]) is not bool
        or not valid_string_list(safety["material_blockers"])
    ):

        reasons.append("GATE_SAFETY_STATE_INVALID")
        safety = None

    return indexed, safety, unique_codes(reasons)


# ============================================================
# 13. REQUIRED MATERIAL DEPENDENCIES
#
# Additional fixture dependencies may be declared.
# The core dependency inventory cannot be omitted.
# ============================================================

def build_dependency_id(
    kind: str,
    reference: object,
) -> str:

    return build_digest({
        "kind": kind,
        "reference": reference,
    })


def build_required_dependency_ids(
    context: dict,
    definition: dict,
    conversion: dict,
) -> list[str]:

    references = (
        ("CONTEXT", context),
        ("INVENTORY", context["gate_inventory_ref"]),
        ("POLICY", context["synthetic_policy_ref"]),
        ("KNOWLEDGE", context["knowledge_result_ref"]),
        ("SNAPSHOT", context["input_snapshot_ref"]),
        ("DEFINITION", definition),
        ("PROVIDER", definition["provider_ref"]),
        ("APPLICABILITY", conversion["applicability_ref"]),
        ("RULE", definition["rule_ref"]),
        ("MATERIALITY_RULE", definition["materiality_rule_ref"]),
    )

    identities = {
        build_dependency_id(kind, reference)
        for kind, reference in references
    }

    identities.update(
        build_dependency_id("SUPPORT", reference)
        for reference in conversion["expected_support_refs"]
    )

    return sorted(identities)


def validate_material_dependencies(
    response: dict,
    assurance: dict,
    context: dict,
    definition: dict,
    conversion: dict,
) -> list[str]:

    reasons = []

    declared = response["dependency_refs"]

    if (
        type(declared) is not list
        or not all(is_valid_binding(x) for x in declared)
        or len(declared) != len(set(declared))
    ):
        return ["GATE_DEPENDENCY_REFERENCE_INVALID"]

    records = assurance["dependencies"]

    if type(records) is not list:
        return ["GATE_DEPENDENCY_REFERENCE_INVALID"]

    seen = set()

    for record in records:

        if not has_exact_fields(
            record,
            DEPENDENCY_RECORD_FIELDS,
        ):

            reasons.append(
                "GATE_DEPENDENCY_REFERENCE_INVALID"
            )
            continue

        identity = record["dependency_id"]

        if (
            not is_valid_binding(identity)
            or identity in seen
        ):

            reasons.append(
                "GATE_DEPENDENCY_REFERENCE_INVALID"
            )
            continue

        seen.add(identity)

        if not same_representation(
            record["context_ref"],
            context,
        ):
            reasons.append("CONTEXT_MISMATCH")

        state = record["state"]

        if state == "INVALIDATED":

            reasons.append(
                "MATERIAL_DEPENDENCY_INVALIDATED"
            )

        elif state != "CURRENT":

            reasons.append(
                "GATE_DEPENDENCY_UNRESOLVED"
            )

        validity = evaluate_validity_interval(
            record["valid_from"],
            record["valid_until"],
            context["evaluation_at"],
        )

        if validity == "EXPIRED":
            reasons.append("GATE_DEPENDENCY_EXPIRED")

        elif validity != "CURRENT":
            reasons.append("GATE_DEPENDENCY_UNRESOLVED")

    mandatory = set(
        build_required_dependency_ids(
            context,
            definition,
            conversion,
        )
    )

    if (
        set(declared) != seen
        or not mandatory.issubset(seen)
    ):

        reasons.append(
            "GATE_DEPENDENCY_INVENTORY_MISMATCH"
        )

    return unique_codes(reasons)


# ============================================================
# 14. RESPONSE STRUCTURE AND TIME VALIDITY
# ============================================================

def validate_response_structure(
    response: object,
) -> list[str]:

    if not has_exact_fields(
        response,
        GATE_RESPONSE_REQUIRED_FIELDS,
    ):

        reasons = ["MALFORMED_RESPONSE"]

        if type(response) is dict and any(
            field in response
            for field in (
                "execution_authorized",
                "financial_execution_authorized",
                "policy_approved",
                "authority_override",
            )
        ):

            reasons.append(
                "UNAUTHORIZED_AUTHORITY_CLAIM"
            )

        return reasons

    for field in (
        "response_id",
        "gate_id",
        "gate_version",
        "provider_ref",
    ):

        if not is_valid_identifier(response[field]):
            return ["MALFORMED_RESPONSE"]

    declared = response["declared_gate_result"]

    if type(declared) is not str:
        return ["MALFORMED_RESPONSE"]

    if declared not in GATE_RESULT_STATES:
        return ["MALFORMED_RESPONSE"]

    if not valid_string_list(response["reason_codes"]):
        return ["MALFORMED_RESPONSE"]

    if (
        type(response["support_refs"]) is not list
        or type(response["dependency_refs"]) is not list
    ):
        return ["MALFORMED_RESPONSE"]

    return []


def validate_response_time(
    response: dict,
    context: dict,
) -> list[str]:

    try:

        evaluated = parse_explicit_utc(
            response["evaluated_at"]
        )

        current = parse_explicit_utc(
            context["evaluation_at"]
        )

        start = parse_explicit_utc(
            response["valid_from"]
        )

        end = parse_explicit_utc(
            response["valid_until"]
        )

    except (
        TypeError,
        ValueError,
        OverflowError,
    ):
        return ["MALFORMED_RESPONSE"]

    if (
        start >= end
        or evaluated > current
        or evaluated >= end
    ):
        return ["MALFORMED_RESPONSE"]

    if current >= end:
        return ["EXPIRED_RESPONSE"]

    if current < start:
        return ["GATE_RESPONSE_NOT_YET_VALID"]

    return []


# ============================================================
# 15. RESPONSE COLLECTION SCREENING
#
# Detect duplicates before shape validation or indexing.
# Malformed responses cannot hide duplicated identities.
# ============================================================

def screen_gate_responses(
    responses: object,
    required_ids: list[str],
) -> tuple[dict, dict, list[str], list[dict]]:

    if type(responses) is not list:

        return {}, {}, [
            "GATE_RESPONSE_COLLECTION_INVALID"
        ], []

    gate_counts = Counter()
    response_counts = Counter()

    for response in responses:

        if type(response) is not dict:
            continue

        gate_id = response.get("gate_id")
        response_id = response.get("response_id")

        if is_valid_identifier(gate_id):
            gate_counts[gate_id] += 1

        if is_valid_identifier(response_id):
            response_counts[response_id] += 1

    reasons = []
    grouped = {}
    invalid_by_gate = {}
    claims = []

    required = set(required_ids)

    for response in responses:

        if type(response) is not dict:

            reasons.append("MALFORMED_RESPONSE")
            continue

        gate_id = response.get("gate_id")
        response_id = response.get("response_id")
        declared = response.get("declared_gate_result")

        valid_gate_id = is_valid_identifier(gate_id)
        valid_response_id = is_valid_identifier(response_id)

        claims.append({
            "gate_id": gate_id if valid_gate_id else None,

            "response_id": (
                response_id
                if valid_response_id
                else None
            ),

            "declared_gate_result": (
                declared
                if type(declared) is str
                and declared in GATE_RESULT_STATES
                else None
            ),

            "claim_is_verified_violation": False,
        })

        local = validate_response_structure(response)

        if valid_gate_id and gate_counts[gate_id] > 1:
            local.append("DUPLICATE_RESPONSE")

        if (
            valid_response_id
            and response_counts[response_id] > 1
        ):

            local.append("DUPLICATE_RESPONSE")

            reasons.append(
                scoped_reason(
                    "DUPLICATE_RESPONSE_ID",
                    response_id,
                )
            )

        if valid_gate_id and gate_id not in required:
            local.append("UNEXPECTED_RESPONSE")

        local = unique_codes(local)

        if local:

            if valid_gate_id:

                scoped = [
                    scoped_reason(code, gate_id)
                    for code in local
                ]

                reasons.extend(scoped)

                invalid_by_gate.setdefault(
                    gate_id, []
                ).extend(local)

            else:
                reasons.extend(local)

            continue

        grouped[gate_id] = response

    # Never retain any response from a duplicated
    # or otherwise invalid gate-response group.

    for gate_id in invalid_by_gate:
        grouped.pop(gate_id, None)

    return (
        grouped,
        {
            key: unique_codes(value)
            for key, value in invalid_by_gate.items()
        },
        unique_codes(reasons),
        claims,
    )


# ============================================================
# 16. RESPONSE VALIDITY CLASSIFICATION
# ============================================================

def determine_response_validity(
    reasons: list[str],
) -> str:

    if not reasons:
        return "VALID"

    precedence = (
        "DUPLICATE_RESPONSE",
        "UNEXPECTED_RESPONSE",
        "MALFORMED_RESPONSE",
        "UNEXPECTED_AUTHORITY",
        "CONTEXT_MISMATCH",
        "EXPIRED_RESPONSE",
        "APPLICABILITY_MISMATCH",
        "UNSUPPORTED_RESULT",
    )

    for state in precedence:

        if state in reasons:
            return state

    if any(
        code.startswith("GATE_DEPENDENCY_")
        or code == "MATERIAL_DEPENDENCY_INVALIDATED"
        for code in reasons
    ):
        return "INVALIDATED_DEPENDENCY"

    if "MISSING_RESPONSE" in reasons:
        return "MISSING_RESPONSE"

    # Unknown local validation failures must not
    # become VALID through missing classification.

    return "UNSUPPORTED_RESULT"


# ============================================================
# 17. VALIDATE SINGLE GATE RESPONSE
# ============================================================

def validate_gate_response(
    response: dict,
    definition: dict,
    context: dict,
    conversion: dict,
    assurance: dict | None,
) -> list[str]:

    reasons = validate_response_structure(response)

    if reasons:
        return reasons

    if (
        response["gate_id"] != definition["gate_id"]
        or response["gate_version"] != definition["gate_version"]
    ):
        reasons.append("CONTEXT_MISMATCH")

    if response["provider_ref"] != definition["provider_ref"]:
        reasons.append("UNEXPECTED_AUTHORITY")

    expected_refs = {
        "context_ref": context,
        "inventory_ref": context["gate_inventory_ref"],
        "policy_ref": context["synthetic_policy_ref"],
        "knowledge_result_ref": context["knowledge_result_ref"],
        "applicability_ref": conversion["applicability_ref"],
    }

    for field, expected in expected_refs.items():

        if not same_representation(
            response[field],
            expected,
        ):
            reasons.append("CONTEXT_MISMATCH")

    reasons.extend(
        validate_response_time(response, context)
    )

    if assurance is None:

        reasons.append("GATE_ASSURANCE_MISSING")

    elif not has_exact_fields(
        assurance,
        ASSURANCE_RECORD_FIELDS,
    ):

        reasons.append("GATE_ASSURANCE_INVALID")

    else:

        if assurance["gate_id"] != definition["gate_id"]:
            reasons.append("CONTEXT_MISMATCH")

        if not digest_matches(
            definition,
            assurance["definition_digest"],
        ):

            reasons.append(
                "GATE_DEFINITION_BINDING_MISMATCH"
            )

        if not digest_matches(
            response,
            assurance["response_digest"],
        ):

            reasons.append(
                "GATE_RESPONSE_BINDING_MISMATCH"
            )

        reasons.extend(
            validate_material_dependencies(
                response,
                assurance,
                context,
                definition,
                conversion,
            )
        )

    try:

        actual_support = normalize_support_references(
            response["support_refs"]
        )

    except (
        TypeError,
        ValueError,
        KeyError,
        RecursionError,
        OverflowError,
    ):

        reasons.append(
            "GATE_SUPPORT_REFERENCE_INVALID"
        )

    else:

        if not same_representation(
            actual_support,
            conversion["expected_support_refs"],
        ):

            reasons.append(
                "GATE_SUPPORT_REFERENCE_MISMATCH"
            )

    declared = response["declared_gate_result"]
    applicability = conversion["applicability"]

    if applicability == "UNKNOWN":

        reasons.append("APPLICABILITY_UNKNOWN")

        if declared == "NOT_APPLICABLE":
            reasons.append("UNSUPPORTED_NOT_APPLICABLE")

    elif (
        applicability == "APPLICABLE"
        and declared == "NOT_APPLICABLE"
    ):

        reasons.append("APPLICABILITY_MISMATCH")

    elif (
        applicability == "NOT_APPLICABLE"
        and declared != "NOT_APPLICABLE"
    ):

        reasons.append("APPLICABILITY_MISMATCH")

    if conversion["domain_evaluation_available"] is not True:
        reasons.append("UNSUPPORTED_RESULT")

    if declared != conversion["derived_gate_result"]:
        reasons.append("UNSUPPORTED_RESULT")

    return unique_codes(reasons)


# ============================================================
# 18. GATE DIAGNOSTIC RECORD
# ============================================================

def build_gate_diagnostic(
    definition: dict,
    applicability: dict,
    conversion: dict,
    response: dict | None,
    validity_reasons: list[str],
) -> dict:

    gate_id = definition["gate_id"]

    validity = determine_response_validity(
        validity_reasons
    )

    valid = validity == "VALID"

    admitted_result = (
        conversion["derived_gate_result"]
        if valid
        else None
    )

    reasons = [
        *validity_reasons,
        *conversion["material_blockers"],
    ]

    if valid and admitted_result == "FAIL":
        reasons.append("MANDATORY_FAIL")

    if valid and admitted_result == "UNKNOWN":
        reasons.append("GATE_UNKNOWN")

    if conversion["known_required_value_mismatch"]:
        reasons.append("KNOWN_REQUIRED_VALUE_MISMATCH")

    established_violation = (
        valid
        and applicability["applicability_result"] == "APPLICABLE"
        and admitted_result == "FAIL"
    )

    return {
        "gate_id": gate_id,
        "gate_version": definition["gate_version"],

        "response_id": (
            response["response_id"]
            if response is not None
            else None
        ),

        "declared_gate_result": (
            response["declared_gate_result"]
            if response is not None
            else None
        ),

        "response_validity": validity,
        "response_valid": valid,

        "applicability_result": (
            applicability["applicability_result"]
        ),

        "derived_gate_result": (
            conversion["derived_gate_result"]
        ),

        "admitted_gate_result": admitted_result,

        "current_violation_established": (
            established_violation
        ),

        "domain_conversion": conversion,

        "dependency_refs": (
            list(response["dependency_refs"])
            if valid and response is not None
            else []
        ),

        "declared_reason_codes": (
            list(response["reason_codes"])
            if response is not None
            else []
        ),

        "blocking_reason_codes": [
            scoped_reason(code, gate_id)
            for code in unique_codes(reasons)
        ],

        "execution_authorized": False,
    }


# ============================================================
# 19. NON-COMPENSATORY AGGREGATION
#
# Every conjunct must be established independently.
# A valid excluded gate is not counted as PASS.
# ============================================================

def aggregate_gate_diagnostics(
    inventory_result: dict,
    knowledge: dict | None,
    diagnostics: list[dict],
    safety: dict | None,
    blocking_reasons: list[str],
) -> dict:

    reasons = list(blocking_reasons)

    required = inventory_result["required_gate_ids"]

    observed = [
        item["gate_id"]
        for item in diagnostics
    ]

    violations = sorted(
        item["gate_id"]
        for item in diagnostics
        if item["current_violation_established"] is True
    )

    applicable = [
        item
        for item in diagnostics
        if item["applicability_result"] == "APPLICABLE"
    ]

    excluded = [
        item
        for item in diagnostics
        if item["applicability_result"] == "NOT_APPLICABLE"
    ]

    for diagnostic in diagnostics:

        reasons.extend(
            diagnostic["blocking_reason_codes"]
        )

    if knowledge is None:

        knowledge_state = "INVALID_CONTEXT"

    else:

        knowledge_state = knowledge["sufficiency_state"]

        reasons.extend(
            knowledge["blocking_reason_codes"]
        )

    if knowledge_state != "SUFFICIENT":
        reasons.append("KNOWLEDGE_INSUFFICIENT")

    if safety is None:

        reasons.append("GATE_SAFETY_STATE_INVALID")

    else:

        if safety["audit_integrity_established"] is not True:

            reasons.append(
                "MANDATORY_AUDIT_INTEGRITY_UNAVAILABLE"
            )

        if safety["active_containment"] is True:
            reasons.append("ACTIVE_CONTAINMENT")

        reasons.extend(safety["material_blockers"])

    inventory_exact = (
        bool(required)
        and len(required) == len(set(required))
        and len(observed) == len(set(observed))
        and set(observed) == set(required)
    )

    checks = {
        "current_common_context_valid": (
            inventory_result["current_context_valid"] is True
            and knowledge is not None
            and knowledge["current_context_valid"] is True
        ),

        "fixture_inventory_valid": (
            inventory_result["inventory_valid"] is True
        ),

        "complete_nonempty_inventory": (
            inventory_exact
            and inventory_result["inventory_complete"] is True
        ),

        "exact_valid_response_per_gate": (
            inventory_exact
            and all(
                item["response_valid"] is True
                for item in diagnostics
            )
        ),

        "all_applicability_resolved": (
            inventory_result["applicability_complete"] is True
        ),

        "nonempty_applicable_subset": bool(applicable),

        "all_applicable_gates_pass": (
            bool(applicable)
            and all(
                item["admitted_gate_result"] == "PASS"
                for item in applicable
            )
        ),

        "all_exclusions_valid": (
            all(
                item["response_valid"] is True
                and item["admitted_gate_result"] == "NOT_APPLICABLE"
                for item in excluded
            )
        ),

        "knowledge_sufficient": (
            knowledge_state == "SUFFICIENT"
            and knowledge is not None
            and knowledge["evaluation_complete"] is True
        ),

        "audit_integrity_established_in_fixture": (
            safety is not None
            and safety["audit_integrity_established"] is True
        ),

        "no_active_containment": (
            safety is not None
            and safety["active_containment"] is False
        ),

        "no_remaining_material_blocker": (
            safety is not None
            and not reasons
        ),
    }

    continuation = all(checks.values())

    if not continuation and not reasons:
        reasons.append("GATE_EVALUATION_INCOMPLETE")

    return {
        "knowledge_sufficiency": knowledge_state,

        "established_violations": violations,

        "continuation_predicates": checks,

        "continuation_conditions_established": (
            continuation
        ),

        "material_blockers": unique_codes(reasons),

        "applicable_gate_count": len(applicable),

        "excluded_gate_count": len(excluded),

        # Final precedence and bounded WAIT handling
        # belong to qht.decision.routing.
        #
        # This module does not issue a final route.

        "candidate_route": None,

        "routing_required": True,

        "execution_authorized": False,
    }


# ============================================================
# 20. FINAL AGGREGATION RECORD
# ============================================================

def build_gate_evaluation_result(
    *,
    context: dict | None,
    inventory_result: dict,
    knowledge: dict | None,
    diagnostics: list[dict],
    claims: list[dict],
    safety: dict | None,
    reasons: list[str],
) -> dict:

    aggregation = aggregate_gate_diagnostics(
        inventory_result,
        knowledge,
        diagnostics,
        safety,
        reasons,
    )

    result = {
        "module_id": MODULE_ID,
        "module_version": MODULE_VERSION,
        "architecture_id": ARCHITECTURE_ID,
        "contract_status": CONTRACT_STATUS,

        "context_ref": context,

        "inventory_ref": inventory_result["inventory_ref"],

        "required_gate_ids": (
            inventory_result["required_gate_ids"]
        ),

        "response_diagnostics": sorted(
            diagnostics,
            key=lambda item: item["gate_id"],
        ),

        "applicability_diagnostics": (
            inventory_result["applicability_diagnostics"]
        ),

        "received_claims": claims,

        "knowledge_result_ref": (
            {"result_id": knowledge["result_id"]}
            if knowledge is not None
            else None
        ),

        "current_context_valid": (
            inventory_result["current_context_valid"]
        ),

        "inventory_valid": inventory_result["inventory_valid"],

        "safety_fixture": safety,

        **aggregation,

        "all_blocking_reasons": (
            aggregation["material_blockers"]
        ),

        "routing_finalized": False,

        "gate_evaluation_complete": (
            bool(inventory_result["required_gate_ids"])
            and inventory_result["inventory_valid"] is True
            and knowledge is not None
            and knowledge["evaluation_complete"] is True
            and safety is not None
            and len(diagnostics)
            == len(inventory_result["required_gate_ids"])
        ),

        "limitations": list(STANDARD_LIMITATIONS),

        **build_safe_boundary(),
    }

    return {
        "result_id": build_digest(result),
        **result,
    }


# ============================================================
# 21. MAIN MANDATORY GATE PIPELINE
# ============================================================

def evaluate_mandatory_gates(
    *,
    context: object,
    trusted_configuration: object,
    inventory: object,
    applicability_records: object,
    applicability_evidence: object,
    expected_inventory_binding: object,
    expected_applicability_binding: object,
    knowledge_inputs: object,
    gate_responses: object,
    assurance_manifest: object,
    expected_assurance_binding: object,
    material_integrity_status: object = "UNKNOWN",
) -> dict:

    # Stage 1: Reevaluate independent inventory.

    inventory_result = evaluate_gate_inventory(
        context=context,
        trusted_configuration=trusted_configuration,
        inventory=inventory,
        applicability_records=applicability_records,
        applicability_evidence=applicability_evidence,
        expected_inventory_binding=expected_inventory_binding,
        expected_applicability_binding=expected_applicability_binding,
        material_integrity_status=material_integrity_status,
    )

    reasons = list(
        inventory_result["blocking_reason_codes"]
    )

    diagnostics = []
    knowledge = None
    safety = None

    current_context = (
        context
        if inventory_result["current_context_valid"] is True
        else None
    )

    # Stage 2: Screen received responses before indexing.

    responses, invalid_responses, response_reasons, claims = (
        screen_gate_responses(
            gate_responses,
            inventory_result["required_gate_ids"],
        )
    )

    reasons.extend(response_reasons)

    def finish() -> dict:

        return build_gate_evaluation_result(
            context=current_context,
            inventory_result=inventory_result,
            knowledge=knowledge,
            diagnostics=diagnostics,
            claims=claims,
            safety=safety,
            reasons=unique_codes(reasons),
        )

    # No current violation can be established from
    # an invalid common context.

    if current_context is None:

        reasons.append("COMMON_CONTEXT_INVALID")
        return finish()

    # The current inventory module does not preserve
    # independently validated partial definitions.
    #
    # Therefore invalid inventories cannot establish
    # local current violations in this version.

    if inventory_result["inventory_valid"] is not True:
        return finish()

    # Stage 3: Reevaluate knowledge using original inputs.

    knowledge, knowledge_reasons = reevaluate_gate_knowledge(
        current_context,
        trusted_configuration,
        knowledge_inputs,
        material_integrity_status=material_integrity_status,
    )

    reasons.extend(knowledge_reasons)

    # Stage 4: Independent fixture assurance and safety.

    assurances, safety, assurance_reasons = (
        validate_assurance_manifest(
            assurance_manifest,
            current_context,
            inventory_result,
            expected_assurance_binding,
        )
    )

    reasons.extend(assurance_reasons)

    # Stage 5: Preserve exact applicability diagnostics.

    applicability_index = {
        item["gate_id"]: item
        for item in inventory_result[
            "applicability_diagnostics"
        ]
    }

    # Stage 6: Evaluate every declared gate.
    #
    # Do not stop after the first established failure.

    for definition in inventory_result["gate_definitions"]:

        gate_id = definition["gate_id"]

        applicability = applicability_index.get(gate_id)

        if applicability is None:

            applicability = {
                "gate_id": gate_id,
                "gate_version": definition["gate_version"],
                "applicability_result": "UNKNOWN",
                "applicability_evidence_refs": [],
                "applicability_established_within_fixture": False,

                "blocking_reason_codes": [
                    scoped_reason(
                        "APPLICABILITY_UNKNOWN",
                        gate_id,
                    )
                ],
            }

        try:

            conversion = evaluate_domain_condition(
                definition,
                applicability,
                current_context,
                knowledge,
            )

            response = responses.get(gate_id)

            validity_reasons = list(
                invalid_responses.get(gate_id, [])
            )

            if not validity_reasons:

                if response is None:

                    validity_reasons.append(
                        "MISSING_RESPONSE"
                    )

                else:

                    validity_reasons.extend(
                        validate_gate_response(
                            response,
                            definition,
                            current_context,
                            conversion,
                            assurances.get(gate_id),
                        )
                    )

            diagnostic = build_gate_diagnostic(
                definition,
                applicability,
                conversion,
                response,
                unique_codes(validity_reasons),
            )

        except (
            TypeError,
            ValueError,
            KeyError,
            OverflowError,
            RecursionError,
        ):

            # Preserve failure of this evaluation without
            # inventing a current mandatory violation.

            diagnostic = {
                "gate_id": gate_id,
                "gate_version": definition["gate_version"],
                "response_id": None,
                "response_validity": "UNSUPPORTED_RESULT",
                "response_valid": False,

                "applicability_result": (
                    applicability["applicability_result"]
                ),

                "derived_gate_result": "UNKNOWN",
                "admitted_gate_result": None,
                "current_violation_established": False,

                "blocking_reason_codes": [
                    scoped_reason(
                        "GATE_EVALUATION_INCOMPLETE",
                        gate_id,
                    )
                ],

                "execution_authorized": False,
            }

        diagnostics.append(diagnostic)

    # Stage 7: Aggregate without scores or compensation.

    return finish()


# ============================================================
# 22. MODULE METADATA
# ============================================================

def get_gates_metadata() -> dict:

    return {
        "module_id": MODULE_ID,
        "module_version": MODULE_VERSION,
        "architecture_id": ARCHITECTURE_ID,
        "readiness_profile": READINESS_PROFILE,
        "contract_status": CONTRACT_STATUS,

        "gate_response_required_fields": list(
            GATE_RESPONSE_REQUIRED_FIELDS
        ),

        "response_validity_states": list(
            GATE_RESPONSE_VALIDITY_STATES
        ),

        "gate_result_states": list(
            GATE_RESULT_STATES
        ),

        "domain_conversion_required_fields": list(
            DOMAIN_CONVERSION_REQUIRED_FIELDS
        ),

        "aggregation_required_fields": list(
            AGGREGATION_REQUIRED_FIELDS
        ),

        "reason_codes": list(GATE_REASON_CODES),

        "reevaluates_knowledge": True,

        "requires_independent_fixture_binding": True,

        "supports_negative_required_values": True,

        "supports_unknown_gate_outcomes": True,

        "supports_justified_exclusions": True,

        "rejects_duplicate_gate_responses": True,

        "rejects_duplicate_response_identities": True,

        "rejects_unsupported_pass": True,

        "rejects_unsupported_fail": True,

        "mandatory_constraints_compensatory": False,

        "weighted_score_override_allowed": False,

        "partial_inventory_violation_evaluation_supported": False,

        "final_routing_implemented": False,

        "hard_resource_enforcement_established": False,

        "requires_external_dependencies": False,

        "uses_system_clock": False,

        **build_safe_boundary(),
    }


# ============================================================
# END OF QHT MANDATORY GATE EVALUATION ENGINE
# ============================================================