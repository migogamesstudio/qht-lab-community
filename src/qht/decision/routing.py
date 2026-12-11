"""
QHT Lab - Diagnostic Decision Routing Engine.

Module: qht.decision.routing
Version: 0.1.0
Architecture: QHT-AR-002
Component: QHT-AR002-C07
Readiness profile: QHT-MC005-RP002
Status: CANDIDATE_UNAPPROVED

Research basis:
    QHT-M-003
    QHT-M-004
    QHT-M-007
    QHT-M-008
    QHT-M-009
    QHT-M-010
    QHT-SR-002
    QHT-SR-003
    QHT-SR-004
    QHT-SR-005
    QHT-AR-002, Sections 26-29

Methodological inspiration:
    Evidence before judgment.
    Recognition of uncertainty.
    Protection before optimization.
    Objective evaluation.
    Preservation of historical accountability.
    Bounded investigation.

Restrictions:
    Synthetic reasoning only.
    No financial recommendations.
    No broker access.
    No execution authorization.
    No automatic containment clearance.
    No automatic resolution attempts.
    No autonomous policy modification.

Independent fixture bindings are not authentication.
This module does not enforce operating-system isolation.
"""

from typing import Final

from ..core.context import (
    INTEGRITY_ESTABLISHED,
    evaluate_integrity_observation,
    parse_explicit_utc,
)

from ..evidence.identity import is_valid_identifier
from ..evidence.admission import has_exact_fields
from ..reasoning.propositions import is_valid_binding

from ..reasoning.inference import (
    build_digest,
    same_representation,
)

from ..policy.gates import (
    evaluate_mandatory_gates,
    valid_string_list,
    unique_codes,
    digest_matches,
)

from ..policy.inventory import build_safe_boundary


# ============================================================
# 01. MODULE IDENTITY
# ============================================================

MODULE_ID: Final[str] = "QHT-DECISION-ROUTING"
MODULE_VERSION: Final[str] = "0.1.0"
ARCHITECTURE_ID: Final[str] = "QHT-AR-002"
READINESS_PROFILE: Final[str] = "QHT-MC005-RP002"
CONTRACT_STATUS: Final[str] = "CANDIDATE_UNAPPROVED"


# ============================================================
# 02. INHERITED SR003 ROUTING CONTRACT
# ============================================================

ROUTE_PRECEDENCE: Final[tuple[str, ...]] = (
    "CONTAINMENT_REQUIRED",
    "REJECTED",
    "REVIEW_REQUIRED",
    "WAIT",
    "CONTINUE_EVALUATION",
)

ROUTING_REQUIRED_FIELDS: Final[tuple[str, ...]] = (
    "primary_route",
    "all_blocking_reasons",
    "established_current_violations",
    "historical_violations",
    "affected_scope",
    "resolution_disposition",
    "execution_authorized",
)

BOUNDED_RESOLUTION_FIELDS: Final[tuple[str, ...]] = (
    "resolution_id",
    "blocked_context_ref",
    "blocker_refs",
    "purpose",
    "allowed_methods",
    "max_attempts",
    "deadline",
    "remaining_budget",
    "attempt_history",
    "disposition",
)

CONTAINMENT_STATES: Final[tuple[str, ...]] = (
    "NOT_CONTAINED",
    "CONTAINED",
    "RESOLUTION_PENDING",
    "RESUMPTION_REVIEW_PENDING",
)

ROUTING_OUTPUT_FIELDS: Final[tuple[str, ...]] = (
    "result_id",
    "context_ref",
    "policy_ref",
    "inventory_ref",
    "knowledge_result_ref",
    "response_refs",
    "gate_diagnostics",
    "all_blocking_reasons",
    "established_current_violations",
    "historical_refs",
    "primary_route",
    "containment_diagnostics",
    "limitations",
    "synthetic_only",
    "execution_authorized",
)


# ============================================================
# 03. CANDIDATE INTEGRATION CONTRACTS
# ============================================================

GATE_INPUT_FIELDS: Final[tuple[str, ...]] = (
    "context",
    "trusted_configuration",
    "inventory",
    "applicability_records",
    "applicability_evidence",
    "expected_inventory_binding",
    "expected_applicability_binding",
    "knowledge_inputs",
    "gate_responses",
    "assurance_manifest",
    "expected_assurance_binding",
    "material_integrity_status",
)

ROUTING_CONTROL_FIELDS: Final[tuple[str, ...]] = (
    "context_ref",
    "fixture_authority_ref",
    "evaluation_mode",
    "common_integrity_established",
    "runtime_integrity_established",
    "audit_integrity_established",
    "containment_state",
    "containment_refs",
    "impact_scope_known",
    "prior_route_invalidated",
    "affected_scope",
    "external_blockers",
    "resolution_plan",
    "historical_records",
)

HISTORICAL_RECORD_FIELDS: Final[tuple[str, ...]] = (
    "result_id",
    "context_id",
    "primary_route",
    "established_current_violations",
)

ATTEMPT_HISTORY_FIELDS: Final[tuple[str, ...]] = (
    "attempt_id",
    "observed_at",
    "outcome",
)

EVALUATION_MODES: Final[tuple[str, ...]] = (
    "CURRENT",
    "HISTORICAL_ONLY",
)

RESOLUTION_METHODS: Final[tuple[str, ...]] = (
    "REVIEW_EXISTING_SYNTHETIC_EVIDENCE",
    "REQUEST_SYNTHETIC_FIXTURE_RESPONSE",
    "REVIEW_SYNTHETIC_KNOWLEDGE_GAP",
)

RESOLUTION_ATTEMPT_OUTCOMES: Final[tuple[str, ...]] = (
    "RESOLVED",
    "UNRESOLVED",
    "INCONCLUSIVE",
    "INVALID",
)

ROUTING_BINDING_VERSION: Final[str] = (
    "QHT-ROUTING-CONTROLS-0.1"
)

BROAD_CONTAINMENT_SCOPE: Final[str] = (
    "ALL_POTENTIALLY_AFFECTED_CONTEXTS"
)


# ============================================================
# 04. REASON CLASSIFICATION
#
# WAIT is an explicit allowlist.
# Unknown blockers require review.
# ============================================================

TEMPORARY_BLOCKER_CODES: Final[tuple[str, ...]] = (
    "MISSING_RESPONSE",
    "GATE_UNKNOWN",
    "KNOWLEDGE_INSUFFICIENT",
    "KNOWLEDGE_THRESHOLD_NOT_MET",
    "KNOWLEDGE_PROPOSITION_MISSING",
)

CONTAINMENT_REASON_CODES: Final[tuple[str, ...]] = (
    "ACTIVE_CONTAINMENT",
    "MATERIAL_INTEGRITY_FAILED",
    "MATERIAL_INTEGRITY_UNESTABLISHED",
    "INTEGRITY_OBSERVATION_INVALID",
    "MATERIAL_RUNTIME_INTEGRITY_UNESTABLISHED",
    "MANDATORY_AUDIT_INTEGRITY_UNAVAILABLE",
    "IMPACT_SCOPE_UNKNOWN",
    "STALE_PRIOR_ROUTE",
    "ROUTING_CONTROLS_INVALID",
    "ROUTING_CONTROL_BINDING_MISMATCH",
    "ROUTING_CONTROL_BINDING_INVALID",
)

ROUTING_REASON_CODES: Final[tuple[str, ...]] = (
    "ACTIVE_CONTAINMENT",
    "COMMON_CONTEXT_INVALID",
    "HISTORICAL_CONTEXT_NOT_CURRENT",
    "IMPACT_SCOPE_UNKNOWN",
    "MANDATORY_FAIL",
    "MATERIAL_INTEGRITY_UNESTABLISHED",
    "MATERIAL_RUNTIME_INTEGRITY_UNESTABLISHED",
    "MANDATORY_AUDIT_INTEGRITY_UNAVAILABLE",
    "REMAINING_MATERIAL_BLOCKER",
    "RESOLUTION_BUDGET_EXHAUSTED",
    "RESOLUTION_UNAVAILABLE",
    "RESUMPTION_REVIEW_REQUIRED",
    "STALE_PRIOR_ROUTE",
    "ROUTING_CONTROLS_INVALID",
    "ROUTING_CONTROL_BINDING_INVALID",
    "ROUTING_CONTROL_BINDING_MISMATCH",
    "ROUTING_GATE_INPUT_INVALID",
    "ROUTING_GATE_RESULT_INVALID",
    "ROUTING_GATE_EVALUATION_ERROR",
    "ROUTING_CONTINUATION_UNESTABLISHED",
    "ROUTING_SAFETY_STATE_MISMATCH",
    "ROUTING_RESOLUTION_INVALID",
    "ROUTING_HISTORICAL_RECORD_INVALID",
)

STANDARD_LIMITATIONS: Final[tuple[str, ...]] = (
    "Restricted synthetic routing only.",
    "Independent fixture authority is not authenticated.",
    "Containment is diagnostic, not operating-system isolation.",
    "Historical records are independently supplied fixture claims.",
    "No durable history or audit persistence is established.",
    "No resolution method is executed by this module.",
    "No automatic containment clearance is permitted.",
    "Unknown reason codes conservatively require review.",
    "Dependency propagation belongs to the invalidation module.",
    "No financial decision or execution authority is granted.",
)


# ============================================================
# 05. GENERAL VALIDATION
# ============================================================

def reason_code(value: str) -> str:
    return value.split(":", 1)[0]


def valid_nonnegative_integer(value: object) -> bool:
    return type(value) is int and value >= 0


def valid_identifier_list(
    values: object,
    *,
    allow_empty: bool = True,
) -> bool:

    return (
        type(values) is list
        and (allow_empty or bool(values))
        and all(is_valid_identifier(x) for x in values)
        and len(values) == len(set(values))
    )


def build_routing_control_binding(
    gate_inputs: dict,
    controls: dict,
) -> str:

    return build_digest({
        "binding_version": ROUTING_BINDING_VERSION,
        "gate_inputs": gate_inputs,
        "controls": controls,
    })


# ============================================================
# 06. ROUTE PRECEDENCE
#
# All conditions are evaluated independently.
# Selecting a primary route never deletes other reasons.
# ============================================================

def determine_primary_route(
    *,
    containment_required: bool,
    current_violation_established: bool,
    review_required: bool,
    bounded_wait_available: bool,
    continuation_established: bool,
) -> str:

    flags = (
        containment_required,
        current_violation_established,
        review_required,
        bounded_wait_available,
        continuation_established,
    )

    if any(type(value) is not bool for value in flags):
        raise TypeError("Routing predicates must be booleans.")

    if containment_required:
        return "CONTAINMENT_REQUIRED"

    if current_violation_established:
        return "REJECTED"

    if review_required:
        return "REVIEW_REQUIRED"

    if bounded_wait_available:
        return "WAIT"

    if continuation_established:
        return "CONTINUE_EVALUATION"

    return "REVIEW_REQUIRED"


# ============================================================
# 07. HISTORICAL RECORD VALIDATION
#
# Historical violations never become current violations.
# ============================================================

def validate_historical_records(
    records: object,
) -> tuple[list[dict], list[str]]:

    if type(records) is not list:
        return [], ["ROUTING_HISTORICAL_RECORD_INVALID"]

    indexed = {}
    seen = set()
    duplicates = set()
    reasons = []

    for record in records:

        if not has_exact_fields(
            record,
            HISTORICAL_RECORD_FIELDS,
        ):
            reasons.append("ROUTING_HISTORICAL_RECORD_INVALID")
            continue

        identity = record["result_id"]

        if (
            not is_valid_binding(identity)
            or not is_valid_identifier(record["context_id"])
            or record["primary_route"] not in ROUTE_PRECEDENCE
            or not valid_identifier_list(
                record["established_current_violations"]
            )
        ):
            reasons.append("ROUTING_HISTORICAL_RECORD_INVALID")
            continue

        if (
            record["established_current_violations"]
            and record["primary_route"] not in (
                "REJECTED",
                "CONTAINMENT_REQUIRED",
            )
        ):
            reasons.append("ROUTING_HISTORICAL_RECORD_INVALID")
            continue

        if (
            record["primary_route"] == "REJECTED"
            and not record["established_current_violations"]
        ):
            reasons.append("ROUTING_HISTORICAL_RECORD_INVALID")
            continue

        if identity in seen:
            duplicates.add(identity)
            reasons.append("ROUTING_HISTORICAL_RECORD_INVALID")
            continue

        seen.add(identity)
        indexed[identity] = record

    for identity in duplicates:
        indexed.pop(identity, None)

    return (
        [indexed[key] for key in sorted(indexed)],
        unique_codes(reasons),
    )


# ============================================================
# 08. INDEPENDENT ROUTING CONTROLS
# ============================================================

def validate_routing_controls(
    gate_inputs: object,
    controls: object,
    expected_binding: object,
) -> list[str]:

    if not has_exact_fields(gate_inputs, GATE_INPUT_FIELDS):
        return ["ROUTING_GATE_INPUT_INVALID"]

    if not has_exact_fields(controls, ROUTING_CONTROL_FIELDS):
        return ["ROUTING_CONTROLS_INVALID"]

    context = gate_inputs["context"]

    if type(context) is not dict:
        return ["ROUTING_GATE_INPUT_INVALID"]

    if not is_valid_binding(expected_binding):
        return ["ROUTING_CONTROL_BINDING_INVALID"]

    try:

        actual_binding = build_routing_control_binding(
            gate_inputs,
            controls,
        )

        if actual_binding != expected_binding:
            return ["ROUTING_CONTROL_BINDING_MISMATCH"]

        if not same_representation(
            controls["context_ref"],
            context,
        ):
            return ["ROUTING_CONTROLS_INVALID"]

        authority = controls["fixture_authority_ref"]

        if (
            not is_valid_identifier(authority)
            or authority != context.get("fixture_authority_ref")
        ):
            return ["ROUTING_CONTROLS_INVALID"]

        boolean_fields = (
            "common_integrity_established",
            "runtime_integrity_established",
            "audit_integrity_established",
            "impact_scope_known",
            "prior_route_invalidated",
        )

        if any(
            type(controls[field]) is not bool
            for field in boolean_fields
        ):
            return ["ROUTING_CONTROLS_INVALID"]

        if controls["evaluation_mode"] not in EVALUATION_MODES:
            return ["ROUTING_CONTROLS_INVALID"]

        state = controls["containment_state"]

        if state not in CONTAINMENT_STATES:
            return ["ROUTING_CONTROLS_INVALID"]

        references = controls["containment_refs"]

        if not valid_identifier_list(references):
            return ["ROUTING_CONTROLS_INVALID"]

        if state != "NOT_CONTAINED" and not references:
            return ["ROUTING_CONTROLS_INVALID"]

        if not valid_identifier_list(
            controls["affected_scope"],
            allow_empty=False,
        ):
            return ["ROUTING_CONTROLS_INVALID"]

        if not valid_string_list(controls["external_blockers"]):
            return ["ROUTING_CONTROLS_INVALID"]

        parse_explicit_utc(context["evaluation_at"])

    except (
        TypeError,
        ValueError,
        KeyError,
        OverflowError,
        RecursionError,
    ):
        return ["ROUTING_CONTROLS_INVALID"]

    return []


# ============================================================
# 09. BOUNDED RESOLUTION
#
# No retries or acquisition are performed.
# The complete current blocker set must be covered.
# ============================================================

def evaluate_resolution_plan(
    plan: object,
    context: dict,
    blockers: list[str],
) -> tuple[bool, str, list[str]]:

    if plan is None:
        return False, "UNAVAILABLE", ["RESOLUTION_UNAVAILABLE"]

    if not has_exact_fields(
        plan,
        BOUNDED_RESOLUTION_FIELDS,
    ):
        return False, "INVALID", ["ROUTING_RESOLUTION_INVALID"]

    try:

        if not is_valid_identifier(plan["resolution_id"]):
            raise ValueError("Invalid resolution identity.")

        if not same_representation(
            plan["blocked_context_ref"],
            context,
        ):
            raise ValueError("Resolution context mismatch.")

        if plan["purpose"] != context["purpose_id"]:
            raise ValueError("Resolution purpose mismatch.")

        references = plan["blocker_refs"]

        if (
            not valid_string_list(
                references,
                allow_empty=False,
            )
            or set(references) != set(blockers)
        ):
            raise ValueError("Incomplete resolution inventory.")

        methods = plan["allowed_methods"]

        if (
            not valid_string_list(methods, allow_empty=False)
            or not set(methods).issubset(RESOLUTION_METHODS)
        ):
            raise ValueError("Unsupported resolution method.")

        maximum = plan["max_attempts"]
        remaining = plan["remaining_budget"]
        history = plan["attempt_history"]

        if (
            not valid_nonnegative_integer(maximum)
            or maximum == 0
            or not valid_nonnegative_integer(remaining)
            or type(history) is not list
            or len(history) > maximum
            or remaining != maximum - len(history)
        ):
            raise ValueError("Invalid resolution budget.")

        current = parse_explicit_utc(context["evaluation_at"])
        deadline = parse_explicit_utc(plan["deadline"])

        seen_attempts = set()
        previous_time = None

        for attempt in history:

            if not has_exact_fields(
                attempt,
                ATTEMPT_HISTORY_FIELDS,
            ):
                raise ValueError("Invalid attempt history.")

            attempt_id = attempt["attempt_id"]

            if (
                not is_valid_identifier(attempt_id)
                or attempt_id in seen_attempts
                or attempt["outcome"]
                not in RESOLUTION_ATTEMPT_OUTCOMES
            ):
                raise ValueError("Invalid attempt record.")

            observed = parse_explicit_utc(
                attempt["observed_at"]
            )

            if (
                observed > current
                or observed >= deadline
                or (
                    previous_time is not None
                    and observed < previous_time
                )
            ):
                raise ValueError("Invalid attempt timestamp.")

            seen_attempts.add(attempt_id)
            previous_time = observed

        if remaining == 0 or current >= deadline:

            return (
                False,
                "EXHAUSTED",
                ["RESOLUTION_BUDGET_EXHAUSTED"],
            )

        # AVAILABLE is a candidate local disposition.
        # It is not authorization to perform an operation.

        if plan["disposition"] != "AVAILABLE":

            return (
                False,
                "UNAVAILABLE",
                ["RESOLUTION_UNAVAILABLE"],
            )

        return True, "AVAILABLE", []

    except (
        TypeError,
        ValueError,
        KeyError,
        OverflowError,
        RecursionError,
    ):

        return (
            False,
            "INVALID",
            ["ROUTING_RESOLUTION_INVALID"],
        )


# ============================================================
# 10. SAFETY PREDICATES
#
# Favorable gates cannot clear containment.
# ============================================================

def evaluate_safety_controls(
    controls: dict,
) -> list[str]:

    reasons = []

    if controls["common_integrity_established"] is not True:
        reasons.append("MATERIAL_INTEGRITY_UNESTABLISHED")

    if controls["runtime_integrity_established"] is not True:
        reasons.append(
            "MATERIAL_RUNTIME_INTEGRITY_UNESTABLISHED"
        )

    if controls["audit_integrity_established"] is not True:
        reasons.append(
            "MANDATORY_AUDIT_INTEGRITY_UNAVAILABLE"
        )

    if controls["impact_scope_known"] is not True:
        reasons.append("IMPACT_SCOPE_UNKNOWN")

    if controls["prior_route_invalidated"] is True:
        reasons.append("STALE_PRIOR_ROUTE")

    state = controls["containment_state"]

    if state != "NOT_CONTAINED":
        reasons.append("ACTIVE_CONTAINMENT")

    if state == "RESUMPTION_REVIEW_PENDING":
        reasons.append("RESUMPTION_REVIEW_REQUIRED")

    return unique_codes(reasons)


# ============================================================
# 11. GATE RESULT INTEGRITY
#
# The main evaluator obtains this result by reevaluating
# mandatory gates rather than trusting a received route.
# ============================================================

def validate_gate_evaluation_result(
    result: object,
) -> bool:

    if type(result) is not dict:
        return False

    try:

        payload = {
            key: value
            for key, value in result.items()
            if key != "result_id"
        }

        if not digest_matches(
            payload,
            result.get("result_id"),
        ):
            return False

        if (
            result["synthetic_only"] is not True
            or result["execution_authorized"] is not False
            or result["financial_execution_authorized"] is not False
        ):
            return False

        boolean_fields = (
            "current_context_valid",
            "inventory_valid",
            "gate_evaluation_complete",
            "continuation_conditions_established",
        )

        if any(
            type(result[field]) is not bool
            for field in boolean_fields
        ):
            return False

        if not valid_string_list(
            result["all_blocking_reasons"]
        ):
            return False

        if not valid_identifier_list(
            result["required_gate_ids"]
        ):
            return False

        if not valid_identifier_list(
            result["established_violations"]
        ):
            return False

        if type(result["response_diagnostics"]) is not list:
            return False

        if result["knowledge_sufficiency"] not in (
            "SUFFICIENT",
            "INSUFFICIENT",
            "CONTRADICTORY",
            "INVALID_CONTEXT",
        ):
            return False

        return True

    except (
        TypeError,
        ValueError,
        KeyError,
        OverflowError,
        RecursionError,
    ):
        return False


# ============================================================
# 12. VERIFIED CURRENT VIOLATIONS
#
# A received FAIL claim is not sufficient.
# ============================================================

def collect_current_violations(
    gate_result: dict,
    controls: dict,
) -> tuple[list[str], list[str]]:

    if (
        gate_result["current_context_valid"] is not True
        or gate_result["inventory_valid"] is not True
        or gate_result["knowledge_result_ref"] is None
        or gate_result["knowledge_sufficiency"] == "INVALID_CONTEXT"
        or controls["common_integrity_established"] is not True
        or controls["runtime_integrity_established"] is not True
        or controls["impact_scope_known"] is not True
        or controls["prior_route_invalidated"] is True
        or controls["evaluation_mode"] != "CURRENT"
    ):
        return [], []

    required = set(gate_result["required_gate_ids"])

    violations = []
    seen = set()

    for diagnostic in gate_result["response_diagnostics"]:

        if type(diagnostic) is not dict:
            return [], ["ROUTING_GATE_RESULT_INVALID"]

        gate_id = diagnostic.get("gate_id")

        if (
            not is_valid_identifier(gate_id)
            or gate_id not in required
            or gate_id in seen
        ):
            return [], ["ROUTING_GATE_RESULT_INVALID"]

        seen.add(gate_id)

        flag = diagnostic.get(
            "current_violation_established"
        )

        if type(flag) is not bool:
            return [], ["ROUTING_GATE_RESULT_INVALID"]

        established = (
            diagnostic.get("response_valid") is True
            and diagnostic.get("response_validity") == "VALID"
            and diagnostic.get("applicability_result") == "APPLICABLE"
            and diagnostic.get("admitted_gate_result") == "FAIL"
            and diagnostic.get("execution_authorized") is False
        )

        if flag != established:
            return [], ["ROUTING_GATE_RESULT_INVALID"]

        if established:
            violations.append(gate_id)

    if set(violations) != set(
        gate_result["established_violations"]
    ):
        return [], ["ROUTING_GATE_RESULT_INVALID"]

    return sorted(violations), []


# ============================================================
# 13. CONTINUATION VALIDATION
#
# No empty-inventory success.
# No compensation.
# ============================================================

def continuation_is_established(
    gate_result: dict,
    controls: dict,
    reasons: list[str],
    violations: list[str],
) -> bool:

    if reasons or violations:
        return False

    if (
        controls["evaluation_mode"] != "CURRENT"
        or evaluate_safety_controls(controls)
        or gate_result["current_context_valid"] is not True
        or gate_result["inventory_valid"] is not True
        or gate_result["gate_evaluation_complete"] is not True
        or gate_result["knowledge_sufficiency"] != "SUFFICIENT"
        or gate_result["continuation_conditions_established"]
        is not True
    ):
        return False

    predicates = gate_result.get("continuation_predicates")

    required_predicates = {
        "current_common_context_valid",
        "fixture_inventory_valid",
        "complete_nonempty_inventory",
        "exact_valid_response_per_gate",
        "all_applicability_resolved",
        "nonempty_applicable_subset",
        "all_applicable_gates_pass",
        "all_exclusions_valid",
        "knowledge_sufficient",
        "audit_integrity_established_in_fixture",
        "no_active_containment",
        "no_remaining_material_blocker",
    }

    if (
        type(predicates) is not dict
        or set(predicates) != required_predicates
        or not all(value is True for value in predicates.values())
    ):
        return False

    required = gate_result["required_gate_ids"]
    diagnostics = gate_result["response_diagnostics"]

    if not required or not diagnostics:
        return False

    observed = []
    applicable_count = 0

    for diagnostic in diagnostics:

        if type(diagnostic) is not dict:
            return False

        gate_id = diagnostic.get("gate_id")

        if not is_valid_identifier(gate_id):
            return False

        observed.append(gate_id)

        if (
            diagnostic.get("response_valid") is not True
            or diagnostic.get("response_validity") != "VALID"
            or diagnostic.get("execution_authorized") is not False
            or diagnostic.get("blocking_reason_codes")
        ):
            return False

        applicability = diagnostic.get("applicability_result")
        outcome = diagnostic.get("admitted_gate_result")

        if applicability == "APPLICABLE":

            applicable_count += 1

            if outcome != "PASS":
                return False

        elif applicability == "NOT_APPLICABLE":

            if outcome != "NOT_APPLICABLE":
                return False

        else:
            return False

    return (
        applicable_count > 0
        and len(observed) == len(set(observed))
        and set(observed) == set(required)
    )


# ============================================================
# 14. STRUCTURED DIAGNOSTIC RECORDS
# ============================================================

def build_reason_entries(
    reasons: list[str],
    context: dict | None,
    gate_diagnostics: list[dict],
    gate_reason_codes: list[str],
    control_reason_codes: list[str],
    historical_only: bool,
) -> list[dict]:

    entries = []

    base_context = (
        context.get("context_ref")
        if type(context) is dict
        else None
    )

    context_id = (
        base_context.get("context_id")
        if type(base_context) is dict
        else None
    )

    diagnostic_index = {
        item["gate_id"]: item
        for item in gate_diagnostics
        if type(item) is dict
        and is_valid_identifier(item.get("gate_id"))
    }

    for reason in sorted(set(reasons)):

        code, separator, suffix = reason.partition(":")

        gate_id = (
            suffix
            if separator and suffix in diagnostic_index
            else None
        )

        diagnostic = diagnostic_index.get(gate_id, {})

        origins = []

        if reason in gate_reason_codes:
            origins.append("GATE_EVALUATION")

        if reason in control_reason_codes:
            origins.append("ROUTING_CONTROLS")

        if not origins:
            origins.append("ROUTING_EVALUATION")

        entries.append({
            "reason_code": code,
            "reason_ref": reason,
            "gate_id": gate_id,
            "subject_ref": suffix if separator else None,
            "context_id": context_id,
            "origin": origins,
            "materiality": "BLOCKING",
            "historical": historical_only,
            "dependency_refs": list(
                diagnostic.get("dependency_refs", [])
            ),
            "related_evidence_refs": [],
        })

    return entries


# ============================================================
# 15. NON-OPERATIONAL ROUTE OUTPUT
# ============================================================

def build_routing_result(
    *,
    route: str,
    reasons: list[str],
    context: dict | None = None,
    gate_result: dict | None = None,
    controls: dict | None = None,
    violations: list[str] | None = None,
    historical_records: list[dict] | None = None,
    resolution_disposition: str = "NOT_EVALUATED",
    gate_reason_codes: list[str] | None = None,
    control_reason_codes: list[str] | None = None,
) -> dict:

    if route not in ROUTE_PRECEDENCE:
        raise ValueError("Unknown diagnostic route.")

    violations = list(violations or [])
    history = list(historical_records or [])
    reasons = sorted(set(reasons))

    gate_diagnostics = (
        gate_result["response_diagnostics"]
        if gate_result is not None
        else []
    )

    historical_violations = [
        {
            "historical_result_id": record["result_id"],
            "historical_context_id": record["context_id"],
            "gate_id": gate_id,
            "current_violation_established": False,
        }
        for record in history
        for gate_id in record["established_current_violations"]
    ]

    historical_only = (
        controls is not None
        and controls["evaluation_mode"] == "HISTORICAL_ONLY"
    )

    if historical_only:
        violations = []

    if route == "CONTINUE_EVALUATION" and (
        reasons
        or violations
        or controls is None
        or gate_result is None
        or not continuation_is_established(
            gate_result,
            controls,
            reasons,
            violations,
        )
    ):
        raise ValueError("Unsupported favorable route.")

    if controls is None or controls["impact_scope_known"] is not True:

        affected_scope = [BROAD_CONTAINMENT_SCOPE]

    else:

        affected_scope = sorted(
            controls["affected_scope"]
        )

    response_refs = sorted({
        item["response_id"]
        for item in gate_diagnostics
        if type(item) is dict
        and is_valid_identifier(item.get("response_id"))
    })

    received_claims = (
        gate_result.get("received_claims", [])
        if gate_result is not None
        else []
    )

    result = {
        "module_id": MODULE_ID,
        "module_version": MODULE_VERSION,
        "architecture_id": ARCHITECTURE_ID,
        "contract_status": CONTRACT_STATUS,

        "context_ref": context,

        "policy_ref": (
            context.get("synthetic_policy_ref")
            if context is not None
            else None
        ),

        "inventory_ref": (
            context.get("gate_inventory_ref")
            if context is not None
            else None
        ),

        "knowledge_result_ref": (
            gate_result["knowledge_result_ref"]
            if gate_result is not None
            else None
        ),

        "gate_evaluation_ref": (
            gate_result["result_id"]
            if gate_result is not None
            else None
        ),

        "response_refs": response_refs,
        "gate_diagnostics": gate_diagnostics,
        "received_claims": received_claims,

        "primary_route": route,

        "blocking_reason_codes": reasons,

        "all_blocking_reasons": build_reason_entries(
            reasons,
            context,
            gate_diagnostics,
            gate_reason_codes or [],
            control_reason_codes or [],
            historical_only,
        ),

        "established_current_violations": violations,
        "historical_violations": historical_violations,

        "historical_refs": [
            record["result_id"]
            for record in history
        ],

        "affected_scope": affected_scope,

        "resolution_disposition": resolution_disposition,

        "containment_diagnostics": {
            "containment_required": (
                route == "CONTAINMENT_REQUIRED"
            ),

            "input_containment_state": (
                controls["containment_state"]
                if controls is not None
                else None
            ),

            "containment_refs": (
                list(controls["containment_refs"])
                if controls is not None
                else []
            ),

            "containment_cleared": False,
            "runtime_isolation_established": False,
        },

        "historical_only": historical_only,

        "continuation_conditions_established": (
            route == "CONTINUE_EVALUATION"
        ),

        "current_favorable_route_issued": (
            route == "CONTINUE_EVALUATION"
        ),

        "resolution_attempts_executed": 0,
        "financial_operations_executed": 0,
        "limitations": list(STANDARD_LIMITATIONS),

        **build_safe_boundary(),
    }

    return {
        "result_id": build_digest(result),
        **result,
    }


# ============================================================
# 16. MAIN DECISION ROUTING PIPELINE
# ============================================================

def evaluate_decision_route(
    *,
    gate_inputs: object,
    controls: object,
    expected_routing_binding: object,
) -> dict:

    # Stage 1: Verify independent routing controls.

    validation_reasons = validate_routing_controls(
        gate_inputs,
        controls,
        expected_routing_binding,
    )

    if validation_reasons:

        return build_routing_result(
            route="CONTAINMENT_REQUIRED",
            reasons=[
                *validation_reasons,
                "MATERIAL_INTEGRITY_UNESTABLISHED",
            ],
        )

    context = gate_inputs["context"]

    safety_reasons = evaluate_safety_controls(controls)

    control_reasons = unique_codes([
        *safety_reasons,
        *controls["external_blockers"],
    ])

    reasons = list(control_reasons)

    # Stage 2: Preserve historical references separately.

    history, history_reasons = validate_historical_records(
        controls["historical_records"]
    )

    reasons.extend(history_reasons)

    # Historical reconstruction cannot produce a new
    # current knowledge or gate determination.

    if controls["evaluation_mode"] == "HISTORICAL_ONLY":

        reasons.append("HISTORICAL_CONTEXT_NOT_CURRENT")

        containment = any(
            reason_code(code) in CONTAINMENT_REASON_CODES
            for code in reasons
        )

        route = determine_primary_route(
            containment_required=containment,
            current_violation_established=False,
            review_required=True,
            bounded_wait_available=False,
            continuation_established=False,
        )

        return build_routing_result(
            route=route,
            reasons=reasons,
            context=context,
            controls=controls,
            historical_records=history,
            control_reason_codes=control_reasons,
            resolution_disposition="HISTORICAL_ONLY",
        )

    # Stage 2.1: Reconcile independently supplied
    # current material integrity observations.
    #
    # A favorable routing control cannot override
    # failed, unknown or invalid material integrity.
    #
    # Historical reconstruction remains separately
    # governed and does not evaluate current gates.

    (
        observed_integrity,
        integrity_diagnostics,
    ) = evaluate_integrity_observation(
        gate_inputs["material_integrity_status"]
    )

    integrity_reasons = [
        diagnostic["reason_code"]
        for diagnostic in integrity_diagnostics
    ]

    if observed_integrity != INTEGRITY_ESTABLISHED:

        integrity_reasons.append(
            "MATERIAL_INTEGRITY_UNESTABLISHED"
        )

    reasons.extend(integrity_reasons)

    # Stage 3: Reevaluate mandatory gates.
    #
    # Do not rely on a caller-supplied favorable result.

    try:

        gate_result = evaluate_mandatory_gates(
            **gate_inputs
        )

    except Exception:

        return build_routing_result(
            route="CONTAINMENT_REQUIRED",
            reasons=[
                *reasons,
                "ROUTING_GATE_EVALUATION_ERROR",
                "MATERIAL_INTEGRITY_UNESTABLISHED",
            ],
            context=context,
            controls=controls,
            historical_records=history,
            control_reason_codes=control_reasons,
        )

    if not validate_gate_evaluation_result(gate_result):

        return build_routing_result(
            route="CONTAINMENT_REQUIRED",
            reasons=[
                *reasons,
                "ROUTING_GATE_RESULT_INVALID",
                "MATERIAL_INTEGRITY_UNESTABLISHED",
            ],
            context=context,
            controls=controls,
            historical_records=history,
            control_reason_codes=control_reasons,
        )

    gate_reasons = list(
        gate_result["all_blocking_reasons"]
    )

    reasons.extend(gate_reasons)

    # Stage 4: Reconcile independent safety assertions.

    safety = gate_result.get("safety_fixture")

    if safety is not None:

        audit_matches = (
            safety.get("audit_integrity_established")
            is controls["audit_integrity_established"]
        )

        containment_matches = (
            safety.get("active_containment")
            is (
                controls["containment_state"]
                != "NOT_CONTAINED"
            )
        )

        if not audit_matches or not containment_matches:

            reasons.append("ROUTING_SAFETY_STATE_MISMATCH")
            reasons.append("MATERIAL_INTEGRITY_UNESTABLISHED")

    if gate_result["current_context_valid"] is not True:
        reasons.append("COMMON_CONTEXT_INVALID")

    # Stage 5: Preserve valid current violations.
    #
    # Independent audit failure does not necessarily
    # invalidate a separately established violation.

    violations, violation_reasons = collect_current_violations(
        gate_result,
        controls,
    )

    reasons.extend(violation_reasons)

    if violation_reasons:

        violations = []
        reasons.append("MATERIAL_INTEGRITY_UNESTABLISHED")

    # Current violations require established common
    # material integrity.
    #
    # This does not erase an independently established
    # current violation merely because a separate
    # mandatory audit commitment is unavailable.

    if (
        observed_integrity != INTEGRITY_ESTABLISHED
        or "ROUTING_SAFETY_STATE_MISMATCH" in reasons
    ):

        violations = []

    reasons.extend(
        f"MANDATORY_FAIL:{gate_id}"
        for gate_id in violations
    )

    reasons = unique_codes(reasons)

    # Stage 6: Establish containment and review predicates.

    containment = any(
        reason_code(code) in CONTAINMENT_REASON_CODES
        for code in reasons
    )

    base_codes = {
        reason_code(code)
        for code in reasons
    }

    temporary_only = (
        bool(base_codes)
        and base_codes.issubset(
            TEMPORARY_BLOCKER_CODES
        )
        and gate_result["current_context_valid"] is True
        and gate_result["inventory_valid"] is True
        and not violations
    )

    # Stage 7: Bounded WAIT.
    #
    # All temporary blockers must have a current
    # independent resolution plan.

    wait_available = False
    resolution_disposition = "NOT_REQUIRED"

    if temporary_only and not containment:

        (
            wait_available,
            resolution_disposition,
            resolution_reasons,
        ) = evaluate_resolution_plan(
            controls["resolution_plan"],
            context,
            reasons,
        )

        reasons.extend(resolution_reasons)

    elif reasons:

        resolution_disposition = "REVIEW_REQUIRED"

    # Stage 8: Strict continuation conjunction.

    continuation = continuation_is_established(
        gate_result,
        controls,
        reasons,
        violations,
    )

    if not reasons and not continuation:

        reasons.append(
            "ROUTING_CONTINUATION_UNESTABLISHED"
        )

    review_required = (
        not continuation
        and not wait_available
    )

    # Stage 9: Primary route.
    #
    # Selection does not erase simultaneous blockers.

    route = determine_primary_route(
        containment_required=containment,
        current_violation_established=bool(violations),
        review_required=review_required,
        bounded_wait_available=wait_available,
        continuation_established=continuation,
    )

    # Stage 10: Explainable synthetic output.

    return build_routing_result(
        route=route,
        reasons=unique_codes(reasons),
        context=context,
        gate_result=gate_result,
        controls=controls,
        violations=violations,
        historical_records=history,
        resolution_disposition=resolution_disposition,
        gate_reason_codes=gate_reasons,
        control_reason_codes=control_reasons,
    )


# ============================================================
# 17. MODULE METADATA
# ============================================================

def get_routing_metadata() -> dict:

    return {
        "module_id": MODULE_ID,
        "module_version": MODULE_VERSION,
        "architecture_id": ARCHITECTURE_ID,
        "readiness_profile": READINESS_PROFILE,
        "contract_status": CONTRACT_STATUS,

        "route_precedence": list(
            ROUTE_PRECEDENCE
        ),

        "routing_required_fields": list(
            ROUTING_REQUIRED_FIELDS
        ),

        "output_required_fields": list(
            ROUTING_OUTPUT_FIELDS
        ),

        "bounded_resolution_fields": list(
            BOUNDED_RESOLUTION_FIELDS
        ),

        "containment_states": list(
            CONTAINMENT_STATES
        ),

        "reason_codes": list(
            ROUTING_REASON_CODES
        ),

        "non_compensatory_routing": True,
        "reevaluates_mandatory_gates": True,
        "unknown_blockers_require_review": True,
        "temporary_wait_requires_bounded_resolution": True,
        "historical_results_grant_current_authority": False,
        "automatic_containment_clearance": False,
        "automatic_resolution_execution": False,
        "automatic_policy_modification": False,
        "durable_audit_established": False,
        "hard_resource_enforcement_established": False,
        "requires_external_dependencies": False,
        "uses_system_clock": False,

        **build_safe_boundary(),
    }


# ============================================================
# END OF QHT DIAGNOSTIC DECISION ROUTING ENGINE
# ============================================================