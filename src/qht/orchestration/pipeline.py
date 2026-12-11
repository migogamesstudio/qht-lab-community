"""
QHT Lab - Central Restricted Reasoning Orchestrator.

Module: qht.orchestration.pipeline
Version: 0.1.0
Architecture: QHT-AR-002
Readiness profile: QHT-MC005-RP002
Status: CANDIDATE_UNAPPROVED

Research basis:
    QHT-M-003 - Verification
    QHT-M-004 - Evidence-Based Decisions
    QHT-M-006 - Resource Management
    QHT-M-007 - Justice and Objectivity
    QHT-M-008 - Documentation and Accountability
    QHT-M-009 - Avoiding Doubtful Matters
    QHT-M-010 - Evaluation and Correction
    QHT-SR-002
    QHT-SR-003
    QHT-SR-004
    QHT-SR-005
    QHT-AR-002, Sections 38-42

Responsibilities:
    Validate restricted runtime prerequisites.
    Verify bounded synthetic inputs.
    Maintain a central logical resource budget.
    Coordinate existing reasoning components.
    Preserve mandatory policy decisions.
    Evaluate synthetic audit commitment.
    Return explainable non-operational results.

Restrictions:
    No financial execution.
    No broker integration.
    No network acquisition.
    No automatic policy modification.
    No automatic recovery.
    No unrestricted retries.

The orchestrator does not establish its own authority.

Runtime assessment, expected bindings and initial resource
grants must originate from separately governed callers.
"""

from datetime import timedelta
from hashlib import sha256
from time import monotonic_ns
from typing import Final
import json
import math

from . import budget as resources

from ..audit.events import (
    valid_identifier,
    valid_digest,
    MAXIMUM_CHECKPOINTS,
)

from ..audit.commitment import (
    evaluate_result_commitment,
)

from ..decision.routing import (
    evaluate_decision_route,
)

from ..reasoning.inference import (
    build_digest,
    construct_dependency_graph,
    index_proposition_catalog,
    topological_order,
)


# ============================================================
# 01. MODULE IDENTITY
# ============================================================

MODULE_ID: Final[str] = "QHT-ORCHESTRATION-PIPELINE"
MODULE_VERSION: Final[str] = "0.1.0"
ARCHITECTURE_ID: Final[str] = "QHT-AR-002"
READINESS_PROFILE: Final[str] = "QHT-MC005-RP002"
CONTRACT_STATUS: Final[str] = "CANDIDATE_UNAPPROVED"

SCHEMA_VERSION: Final[str] = "1.0.0"


# ============================================================
# 02. INHERITED SR004 CONTRACTS
# ============================================================

RUNTIME_REQUIRED_FIELDS: Final[tuple[str, ...]] = (
    "runtime_assessment_id",
    "interpreter_identity",
    "runtime_version",
    "operating_system_identity",
    "dependency_inventory_ref",
    "security_assessment_ref",
    "isolation_assessment_ref",
    "independent_review_ref",
    "approval_ref",
    "assessment_validity",
)

ORCHESTRATION_REQUIRED_FIELDS: Final[tuple[str, ...]] = (
    "run_id",
    "context_ref",
    "current_stage",
    "completed_stage_refs",
    "budget_ref",
    "dependency_refs",
    "blocking_reasons",
    "terminal_disposition",
)

OUTPUT_REQUIRED_FIELDS: Final[tuple[str, ...]] = (
    "result_id",
    "run_id",
    "context_ref",
    "primary_route",
    "all_blocking_reasons",
    "containment_status",
    "resource_summary",
    "audit_status",
    "limitations",
    "synthetic_only",
    "execution_authorized",
)


# ============================================================
# 03. AR002 CANDIDATE PROCESSING STAGES
# ============================================================

PIPELINE_STAGES: Final[tuple[str, ...]] = (
    "VALIDATE_RUNTIME_READINESS",
    "VALIDATE_INPUT_BOUNDARY",
    "VALIDATE_COMMON_CONTEXT",
    "EVALUATE_EVIDENCE_IDENTITY",
    "EVALUATE_EVIDENCE_ADMISSION",
    "EVALUATE_DIRECT_SUPPORT",
    "EVALUATE_GROUNDED_INFERENCE",
    "EVALUATE_FINAL_PROPOSITION_SUPPORT",
    "EVALUATE_KNOWLEDGE_SUFFICIENCY",
    "EVALUATE_MANDATORY_GATES",
    "DETERMINE_DIAGNOSTIC_ROUTE",
    "PREPARE_RESULT",
    "ESTABLISH_REQUIRED_AUDIT_COMMITMENT",
    "RETURN_NON_OPERATIONAL_RESULT",
)

ROUTE_PRECEDENCE: Final[tuple[str, ...]] = (
    "CONTAINMENT_REQUIRED",
    "REJECTED",
    "REVIEW_REQUIRED",
    "WAIT",
    "CONTINUE_EVALUATION",
)

TERMINAL_DISPOSITIONS: Final[tuple[str, ...]] = (
    "BLOCKED",
    "CONTAINED",
    "EXHAUSTED",
    "INTERRUPTED",
    "INCOMPLETE",
    "SYNTHETIC_COMPLETED",
)


# ============================================================
# 04. CANDIDATE PIPELINE INPUT CONTRACT
#
# The serialized synthetic input cannot establish authority.
# Trusted configuration is supplied independently.
# ============================================================

PIPELINE_INPUT_FIELDS: Final[tuple[str, ...]] = (
    "run_id",
    "gate_inputs",
    "routing_controls",
)

GATE_INPUT_REQUIRED_FIELDS: Final[tuple[str, ...]] = (
    "context",
    "inventory",
    "applicability_records",
    "applicability_evidence",
    "expected_inventory_binding",
    "expected_applicability_binding",
    "knowledge_inputs",
    "gate_responses",
    "assurance_manifest",
    "expected_assurance_binding",
)

GATE_INPUT_OPTIONAL_FIELDS: Final[tuple[str, ...]] = (
    "trusted_configuration",
    "material_integrity_status",
)

AUDIT_INTERFACE_FIELDS: Final[tuple[str, ...]] = (
    "receipt",
    "expected_receipt_binding",
    "expected_required_event_ids",
    "history",
    "checkpoints",
    "expected_latest_checkpoint_id",
    "expected_checkpoint_binding",
)

KNOWLEDGE_BUDGET_FIELDS: Final[tuple[str, ...]] = (
    "maximum_inference_work_units",
    "maximum_sufficiency_work_units",
)

# Candidate reservation for orchestration overhead.
# This is not a measured computational cost.

PIPELINE_OVERHEAD_WORK_UNITS: Final[int] = 32


# ============================================================
# 05. PIPELINE DIAGNOSTICS
# ============================================================

PIPELINE_REASON_CODES: Final[tuple[str, ...]] = (
    "PIPELINE_RUNTIME_ASSESSMENT_MISSING",
    "PIPELINE_RUNTIME_ASSESSMENT_INVALID",
    "PIPELINE_RUNTIME_BINDING_MISMATCH",
    "PIPELINE_RUNTIME_APPROVAL_MISSING",
    "PIPELINE_BUDGET_INVALID",
    "PIPELINE_INPUT_INVALID",
    "PIPELINE_INPUT_BINDING_MISMATCH",
    "PIPELINE_CONTEXT_BINDING_MISMATCH",
    "PIPELINE_CONTEXT_TIMESTAMP_MISMATCH",
    "PIPELINE_TRUSTED_CONFIGURATION_MISMATCH",
    "PIPELINE_INTEGRITY_OBSERVATION_MISMATCH",
    "PIPELINE_KNOWLEDGE_INPUT_INVALID",
    "PIPELINE_WORK_RESERVATION_INVALID",
    "PIPELINE_ROUTING_BINDING_MISSING",
    "PIPELINE_ROUTING_RESULT_INVALID",
    "PIPELINE_ROUTING_RESULT_DIGEST_MISMATCH",
    "PIPELINE_AUDIT_INTERFACE_INVALID",
    "PIPELINE_AUDIT_COMMITMENT_UNRESOLVED",
    "PIPELINE_OUTPUT_LIMIT_EXCEEDED",
    "PIPELINE_COMPONENT_FAILURE",
    "PIPELINE_INTERRUPTED",
    "PIPELINE_BUDGET_EXHAUSTED",
    "MATERIAL_INTEGRITY_UNESTABLISHED",
    "MANDATORY_AUDIT_INTEGRITY_UNAVAILABLE",
    "ACTIVE_CONTAINMENT",
)

STANDARD_LIMITATIONS: Final[tuple[str, ...]] = (
    "Restricted synthetic reasoning only.",
    "Architecture and runtime approval remain external.",
    "Fixture bindings do not authenticate their authority.",
    "Local logical counters are not hard process limits.",
    "Nested engine accounting requires integration review.",
    "Only a single routing invocation is scheduled.",
    "Detailed nested lineage requires interface integration.",
    "Actual durable persistence is not established.",
    "Independent semantic validation remains pending.",
    "No actual Shariah eligibility determination is made.",
    "No investment recommendation or execution is authorized.",
)


# ============================================================
# 06. COMMON HELPERS
# ============================================================

def has_exact_fields(
    value: object,
    fields: tuple[str, ...],
) -> bool:

    return (
        type(value) is dict
        and set(value) == set(fields)
    )


def valid_positive_integer(value: object) -> bool:

    return type(value) is int and value > 0


def unique_codes(codes: list[str]) -> list[str]:

    return sorted(set(codes))


def safe_digest(value: object) -> str | None:

    try:
        result = build_digest(value)

        return result if valid_digest(result) else None

    except (
        TypeError,
        ValueError,
        OverflowError,
        RecursionError,
    ):
        return None


def same_representation(
    left: object,
    right: object,
) -> bool:

    left_digest = safe_digest(left)
    right_digest = safe_digest(right)

    return (
        left_digest is not None
        and right_digest is not None
        and left_digest == right_digest
    )


def build_pipeline_boundary() -> dict:

    return {
        "synthetic_only": True,
        "execution_authorized": False,
        "financial_execution_authorized": False,
        "financial_operations_executed": 0,
        "broker_integration_activated": False,
        "network_acquisitions_executed": 0,
        "actual_persistence_established": False,
        "runtime_isolation_established_by_pipeline": False,
        "authority_authentication_established": False,
        "architecture_approval_implied": False,
        "containment_cleared": False,
        "automatic_recovery_performed": False,
        "automatic_reevaluations_scheduled": 0,
        "automatic_policy_modification_allowed": False,
    }


# ============================================================
# 07. STRICT JSON DECODING
# ============================================================

def reject_duplicate_properties(
    pairs: list[tuple],
) -> dict:

    result = {}

    for key, value in pairs:

        if key in result:

            raise ValueError(
                "PIPELINE_DUPLICATE_JSON_PROPERTY"
            )

        result[key] = value

    return result


def reject_nonfinite_constant(value: str):

    raise ValueError("PIPELINE_NONFINITE_NUMBER")


def parse_finite_float(value: str) -> float:

    number = float(value)

    if not math.isfinite(number):

        raise ValueError(
            "PIPELINE_NONFINITE_NUMBER"
        )

    return number


def parse_synthetic_input(raw: bytes) -> dict:

    result = json.loads(
        raw.decode("utf-8", errors="strict"),
        object_pairs_hook=reject_duplicate_properties,
        parse_constant=reject_nonfinite_constant,
        parse_float=parse_finite_float,
    )

    if not has_exact_fields(
        result,
        PIPELINE_INPUT_FIELDS,
    ):

        raise ValueError(
            "PIPELINE_INPUT_INVALID"
        )

    if not valid_identifier(result["run_id"]):

        raise ValueError(
            "PIPELINE_INPUT_INVALID"
        )

    if (
        type(result["gate_inputs"]) is not dict
        or type(result["routing_controls"]) is not dict
    ):

        raise ValueError(
            "PIPELINE_INPUT_INVALID"
        )

    return result


def build_raw_input_digest(raw: bytes) -> str:

    if type(raw) is not bytes:

        raise TypeError(
            "Synthetic input must be serialized bytes."
        )

    return sha256(raw).hexdigest()


# ============================================================
# 08. RUNTIME READINESS
#
# VALID is a candidate fixture vocabulary.
#
# The expected binding must be independently governed.
# A matching digest does not authenticate actual approval.
# ============================================================

def validate_runtime_readiness(
    assessment: object,
    expected_runtime_binding: object,
) -> list[str]:

    if assessment is None:

        return [
            "PIPELINE_RUNTIME_ASSESSMENT_MISSING"
        ]

    if not has_exact_fields(
        assessment,
        RUNTIME_REQUIRED_FIELDS,
    ):

        return [
            "PIPELINE_RUNTIME_ASSESSMENT_INVALID"
        ]

    if (
        not valid_digest(expected_runtime_binding)
        or safe_digest(assessment)
        != expected_runtime_binding
    ):

        return [
            "PIPELINE_RUNTIME_BINDING_MISMATCH"
        ]

    reasons = []

    for field in RUNTIME_REQUIRED_FIELDS:

        if field == "assessment_validity":
            continue

        value = assessment[field]

        if (
            type(value) is not str
            or not value.strip()
            or len(value) > 512
        ):

            reasons.append(
                "PIPELINE_RUNTIME_ASSESSMENT_INVALID"
            )

    if (
        not assessment["approval_ref"]
        or not assessment["independent_review_ref"]
    ):

        reasons.append(
            "PIPELINE_RUNTIME_APPROVAL_MISSING"
        )

    if assessment["assessment_validity"] != "VALID":

        reasons.append(
            "PIPELINE_RUNTIME_ASSESSMENT_INVALID"
        )

    return unique_codes(reasons)


# ============================================================
# 09. INITIAL BUDGET VALIDATION
# ============================================================

def validate_initial_budget(
    approved_budget: object,
) -> dict:

    resources.validate_budget(
        approved_budget
    )

    initial_grant = resources.copy_budget(
        approved_budget
    )

    resources.verify_initial_grant(
        initial_grant,
        initial_grant,
    )

    return initial_grant


# ============================================================
# 10. LOCAL ELAPSED TIME OBSERVATION
#
# This is cooperative in-process observation.
# It is not independent supervisor enforcement.
# ============================================================

def build_current_timestamp(
    initial_timestamp: str,
    started_ns: int,
) -> str:

    initial = resources.parse_budget_timestamp(
        initial_timestamp
    )

    elapsed_ns = max(
        0,
        monotonic_ns() - started_ns,
    )

    current = initial + timedelta(
        microseconds=elapsed_ns // 1000
    )

    return current.isoformat().replace(
        "+00:00",
        "Z",
    )


# ============================================================
# 11. PREPARE GOVERNED GATE INPUTS
#
# Never derive authority from received synthetic input.
# Independently supplied configuration is preserved.
# ============================================================

def prepare_gate_inputs(
    received: object,
    trusted_configuration: object,
    material_integrity_status: object,
) -> tuple[dict | None, list[str]]:

    if (
        type(received) is not dict
        or type(trusted_configuration) is not dict
    ):

        return None, [
            "PIPELINE_INPUT_INVALID"
        ]

    required = set(GATE_INPUT_REQUIRED_FIELDS)

    allowed = required | set(
        GATE_INPUT_OPTIONAL_FIELDS
    )

    if (
        not required.issubset(received)
        or not set(received).issubset(allowed)
    ):

        return None, [
            "PIPELINE_INPUT_INVALID"
        ]

    if "trusted_configuration" in received:

        if not same_representation(
            received["trusted_configuration"],
            trusted_configuration,
        ):

            return None, [
                "PIPELINE_TRUSTED_CONFIGURATION_MISMATCH"
            ]

    if "material_integrity_status" in received:

        if not same_representation(
            received["material_integrity_status"],
            material_integrity_status,
        ):

            return None, [
                "PIPELINE_INTEGRITY_OBSERVATION_MISMATCH"
            ]

    result = {
        **received,
        "trusted_configuration": trusted_configuration,
        "material_integrity_status": material_integrity_status,
    }

    return result, []


# ============================================================
# 12. BIND GATE CONTEXT TO CENTRAL BUDGET
#
# Candidate convention:
# evaluation_context_ref is the digest of the complete
# SR003 gate evaluation context.
# ============================================================

def validate_context_budget_binding(
    gate_context: object,
    initial_grant: dict,
    evaluation_at: str,
) -> list[str]:

    if type(gate_context) is not dict:

        return [
            "PIPELINE_CONTEXT_BINDING_MISMATCH"
        ]

    calculated = safe_digest(gate_context)

    if (
        calculated is None
        or calculated
        != initial_grant["evaluation_context_ref"]
    ):

        return [
            "PIPELINE_CONTEXT_BINDING_MISMATCH"
        ]

    try:

        context_time = resources.parse_budget_timestamp(
            gate_context["evaluation_at"]
        )

        supplied_time = resources.parse_budget_timestamp(
            evaluation_at
        )

        if context_time != supplied_time:

            return [
                "PIPELINE_CONTEXT_TIMESTAMP_MISMATCH"
            ]

    except (
        KeyError,
        TypeError,
        ValueError,
    ):

        return [
            "PIPELINE_CONTEXT_TIMESTAMP_MISMATCH"
        ]

    return []


# ============================================================
# 13. NESTED ENGINE RESOURCE RESERVATION
#
# Do not change engine limits after their input bindings
# have been independently established.
#
# Reserve the declared inference and sufficiency allowances
# before the single routing invocation.
# ============================================================

def build_nested_resource_reservation(
    knowledge_inputs: object,
) -> tuple[dict | None, list[str]]:

    if type(knowledge_inputs) is not dict:

        return None, [
            "PIPELINE_KNOWLEDGE_INPUT_INVALID"
        ]

    if not all(
        field in knowledge_inputs
        for field in KNOWLEDGE_BUDGET_FIELDS
    ):

        return None, [
            "PIPELINE_WORK_RESERVATION_INVALID"
        ]

    inference_allowance = knowledge_inputs[
        "maximum_inference_work_units"
    ]

    sufficiency_allowance = knowledge_inputs[
        "maximum_sufficiency_work_units"
    ]

    if not all(
        valid_positive_integer(value)
        for value in (
            inference_allowance,
            sufficiency_allowance,
        )
    ):

        return None, [
            "PIPELINE_WORK_RESERVATION_INVALID"
        ]

    work_reservation = (
        inference_allowance
        + sufficiency_allowance
        + PIPELINE_OVERHEAD_WORK_UNITS
    )

    evidence = knowledge_inputs.get(
        "evidence_records"
    )

    policies = knowledge_inputs.get(
        "support_policies"
    )

    verification_profile = knowledge_inputs.get(
        "verification_profile"
    )

    rule_manifest = knowledge_inputs.get(
        "rule_manifest"
    )

    if (
        type(evidence) is not list
        or type(policies) is not list
        or type(verification_profile) is not dict
        or type(rule_manifest) is not dict
    ):

        return None, [
            "PIPELINE_KNOWLEDGE_INPUT_INVALID"
        ]

    catalog = verification_profile.get(
        "proposition_catalog"
    )

    rules = rule_manifest.get("rules")

    if (
        type(catalog) is not list
        or type(rules) is not list
    ):

        return None, [
            "PIPELINE_KNOWLEDGE_INPUT_INVALID"
        ]

    # Preserve the existing policy collection boundary
    # while accounting for the declared proposition catalog.

    proposition_reservation = max(
        len(catalog),
        len(policies),
    )

    # Reserve an upper bound on dependency edges.
    #
    # Repeated proposition pairs may collapse into
    # a single graph edge during actual inference.
    #
    # This is a conservative reservation, not a
    # measured count of unique graph edges.

    edge_reservation = 0

    for rule in rules:

        if type(rule) is not dict:

            return None, [
                "PIPELINE_KNOWLEDGE_INPUT_INVALID"
            ]

        premises = rule.get(
            "signed_premise_keys"
        )

        if type(premises) is not list:

            return None, [
                "PIPELINE_KNOWLEDGE_INPUT_INVALID"
            ]

        edge_reservation += len(premises)

    reservation = {
        "work_units": work_reservation,
        "evidence_records": len(evidence),
        "propositions": proposition_reservation,
        "inference_rules": len(rules),
        "dependency_edges": edge_reservation,
    }

    # Oversized collections must reach the central budget
    # rejection without constructing a dependency graph.
    if any(
        amount > resources.CANDIDATE_LIMITS[resource]
        for resource, amount in reservation.items()
    ):
        return reservation, []

    # Candidate convention: depth is the longest directed
    # path in edges; isolated propositions have depth zero.
    # The graph is inspected, not evaluated as evidence.
    indexed_catalog, catalog_reasons = index_proposition_catalog(
        catalog
    )

    if catalog_reasons:
        return None, catalog_reasons

    try:
        graph = construct_dependency_graph(
            rule_manifest,
            indexed_catalog,
        )
        order = topological_order(graph)

    except (TypeError, ValueError, KeyError):
        return None, ["PIPELINE_KNOWLEDGE_INPUT_INVALID"]

    if order is None:
        return None, ["INFERENCE_RULE_CYCLE"]

    depths = dict.fromkeys(graph, 0)

    for node in order:
        for child in graph[node]:
            depths[child] = max(
                depths[child],
                depths[node] + 1,
            )

    reservation["inference_depth"] = max(
        depths.values(),
        default=0,
    )

    return reservation, []


# ============================================================
# 14. ROUTING RESULT VERIFICATION
#
# Structural identity does not prove semantic correctness.
# ============================================================

def validate_routing_result(
    result: object,
) -> list[str]:

    if type(result) is not dict:

        return [
            "PIPELINE_ROUTING_RESULT_INVALID"
        ]

    required = (
        "result_id",
        "context_ref",
        "primary_route",
        "all_blocking_reasons",
        "established_current_violations",
        "historical_refs",
        "containment_diagnostics",
        "synthetic_only",
        "execution_authorized",
        "financial_execution_authorized",
    )

    if not all(
        field in result
        for field in required
    ):

        return [
            "PIPELINE_ROUTING_RESULT_INVALID"
        ]

    if (
        result["synthetic_only"] is not True
        or result["execution_authorized"] is not False
        or result["financial_execution_authorized"]
        is not False
    ):

        return [
            "PIPELINE_ROUTING_RESULT_INVALID"
        ]

    if result["primary_route"] not in ROUTE_PRECEDENCE:

        return [
            "PIPELINE_ROUTING_RESULT_INVALID"
        ]

    if not all(
        type(result[field]) is list
        for field in (
            "all_blocking_reasons",
            "established_current_violations",
            "historical_refs",
        )
    ):

        return [
            "PIPELINE_ROUTING_RESULT_INVALID"
        ]

    body = {
        key: value
        for key, value in result.items()
        if key != "result_id"
    }

    if (
        not valid_digest(result["result_id"])
        or safe_digest(body) != result["result_id"]
    ):

        return [
            "PIPELINE_ROUTING_RESULT_DIGEST_MISMATCH"
        ]

    if result["primary_route"] == "CONTINUE_EVALUATION":

        if (
            result["all_blocking_reasons"]
            or result["established_current_violations"]
            or result.get("historical_only") is not False
            or result.get(
                "continuation_conditions_established"
            ) is not True
        ):

            return [
                "PIPELINE_ROUTING_RESULT_INVALID"
            ]

        containment = result["containment_diagnostics"]

        if (
            type(containment) is not dict
            or containment.get("containment_required")
            is not False
        ):

            return [
                "PIPELINE_ROUTING_RESULT_INVALID"
            ]

    return []


# ============================================================
# 15. PRESERVE ALL SAFELY AVAILABLE ROUTING DIAGNOSTICS
# ============================================================

def extract_routing_reason_codes(
    routing_result: dict | None,
) -> list[str]:

    if routing_result is None:

        return []

    codes = []

    direct_codes = routing_result.get(
        "blocking_reason_codes",
        [],
    )

    if type(direct_codes) is list:

        codes.extend(
            code
            for code in direct_codes
            if type(code) is str
        )

    for entry in routing_result.get(
        "all_blocking_reasons",
        [],
    ):

        if type(entry) is str:

            codes.append(entry)

        elif type(entry) is dict:

            code = entry.get("reason_code")

            if type(code) is str:

                codes.append(code)

    return unique_codes(codes)


def select_primary_route(
    routes: list[str],
) -> str:

    for route in ROUTE_PRECEDENCE:

        if route in routes:

            return route

    return "REVIEW_REQUIRED"


# ============================================================
# 16. CANDIDATE AUDIT INTERFACE
#
# This is an externally supplied synthetic evidence packet.
# It is not an executable callback or storage adapter.
# ============================================================

def validate_audit_interface(
    interface: object,
) -> list[str]:

    if interface is None:

        return []

    if not has_exact_fields(
        interface,
        AUDIT_INTERFACE_FIELDS,
    ):

        return [
            "PIPELINE_AUDIT_INTERFACE_INVALID"
        ]

    if (
        type(interface["history"]) is not list
        or type(interface["checkpoints"]) is not list
    ):

        return [
            "PIPELINE_AUDIT_INTERFACE_INVALID"
        ]

    if (
        len(interface["history"])
        > resources.CANDIDATE_LIMITS["audit_events"]

        or len(interface["checkpoints"])
        > MAXIMUM_CHECKPOINTS
    ):

        return [
            "PIPELINE_AUDIT_INTERFACE_INVALID"
        ]

    return []


def evaluate_pipeline_commitment(
    routing_result: dict,
    audit_interface: dict | None,
) -> dict:

    # Never manufacture a persistence receipt.
    #
    # Missing evidence must reach the commitment engine
    # as missing evidence.

    arguments = (
        dict(audit_interface)
        if audit_interface is not None
        else {}
    )

    return evaluate_result_commitment(
        routing_result=routing_result,
        expected_result_id=routing_result["result_id"],
        request="FINALIZE",
        **arguments,
    )


# ============================================================
# 17. RESOURCE SUMMARY
# ============================================================

def build_resource_summary(
    budget: dict | None,
) -> dict:

    if budget is None:

        return {
            "budget_available": False,
            "hard_resource_enforcement_established": False,
        }

    return {
        "budget_available": True,

        "budget_id": budget["budget_id"],

        "budget_state": (
            budget["exhaustion_disposition"]
        ),

        "initial_limits": dict(
            budget["initial_limits"]
        ),

        "consumed_resources": dict(
            budget["consumed_resources"]
        ),

        "remaining_resources": dict(
            budget["remaining_resources"]
        ),

        "work_accounting_mode": (
            "CONSERVATIVE_ALLOWANCE_RESERVATION"
        ),

        "actual_nested_work_measured": False,

        "hard_resource_enforcement_established": False,

        "output_size_checked_separately": True,
    }


# ============================================================
# 18. AUDIT SUMMARY
# ============================================================

def build_audit_summary(
    commitment_result: dict | None,
) -> dict:

    if commitment_result is None:

        return {
            "commitment_state": "NOT_EVALUATED",
            "commitment_ref": None,
            "synthetic_audit_confirmed": False,
            "synthetic_result_finalized": False,
            "actual_persistence_established": False,
        }

    return {
        "commitment_state": commitment_result.get(
            "commitment_state"
        ),

        "commitment_ref": commitment_result.get(
            "result_id"
        ),

        "synthetic_audit_confirmed": (
            commitment_result.get(
                "synthetic_audit_confirmed"
            ) is True
        ),

        "synthetic_result_finalized": (
            commitment_result.get(
                "synthetic_result_finalized"
            ) is True
        ),

        "actual_persistence_established": False,

        "recovery_required": (
            commitment_result.get(
                "recovery_required"
            ) is True
        ),
    }


# ============================================================
# 19. ORCHESTRATION RESULT
#
# No synthetic result represents a financial action.
# No missing reference is manufactured.
# ============================================================

def build_pipeline_result(
    *,
    run_id: str | None,
    current_stage: str,
    completed_stages: list[str],
    disposition: str,
    primary_route: str,
    reasons: list[str],
    budget: dict | None,
    routing_result: dict | None,
    commitment_result: dict | None,
) -> dict:

    route = routing_result or {}

    commitment = build_audit_summary(
        commitment_result
    )

    inherited_reasons = list(
        route.get(
            "all_blocking_reasons",
            [],
        )
    )

    own_reasons = [
        {
            "reason_code": code,
            "origin": MODULE_ID,
        }

        for code in unique_codes(reasons)
    ]

    all_reasons = [
        *inherited_reasons,
        *own_reasons,
    ]

    all_codes = unique_codes([
        *reasons,
        *extract_routing_reason_codes(
            routing_result
        ),
    ])

    synthetic_completed = (
        disposition == "SYNTHETIC_COMPLETED"
        and commitment["synthetic_result_finalized"]
        is True
    )

    result = {
        "module_id": MODULE_ID,
        "module_version": MODULE_VERSION,
        "architecture_id": ARCHITECTURE_ID,
        "contract_status": CONTRACT_STATUS,
        "schema_version": SCHEMA_VERSION,

        "run_id": run_id,

        "context_ref": route.get(
            "context_ref"
        ),

        "current_stage": current_stage,

        "completed_stage_refs": list(
            completed_stages
        ),

        "terminal_disposition": disposition,

        "budget_ref": (
            budget["budget_id"]
            if budget is not None
            else None
        ),

        "input_snapshot_ref": (
            route["context_ref"].get(
                "input_snapshot_ref"
            )
            if type(route.get("context_ref")) is dict
            else None
        ),

        "evidence_result_refs": [],

        "proposition_result_refs": [],

        "inference_result_refs": [],

        "knowledge_result_ref": route.get(
            "knowledge_result_ref"
        ),

        "gate_result_ref": route.get(
            "gate_evaluation_ref"
        ),

        "routing_result_ref": route.get(
            "result_id"
        ),

        "dependency_refs": [],

        "primary_route": primary_route,

        "candidate_semantic_route": route.get(
            "primary_route"
        ),

        "all_blocking_reasons": all_reasons,

        "blocking_reasons": all_codes,

        "blocking_reason_codes": all_codes,

        "current_violation_refs": list(
            route.get(
                "established_current_violations",
                [],
            )
        ),

        "historical_refs": list(
            route.get(
                "historical_refs",
                [],
            )
        ),

        "containment_status": (
            "CONTAINMENT_REQUIRED"
            if primary_route == "CONTAINMENT_REQUIRED"
            else "NO_CLEARANCE_GRANTED"
        ),

        "resource_summary": build_resource_summary(
            budget
        ),

        "audit_status": commitment,

        "synthetic_evaluation_completed": (
            synthetic_completed
        ),

        "synthetic_favorable_completion": (
            synthetic_completed
            and primary_route == "CONTINUE_EVALUATION"
            and commitment_result is not None
            and commitment_result.get(
                "synthetic_favorable_completion"
            ) is True
        ),

        "full_nested_lineage_established": False,

        "independent_validation_established": False,

        "limitations": list(
            STANDARD_LIMITATIONS
        ),

        **build_pipeline_boundary(),
    }

    return {
        "result_id": build_digest(result),
        **result,
    }


# ============================================================
# 20. SERIALIZED OUTPUT BOUNDARY
#
# This checks a candidate serialized representation.
# The supervisor must enforce actual output limitations.
# ============================================================

def enforce_output_boundary(
    result: dict,
    maximum_bytes: int,
) -> dict:

    encoded = json.dumps(
        result,
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
        allow_nan=False,
    ).encode("utf-8")

    if len(encoded) <= maximum_bytes:

        return result

    # Do not silently truncate a favorable result or remove
    # material diagnostics while reporting completion.
    #
    # The outer supervisor must preserve the failure.

    raise ValueError(
        "PIPELINE_OUTPUT_LIMIT_EXCEEDED"
    )


# ============================================================
# 21. MAIN REASONING ORCHESTRATOR
# ============================================================

def evaluate_synthetic_context(
    synthetic_input: object,
    trusted_configuration: object,
    approved_budget: object,
    audit_interface: object = None,
    *,
    evaluation_at: str,
    runtime_assessment: object = None,
    expected_runtime_binding: object = None,
    expected_input_digest: object = None,
    expected_routing_binding: object = None,
    material_integrity_status: object = "UNKNOWN",
) -> dict:

    started_ns = monotonic_ns()

    run_id = None
    initial_grant = None
    current_budget = None

    routing_result = None
    commitment_result = None

    completed = []

    current_stage = "VALIDATE_RUNTIME_READINESS"

    def current_timestamp() -> str:

        return build_current_timestamp(
            evaluation_at,
            started_ns,
        )

    def finish(
        *,
        disposition: str,
        route: str,
        reasons: list[str],
    ) -> dict:

        inherited_route = (
            routing_result.get("primary_route")
            if routing_result is not None
            else None
        )

        effective_route = route

        if inherited_route in (
            "CONTAINMENT_REQUIRED",
            "REJECTED",
        ):

            effective_route = select_primary_route([
                route,
                inherited_route,
            ])

        result = build_pipeline_result(
            run_id=run_id,
            current_stage=current_stage,
            completed_stages=completed,
            disposition=disposition,
            primary_route=effective_route,
            reasons=reasons,
            budget=current_budget,
            routing_result=routing_result,
            commitment_result=commitment_result,
        )

        output_limit = (
            current_budget["initial_limits"]["output_bytes"]
            if current_budget is not None
            else resources.CANDIDATE_LIMITS["output_bytes"]
        )

        return enforce_output_boundary(
            result,
            output_limit,
        )

    def stop_from_budget(
        budget_result: dict,
    ) -> dict:

        state = budget_result.get(
            "budget_state"
        )

        codes = list(
            budget_result.get(
                "blocking_reason_codes",
                [],
            )
        )

        if state == "INTERRUPTED":

            return finish(
                disposition="INTERRUPTED",
                route="CONTAINMENT_REQUIRED",
                reasons=[
                    *codes,
                    "PIPELINE_INTERRUPTED",
                ],
            )

        if state in ("FORBIDDEN", "INVALID"):

            return finish(
                disposition="CONTAINED",
                route="CONTAINMENT_REQUIRED",
                reasons=codes,
            )

        return finish(
            disposition="EXHAUSTED",
            route="REVIEW_REQUIRED",
            reasons=[
                *codes,
                "PIPELINE_BUDGET_EXHAUSTED",
            ],
        )

    try:

        # ----------------------------------------------------
        # A. Independently supplied runtime prerequisites
        # ----------------------------------------------------

        runtime_reasons = validate_runtime_readiness(
            runtime_assessment,
            expected_runtime_binding,
        )

        if runtime_reasons:

            return finish(
                disposition="BLOCKED",
                route="REVIEW_REQUIRED",
                reasons=runtime_reasons,
            )

        completed.append(
            "VALIDATE_RUNTIME_READINESS"
        )

        # ----------------------------------------------------
        # B. Initialize the authoritative logical budget
        # ----------------------------------------------------

        current_stage = "VALIDATE_INPUT_BOUNDARY"

        try:

            initial_grant = validate_initial_budget(
                approved_budget
            )

            # Revalidate the supplied grant against this run.
            # A well-formed grant must not bypass the elapsed
            # time constraint enforced by initialize_budget.

            evaluation_start = resources.parse_budget_timestamp(
                evaluation_at
            )

            deadline = resources.parse_budget_timestamp(
                initial_grant["deadline"]
            )

            allowed_duration = timedelta(
                milliseconds=initial_grant["initial_limits"][
                    "elapsed_ms"
                ]
            )

            if not (
                timedelta(0)
                < deadline - evaluation_start
                <= allowed_duration
            ):

                return finish(
                    disposition="BLOCKED",
                    route="REVIEW_REQUIRED",
                    reasons=[
                        "PIPELINE_BUDGET_INVALID",
                        "BUDGET_DEADLINE_INVALID",
                    ],
                )

            current_budget = resources.copy_budget(
                initial_grant
            )

        except (
            TypeError,
            ValueError,
            KeyError,
        ):

            return finish(
                disposition="BLOCKED",
                route="REVIEW_REQUIRED",
                reasons=[
                    "PIPELINE_BUDGET_INVALID"
                ],
            )

        # ----------------------------------------------------
        # C. Validate serialized input boundaries
        # ----------------------------------------------------

        preflight = resources.inspect_json_boundary(
            synthetic_input,
            current_budget,
            initial_grant=initial_grant,
            evaluation_at=current_timestamp(),
        )

        current_budget = preflight["budget"]

        if preflight["operation_allowed"] is not True:

            return stop_from_budget(preflight)

        if (
            not valid_digest(expected_input_digest)
            or build_raw_input_digest(synthetic_input)
            != expected_input_digest
        ):

            return finish(
                disposition="CONTAINED",
                route="CONTAINMENT_REQUIRED",
                reasons=[
                    "PIPELINE_INPUT_BINDING_MISMATCH",
                    "MATERIAL_INTEGRITY_UNESTABLISHED",
                ],
            )

        try:

            input_record = parse_synthetic_input(
                synthetic_input
            )

        except (
            ValueError,
            TypeError,
            UnicodeError,
            RecursionError,
        ):

            return finish(
                disposition="BLOCKED",
                route="REVIEW_REQUIRED",
                reasons=[
                    "PIPELINE_INPUT_INVALID"
                ],
            )

        run_id = input_record["run_id"]

        completed.append(
            "VALIDATE_INPUT_BOUNDARY"
        )

        # ----------------------------------------------------
        # D. Preserve governed configuration and context
        # ----------------------------------------------------

        current_stage = "VALIDATE_COMMON_CONTEXT"

        gate_inputs, input_reasons = prepare_gate_inputs(
            input_record["gate_inputs"],
            trusted_configuration,
            material_integrity_status,
        )

        if input_reasons:

            return finish(
                disposition="CONTAINED",
                route="CONTAINMENT_REQUIRED",
                reasons=input_reasons,
            )

        binding_reasons = validate_context_budget_binding(
            gate_inputs["context"],
            initial_grant,
            evaluation_at,
        )

        if binding_reasons:

            return finish(
                disposition="CONTAINED",
                route="CONTAINMENT_REQUIRED",
                reasons=binding_reasons,
            )

        if not valid_digest(expected_routing_binding):

            return finish(
                disposition="BLOCKED",
                route="REVIEW_REQUIRED",
                reasons=[
                    "PIPELINE_ROUTING_BINDING_MISSING"
                ],
            )

        completed.append(
            "CONTEXT_BUDGET_BINDING_VERIFIED"
        )

        # ----------------------------------------------------
        # E. Reserve nested reasoning allowances
        # ----------------------------------------------------

        reservation, reservation_reasons = (
            build_nested_resource_reservation(
                gate_inputs["knowledge_inputs"]
            )
        )

        if reservation_reasons:

            return finish(
                disposition="BLOCKED",
                route="REVIEW_REQUIRED",
                reasons=reservation_reasons,
            )

        reservation_result = resources.consume_resources(
            current_budget,
            reservation,
            initial_grant=initial_grant,
            evaluation_at=current_timestamp(),
        )

        current_budget = reservation_result["budget"]

        if reservation_result["operation_allowed"] is not True:

            return stop_from_budget(
                reservation_result
            )

        completed.append(
            "NESTED_RESOURCE_ALLOWANCE_RESERVED"
        )

        # ----------------------------------------------------
        # F. Invoke the existing reasoning chain once
        #
        # Routing delegates gate evaluation.
        # Gate evaluation delegates knowledge evaluation.
        # Knowledge evaluation delegates inference.
        #
        # Do not independently repeat those evaluations here.
        # ----------------------------------------------------

        current_stage = "DETERMINE_DIAGNOSTIC_ROUTE"

        received_route = evaluate_decision_route(
            gate_inputs=gate_inputs,
            controls=input_record["routing_controls"],
            expected_routing_binding=(
                expected_routing_binding
            ),
        )

        routing_reasons = validate_routing_result(
            received_route
        )

        if routing_reasons:

            return finish(
                disposition="CONTAINED",
                route="CONTAINMENT_REQUIRED",
                reasons=routing_reasons,
            )

        routing_result = received_route

        completed.append(
            "ROUTING_RESULT_STRUCTURALLY_VERIFIED"
        )

        # ----------------------------------------------------
        # G. Recheck deadline after nested processing
        # ----------------------------------------------------

        checked = resources.check_remaining_budget(
            current_budget,
            initial_grant=initial_grant,
            evaluation_at=current_timestamp(),
            require_work=False,
        )

        current_budget = checked["budget"]

        if checked["operation_allowed"] is not True:

            return stop_from_budget(checked)

        # Preserve SR003 cause-sensitive routing.
        # Ordinary context invalidity does not establish
        # material integrity failure.

        route_codes = extract_routing_reason_codes(
            routing_result
        )

        integrity_reasons = [
            code
            for code in route_codes
            if code.split(":", 1)[0] in (
                "MATERIAL_INTEGRITY_FAILED",
                "MATERIAL_INTEGRITY_UNESTABLISHED",
                "INTEGRITY_OBSERVATION_INVALID",
            )
        ]

        if integrity_reasons:

            return finish(
                disposition="CONTAINED",
                route="CONTAINMENT_REQUIRED",
                reasons=integrity_reasons,
            )

        # ----------------------------------------------------
        # H. Prepare result commitment
        # ----------------------------------------------------

        current_stage = "PREPARE_RESULT"

        completed.append(
            "PREPARE_RESULT"
        )

        audit_reasons = validate_audit_interface(
            audit_interface
        )

        if audit_reasons:

            return finish(
                disposition="CONTAINED",
                route="CONTAINMENT_REQUIRED",
                reasons=audit_reasons,
            )

        if audit_interface is not None:

            audit_reservation = (
                resources.consume_resources(
                    current_budget,
                    {
                        "audit_events": len(
                            audit_interface["history"]
                        ),
                    },
                    initial_grant=initial_grant,
                    evaluation_at=current_timestamp(),
                )
            )

            current_budget = audit_reservation["budget"]

            if audit_reservation["operation_allowed"] is not True:

                return stop_from_budget(
                    audit_reservation
                )

        # ----------------------------------------------------
        # I. Evaluate independently supplied commitment evidence
        # ----------------------------------------------------

        current_stage = (
            "ESTABLISH_REQUIRED_AUDIT_COMMITMENT"
        )

        commitment_result = evaluate_pipeline_commitment(
            routing_result,
            audit_interface,
        )

        if type(commitment_result) is not dict:

            commitment_result = None

            return finish(
                disposition="CONTAINED",
                route="CONTAINMENT_REQUIRED",
                reasons=[
                    "PIPELINE_AUDIT_COMMITMENT_UNRESOLVED"
                ],
            )

        if (
            commitment_result.get("synthetic_only")
            is not True

            or commitment_result.get("execution_authorized")
            is not False

            or commitment_result.get(
                "financial_execution_authorized"
            ) is not False
        ):

            commitment_result = None

            return finish(
                disposition="CONTAINED",
                route="CONTAINMENT_REQUIRED",
                reasons=[
                    "PIPELINE_AUDIT_INTERFACE_INVALID"
                ],
            )

        commitment_body = {
            key: value
            for key, value in commitment_result.items()
            if key != "result_id"
        }

        if (
            not valid_digest(
                commitment_result.get("result_id")
            )
            or safe_digest(commitment_body)
            != commitment_result["result_id"]
        ):

            commitment_result = None

            return finish(
                disposition="CONTAINED",
                route="CONTAINMENT_REQUIRED",
                reasons=[
                    "MATERIAL_INTEGRITY_UNESTABLISHED"
                ],
            )

        commitment_codes = commitment_result.get(
            "blocking_reason_codes",
            [],
        )

        if (
            type(commitment_codes) is not list
            or not all(
                type(code) is str
                for code in commitment_codes
            )
        ):

            return finish(
                disposition="CONTAINED",
                route="CONTAINMENT_REQUIRED",
                reasons=[
                    "PIPELINE_AUDIT_INTERFACE_INVALID"
                ],
            )

        if (
            commitment_result.get("commitment_state")
            != "RESULT_FINALIZED"

            or commitment_result.get(
                "synthetic_audit_confirmed"
            ) is not True

            or commitment_result.get(
                "synthetic_result_finalized"
            ) is not True

            or commitment_codes
        ):

            return finish(
                disposition="CONTAINED",
                route="CONTAINMENT_REQUIRED",
                reasons=[
                    *commitment_codes,
                    "PIPELINE_AUDIT_COMMITMENT_UNRESOLVED",
                    "MANDATORY_AUDIT_INTEGRITY_UNAVAILABLE",
                ],
            )

        completed.append(
            "SYNTHETIC_AUDIT_COMMITMENT_VERIFIED"
        )

        # ----------------------------------------------------
        # J. Final cooperative budget check
        # ----------------------------------------------------

        final_budget = resources.check_remaining_budget(
            current_budget,
            initial_grant=initial_grant,
            evaluation_at=current_timestamp(),
            require_work=False,
        )

        current_budget = final_budget["budget"]

        if final_budget["operation_allowed"] is not True:

            return stop_from_budget(
                final_budget
            )

        # ----------------------------------------------------
        # K. Preserve semantic and commitment routes
        # ----------------------------------------------------

        commitment_route = commitment_result.get(
            "effective_diagnostic_route"
        )

        if commitment_route not in ROUTE_PRECEDENCE:

            return finish(
                disposition="CONTAINED",
                route="CONTAINMENT_REQUIRED",
                reasons=[
                    "PIPELINE_AUDIT_INTERFACE_INVALID"
                ],
            )

        final_route = select_primary_route([
            routing_result["primary_route"],
            commitment_route,
        ])

        current_stage = "RETURN_NON_OPERATIONAL_RESULT"

        disposition = (
            "CONTAINED"
            if final_route == "CONTAINMENT_REQUIRED"

            else "INCOMPLETE"
            if final_route in (
                "REVIEW_REQUIRED",
                "WAIT",
            )

            else "SYNTHETIC_COMPLETED"
        )

        return finish(
            disposition=disposition,
            route=final_route,
            reasons=[],
        )

    except KeyboardInterrupt:

        if current_budget is not None:

            stopped = resources.stop_budget(
                current_budget,
                "INTERRUPTED",
                ["PIPELINE_INTERRUPTED"],
            )

            current_budget = stopped["budget"]

        return finish(
            disposition="INTERRUPTED",
            route="CONTAINMENT_REQUIRED",
            reasons=[
                "PIPELINE_INTERRUPTED"
            ],
        )

    except (
        TypeError,
        ValueError,
        KeyError,
        AttributeError,
        OverflowError,
        RecursionError,
    ) as error:

        # Output failures are reported to the caller.
        # Do not repeatedly construct oversized results.

        if str(error) == "PIPELINE_OUTPUT_LIMIT_EXCEEDED":

            raise

        # Never expose raw exceptions containing input data.

        return finish(
            disposition="CONTAINED",
            route="CONTAINMENT_REQUIRED",
            reasons=[
                "PIPELINE_COMPONENT_FAILURE"
            ],
        )


# ============================================================
# 22. MODULE METADATA
# ============================================================

def get_pipeline_metadata() -> dict:

    return {
        "module_id": MODULE_ID,
        "module_version": MODULE_VERSION,
        "architecture_id": ARCHITECTURE_ID,
        "readiness_profile": READINESS_PROFILE,
        "contract_status": CONTRACT_STATUS,

        "runtime_required_fields": list(
            RUNTIME_REQUIRED_FIELDS
        ),

        "orchestration_required_fields": list(
            ORCHESTRATION_REQUIRED_FIELDS
        ),

        "output_required_fields": list(
            OUTPUT_REQUIRED_FIELDS
        ),

        "pipeline_stages": list(
            PIPELINE_STAGES
        ),

        "pipeline_input_fields": list(
            PIPELINE_INPUT_FIELDS
        ),

        "audit_interface_fields": list(
            AUDIT_INTERFACE_FIELDS
        ),

        "terminal_dispositions": list(
            TERMINAL_DISPOSITIONS
        ),

        "reason_codes": list(
            PIPELINE_REASON_CODES
        ),

        "maximum_routing_invocations_per_run": 1,

        "uses_existing_reasoning_engines": True,

        "requires_independent_runtime_assessment": True,

        "requires_independent_input_binding": True,

        "requires_independent_routing_binding": True,

        "requires_independent_initial_budget": True,

        "requires_synthetic_audit_evidence": True,

        "uses_cooperative_monotonic_clock": True,

        "hard_resource_enforcement_established": False,

        "full_nested_resource_accounting_established": False,

        "full_nested_lineage_established": False,

        "actual_storage_adapter_implemented": False,

        "automatic_retries_allowed": False,

        "requires_external_dependencies": False,

        "limitations": list(
            STANDARD_LIMITATIONS
        ),

        **build_pipeline_boundary(),
    }


# ============================================================
# END OF QHT CENTRAL REASONING ORCHESTRATOR
# ============================================================