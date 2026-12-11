
"""
QHT Lab - Core Contracts

Module:
    qht.core.contracts

Version:
    0.1.0

Architecture:
    QHT-AR-002

Target profile:
    QHT-MC005-RP002

Status:
    CANDIDATE_UNAPPROVED

Purpose:
    Define shared controlled vocabularies and strict
    contract validation primitives for the restricted
    offline reasoning architecture.

Research basis:
    QHT-SR-002
    QHT-SR-003
    QHT-SR-004
    QHT-SR-005

Methodological inspiration:
    Verification, evidence-based reasoning, objectivity,
    recognition of uncertainty, accountability and
    controlled correction.

Religious inspiration does not independently establish
software correctness or financial compliance.

This module contains no broker integration, network
operations, financial execution or operational approval.

Logical output restrictions are not operating-system
security enforcement.
"""

from typing import Final


# ============================================================
# 01. MODULE IDENTITY
# ============================================================


MODULE_ID: Final[str] = "QHT-CORE-CONTRACTS"

MODULE_VERSION: Final[str] = "0.1.0"

ARCHITECTURE_ID: Final[str] = "QHT-AR-002"

READINESS_PROFILE: Final[str] = "QHT-MC005-RP002"

CONTRACT_STATUS: Final[str] = "CANDIDATE_UNAPPROVED"


# ============================================================
# 02. RESTRICTED CAPABILITY BOUNDARY
# ============================================================


SYNTHETIC_ONLY: Final[bool] = True

EXECUTION_AUTHORIZED: Final[bool] = False


# ============================================================
# 03. VERIFICATION STATES
#
# Source: QHT-SR-002
#
# Verification status is not equivalent to proposition truth.
# ============================================================


NOT_VERIFIED: Final[str] = "NOT_VERIFIED"

PARTIALLY_VERIFIED: Final[str] = "PARTIALLY_VERIFIED"

VERIFIED: Final[str] = "VERIFIED"

CONTRADICTED: Final[str] = "CONTRADICTED"

INSUFFICIENT_EVIDENCE: Final[str] = "INSUFFICIENT_EVIDENCE"

NOT_APPLICABLE: Final[str] = "NOT_APPLICABLE"


VERIFICATION_STATES: Final[tuple[str, ...]] = (
    NOT_VERIFIED,
    PARTIALLY_VERIFIED,
    VERIFIED,
    CONTRADICTED,
    INSUFFICIENT_EVIDENCE,
    NOT_APPLICABLE,
)


# ============================================================
# 04. EVIDENCE PROCESSING STATES
#
# Source: QHT-SR-002
#
# Processing state and verification state are distinct.
# ============================================================


RECEIVED: Final[str] = "RECEIVED"

NORMALIZED: Final[str] = "NORMALIZED"

UNDER_VERIFICATION: Final[str] = "UNDER_VERIFICATION"

QUARANTINED: Final[str] = "QUARANTINED"

ADMITTED: Final[str] = "ADMITTED"

SUPERSEDED: Final[str] = "SUPERSEDED"

EXPIRED: Final[str] = "EXPIRED"

REVOKED: Final[str] = "REVOKED"


EVIDENCE_PROCESSING_STATES: Final[tuple[str, ...]] = (
    RECEIVED,
    NORMALIZED,
    UNDER_VERIFICATION,
    QUARANTINED,
    ADMITTED,
    SUPERSEDED,
    EXPIRED,
    REVOKED,
)


# ============================================================
# 05. PROPOSITION SIGNS
#
# Explicit positive and negative assertions.
#
# Missing positive support is not negative support.
# ============================================================


SIGN_TRUE: Final[str] = "TRUE"

SIGN_FALSE: Final[str] = "FALSE"


PROPOSITION_SIGNS: Final[tuple[str, ...]] = (
    SIGN_TRUE,
    SIGN_FALSE,
)


# ============================================================
# 06. EPISTEMIC STATES
#
# Source: QHT-SR-002
#
# UNKNOWN         : Neither sign sufficiently supported.
# SUPPORTED_TRUE  : Positive sign sufficiently supported.
# SUPPORTED_FALSE : Negative sign sufficiently supported.
# CONFLICTED      : Both signs sufficiently supported.
#
# An invalid context does not establish UNKNOWN.
# ============================================================


UNKNOWN: Final[str] = "UNKNOWN"

SUPPORTED_TRUE: Final[str] = "SUPPORTED_TRUE"

SUPPORTED_FALSE: Final[str] = "SUPPORTED_FALSE"

CONFLICTED: Final[str] = "CONFLICTED"


PROPOSITION_STATES: Final[tuple[str, ...]] = (
    UNKNOWN,
    SUPPORTED_TRUE,
    SUPPORTED_FALSE,
    CONFLICTED,
)


# ============================================================
# 07. KNOWLEDGE DETERMINATIONS
#
# Source: QHT-SR-002
#
# A known negative proposition can satisfy a factual
# truth-determination requirement.
#
# It does not necessarily satisfy a requirement that
# demands positive establishment.
# ============================================================


DETERMINE_TRUTH: Final[str] = "DETERMINE_TRUTH"

ESTABLISH_TRUE: Final[str] = "ESTABLISH_TRUE"

ESTABLISH_FALSE: Final[str] = "ESTABLISH_FALSE"


REQUIRED_DETERMINATIONS: Final[tuple[str, ...]] = (
    DETERMINE_TRUTH,
    ESTABLISH_TRUE,
    ESTABLISH_FALSE,
)


# ============================================================
# 08. KNOWLEDGE SUFFICIENCY STATES
#
# Source: QHT-SR-002
#
# Sufficiency is purpose-specific and distinct from
# signed proposition support.
# ============================================================


INVALID_CONTEXT: Final[str] = "INVALID_CONTEXT"

CONTRADICTORY: Final[str] = "CONTRADICTORY"

INSUFFICIENT: Final[str] = "INSUFFICIENT"

SUFFICIENT: Final[str] = "SUFFICIENT"


KNOWLEDGE_STATES: Final[tuple[str, ...]] = (
    INVALID_CONTEXT,
    CONTRADICTORY,
    INSUFFICIENT,
    SUFFICIENT,
)


KNOWLEDGE_DIAGNOSTIC_PRECEDENCE: Final[
    tuple[str, ...]
] = (
    INVALID_CONTEXT,
    CONTRADICTORY,
    INSUFFICIENT,
    SUFFICIENT,
)


# ============================================================
# 09. APPLICABILITY STATES
#
# Source: QHT-SR-003
#
# Applicability is distinct from gate result.
# ============================================================


APPLICABLE: Final[str] = "APPLICABLE"


APPLICABILITY_STATES: Final[tuple[str, ...]] = (
    APPLICABLE,
    NOT_APPLICABLE,
    UNKNOWN,
)


# ============================================================
# 10. VERIFICATION CHECK AND GATE RESULT STATES
#
# Sources:
#     QHT-SR-002
#     QHT-SR-003
#
# NOT_APPLICABLE is an exclusion claim requiring
# independent justification. It is not PASS.
# ============================================================


PASS: Final[str] = "PASS"

FAIL: Final[str] = "FAIL"


VERIFICATION_CHECK_RESULTS: Final[tuple[str, ...]] = (
    PASS,
    FAIL,
    UNKNOWN,
    NOT_APPLICABLE,
)


GATE_RESULT_STATES: Final[tuple[str, ...]] = (
    PASS,
    FAIL,
    UNKNOWN,
    NOT_APPLICABLE,
)


# ============================================================
# 11. GATE RESPONSE VALIDITY
#
# Source: QHT-SR-003
#
# Received claims must remain distinct from independently
# established current gate evaluations.
# ============================================================


VALID: Final[str] = "VALID"

MISSING_RESPONSE: Final[str] = "MISSING_RESPONSE"

MALFORMED_RESPONSE: Final[str] = "MALFORMED_RESPONSE"

DUPLICATE_RESPONSE: Final[str] = "DUPLICATE_RESPONSE"

UNEXPECTED_RESPONSE: Final[str] = "UNEXPECTED_RESPONSE"

UNEXPECTED_AUTHORITY: Final[str] = "UNEXPECTED_AUTHORITY"

CONTEXT_MISMATCH: Final[str] = "CONTEXT_MISMATCH"

EXPIRED_RESPONSE: Final[str] = "EXPIRED_RESPONSE"

INVALIDATED_DEPENDENCY: Final[str] = (
    "INVALIDATED_DEPENDENCY"
)

UNSUPPORTED_RESULT: Final[str] = "UNSUPPORTED_RESULT"

APPLICABILITY_MISMATCH: Final[str] = (
    "APPLICABILITY_MISMATCH"
)


GATE_RESPONSE_VALIDITY_STATES: Final[
    tuple[str, ...]
] = (
    VALID,
    MISSING_RESPONSE,
    MALFORMED_RESPONSE,
    DUPLICATE_RESPONSE,
    UNEXPECTED_RESPONSE,
    UNEXPECTED_AUTHORITY,
    CONTEXT_MISMATCH,
    EXPIRED_RESPONSE,
    INVALIDATED_DEPENDENCY,
    UNSUPPORTED_RESULT,
    APPLICABILITY_MISMATCH,
)


# ============================================================
# 12. DIAGNOSTIC ROUTING
#
# Source: QHT-SR-003
#
# Primary route precedence selects a diagnostic label.
#
# It does not determine absolute truth, erase secondary
# blockers or grant operational authority.
# ============================================================


CONTAINMENT_REQUIRED: Final[str] = "CONTAINMENT_REQUIRED"

REJECTED: Final[str] = "REJECTED"

REVIEW_REQUIRED: Final[str] = "REVIEW_REQUIRED"

WAIT: Final[str] = "WAIT"

CONTINUE_EVALUATION: Final[str] = "CONTINUE_EVALUATION"


ROUTE_PRECEDENCE: Final[tuple[str, ...]] = (
    CONTAINMENT_REQUIRED,
    REJECTED,
    REVIEW_REQUIRED,
    WAIT,
    CONTINUE_EVALUATION,
)


DIAGNOSTIC_ROUTES: Final[tuple[str, ...]] = (
    ROUTE_PRECEDENCE
)


# ============================================================
# 13. CONTAINMENT STATES
#
# Source: QHT-SR-003
#
# A favorable reasoning result cannot independently
# clear containment.
# ============================================================


NOT_CONTAINED: Final[str] = "NOT_CONTAINED"

CONTAINED: Final[str] = "CONTAINED"

RESOLUTION_PENDING: Final[str] = "RESOLUTION_PENDING"

RESUMPTION_REVIEW_PENDING: Final[str] = (
    "RESUMPTION_REVIEW_PENDING"
)


CONTAINMENT_STATES: Final[tuple[str, ...]] = (
    NOT_CONTAINED,
    CONTAINED,
    RESOLUTION_PENDING,
    RESUMPTION_REVIEW_PENDING,
)


# ============================================================
# 14. AUDIT COMMITMENT STATES
#
# Source: QHT-SR-004
#
# A computed result is not necessarily a durably
# recorded or finalized result.
# ============================================================


RESULT_PREPARED: Final[str] = "RESULT_PREPARED"

AUDIT_PENDING: Final[str] = "AUDIT_PENDING"

AUDIT_CONFIRMED: Final[str] = "AUDIT_CONFIRMED"

RESULT_FINALIZED: Final[str] = "RESULT_FINALIZED"

COMMITMENT_UNRESOLVED: Final[str] = (
    "COMMITMENT_UNRESOLVED"
)


AUDIT_COMMITMENT_STATES: Final[tuple[str, ...]] = (
    RESULT_PREPARED,
    AUDIT_PENDING,
    AUDIT_CONFIRMED,
    RESULT_FINALIZED,
    COMMITMENT_UNRESOLVED,
)


# ============================================================
# 15. VALIDATION DESIGN STATES
#
# Source: QHT-SR-005
#
# A candidate reference is not verified coverage.
# ============================================================


NOT_ASSESSED: Final[str] = "NOT_ASSESSED"

CANDIDATE_MATCH: Final[str] = "CANDIDATE_MATCH"

PARTIAL_CANDIDATE_MATCH: Final[str] = (
    "PARTIAL_CANDIDATE_MATCH"
)

CANDIDATE_ASSERTION_GAP: Final[str] = (
    "CANDIDATE_ASSERTION_GAP"
)

APPLICABILITY_UNRESOLVED: Final[str] = (
    "APPLICABILITY_UNRESOLVED"
)

PROPOSED_OUTSIDE_SCOPE: Final[str] = (
    "PROPOSED_OUTSIDE_SCOPE"
)

INDEPENDENTLY_REVIEWED: Final[str] = (
    "INDEPENDENTLY_REVIEWED"
)

APPROVED_TEST_DESIGN: Final[str] = (
    "APPROVED_TEST_DESIGN"
)


VALIDATION_DESIGN_STATES: Final[tuple[str, ...]] = (
    NOT_ASSESSED,
    CANDIDATE_MATCH,
    PARTIAL_CANDIDATE_MATCH,
    CANDIDATE_ASSERTION_GAP,
    APPLICABILITY_UNRESOLVED,
    PROPOSED_OUTSIDE_SCOPE,
    INDEPENDENTLY_REVIEWED,
    APPROVED_TEST_DESIGN,
)


# ============================================================
# 16. VALIDATION EXECUTION STATES
#
# Source: QHT-SR-005
#
# PASS requires actual authorized execution and
# satisfaction of independently approved assertions.
# ============================================================


NOT_RUN: Final[str] = "NOT_RUN"

ERROR: Final[str] = "ERROR"

BLOCKED: Final[str] = "BLOCKED"

INCONCLUSIVE: Final[str] = "INCONCLUSIVE"

INVALID: Final[str] = "INVALID"


VALIDATION_EXECUTION_STATES: Final[
    tuple[str, ...]
] = (
    NOT_RUN,
    PASS,
    FAIL,
    ERROR,
    BLOCKED,
    INCONCLUSIVE,
    INVALID,
)


# ============================================================
# 17. CAUSAL HYPOTHESIS STATES
#
# Sources:
#     QHT-M-010
#     QHT-SR-005
#
# Reproduction does not independently prove causation.
# ============================================================


PROPOSED: Final[str] = "PROPOSED"

UNDER_INVESTIGATION: Final[str] = "UNDER_INVESTIGATION"

SUPPORTED: Final[str] = "SUPPORTED"


CAUSAL_HYPOTHESIS_STATES: Final[
    tuple[str, ...]
] = (
    PROPOSED,
    UNDER_INVESTIGATION,
    SUPPORTED,
    CONTRADICTED,
    INCONCLUSIVE,
    SUPERSEDED,
)


# ============================================================
# 18. STRICT BOOLEAN VALIDATION
#
# Python permits bool as a subtype of int.
# QHT contracts must distinguish these values.
# ============================================================


def is_strict_boolean(value: object) -> bool:
    """Return whether a value is exactly a boolean."""

    return type(value) is bool


def require_boolean(
    value: object,
    field_name: str,
) -> bool:
    """Validate and return an exact boolean value."""

    if not is_strict_boolean(value):
        raise TypeError(
            f"{field_name}: expected a boolean."
        )

    return value


# ============================================================
# 19. STRICT INTEGER VALIDATION
# ============================================================


def is_strict_integer(value: object) -> bool:
    """Return whether a value is exactly an integer."""

    return type(value) is int


def require_integer(
    value: object,
    field_name: str,
) -> int:
    """Validate an integer without accepting booleans."""

    if not is_strict_integer(value):
        raise TypeError(
            f"{field_name}: expected an integer."
        )

    return value


def require_positive_integer(
    value: object,
    field_name: str,
) -> int:
    """Require an integer greater than zero."""

    integer = require_integer(
        value,
        field_name,
    )

    if integer <= 0:
        raise ValueError(
            f"{field_name}: must be greater than zero."
        )

    return integer


def require_nonnegative_integer(
    value: object,
    field_name: str,
) -> int:
    """Require an integer greater than or equal to zero."""

    integer = require_integer(
        value,
        field_name,
    )

    if integer < 0:
        raise ValueError(
            f"{field_name}: must not be negative."
        )

    return integer


# ============================================================
# 20. STRICT CONTROLLED VOCABULARY VALIDATION
#
# Do not normalize or silently reinterpret unknown states.
# ============================================================


def require_state(
    value: object,
    allowed_states: tuple[str, ...],
    field_name: str,
) -> str:
    """
    Validate membership in a controlled vocabulary.

    Unknown values are rejected rather than converted
    into a convenient default.
    """

    if type(value) is not str:
        raise TypeError(
            f"{field_name}: expected a string state."
        )

    if not allowed_states:
        raise ValueError(
            f"{field_name}: empty controlled vocabulary."
        )

    if value not in allowed_states:
        raise ValueError(
            f"{field_name}: unsupported state."
        )

    return value


# ============================================================
# 21. DOMAIN-SPECIFIC STATE VALIDATORS
# ============================================================


def require_verification_state(
    value: object,
) -> str:

    return require_state(
        value,
        VERIFICATION_STATES,
        "verification_status",
    )


def require_evidence_processing_state(
    value: object,
) -> str:

    return require_state(
        value,
        EVIDENCE_PROCESSING_STATES,
        "processing_state",
    )


def require_proposition_sign(
    value: object,
) -> str:

    return require_state(
        value,
        PROPOSITION_SIGNS,
        "proposition_sign",
    )


def require_proposition_state(
    value: object,
) -> str:

    return require_state(
        value,
        PROPOSITION_STATES,
        "proposition_state",
    )


def require_required_determination(
    value: object,
) -> str:

    return require_state(
        value,
        REQUIRED_DETERMINATIONS,
        "required_determination",
    )


def require_knowledge_state(
    value: object,
) -> str:

    return require_state(
        value,
        KNOWLEDGE_STATES,
        "sufficiency_state",
    )


def require_applicability_state(
    value: object,
) -> str:

    return require_state(
        value,
        APPLICABILITY_STATES,
        "applicability_result",
    )


def require_verification_check_result(
    value: object,
) -> str:

    return require_state(
        value,
        VERIFICATION_CHECK_RESULTS,
        "check_result",
    )


def require_gate_result(
    value: object,
) -> str:

    return require_state(
        value,
        GATE_RESULT_STATES,
        "gate_result",
    )


def require_gate_response_validity(
    value: object,
) -> str:

    return require_state(
        value,
        GATE_RESPONSE_VALIDITY_STATES,
        "response_validity",
    )


def require_diagnostic_route(
    value: object,
) -> str:

    return require_state(
        value,
        DIAGNOSTIC_ROUTES,
        "primary_route",
    )


def require_containment_state(
    value: object,
) -> str:

    return require_state(
        value,
        CONTAINMENT_STATES,
        "containment_status",
    )


def require_audit_commitment_state(
    value: object,
) -> str:

    return require_state(
        value,
        AUDIT_COMMITMENT_STATES,
        "audit_status",
    )


def require_validation_design_state(
    value: object,
) -> str:

    return require_state(
        value,
        VALIDATION_DESIGN_STATES,
        "validation_design_status",
    )


def require_validation_execution_state(
    value: object,
) -> str:

    return require_state(
        value,
        VALIDATION_EXECUTION_STATES,
        "validation_execution_status",
    )


def require_causal_hypothesis_state(
    value: object,
) -> str:

    return require_state(
        value,
        CAUSAL_HYPOTHESIS_STATES,
        "causal_hypothesis_status",
    )


# ============================================================
# 22. RESTRICTED OUTPUT BOUNDARY
#
# These functions validate output declarations.
#
# They do not establish runtime isolation, approved
# authority or actual absence of external effects.
# ============================================================


def build_restricted_boundary() -> dict[str, bool]:
    """Return a fresh restricted capability declaration."""

    return {
        "synthetic_only": True,
        "execution_authorized": False,
    }


def validate_restricted_boundary(
    result: object,
) -> None:
    """
    Validate mandatory restricted output flags.

    Reject absent, invalid or unauthorized declarations.

    This is a logical contract check only.
    """

    if type(result) is not dict:
        raise TypeError(
            "Result must be a dictionary."
        )

    if "synthetic_only" not in result:
        raise ValueError(
            "Missing synthetic_only declaration."
        )

    if "execution_authorized" not in result:
        raise ValueError(
            "Missing execution_authorized declaration."
        )

    synthetic_only = require_boolean(
        result["synthetic_only"],
        "synthetic_only",
    )

    execution_authorized = require_boolean(
        result["execution_authorized"],
        "execution_authorized",
    )

    if synthetic_only is not True:
        raise ValueError(
            "Only synthetic evaluation is permitted."
        )

    if execution_authorized is not False:
        raise ValueError(
            "Execution authorization is prohibited."
        )


# ============================================================
# 23. DOCUMENTARY MODULE METADATA
#
# Metadata does not grant formal approval.
# ============================================================


def get_contract_metadata() -> dict[str, object]:
    """Return documentary module information."""

    return {
        "module_id": MODULE_ID,
        "module_version": MODULE_VERSION,
        "architecture_id": ARCHITECTURE_ID,
        "readiness_profile": READINESS_PROFILE,
        "contract_status": CONTRACT_STATUS,
        "research_approval_implied": False,
        "runtime_security_established": False,
        **build_restricted_boundary(),
    }


# ============================================================
# END OF QHT CORE CONTRACTS
# ============================================================
