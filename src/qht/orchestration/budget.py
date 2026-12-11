"""
QHT Lab - Bounded Resource Management Engine.

Module: qht.orchestration.budget
Version: 0.1.0
Architecture: QHT-AR-002
Component: QHT-AR002-C09
Readiness profile: QHT-MC005-RP002
Status: CANDIDATE_UNAPPROVED

Research basis:
    QHT-M-003 - Verification
    QHT-M-004 - Evidence-Based Decisions
    QHT-M-006 - Resource Management and Preparation
    QHT-M-009 - Avoiding Doubtful Matters
    QHT-M-010 - Evaluation and Correction
    QHT-SR-004
    QHT-SR-005
    QHT-AR-002, Sections 38-40

Responsibilities:
    Initialize independently supplied resource budgets.
    Enforce candidate logical resource allowances.
    Preserve nonrenewable work and investigation counters.
    Validate explicit deadlines.
    Reject prohibited resource acquisition.
    Preserve terminal exhaustion and interruption states.
    Report unresolved work.
    Inspect serialized input boundaries before JSON parsing.

Restrictions:
    No network access.
    No financial execution.
    No automatic budget expansion.
    No automatic reevaluation.
    No automatic recovery.
    No operating-system resource modification.

Important:
    Logical resource accounting does not establish
    actual CPU, RAM or process isolation enforcement.

    The caller must maintain the authoritative budget
    state and a separately protected initial grant.
"""

from datetime import datetime, timezone
from typing import Final
import re


# ============================================================
# 01. MODULE IDENTITY
# ============================================================

MODULE_ID: Final[str] = "QHT-ORCHESTRATION-BUDGET"
MODULE_VERSION: Final[str] = "0.1.0"
ARCHITECTURE_ID: Final[str] = "QHT-AR-002"
READINESS_PROFILE: Final[str] = "QHT-MC005-RP002"
CONTRACT_STATUS: Final[str] = "CANDIDATE_UNAPPROVED"


# ============================================================
# 02. INHERITED SR004 BUDGET CONTRACT
# ============================================================

BUDGET_REQUIRED_FIELDS: Final[tuple[str, ...]] = (
    "budget_id",
    "evaluation_context_ref",
    "initial_limits",
    "consumed_resources",
    "remaining_resources",
    "deadline",
    "limit_authority_ref",
    "supervisor_ref",
    "exhaustion_disposition",
)


# ============================================================
# 03. CANDIDATE RESOURCE LIMITS
#
# Inherited numerical targets from SR004.
#
# Time is represented in integer milliseconds.
# Memory and storage are represented in integer bytes.
#
# These are not approved operational limits.
# ============================================================

CANDIDATE_LIMITS: Final[dict[str, int]] = {
    "input_bytes": 1048576,
    "json_depth": 32,
    "evidence_records": 500,
    "propositions": 500,
    "inference_rules": 200,
    "inference_depth": 16,
    "dependency_edges": 5000,
    "work_units": 10000,
    "resolution_attempts": 3,
    "reevaluations": 0,
    "elapsed_ms": 10000,
    "worker_memory_bytes": 268435456,
    "audit_events": 1000,
    "output_bytes": 2097152,
    "run_storage_bytes": 16777216,
    "network_acquisitions": 0,
    "financial_executions": 0,
}


# ============================================================
# 04. SOURCE TRACEABILITY
#
# Each entry identifies the source field and conversion
# multiplier used by the candidate implementation.
# ============================================================

RESOURCE_SOURCE_KEYS: Final[dict[str, tuple[str, int]]] = {
    "input_bytes": ("candidate_input_bytes", 1),

    "json_depth": (
        "candidate_maximum_json_depth", 1
    ),

    "evidence_records": (
        "candidate_evidence_records", 1
    ),

    "propositions": ("candidate_propositions", 1),

    "inference_rules": (
        "candidate_inference_rules", 1
    ),

    "inference_depth": (
        "candidate_inference_depth", 1
    ),

    "dependency_edges": (
        "candidate_dependency_edges", 1
    ),

    "work_units": ("candidate_work_units", 1),

    "resolution_attempts": (
        "candidate_resolution_attempts", 1
    ),

    "reevaluations": (
        "candidate_reevaluations_per_run", 1
    ),

    "elapsed_ms": (
        "candidate_elapsed_seconds", 1000
    ),

    "worker_memory_bytes": (
        "candidate_worker_memory_mib", 1048576
    ),

    "audit_events": (
        "candidate_audit_events_per_run", 1
    ),

    "output_bytes": (
        "candidate_output_bytes", 1
    ),

    "run_storage_bytes": (
        "candidate_run_storage_mib", 1048576
    ),

    "network_acquisitions": (
        "network_acquisition_limit", 1
    ),

    "financial_executions": (
        "financial_execution_limit", 1
    ),
}


# ============================================================
# 05. RESOURCE ACCOUNTING MODES
#
# Cumulative:
#     Add every new consumption.
#
# Peak:
#     Preserve the largest reported observation.
#
# Prohibited:
#     Positive consumption requests are always denied.
# ============================================================

CUMULATIVE_RESOURCES: Final[tuple[str, ...]] = (
    "work_units",
    "resolution_attempts",
    "audit_events",
)

PEAK_RESOURCES: Final[tuple[str, ...]] = (
    "input_bytes",
    "json_depth",
    "evidence_records",
    "propositions",
    "inference_rules",
    "inference_depth",
    "dependency_edges",
    "elapsed_ms",
    "worker_memory_bytes",
    "output_bytes",
    "run_storage_bytes",
)

PROHIBITED_RESOURCES: Final[tuple[str, ...]] = (
    "reevaluations",
    "network_acquisitions",
    "financial_executions",
)

SUPERVISOR_OBSERVED_RESOURCES: Final[tuple[str, ...]] = (
    "elapsed_ms",
    "worker_memory_bytes",
    "run_storage_bytes",
)


# ============================================================
# 06. BUDGET STATE VOCABULARY
# ============================================================

BUDGET_STATES: Final[tuple[str, ...]] = (
    "ACTIVE",
    "EXHAUSTED",
    "INTERRUPTED",
    "FORBIDDEN",
    "INVALID",
)

TERMINAL_BUDGET_STATES: Final[tuple[str, ...]] = (
    "EXHAUSTED",
    "INTERRUPTED",
    "FORBIDDEN",
    "INVALID",
)

BUDGET_REASON_CODES: Final[tuple[str, ...]] = (
    "BUDGET_CONTRACT_INVALID",
    "BUDGET_GRANT_MISMATCH",
    "BUDGET_LIMIT_INVALID",
    "BUDGET_COUNTER_INVALID",
    "BUDGET_RESOURCE_UNKNOWN",
    "BUDGET_RESOURCE_LIMIT_EXCEEDED",
    "BUDGET_WORK_EXHAUSTED",
    "BUDGET_DEADLINE_REACHED",
    "BUDGET_DEADLINE_INVALID",
    "BUDGET_TERMINAL_STATE",
    "BUDGET_SUPERVISOR_INTERRUPTED",
    "BUDGET_SUPERVISOR_REFERENCE_MISMATCH",
    "BUDGET_PROHIBITED_RESOURCE",
    "BUDGET_INPUT_INVALID",
    "BUDGET_INPUT_SIZE_EXCEEDED",
    "BUDGET_JSON_DEPTH_EXCEEDED",
    "BUDGET_JSON_STRUCTURE_INVALID",
    "BUDGET_UNRESOLVED_WORK_INVALID",
)

GRANT_FIELDS: Final[tuple[str, ...]] = (
    "budget_id",
    "evaluation_context_ref",
    "initial_limits",
    "deadline",
    "limit_authority_ref",
    "supervisor_ref",
)

STANDARD_LIMITATIONS: Final[tuple[str, ...]] = (
    "Restricted synthetic budget accounting only.",
    "Numerical limits remain unmeasured candidates.",
    "Fixture authority references are not authentication.",
    "Application counters are not operating-system limits.",
    "A separately governed caller maintains budget state.",
    "Supervisor observations require independent protection.",
    "No actual runtime isolation is established.",
    "No automatic resource expansion or restart.",
    "No financial execution authority is granted.",
)


# ============================================================
# 07. BASIC VALIDATION
# ============================================================

def has_exact_fields(
    value: object,
    fields,
) -> bool:

    return (
        type(value) is dict
        and set(value) == set(fields)
    )


def valid_identifier(value: object) -> bool:

    return (
        type(value) is str
        and 0 < len(value) <= 128
        and re.fullmatch(
            r"[A-Za-z0-9][A-Za-z0-9_.-]*",
            value,
        ) is not None
    )


def valid_context_reference(value: object) -> bool:

    return (
        type(value) is str
        and re.fullmatch(
            r"[0-9a-f]{64}",
            value,
        ) is not None
    )


def valid_nonnegative_integer(value: object) -> bool:

    return type(value) is int and value >= 0


def unique_codes(codes: list[str]) -> list[str]:

    return sorted(set(codes))


def get_candidate_limits() -> dict[str, int]:

    return dict(CANDIDATE_LIMITS)


# ============================================================
# 08. EXPLICIT TIME VALIDATION
#
# No hidden system clock is used.
# The independent supervisor must provide current time.
#
# Deadline equality means the deadline has been reached.
# ============================================================

def parse_budget_timestamp(value: object) -> datetime:

    if (
        type(value) is not str
        or len(value) > 40
        or re.fullmatch(
            r"[0-9]{4}-[0-9]{2}-[0-9]{2}T"
            r"[0-9]{2}:[0-9]{2}:[0-9]{2}"
            r"(?:\.[0-9]{1,6})?"
            r"(?:Z|\+00:00)",
            value,
        ) is None
    ):

        raise ValueError("BUDGET_DEADLINE_INVALID")

    try:

        parsed = datetime.fromisoformat(
            value.replace("Z", "+00:00")
        )

        return parsed.astimezone(timezone.utc)

    except (
        TypeError,
        ValueError,
        OverflowError,
    ):

        raise ValueError(
            "BUDGET_DEADLINE_INVALID"
        ) from None


# ============================================================
# 09. VALIDATE INITIAL RESOURCE ALLOWANCES
#
# A synthetic grant may be more restrictive than the
# candidate profile, but never more permissive.
#
# All resources must be explicitly defined.
# ============================================================

def validate_limits(limits: object) -> None:

    if not has_exact_fields(
        limits,
        CANDIDATE_LIMITS,
    ):

        raise ValueError("BUDGET_LIMIT_INVALID")

    for resource, maximum in CANDIDATE_LIMITS.items():

        value = limits[resource]

        if (
            not valid_nonnegative_integer(value)
            or value > maximum
        ):

            raise ValueError("BUDGET_LIMIT_INVALID")

    if any(
        limits[resource] != 0
        for resource in PROHIBITED_RESOURCES
    ):

        raise ValueError("BUDGET_PROHIBITED_RESOURCE")

    for required in (
        "work_units",
        "input_bytes",
        "json_depth",
        "elapsed_ms",
    ):

        if limits[required] <= 0:

            raise ValueError("BUDGET_LIMIT_INVALID")


# ============================================================
# 10. INITIALIZE BUDGET
#
# approved_limits means independently supplied limits
# for the synthetic fixture.
#
# It does not imply formal project approval.
# ============================================================

def initialize_budget(
    approved_limits: object,
    *,
    budget_id: str,
    evaluation_context_ref: str,
    deadline: str,
    limit_authority_ref: str,
    supervisor_ref: str,
    evaluation_at: str,
) -> dict:

    validate_limits(approved_limits)

    if not all(
        valid_identifier(value)
        for value in (
            budget_id,
            limit_authority_ref,
            supervisor_ref,
        )
    ):

        raise ValueError("BUDGET_CONTRACT_INVALID")

    if not valid_context_reference(
        evaluation_context_ref
    ):

        raise ValueError("BUDGET_CONTRACT_INVALID")

    current = parse_budget_timestamp(evaluation_at)
    expires = parse_budget_timestamp(deadline)

    interval = expires - current

    duration_microseconds = (
        interval.days * 86400000000
        + interval.seconds * 1000000
        + interval.microseconds
    )

    if (
        duration_microseconds <= 0
        or duration_microseconds
        > approved_limits["elapsed_ms"] * 1000
    ):

        raise ValueError("BUDGET_DEADLINE_INVALID")

    limits = dict(approved_limits)

    return {
        "budget_id": budget_id,

        "evaluation_context_ref": (
            evaluation_context_ref
        ),

        "initial_limits": limits,

        "consumed_resources": {
            resource: 0
            for resource in limits
        },

        "remaining_resources": dict(limits),

        "deadline": deadline,

        "limit_authority_ref": limit_authority_ref,

        "supervisor_ref": supervisor_ref,

        "exhaustion_disposition": "ACTIVE",
    }


# ============================================================
# 11. COPY AND VERIFY BUDGET STATE
#
# Never modify a caller-owned dictionary.
# ============================================================

def copy_budget(budget: dict) -> dict:

    return {
        **budget,

        "initial_limits": dict(
            budget["initial_limits"]
        ),

        "consumed_resources": dict(
            budget["consumed_resources"]
        ),

        "remaining_resources": dict(
            budget["remaining_resources"]
        ),
    }


def validate_budget(budget: object) -> None:

    if not has_exact_fields(
        budget,
        BUDGET_REQUIRED_FIELDS,
    ):

        raise ValueError("BUDGET_CONTRACT_INVALID")

    if not all(
        valid_identifier(budget[field])
        for field in (
            "budget_id",
            "limit_authority_ref",
            "supervisor_ref",
        )
    ):

        raise ValueError("BUDGET_CONTRACT_INVALID")

    if not valid_context_reference(
        budget["evaluation_context_ref"]
    ):

        raise ValueError("BUDGET_CONTRACT_INVALID")

    validate_limits(
        budget["initial_limits"]
    )

    parse_budget_timestamp(
        budget["deadline"]
    )

    if (
        budget["exhaustion_disposition"]
        not in BUDGET_STATES
    ):

        raise ValueError("BUDGET_CONTRACT_INVALID")

    limits = budget["initial_limits"]
    consumed = budget["consumed_resources"]
    remaining = budget["remaining_resources"]

    if (
        not has_exact_fields(consumed, limits)
        or not has_exact_fields(remaining, limits)
    ):

        raise ValueError("BUDGET_COUNTER_INVALID")

    for resource, maximum in limits.items():

        used = consumed[resource]
        available = remaining[resource]

        if (
            not valid_nonnegative_integer(used)
            or not valid_nonnegative_integer(available)
            or used > maximum
            or available != maximum - used
        ):

            raise ValueError("BUDGET_COUNTER_INVALID")


# ============================================================
# 12. INITIAL GRANT PRESERVATION
#
# The initial grant must be retained separately by the
# governed orchestration caller.
#
# Comparison detects changed limits and identity fields.
# It does not authenticate the supplied grant.
# ============================================================

def verify_initial_grant(
    budget: dict,
    initial_grant: object,
) -> None:

    validate_budget(budget)
    validate_budget(initial_grant)

    if (
        initial_grant["exhaustion_disposition"]
        != "ACTIVE"

        or any(
            value != 0
            for value in initial_grant[
                "consumed_resources"
            ].values()
        )
    ):

        raise ValueError("BUDGET_GRANT_MISMATCH")

    if any(
        budget[field] != initial_grant[field]
        for field in GRANT_FIELDS
    ):

        raise ValueError("BUDGET_GRANT_MISMATCH")


# ============================================================
# 13. NON-OPERATIONAL OUTPUT
# ============================================================

def build_budget_boundary() -> dict:

    return {
        "synthetic_only": True,
        "execution_authorized": False,
        "financial_execution_authorized": False,
        "research_approval_implied": False,
        "actual_runtime_isolation_established": False,
        "hard_resource_enforcement_established": False,
        "authority_authentication_established": False,
        "automatic_budget_expansion_allowed": False,
        "automatic_reevaluation_allowed": False,
        "automatic_recovery_allowed": False,
    }


def build_budget_result(
    budget: dict,
    *,
    reasons: list[str],
    exceeded_resources: dict | None = None,
) -> dict:

    validate_budget(budget)

    current_state = budget[
        "exhaustion_disposition"
    ]

    terminal = current_state in TERMINAL_BUDGET_STATES

    return {
        "module_id": MODULE_ID,
        "module_version": MODULE_VERSION,

        "budget": copy_budget(budget),

        "budget_state": current_state,

        "operation_allowed": (
            not terminal and not reasons
        ),

        "terminal": terminal,

        "interrupted": (
            current_state == "INTERRUPTED"
        ),

        "candidate_route": (
            "CONTAINMENT_REQUIRED"
            if current_state in ("FORBIDDEN", "INVALID")
            else "REVIEW_REQUIRED"
            if terminal
            else None
        ),

        "favorable_completion_allowed": False,

        "unresolved_work_must_be_preserved": terminal,

        "blocking_reason_codes": unique_codes(
            reasons
        ),

        "exceeded_resources": (
            exceeded_resources or {}
        ),

        "limitations": list(
            STANDARD_LIMITATIONS
        ),

        **build_budget_boundary(),
    }


# ============================================================
# 14. TERMINAL BUDGET STATE
#
# Once terminal, the supplied authoritative budget
# cannot be reactivated by this module.
# ============================================================

def stop_budget(
    budget: dict,
    state: str,
    reasons: list[str],
    *,
    exceeded_resources: dict | None = None,
) -> dict:

    validate_budget(budget)

    if state not in TERMINAL_BUDGET_STATES:

        raise ValueError("BUDGET_CONTRACT_INVALID")

    updated = copy_budget(budget)

    if (
        updated["exhaustion_disposition"]
        == "ACTIVE"
    ):

        updated["exhaustion_disposition"] = state

    else:

        reasons = [
            *reasons,
            "BUDGET_TERMINAL_STATE",
        ]

    return build_budget_result(
        updated,

        reasons=reasons,

        exceeded_resources=exceeded_resources,
    )


# ============================================================
# 15. CHECK REMAINING BUDGET
#
# A zero allowance does not automatically mean failure.
# For example, network acquisitions must always be zero.
#
# Work exhaustion is material when additional work
# is required.
# ============================================================

def check_remaining_budget(
    budget: dict,
    *,
    initial_grant: dict,
    evaluation_at: str,
    require_work: bool = True,
) -> dict:

    validate_budget(budget)

    if type(require_work) is not bool:

        return stop_budget(
            budget,
            "INVALID",
            ["BUDGET_CONTRACT_INVALID"],
        )

    if (
        budget["exhaustion_disposition"]
        != "ACTIVE"
    ):

        return build_budget_result(
            budget,

            reasons=["BUDGET_TERMINAL_STATE"],
        )

    try:

        verify_initial_grant(
            budget,
            initial_grant,
        )

    except ValueError:

        return stop_budget(
            budget,

            "INVALID",

            ["BUDGET_GRANT_MISMATCH"],
        )

    try:

        current = parse_budget_timestamp(
            evaluation_at
        )

        deadline = parse_budget_timestamp(
            budget["deadline"]
        )

    except ValueError:

        return stop_budget(
            budget,

            "INVALID",

            ["BUDGET_DEADLINE_INVALID"],
        )

    if current >= deadline:

        return stop_budget(
            budget,

            "EXHAUSTED",

            ["BUDGET_DEADLINE_REACHED"],
        )

    if (
        require_work

        and budget["remaining_resources"][
            "work_units"
        ] == 0
    ):

        return stop_budget(
            budget,

            "EXHAUSTED",

            ["BUDGET_WORK_EXHAUSTED"],
        )

    return build_budget_result(
        budget,
        reasons=[],
    )


# ============================================================
# 16. ATOMIC LOGICAL RESOURCE ACCOUNTING
#
# Cumulative values are additional consumption.
# Peak values are absolute reported observations.
#
# An exceeded allowance blocks the entire candidate update.
# Reported excessive observations remain visible separately.
# ============================================================

def consume_resources(
    budget: dict,
    amounts: object,
    *,
    initial_grant: dict,
    evaluation_at: str,
    observation_supervisor_ref: str | None = None,
) -> dict:

    checked = check_remaining_budget(
        budget,

        initial_grant=initial_grant,

        evaluation_at=evaluation_at,

        require_work=False,
    )

    if checked["operation_allowed"] is not True:

        return checked

    current = checked["budget"]

    if (
        type(amounts) is not dict
        or not amounts
        or len(amounts) > len(CANDIDATE_LIMITS)
    ):

        return stop_budget(
            current,
            "INVALID",
            ["BUDGET_COUNTER_INVALID"],
        )

    if not set(amounts).issubset(CANDIDATE_LIMITS):

        return stop_budget(
            current,
            "INVALID",
            ["BUDGET_RESOURCE_UNKNOWN"],
        )

    if any(
        not valid_nonnegative_integer(value)
        for value in amounts.values()
    ):

        return stop_budget(
            current,
            "INVALID",
            ["BUDGET_COUNTER_INVALID"],
        )

    prohibited = {
        resource: {
            "limit": 0,
            "requested": amounts[resource],
        }

        for resource in PROHIBITED_RESOURCES

        if amounts.get(resource, 0) > 0
    }

    if prohibited:

        return stop_budget(
            current,
            "FORBIDDEN",
            ["BUDGET_PROHIBITED_RESOURCE"],
            exceeded_resources=prohibited,
        )

    supervisor_resources = set(
        SUPERVISOR_OBSERVED_RESOURCES
    ).intersection(amounts)

    if (
        supervisor_resources

        and observation_supervisor_ref
        != current["supervisor_ref"]
    ):

        return stop_budget(
            current,
            "INVALID",
            ["BUDGET_SUPERVISOR_REFERENCE_MISMATCH"],
        )

    updated = copy_budget(current)

    consumed = updated["consumed_resources"]
    limits = updated["initial_limits"]

    proposed = dict(consumed)

    for resource, amount in amounts.items():

        if resource in CUMULATIVE_RESOURCES:

            proposed[resource] = (
                consumed[resource] + amount
            )

        elif resource in PEAK_RESOURCES:

            proposed[resource] = max(
                consumed[resource],
                amount,
            )

        elif resource in PROHIBITED_RESOURCES:

            proposed[resource] = 0

        else:

            return stop_budget(
                current,
                "INVALID",
                ["BUDGET_RESOURCE_UNKNOWN"],
            )

    exceeded = {
        resource: {
            "limit": limits[resource],
            "proposed_consumption": proposed[resource],
        }

        for resource in proposed

        if proposed[resource] > limits[resource]
    }

    if exceeded:

        reasons = [
            "BUDGET_RESOURCE_LIMIT_EXCEEDED"
        ]

        if "work_units" in exceeded:

            reasons.append(
                "BUDGET_WORK_EXHAUSTED"
            )

        return stop_budget(
            current,
            "EXHAUSTED",
            reasons,
            exceeded_resources=exceeded,
        )

    updated["consumed_resources"] = proposed

    updated["remaining_resources"] = {
        resource: limits[resource] - proposed[resource]
        for resource in limits
    }

    validate_budget(updated)

    return build_budget_result(
        updated,
        reasons=[],
    )


# ============================================================
# 17. WORK CONSUMPTION
#
# Every nonterminal orchestration transition must
# consume a positive work allowance.
# ============================================================

def consume_work_units(
    budget: dict,
    amount: object,
    *,
    initial_grant: dict,
    evaluation_at: str,
) -> dict:

    if (
        type(amount) is not int
        or amount <= 0
    ):

        return stop_budget(
            budget,
            "INVALID",
            ["BUDGET_COUNTER_INVALID"],
        )

    return consume_resources(
        budget,

        {"work_units": amount},

        initial_grant=initial_grant,

        evaluation_at=evaluation_at,
    )


# ============================================================
# 18. BOUNDED INVESTIGATION ATTEMPTS
#
# Attempts cannot be renewed inside the current run.
# This function does not perform an investigation.
# ============================================================

def consume_resolution_attempt(
    budget: dict,
    *,
    initial_grant: dict,
    evaluation_at: str,
) -> dict:

    return consume_resources(
        budget,

        {
            "resolution_attempts": 1,
            "work_units": 1,
        },

        initial_grant=initial_grant,

        evaluation_at=evaluation_at,
    )


# ============================================================
# 19. INDEPENDENT SUPERVISOR OBSERVATIONS
#
# These are supplied observations, not measurements
# performed or authenticated by this module.
# ============================================================

def record_supervisor_observation(
    budget: dict,
    *,
    initial_grant: dict,
    supervisor_ref: str,
    evaluation_at: str,
    elapsed_ms: object,
    worker_memory_bytes: object,
    run_storage_bytes: object,
) -> dict:

    return consume_resources(
        budget,

        {
            "elapsed_ms": elapsed_ms,

            "worker_memory_bytes": (
                worker_memory_bytes
            ),

            "run_storage_bytes": (
                run_storage_bytes
            ),
        },

        initial_grant=initial_grant,

        evaluation_at=evaluation_at,

        observation_supervisor_ref=supervisor_ref,
    )


# ============================================================
# 20. SUPERVISOR INTERRUPTION
#
# A reported interrupted worker must never be represented
# as a completed reasoning result.
# ============================================================

def record_supervisor_interruption(
    budget: dict,
    *,
    initial_grant: dict,
    supervisor_ref: str,
) -> dict:

    try:

        verify_initial_grant(
            budget,
            initial_grant,
        )

    except ValueError:

        return stop_budget(
            budget,

            "INVALID",

            ["BUDGET_GRANT_MISMATCH"],
        )

    if supervisor_ref != budget["supervisor_ref"]:

        return stop_budget(
            budget,

            "INVALID",

            ["BUDGET_SUPERVISOR_REFERENCE_MISMATCH"],
        )

    result = stop_budget(
        budget,

        "INTERRUPTED",

        ["BUDGET_SUPERVISOR_INTERRUPTED"],
    )

    result["supervisor_interruption_reported"] = True

    return result


# ============================================================
# 21. PRE-PARSING JSON BOUNDARY
#
# Check serialized bytes before parsing.
#
# Strings and escaped quotation marks are handled so
# brackets inside JSON strings do not increase depth.
#
# This is a structural preflight, not a JSON parser.
# Full syntax and duplicate-key checks remain separate.
# ============================================================

def inspect_json_boundary(
    raw: object,
    budget: dict,
    *,
    initial_grant: dict,
    evaluation_at: str,
) -> dict:

    checked = check_remaining_budget(
        budget,

        initial_grant=initial_grant,

        evaluation_at=evaluation_at,
    )

    if checked["operation_allowed"] is not True:

        return checked

    current = checked["budget"]

    if type(raw) is not bytes:

        return stop_budget(
            current,
            "INVALID",
            ["BUDGET_INPUT_INVALID"],
        )

    limits = current["initial_limits"]

    input_size = len(raw)

    if input_size > limits["input_bytes"]:

        return stop_budget(
            current,

            "EXHAUSTED",

            ["BUDGET_INPUT_SIZE_EXCEEDED"],

            exceeded_resources={
                "input_bytes": {
                    "limit": limits["input_bytes"],
                    "observed": input_size,
                }
            },
        )

    if not raw:

        return stop_budget(
            current,
            "INVALID",
            ["BUDGET_INPUT_INVALID"],
        )

    try:

        text = raw.decode(
            "utf-8",
            errors="strict",
        )

    except UnicodeError:

        return stop_budget(
            current,
            "INVALID",
            ["BUDGET_INPUT_INVALID"],
        )

    stripped = text.strip()

    if (
        not stripped
        or stripped[0] not in ("{", "[")
    ):

        return stop_budget(
            current,
            "INVALID",
            ["BUDGET_JSON_STRUCTURE_INVALID"],
        )

    stack = []

    maximum_depth = 0

    inside_string = False

    escaped = False

    closing = {
        "}": "{",
        "]": "[",
    }

    for character in text:

        if inside_string:

            if escaped:

                escaped = False

            elif character == "\\":

                escaped = True

            elif character == '"':

                inside_string = False

            continue

        if character == '"':

            inside_string = True

        elif character in ("{", "["):

            stack.append(character)

            maximum_depth = max(
                maximum_depth,
                len(stack),
            )

            if maximum_depth > limits["json_depth"]:

                return stop_budget(
                    current,

                    "EXHAUSTED",

                    ["BUDGET_JSON_DEPTH_EXCEEDED"],

                    exceeded_resources={
                        "json_depth": {
                            "limit": limits["json_depth"],

                            "observed": maximum_depth,
                        }
                    },
                )

        elif character in ("}", "]"):

            if (
                not stack
                or stack[-1] != closing[character]
            ):

                return stop_budget(
                    current,

                    "INVALID",

                    ["BUDGET_JSON_STRUCTURE_INVALID"],
                )

            stack.pop()

    if inside_string or escaped or stack:

        return stop_budget(
            current,

            "INVALID",

            ["BUDGET_JSON_STRUCTURE_INVALID"],
        )

    result = consume_resources(
        current,

        {
            "input_bytes": input_size,
            "json_depth": maximum_depth,
            "work_units": 1,
        },

        initial_grant=initial_grant,

        evaluation_at=evaluation_at,
    )

    result["input_boundary_passed"] = (
        result["operation_allowed"] is True
    )

    result["json_parsed"] = False

    result["full_json_syntax_verified"] = False

    return result


# ============================================================
# 22. TERMINAL UNRESOLVED WORK REPORT
#
# Preserve unresolved references.
# Do not manufacture knowledge or successful completion.
# ============================================================

def report_budget_exhaustion(
    budget: dict,
    unresolved_work: object,
    *,
    initial_grant: dict,
    evaluation_at: str,
) -> dict:

    checked = check_remaining_budget(
        budget,

        initial_grant=initial_grant,

        evaluation_at=evaluation_at,

        require_work=True,
    )

    if checked["terminal"] is not True:

        raise ValueError(
            "Budget has not reached a terminal state."
        )

    valid_inventory = (
        type(unresolved_work) is list

        and len(unresolved_work)
        <= CANDIDATE_LIMITS["work_units"]

        and all(
            valid_identifier(value)
            for value in unresolved_work
        )
    )

    reasons = list(
        checked["blocking_reason_codes"]
    )

    if not valid_inventory:

        reasons.append(
            "BUDGET_UNRESOLVED_WORK_INVALID"
        )

    return {
        **checked,

        "unresolved_work_refs": (
            sorted(set(unresolved_work))
            if valid_inventory
            else []
        ),

        "unresolved_work_inventory_valid": (
            valid_inventory
        ),

        "unresolved_knowledge_preserved": (
            valid_inventory
        ),

        "complete_unresolved_inventory_established": False,

        "reasoning_completed": False,

        "new_run_authorization_required": True,

        "automatic_restart_performed": False,

        "blocking_reason_codes": unique_codes(
            reasons
        ),
    }


# ============================================================
# 23. MODULE METADATA
# ============================================================

def get_budget_metadata() -> dict:

    return {
        "module_id": MODULE_ID,
        "module_version": MODULE_VERSION,
        "architecture_id": ARCHITECTURE_ID,
        "readiness_profile": READINESS_PROFILE,
        "contract_status": CONTRACT_STATUS,

        "budget_required_fields": list(
            BUDGET_REQUIRED_FIELDS
        ),

        "candidate_limits": get_candidate_limits(),

        "cumulative_resources": list(
            CUMULATIVE_RESOURCES
        ),

        "peak_resources": list(
            PEAK_RESOURCES
        ),

        "prohibited_resources": list(
            PROHIBITED_RESOURCES
        ),

        "budget_states": list(
            BUDGET_STATES
        ),

        "reason_codes": list(
            BUDGET_REASON_CODES
        ),

        "numerical_limits_approved": False,

        "numerical_limits_measured": False,

        "requires_independent_initial_grant": True,

        "requires_authoritative_budget_state": True,

        "uses_explicit_timestamps": True,

        "uses_system_clock": False,

        "supports_input_size_preflight": True,

        "supports_json_depth_preflight": True,

        "supports_logical_work_accounting": True,

        "supports_terminal_interruption_reporting": True,

        "supports_unresolved_work_reporting": True,

        "requires_external_dependencies": False,

        "limitations": list(
            STANDARD_LIMITATIONS
        ),

        **build_budget_boundary(),
    }


# ============================================================
# END OF QHT BOUNDED RESOURCE MANAGEMENT ENGINE
# ============================================================