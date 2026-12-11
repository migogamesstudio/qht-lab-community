
"""
QHT Lab - Context Validation Engine

Module:
    qht.core.context

Version:
    0.1.0

Architecture:
    QHT-AR-002

Target profile:
    QHT-MC005-RP002

Status:
    CANDIDATE_UNAPPROVED

Research basis:
    QHT-M-003
    QHT-M-004
    QHT-M-007
    QHT-M-008
    QHT-M-009
    QHT-SR-002
    QHT-SR-003
    QHT-SR-005

Purpose:
    Validate the structural, temporal and referential
    integrity of a restricted synthetic evaluation context.

Methodological inspiration:
    Verification before judgment, evidence-based reasoning,
    objectivity, accountability and recognition of uncertainty.

Trust boundary:
    Trusted configuration and integrity observations must
    originate from separately designated authorities.

    This module cannot independently authenticate those
    authorities or enforce operating-system isolation.

Restrictions:
    No network access.
    No broker integration.
    No financial execution.
    No automatic policy modification.
    No hidden dependency on the system clock.
"""

from datetime import datetime, timedelta
import re
from typing import Final

from .contracts import build_restricted_boundary


# ============================================================
# 01. MODULE IDENTITY
# ============================================================

MODULE_ID: Final[str] = "QHT-CORE-CONTEXT"

MODULE_VERSION: Final[str] = "0.1.0"

CONTRACT_STATUS: Final[str] = "CANDIDATE_UNAPPROVED"

ARCHITECTURE_ID: Final[str] = "QHT-AR-002"

READINESS_PROFILE: Final[str] = "QHT-MC005-RP002"


# ============================================================
# 02. INHERITED SR002 CONTEXT FIELDS
# ============================================================

CONTEXT_REQUIRED_FIELDS: Final[tuple[str, ...]] = (
    "context_id",
    "purpose_id",
    "profile_id",
    "profile_version",
    "synthetic_policy_id",
    "synthetic_policy_version",
    "rule_set_id",
    "rule_set_version",
    "evaluation_at",
    "source_manifest_id",
    "source_manifest_version",
    "input_snapshot_id",
    "input_snapshot_version",
    "synthetic_only",
)

CONTEXT_TEXT_FIELDS: Final[tuple[str, ...]] = (
    "context_id",
    "purpose_id",
    "profile_id",
    "profile_version",
    "synthetic_policy_id",
    "synthetic_policy_version",
    "rule_set_id",
    "rule_set_version",
    "source_manifest_id",
    "source_manifest_version",
    "input_snapshot_id",
    "input_snapshot_version",
)

CONTEXT_REFERENCE_FIELDS: Final[tuple[str, ...]] = (
    "purpose_id",
    "profile_id",
    "profile_version",
    "synthetic_policy_id",
    "synthetic_policy_version",
    "rule_set_id",
    "rule_set_version",
    "source_manifest_id",
    "source_manifest_version",
    "input_snapshot_id",
    "input_snapshot_version",
)


# ============================================================
# 03. CANDIDATE TRUSTED CONFIGURATION CONTRACT
#
# This wrapper is a proposed implementation contract.
# Its presence does not establish actual authority.
# ============================================================

TRUSTED_CONFIGURATION_FIELDS: Final[tuple[str, ...]] = (
    "fixture_authority_reference",
    "contexts",
)


# ============================================================
# 04. INDEPENDENT INTEGRITY OBSERVATION STATES
#
# These are proposed local context-validation states.
# They are not inherited SR003 gate response states.
# ============================================================

INTEGRITY_ESTABLISHED: Final[str] = "ESTABLISHED"

INTEGRITY_FAILED: Final[str] = "FAILED"

INTEGRITY_UNKNOWN: Final[str] = "UNKNOWN"

MATERIAL_INTEGRITY_STATES: Final[tuple[str, ...]] = (
    INTEGRITY_ESTABLISHED,
    INTEGRITY_FAILED,
    INTEGRITY_UNKNOWN,
)


# ============================================================
# 05. LOCAL DIAGNOSTIC CODES
#
# Candidate context-specific codes.
# Final diagnostic normalization belongs to diagnostics.py.
# ============================================================

CONTEXT_NOT_OBJECT: Final[str] = (
    "CONTEXT_NOT_OBJECT"
)

CONTEXT_FIELD_MISSING: Final[str] = (
    "CONTEXT_FIELD_MISSING"
)

CONTEXT_FIELD_UNEXPECTED: Final[str] = (
    "CONTEXT_FIELD_UNEXPECTED"
)

CONTEXT_TEXT_INVALID: Final[str] = (
    "CONTEXT_TEXT_INVALID"
)

CONTEXT_TIME_INVALID: Final[str] = (
    "CONTEXT_TIME_INVALID"
)

SYNTHETIC_BOUNDARY_INVALID: Final[str] = (
    "SYNTHETIC_BOUNDARY_INVALID"
)

TRUSTED_CONFIGURATION_INVALID: Final[str] = (
    "TRUSTED_CONFIGURATION_INVALID"
)

FIXTURE_AUTHORITY_MISSING: Final[str] = (
    "FIXTURE_AUTHORITY_MISSING"
)

CONTEXT_INVENTORY_INVALID: Final[str] = (
    "CONTEXT_INVENTORY_INVALID"
)

CONTEXT_INVENTORY_EMPTY: Final[str] = (
    "CONTEXT_INVENTORY_EMPTY"
)

DUPLICATE_CONTEXT_IDENTITY: Final[str] = (
    "DUPLICATE_CONTEXT_IDENTITY"
)

TRUSTED_CONTEXT_NOT_FOUND: Final[str] = (
    "TRUSTED_CONTEXT_NOT_FOUND"
)

CONTEXT_REFERENCE_MISMATCH: Final[str] = (
    "CONTEXT_REFERENCE_MISMATCH"
)

CONTEXT_TIME_MISMATCH: Final[str] = (
    "CONTEXT_TIME_MISMATCH"
)

MATERIAL_INTEGRITY_FAILED: Final[str] = (
    "MATERIAL_INTEGRITY_FAILED"
)

MATERIAL_INTEGRITY_UNESTABLISHED: Final[str] = (
    "MATERIAL_INTEGRITY_UNESTABLISHED"
)

INTEGRITY_OBSERVATION_INVALID: Final[str] = (
    "INTEGRITY_OBSERVATION_INVALID"
)


# ============================================================
# 06. EXPLICIT UTC TIMESTAMP FORMAT
#
# Accepted candidate representations:
#
# YYYY-MM-DDTHH:MM:SSZ
# YYYY-MM-DDTHH:MM:SS+00:00
#
# Optional fractional seconds: 1-6 digits.
#
# No implicit timezone conversion.
# No ambiguous local timestamps.
# ============================================================

UTC_TIMESTAMP_PATTERN: Final[re.Pattern[str]] = (
    re.compile(
        r"[0-9]{4}-[0-9]{2}-[0-9]{2}"
        r"T[0-9]{2}:[0-9]{2}:[0-9]{2}"
        r"(?:\.[0-9]{1,6})?"
        r"(?:Z|\+00:00)"
    )
)


# ============================================================
# 07. DIAGNOSTIC CONSTRUCTION
# ============================================================

def build_context_diagnostic(
    reason_code: str,
    field: str,
    source: str,
) -> dict[str, str]:
    """
    Construct a local context diagnostic.

    Do not include raw untrusted values in diagnostics.
    """

    return {
        "reason_code": reason_code,
        "affected_component": MODULE_ID,
        "field": field,
        "source": source,
    }


# ============================================================
# 08. STRICT TEXT VALIDATION
# ============================================================

def is_valid_context_text(
    value: object,
) -> bool:
    """
    Validate a nonempty textual identifier or version.

    Values are not silently trimmed, normalized or
    converted from another type.
    """

    if type(value) is not str:
        return False

    if not value:
        return False

    if value != value.strip():
        return False

    if not value.isprintable():
        return False

    return True


# ============================================================
# 09. EXPLICIT UTC PARSING
# ============================================================

def parse_explicit_utc(
    value: object,
) -> datetime:
    """
    Parse an explicitly declared UTC timestamp.

    Never use the current machine time as a fallback.
    """

    if type(value) is not str:
        raise TypeError(
            "Timestamp must be a string."
        )

    if UTC_TIMESTAMP_PATTERN.fullmatch(value) is None:
        raise ValueError(
            "Timestamp must use explicit UTC."
        )

    timestamp = datetime.fromisoformat(value)

    if timestamp.tzinfo is None:
        raise ValueError(
            "Timestamp timezone is missing."
        )

    if timestamp.utcoffset() != timedelta(0):
        raise ValueError(
            "Timestamp must represent UTC."
        )

    return timestamp


def is_valid_utc_timestamp(
    value: object,
) -> bool:
    """Check whether an explicit UTC timestamp is valid."""

    try:
        parse_explicit_utc(value)

    except (TypeError, ValueError, OverflowError):
        return False

    return True


# ============================================================
# 10. CONTEXT STRUCTURAL VALIDATION
# ============================================================

def validate_context_structure(
    context: object,
    *,
    source: str = "RECEIVED_CONTEXT",
) -> list[dict[str, str]]:
    """
    Validate all inherited mandatory context fields.

    This function assumes that bounded parsing and
    duplicate JSON property detection occur upstream.
    """

    diagnostics: list[dict[str, str]] = []

    if type(context) is not dict:
        return [
            build_context_diagnostic(
                CONTEXT_NOT_OBJECT,
                "context",
                source,
            )
        ]

    # Preserve every missing required field.

    for field in CONTEXT_REQUIRED_FIELDS:

        if field not in context:

            diagnostics.append(
                build_context_diagnostic(
                    CONTEXT_FIELD_MISSING,
                    field,
                    source,
                )
            )

    # Unknown fields are rejected in this restricted
    # candidate contract.

    if any(
        type(key) is not str
        or key not in CONTEXT_REQUIRED_FIELDS
        for key in context
    ):

        diagnostics.append(
            build_context_diagnostic(
                CONTEXT_FIELD_UNEXPECTED,
                "context",
                source,
            )
        )

    # Validate textual identities and exact versions.

    for field in CONTEXT_TEXT_FIELDS:

        if field not in context:
            continue

        if not is_valid_context_text(context[field]):

            diagnostics.append(
                build_context_diagnostic(
                    CONTEXT_TEXT_INVALID,
                    field,
                    source,
                )
            )

    # Evaluation time must be explicit and valid.

    if "evaluation_at" in context:

        if not is_valid_utc_timestamp(
            context["evaluation_at"]
        ):

            diagnostics.append(
                build_context_diagnostic(
                    CONTEXT_TIME_INVALID,
                    "evaluation_at",
                    source,
                )
            )

    # True is required as an exact boolean.
    # The integer 1 must not be accepted.

    if "synthetic_only" in context:

        if context["synthetic_only"] is not True:

            diagnostics.append(
                build_context_diagnostic(
                    SYNTHETIC_BOUNDARY_INVALID,
                    "synthetic_only",
                    source,
                )
            )

    return diagnostics


# ============================================================
# 11. TRUSTED CONFIGURATION VALIDATION
# ============================================================

def validate_trusted_configuration(
    trusted_configuration: object,
) -> list[dict[str, str]]:
    """
    Validate the structure of independently supplied
    candidate fixture configuration.

    Structural validity is not proof of authenticity.
    """

    diagnostics: list[dict[str, str]] = []

    source = "TRUSTED_CONFIGURATION"

    if type(trusted_configuration) is not dict:

        return [
            build_context_diagnostic(
                TRUSTED_CONFIGURATION_INVALID,
                "trusted_configuration",
                source,
            )
        ]

    if (
        len(trusted_configuration)
        != len(TRUSTED_CONFIGURATION_FIELDS)
        or any(
            type(key) is not str
            or key not in TRUSTED_CONFIGURATION_FIELDS
            for key in trusted_configuration
        )
    ):

        diagnostics.append(
            build_context_diagnostic(
                TRUSTED_CONFIGURATION_INVALID,
                "trusted_configuration",
                source,
            )
        )

    authority = trusted_configuration.get(
        "fixture_authority_reference"
    )

    if not is_valid_context_text(authority):

        diagnostics.append(
            build_context_diagnostic(
                FIXTURE_AUTHORITY_MISSING,
                "fixture_authority_reference",
                source,
            )
        )

    contexts = trusted_configuration.get("contexts")

    if type(contexts) is not list:

        diagnostics.append(
            build_context_diagnostic(
                CONTEXT_INVENTORY_INVALID,
                "contexts",
                source,
            )
        )

        return diagnostics

    if not contexts:

        diagnostics.append(
            build_context_diagnostic(
                CONTEXT_INVENTORY_EMPTY,
                "contexts",
                source,
            )
        )

        return diagnostics

    seen_context_ids: set[str] = set()

    for index, entry in enumerate(contexts):

        entry_source = f"TRUSTED_CONTEXT[{index}]"

        entry_diagnostics = validate_context_structure(
            entry,
            source=entry_source,
        )

        diagnostics.extend(entry_diagnostics)

        if type(entry) is not dict:
            continue

        context_id = entry.get("context_id")

        if not is_valid_context_text(context_id):
            continue

        if context_id in seen_context_ids:

            diagnostics.append(
                build_context_diagnostic(
                    DUPLICATE_CONTEXT_IDENTITY,
                    "context_id",
                    entry_source,
                )
            )

        else:

            seen_context_ids.add(context_id)

    return diagnostics


# ============================================================
# 12. TRUSTED CONTEXT LOOKUP
# ============================================================

def find_trusted_context(
    context_id: str,
    trusted_configuration: dict,
) -> dict | None:
    """
    Locate one exact context identity.

    The configuration must have passed structural
    validation before this function is used.
    """

    matches = [
        entry
        for entry in trusted_configuration["contexts"]
        if entry["context_id"] == context_id
    ]

    if len(matches) != 1:
        return None

    return matches[0].copy()


# ============================================================
# 13. EXACT REFERENCE VERIFICATION
# ============================================================

def compare_context_references(
    received_context: dict,
    trusted_context: dict,
) -> list[dict[str, str]]:
    """
    Compare exact context identities and versions.

    Preconditions:
        Both contexts have passed structural validation.
    """

    diagnostics: list[dict[str, str]] = []

    fields = (
        "context_id",
        *CONTEXT_REFERENCE_FIELDS,
    )

    for field in fields:

        if received_context[field] != trusted_context[field]:

            diagnostics.append(
                build_context_diagnostic(
                    CONTEXT_REFERENCE_MISMATCH,
                    field,
                    "REFERENCE_COMPARISON",
                )
            )

    received_time = parse_explicit_utc(
        received_context["evaluation_at"]
    )

    trusted_time = parse_explicit_utc(
        trusted_context["evaluation_at"]
    )

    # Compare actual UTC instants rather than
    # differences in accepted timestamp formatting.

    if received_time != trusted_time:

        diagnostics.append(
            build_context_diagnostic(
                CONTEXT_TIME_MISMATCH,
                "evaluation_at",
                "REFERENCE_COMPARISON",
            )
        )

    return diagnostics


# ============================================================
# 14. INDEPENDENT INTEGRITY OBSERVATION
# ============================================================

def evaluate_integrity_observation(
    observation: object,
) -> tuple[str, list[dict[str, str]]]:
    """
    Evaluate a separately supplied integrity observation.

    Missing, unknown or invalid observations cannot
    establish material integrity.

    This function does not authenticate the observer.
    """

    source = "INDEPENDENT_INTEGRITY_OBSERVATION"

    if (
        type(observation) is not str
        or observation not in MATERIAL_INTEGRITY_STATES
    ):

        return (
            INTEGRITY_UNKNOWN,
            [
                build_context_diagnostic(
                    INTEGRITY_OBSERVATION_INVALID,
                    "material_integrity_status",
                    source,
                )
            ],
        )

    if observation == INTEGRITY_FAILED:

        return (
            INTEGRITY_FAILED,
            [
                build_context_diagnostic(
                    MATERIAL_INTEGRITY_FAILED,
                    "material_integrity_status",
                    source,
                )
            ],
        )

    if observation == INTEGRITY_UNKNOWN:

        return (
            INTEGRITY_UNKNOWN,
            [
                build_context_diagnostic(
                    MATERIAL_INTEGRITY_UNESTABLISHED,
                    "material_integrity_status",
                    source,
                )
            ],
        )

    return INTEGRITY_ESTABLISHED, []


# ============================================================
# 15. CONTEXT RESULT CONSTRUCTION
# ============================================================

def build_context_result(
    *,
    structural_validity: bool,
    reference_validity: bool,
    material_integrity_status: str,
    blocking_reasons: list[dict[str, str]],
    context_ref: dict | None,
    fixture_authority_reference: str | None,
) -> dict[str, object]:
    """
    Construct a non-operational context evaluation result.

    No favorable declaration may independently
    grant operational authority.
    """

    current_context_valid = (
        structural_validity is True
        and reference_validity is True
        and material_integrity_status
        == INTEGRITY_ESTABLISHED
        and not blocking_reasons
        and context_ref is not None
        and fixture_authority_reference is not None
    )

    return {
        "module_id": MODULE_ID,
        "module_version": MODULE_VERSION,
        "contract_status": CONTRACT_STATUS,

        "current_context_valid": current_context_valid,

        "structural_validity": structural_validity,

        "reference_validity": reference_validity,

        "material_integrity_status": (
            material_integrity_status
        ),

        "context_ref": (
            context_ref.copy()
            if current_context_valid
            else None
        ),

        "fixture_authority_reference": (
            fixture_authority_reference
            if current_context_valid
            else None
        ),

        "blocking_reasons": [
            reason.copy()
            for reason in blocking_reasons
        ],

        "blocking_reason_codes": list(
            dict.fromkeys(
                reason["reason_code"]
                for reason in blocking_reasons
            )
        ),

        "limitations": [
            "Synthetic context evaluation only.",
            "Trusted authority authentication is external.",
            "Bounded input parsing is an upstream requirement.",
            "Operating-system isolation is not established.",
            "No financial or operational authority is granted.",
        ],

        **build_restricted_boundary(),
    }


# ============================================================
# 16. MAIN CONTEXT VALIDATION FUNCTION
# ============================================================

def validate_context(
    context: object,
    trusted_configuration: object,
    *,
    material_integrity_status: object = INTEGRITY_UNKNOWN,
) -> dict[str, object]:
    """
    Validate a restricted synthetic evaluation context.

    Evaluation stages:

        1. Validate received context structure.
        2. Validate trusted configuration structure.
        3. Evaluate independent integrity observation.
        4. Locate exact trusted context.
        5. Compare identities, versions and time.
        6. Preserve all safely established blockers.
        7. Return a non-operational result.

    The default integrity state is UNKNOWN.

    No information contained inside the received
    context can establish its own authority.
    """

    context_diagnostics = validate_context_structure(
        context
    )

    configuration_diagnostics = (
        validate_trusted_configuration(
            trusted_configuration
        )
    )

    integrity_status, integrity_diagnostics = (
        evaluate_integrity_observation(
            material_integrity_status
        )
    )

    blocking_reasons = [
        *context_diagnostics,
        *configuration_diagnostics,
        *integrity_diagnostics,
    ]

    structural_validity = (
        not context_diagnostics
        and not configuration_diagnostics
    )

    reference_validity = False

    context_ref = None

    fixture_authority_reference = None

    # Compare references only after structural validation.

    if structural_validity:

        trusted_context = find_trusted_context(
            context["context_id"],
            trusted_configuration,
        )

        if trusted_context is None:

            blocking_reasons.append(
                build_context_diagnostic(
                    TRUSTED_CONTEXT_NOT_FOUND,
                    "context_id",
                    "TRUSTED_CONTEXT_LOOKUP",
                )
            )

        else:

            reference_diagnostics = (
                compare_context_references(
                    context,
                    trusted_context,
                )
            )

            blocking_reasons.extend(
                reference_diagnostics
            )

            reference_validity = not reference_diagnostics

            if reference_validity:

                context_ref = {
                    field: context[field]
                    for field in CONTEXT_REQUIRED_FIELDS
                }

                fixture_authority_reference = (
                    trusted_configuration[
                        "fixture_authority_reference"
                    ]
                )

    return build_context_result(
        structural_validity=structural_validity,
        reference_validity=reference_validity,
        material_integrity_status=integrity_status,
        blocking_reasons=blocking_reasons,
        context_ref=context_ref,
        fixture_authority_reference=(
            fixture_authority_reference
        ),
    )


# ============================================================
# 17. MODULE METADATA
# ============================================================

def get_context_metadata() -> dict[str, object]:
    """Return documentary module information."""

    return {
        "module_id": MODULE_ID,
        "module_version": MODULE_VERSION,
        "architecture_id": ARCHITECTURE_ID,
        "readiness_profile": READINESS_PROFILE,
        "contract_status": CONTRACT_STATUS,
        "required_context_fields": list(
            CONTEXT_REQUIRED_FIELDS
        ),
        "uses_system_clock": False,
        "requires_external_dependencies": False,
        "authority_authentication_established": False,
        "runtime_security_established": False,
        "research_approval_implied": False,

        **build_restricted_boundary(),
    }


# ============================================================
# END OF QHT CONTEXT VALIDATION ENGINE
# ============================================================
