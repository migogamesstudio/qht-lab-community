
"""
QHT Lab - Evidence Admission Engine.

Module: qht.evidence.admission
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
    QHT-SR-002
    QHT-SR-005
    QHT-AR-002, Sections 16-19

Methodological inspiration:
    Verification before judgment.
    Evidence-based reasoning.
    Objective evaluation.
    Preservation of uncertainty.
    Accountability.

Responsibilities:
    Validate evidence admission prerequisites.
    Evaluate temporal eligibility.
    Evaluate source scope and purpose.
    Validate independent verification responses.
    Preserve evidence quarantine and blocking reasons.

Trust boundary:
    Configuration, manifests, snapshots and verification
    responses must originate from designated independent
    authorities.

    Matching references and content fingerprints do not
    authenticate those authorities.

Restrictions:
    Synthetic observations only.
    No network access.
    No financial execution.
    No autonomous policy modification.
    No operating-system isolation claims.
"""

from hashlib import sha256
from typing import Final

from ..core.contracts import (
    ADMITTED,
    QUARANTINED,
    EXPIRED,
    NOT_VERIFIED,
    INSUFFICIENT_EVIDENCE,
    VERIFIED,
    PASS,
    FAIL,
    UNKNOWN,
    NOT_APPLICABLE,
    PROPOSITION_SIGNS,
    VERIFICATION_CHECK_RESULTS,
    build_restricted_boundary,
)

from ..core.context import (
    validate_context,
    parse_explicit_utc,
)

from .identity import (
    validate_evidence_identity,
    validate_envelope_fields,
    validate_revision_lineage,
    validate_source_reference,
    resolve_origin_groups,
    build_evidence_reference,
    parse_evidence_reference,
    build_comparison_representation,
    is_valid_identifier,
)


# ============================================================
# 01. MODULE IDENTITY
# ============================================================

MODULE_ID: Final[str] = "QHT-EVIDENCE-ADMISSION"
MODULE_VERSION: Final[str] = "0.1.0"
ARCHITECTURE_ID: Final[str] = "QHT-AR-002"
READINESS_PROFILE: Final[str] = "QHT-MC005-RP002"
CONTRACT_STATUS: Final[str] = "CANDIDATE_UNAPPROVED"


# ============================================================
# 02. INHERITED VERIFICATION INVENTORY
#
# Source: SR002 synthetic fixture conventions.
# ============================================================

DEFAULT_REQUIRED_CHECKS: Final[tuple[str, ...]] = (
    "IDENTITY",
    "AUTHORITY",
    "INTEGRITY",
    "SEMANTIC",
    "TEMPORAL",
    "PROVENANCE",
)


# ============================================================
# 03. INHERITED PROPOSITION IDENTITY
# ============================================================

PROPOSITION_REQUIRED_FIELDS: Final[tuple[str, ...]] = (
    "proposition_id",
    "subject_id",
    "predicate",
    "object_or_value_id",
    "scope_id",
    "reference_period_id",
)


# ============================================================
# 04. INHERITED ADMISSION OUTPUT FIELDS
# ============================================================

ADMISSION_OUTPUT_FIELDS: Final[tuple[str, ...]] = (
    "evidence_ref",
    "purpose_id",
    "context_id",
    "verification_status",
    "processing_state",
    "eligible_support_sign",
    "origin_ids",
    "blocking_reason_codes",
    "check_references",
    "limitations",
    "execution_authorized",
)


# ============================================================
# 05. CANDIDATE INDEPENDENT PROFILE CONTRACT
#
# The profile is supplied independently of the evidence.
# These implementation-specific fields remain proposed.
# ============================================================

VERIFICATION_PROFILE_FIELDS: Final[tuple[str, ...]] = (
    "context_ref",
    "verification_policy_id",
    "verification_policy_version",
    "schema_version",
    "normalization_version",
    "required_checks",
    "allowed_exemptions",
    "proposition_catalog",
)

VERIFICATION_RESPONSE_FIELDS: Final[tuple[str, ...]] = (
    "response_id",
    "check_id",
    "evidence_ref",
    "context_id",
    "purpose_id",
    "verification_policy_id",
    "verification_policy_version",
    "verification_binding",
    "result",
    "checked_at",
    "valid_until",
    "justification_ref",
)

EXEMPTION_FIELDS: Final[tuple[str, ...]] = (
    "check_id",
    "evidence_ref",
    "justification_ref",
)


# ============================================================
# 06. TEMPORAL CONTRACT
# ============================================================

EVIDENCE_TIMESTAMP_FIELDS: Final[tuple[str, ...]] = (
    "event_at",
    "available_at",
    "observed_at",
    "ingested_at",
    "verified_at",
    "valid_until",
)


# ============================================================
# 07. CANDIDATE DIAGNOSTIC INVENTORY
# ============================================================

ADMISSION_REASON_CODES: Final[tuple[str, ...]] = (
    "ADMISSION_CONTEXT_INVALID",
    "ADMISSION_ENVELOPE_INVALID",
    "ADMISSION_IDENTITY_INVALID",
    "ADMISSION_SNAPSHOT_INVALID",
    "ADMISSION_SNAPSHOT_MISMATCH",
    "ADMISSION_LINEAGE_UNRESOLVED",
    "SUPERSEDING_REVISION_PRESENT",
    "DERIVED_EVIDENCE_REVIEW_REQUIRED",
    "PROPOSITION_SIGN_INVALID",
    "PROPOSITION_CATALOG_INVALID",
    "PROPOSITION_NOT_FOUND",
    "EVIDENCE_REFERENCE_FIELD_INVALID",
    "EVIDENCE_LIMITATIONS_INVALID",
    "SOURCE_LIMITATIONS_INVALID",
    "SOURCE_AUTHORITY_UNESTABLISHED",
    "SOURCE_SCOPE_NOT_ALLOWED",
    "SOURCE_PURPOSE_NOT_ALLOWED",
    "EVIDENCE_PURPOSE_NOT_ALLOWED",
    "SOURCE_VALIDITY_INVALID",
    "SOURCE_NOT_YET_VALID",
    "SOURCE_EXPIRED",
    "TEMPORAL_FIELD_INVALID",
    "TEMPORAL_CHRONOLOGY_INVALID",
    "FUTURE_EVIDENCE_AVAILABILITY",
    "FUTURE_EVIDENCE_VERIFICATION",
    "EVIDENCE_EXPIRED",
    "VERIFICATION_PROFILE_INVALID",
    "VERIFICATION_CONTEXT_MISMATCH",
    "VERIFICATION_POLICY_MISMATCH",
    "EVIDENCE_SCHEMA_MISMATCH",
    "NORMALIZATION_VERSION_MISMATCH",
    "VERIFICATION_INVENTORY_INVALID",
    "VERIFICATION_RESPONSE_INVALID",
    "VERIFICATION_RESPONSE_DUPLICATE",
    "VERIFICATION_RESPONSE_MISSING",
    "VERIFICATION_RESPONSE_UNEXPECTED",
    "VERIFICATION_RESPONSE_MISMATCH",
    "VERIFICATION_RESPONSE_EXPIRED",
    "VERIFICATION_RESPONSE_TIME_INVALID",
    "VERIFICATION_REFERENCE_MISMATCH",
    "VERIFICATION_CHECK_FAILED",
    "VERIFICATION_CHECK_UNKNOWN",
    "VERIFICATION_EXEMPTION_UNSUPPORTED",
    "VERIFICATION_EXEMPTION_INVALID",
    "NO_APPLICABLE_VERIFICATION_CHECKS",
    "VERIFICATION_BINDING_UNAVAILABLE",
)


# ============================================================
# 08. STANDARD LIMITATIONS
# ============================================================

STANDARD_LIMITATIONS: Final[tuple[str, ...]] = (
    "Restricted synthetic evidence evaluation only.",
    "Trusted authorities require external authentication.",
    "Content fingerprints do not establish authenticity.",
    "Admission does not establish proposition truth.",
    "Admission does not establish sufficient knowledge.",
    "Origin matching does not prove independent support.",
    "Quarantined material opposition requires separate review.",
    "Historical reconstruction requires its own context.",
    "No religious or financial eligibility is established.",
    "Operating-system isolation is not established.",
    "No operational or financial authority is granted.",
)


# ============================================================
# 09. STRUCTURAL HELPERS
# ============================================================

def has_exact_fields(
    record: object,
    required_fields: tuple[str, ...],
) -> bool:
    return (
        type(record) is dict
        and all(type(key) is str for key in record)
        and set(record) == set(required_fields)
    )


def is_identifier_list(
    value: object,
    *,
    allow_empty: bool = False,
) -> bool:
    if type(value) is not list:
        return False

    if not value and not allow_empty:
        return False

    if not all(
        is_valid_identifier(item)
        for item in value
    ):
        return False

    return len(value) == len(set(value))


def is_limitations_list(value: object) -> bool:
    return (
        type(value) is list
        and all(
            is_valid_identifier(item)
            for item in value
        )
    )


def unique_codes(codes: list[str]) -> list[str]:
    return list(dict.fromkeys(codes))


# ============================================================
# 10. TEMPORAL VALIDATION
#
# Availability is inclusive.
# Expiration is exclusive.
#
# No current system-clock fallback.
# ============================================================

def validate_temporal_fields(
    evidence: dict,
) -> tuple[dict, list[str]]:

    timestamps = {}
    reasons = []

    for field in EVIDENCE_TIMESTAMP_FIELDS:

        try:
            timestamps[field] = parse_explicit_utc(
                evidence.get(field)
            )

        except (TypeError, ValueError, OverflowError):
            reasons.append("TEMPORAL_FIELD_INVALID")

    if reasons:
        return timestamps, unique_codes(reasons)

    # Conservative direct-observation fixture chronology.

    chronology_valid = (
        timestamps["event_at"]
        <= timestamps["available_at"]
        <= timestamps["observed_at"]
        <= timestamps["ingested_at"]
        <= timestamps["verified_at"]
        < timestamps["valid_until"]
    )

    if not chronology_valid:
        reasons.append(
            "TEMPORAL_CHRONOLOGY_INVALID"
        )

    return timestamps, reasons


def evaluate_temporal_eligibility(
    evidence: dict,
    context: dict,
) -> list[str]:

    timestamps, reasons = validate_temporal_fields(
        evidence
    )

    if reasons:
        return reasons

    try:
        evaluation_at = parse_explicit_utc(
            context.get("evaluation_at")
        )

    except (TypeError, ValueError, OverflowError):
        return ["ADMISSION_CONTEXT_INVALID"]

    if timestamps["available_at"] > evaluation_at:
        reasons.append(
            "FUTURE_EVIDENCE_AVAILABILITY"
        )

    if timestamps["verified_at"] > evaluation_at:
        reasons.append(
            "FUTURE_EVIDENCE_VERIFICATION"
        )

    if evaluation_at >= timestamps["valid_until"]:
        reasons.append("EVIDENCE_EXPIRED")

    return reasons


# ============================================================
# 11. PROPOSITION CATALOG VALIDATION
#
# One identity binds to one exact semantic key.
# No implicit negation or unit conversion.
# ============================================================

def resolve_proposition(
    proposition_id: object,
    catalog: object,
) -> tuple[dict | None, list[str]]:

    if not is_valid_identifier(proposition_id):
        return None, ["PROPOSITION_NOT_FOUND"]

    if type(catalog) is not list or not catalog:
        return None, ["PROPOSITION_CATALOG_INVALID"]

    seen_ids = set()
    seen_semantic_keys = set()
    matched = None

    for proposition in catalog:

        if not has_exact_fields(
            proposition,
            PROPOSITION_REQUIRED_FIELDS,
        ):
            return None, [
                "PROPOSITION_CATALOG_INVALID"
            ]

        if not all(
            is_valid_identifier(value)
            for value in proposition.values()
        ):
            return None, [
                "PROPOSITION_CATALOG_INVALID"
            ]

        identity = proposition["proposition_id"]

        semantic_key = tuple(
            proposition[field]
            for field in PROPOSITION_REQUIRED_FIELDS
            if field != "proposition_id"
        )

        if (
            identity in seen_ids
            or semantic_key in seen_semantic_keys
        ):
            return None, [
                "PROPOSITION_CATALOG_INVALID"
            ]

        seen_ids.add(identity)
        seen_semantic_keys.add(semantic_key)

        if identity == proposition_id:
            matched = proposition.copy()

    if matched is None:
        return None, ["PROPOSITION_NOT_FOUND"]

    return matched, []


# ============================================================
# 12. EVIDENCE VALUE VALIDATION
# ============================================================

def validate_evidence_values(
    evidence: dict,
) -> list[str]:

    reasons = []

    identifier_fields = (
        "proposition_id",
        "source_id",
        "source_version",
        "raw_payload_reference",
        "schema_version",
        "normalization_version",
        "verification_policy_id",
        "verification_policy_version",
    )

    if any(
        not is_valid_identifier(
            evidence.get(field)
        )
        for field in identifier_fields
    ):
        reasons.append(
            "EVIDENCE_REFERENCE_FIELD_INVALID"
        )

    sign = evidence.get("sign")

    if (
        type(sign) is not str
        or sign not in PROPOSITION_SIGNS
    ):
        reasons.append("PROPOSITION_SIGN_INVALID")

    if not is_limitations_list(
        evidence.get("limitations")
    ):
        reasons.append(
            "EVIDENCE_LIMITATIONS_INVALID"
        )

    if not is_identifier_list(
        evidence.get("allowed_purposes")
    ):
        reasons.append(
            "EVIDENCE_PURPOSE_NOT_ALLOWED"
        )

    # Grounded inference is handled by a later module.
    # Parent-dependent observations are not automatically
    # treated as independent direct observations.

    if evidence.get("parent_evidence_refs") != []:
        reasons.append(
            "DERIVED_EVIDENCE_REVIEW_REQUIRED"
        )

    return reasons


# ============================================================
# 13. SOURCE ELIGIBILITY
#
# Matching identity alone does not establish authority.
# ============================================================

def evaluate_source_eligibility(
    evidence: dict,
    context: dict,
    proposition: dict,
    source_manifest: object,
) -> tuple[list[str], list[str]]:

    reasons = []

    source_result = validate_source_reference(
        evidence,
        source_manifest,
    )

    if not source_result["source_reference_matched"]:
        return [], [source_result["reason_code"]]

    source = next(
        entry
        for entry in source_manifest
        if (
            entry["source_id"]
            == evidence["source_id"]
            and entry["source_version"]
            == evidence["source_version"]
        )
    )

    if not is_valid_identifier(
        source.get("authority_basis")
    ):
        reasons.append(
            "SOURCE_AUTHORITY_UNESTABLISHED"
        )

    if not is_limitations_list(
        source.get("limitations")
    ):
        reasons.append(
            "SOURCE_LIMITATIONS_INVALID"
        )

    scopes = source.get("allowed_claim_scopes")

    if (
        not is_identifier_list(scopes)
        or proposition["scope_id"] not in scopes
    ):
        reasons.append(
            "SOURCE_SCOPE_NOT_ALLOWED"
        )

    purpose_id = context["purpose_id"]
    source_purposes = source.get("allowed_purposes")
    evidence_purposes = evidence.get("allowed_purposes")

    if (
        not is_identifier_list(source_purposes)
        or purpose_id not in source_purposes
    ):
        reasons.append(
            "SOURCE_PURPOSE_NOT_ALLOWED"
        )

    if (
        not is_identifier_list(evidence_purposes)
        or purpose_id not in evidence_purposes
    ):
        reasons.append(
            "EVIDENCE_PURPOSE_NOT_ALLOWED"
        )

    try:
        valid_from = parse_explicit_utc(
            source["valid_from"]
        )

        valid_until = parse_explicit_utc(
            source["valid_until"]
        )

        evaluation_at = parse_explicit_utc(
            context["evaluation_at"]
        )

        verified_at = parse_explicit_utc(
            evidence["verified_at"]
        )

    except (TypeError, ValueError, OverflowError):
        reasons.append("SOURCE_VALIDITY_INVALID")

    else:

        if valid_from >= valid_until:
            reasons.append("SOURCE_VALIDITY_INVALID")

        else:

            if (
                evaluation_at < valid_from
                or verified_at < valid_from
            ):
                reasons.append("SOURCE_NOT_YET_VALID")

            if (
                evaluation_at >= valid_until
                or verified_at >= valid_until
            ):
                reasons.append("SOURCE_EXPIRED")

    origin_result = resolve_origin_groups(
        evidence,
        source_manifest,
    )

    if not origin_result["origin_declarations_matched"]:

        reasons.append(
            origin_result["reason_code"]
        )

        return [], unique_codes(reasons)

    return (
        origin_result["candidate_origin_ids"],
        unique_codes(reasons),
    )


# ============================================================
# 14. INDEPENDENT PROFILE VALIDATION
# ============================================================

def validate_verification_profile(
    profile: object,
    evidence: dict,
    context: dict,
) -> list[str]:

    if not has_exact_fields(
        profile,
        VERIFICATION_PROFILE_FIELDS,
    ):
        return ["VERIFICATION_PROFILE_INVALID"]

    reasons = []

    fields = (
        "verification_policy_id",
        "verification_policy_version",
        "schema_version",
        "normalization_version",
    )

    if not all(
        is_valid_identifier(profile[field])
        for field in fields
    ):
        reasons.append(
            "VERIFICATION_PROFILE_INVALID"
        )

    try:
        context_matches = (
            build_comparison_representation(
                profile["context_ref"]
            )
            == build_comparison_representation(
                context
            )
        )

    except (TypeError, ValueError, OverflowError):
        context_matches = False

    if not context_matches:
        reasons.append(
            "VERIFICATION_CONTEXT_MISMATCH"
        )

    if (
        profile["verification_policy_id"]
        != evidence["verification_policy_id"]
        or profile["verification_policy_version"]
        != evidence["verification_policy_version"]
    ):
        reasons.append(
            "VERIFICATION_POLICY_MISMATCH"
        )

    if (
        profile["schema_version"]
        != evidence["schema_version"]
    ):
        reasons.append(
            "EVIDENCE_SCHEMA_MISMATCH"
        )

    if (
        profile["normalization_version"]
        != evidence["normalization_version"]
    ):
        reasons.append(
            "NORMALIZATION_VERSION_MISMATCH"
        )

    required = profile["required_checks"]

    if (
        not is_identifier_list(required)
        or not set(DEFAULT_REQUIRED_CHECKS).issubset(
            required
        )
    ):
        reasons.append(
            "VERIFICATION_INVENTORY_INVALID"
        )

    exemptions = profile["allowed_exemptions"]

    if type(exemptions) is not list:
        reasons.append(
            "VERIFICATION_EXEMPTION_INVALID"
        )

        return unique_codes(reasons)

    seen = set()

    for exemption in exemptions:

        if not has_exact_fields(
            exemption,
            EXEMPTION_FIELDS,
        ):
            reasons.append(
                "VERIFICATION_EXEMPTION_INVALID"
            )
            continue

        check_id = exemption["check_id"]

        if (
            not is_valid_identifier(check_id)
            or not is_valid_identifier(
                exemption["justification_ref"]
            )
        ):
            reasons.append(
                "VERIFICATION_EXEMPTION_INVALID"
            )
            continue

        try:
            evidence_key = parse_evidence_reference(
                exemption["evidence_ref"]
            )

        except (TypeError, ValueError):
            reasons.append(
                "VERIFICATION_EXEMPTION_INVALID"
            )
            continue

        key = (check_id, evidence_key)

        if key in seen:
            reasons.append(
                "VERIFICATION_EXEMPTION_INVALID"
            )

        seen.add(key)

        # First restricted prototype:
        # the six baseline checks cannot be waived.
        # Additional independently required checks may
        # have explicitly authorized applicability rules.

        if (
            not is_identifier_list(required)
            or check_id not in required
            or check_id in DEFAULT_REQUIRED_CHECKS
        ):
            reasons.append(
                "VERIFICATION_EXEMPTION_UNSUPPORTED"
            )

    return unique_codes(reasons)


# ============================================================
# 15. CONTENT BINDING
#
# Candidate SHA-256 representation for fixture binding.
# Not an approved audit canonicalization scheme.
#
# Verification claims are excluded to avoid circular
# fingerprints. They are checked separately.
# ============================================================

def build_verification_binding(
    evidence: dict,
    context: dict,
    source_manifest: list,
    verification_profile: dict,
    evidence_records: list,
) -> str:

    def without_check_claims(record: dict) -> dict:

        return {
            key: value
            for key, value in record.items()
            if key != "verification_checks"
        }

    binding_payload = {
        "binding_version": "QHT-ADMISSION-BINDING-0.1",
        "evidence": without_check_claims(evidence),
        "context": context,
        "source_manifest": source_manifest,
        "verification_profile": verification_profile,
        "evidence_snapshot": [
            without_check_claims(record)
            for record in evidence_records
        ],
    }

    representation = build_comparison_representation(
        binding_payload
    )

    return sha256(
        representation.encode("utf-8")
    ).hexdigest()


# ============================================================
# 16. SNAPSHOT AND REVISION VALIDATION
# ============================================================

def evaluate_snapshot_membership(
    evidence: dict,
    evidence_records: object,
    context: dict,
) -> list[str]:

    if type(evidence_records) is not list:
        return ["ADMISSION_SNAPSHOT_INVALID"]

    try:
        lineage = validate_revision_lineage(
            evidence_records
        )

        evidence_key = validate_evidence_identity(
            evidence
        )

        content = build_comparison_representation(
            evidence
        )

    except (
        TypeError,
        ValueError,
        OverflowError,
        RecursionError,
    ):
        return ["ADMISSION_SNAPSHOT_INVALID"]

    if not lineage["identity_stage_ready"]:
        return ["ADMISSION_LINEAGE_UNRESOLVED"]

    candidates = lineage["identity_candidates"]
    matched = False

    for candidate in candidates:

        candidate_key = parse_evidence_reference(
            candidate["evidence_ref"]
        )

        if candidate_key != evidence_key:
            continue

        original = evidence_records[
            candidate["record_index"]
        ]

        if (
            build_comparison_representation(original)
            == content
        ):
            matched = True

    if not matched:
        return ["ADMISSION_SNAPSHOT_MISMATCH"]

    evaluation_at = parse_explicit_utc(
        context["evaluation_at"]
    )

    evidence_id, revision = evidence_key

    for candidate in candidates:

        candidate_key = parse_evidence_reference(
            candidate["evidence_ref"]
        )

        if (
            candidate_key[0] != evidence_id
            or candidate_key[1] <= revision
        ):
            continue

        newer = evidence_records[
            candidate["record_index"]
        ]

        try:
            available_at = parse_explicit_utc(
                newer["available_at"]
            )

        except (
            TypeError,
            ValueError,
            OverflowError,
        ):
            return ["ADMISSION_LINEAGE_UNRESOLVED"]

        # A known later revision prevents unconditional
        # reuse of the older revision in current evaluation.
        # A future revision is not used as historical evidence.

        if available_at <= evaluation_at:
            return ["SUPERSEDING_REVISION_PRESENT"]

    return []


# ============================================================
# 17. INDEPENDENT EXEMPTION RESOLUTION
# ============================================================

def exemption_is_established(
    response: dict,
    profile: dict,
) -> bool:

    if response["check_id"] in DEFAULT_REQUIRED_CHECKS:
        return False

    justification = response["justification_ref"]

    if not is_valid_identifier(justification):
        return False

    target_key = parse_evidence_reference(
        response["evidence_ref"]
    )

    matches = [
        exemption
        for exemption in profile["allowed_exemptions"]
        if (
            exemption["check_id"]
            == response["check_id"]
            and parse_evidence_reference(
                exemption["evidence_ref"]
            ) == target_key
            and exemption["justification_ref"]
            == justification
        )
    ]

    return len(matches) == 1


# ============================================================
# 18. RESPONSE TIME VALIDATION
# ============================================================

def evaluate_response_time(
    response: dict,
    evidence: dict,
    context: dict,
) -> list[str]:

    try:
        checked_at = parse_explicit_utc(
            response["checked_at"]
        )

        valid_until = parse_explicit_utc(
            response["valid_until"]
        )

        ingested_at = parse_explicit_utc(
            evidence["ingested_at"]
        )

        verified_at = parse_explicit_utc(
            evidence["verified_at"]
        )

        evaluation_at = parse_explicit_utc(
            context["evaluation_at"]
        )

    except (TypeError, ValueError, OverflowError):
        return ["VERIFICATION_RESPONSE_TIME_INVALID"]

    reasons = []

    if not (
        ingested_at
        <= checked_at
        <= verified_at
        <= evaluation_at
    ):
        reasons.append(
            "VERIFICATION_RESPONSE_TIME_INVALID"
        )

    if checked_at >= valid_until:
        reasons.append(
            "VERIFICATION_RESPONSE_TIME_INVALID"
        )

    if evaluation_at >= valid_until:
        reasons.append(
            "VERIFICATION_RESPONSE_EXPIRED"
        )

    return unique_codes(reasons)


# ============================================================
# 19. INDEPENDENT VERIFICATION RESPONSES
#
# An evidence envelope cannot certify itself.
#
# Its verification_checks field is treated as a list
# of claimed response identifiers in this candidate.
# ============================================================

def evaluate_verification_responses(
    evidence: dict,
    context: dict,
    profile: dict,
    responses: object,
    verification_binding: str,
) -> tuple[list[str], list[str]]:

    reasons = []
    verified_refs = []

    if type(responses) is not list:
        return [], ["VERIFICATION_RESPONSE_INVALID"]

    required = set(profile["required_checks"])
    evidence_key = validate_evidence_identity(evidence)

    grouped = {}
    seen_response_ids = set()
    applicable_pass_count = 0

    for response in responses:

        if not has_exact_fields(
            response,
            VERIFICATION_RESPONSE_FIELDS,
        ):
            reasons.append(
                "VERIFICATION_RESPONSE_INVALID"
            )
            continue

        response_id = response["response_id"]
        check_id = response["check_id"]

        if (
            not is_valid_identifier(response_id)
            or not is_valid_identifier(check_id)
        ):
            reasons.append(
                "VERIFICATION_RESPONSE_INVALID"
            )
            continue

        if response_id in seen_response_ids:
            reasons.append(
                "VERIFICATION_RESPONSE_DUPLICATE"
            )

        seen_response_ids.add(response_id)

        if check_id not in required:
            reasons.append(
                "VERIFICATION_RESPONSE_UNEXPECTED"
            )
            continue

        grouped.setdefault(
            check_id,
            [],
        ).append(response)

    for check_id in profile["required_checks"]:

        matches = grouped.get(check_id, [])

        if not matches:
            reasons.append(
                "VERIFICATION_RESPONSE_MISSING"
            )
            continue

        if len(matches) != 1:
            reasons.append(
                "VERIFICATION_RESPONSE_DUPLICATE"
            )
            continue

        response = matches[0]

        try:
            response_key = parse_evidence_reference(
                response["evidence_ref"]
            )

        except (TypeError, ValueError):
            reasons.append(
                "VERIFICATION_RESPONSE_INVALID"
            )
            continue

        expected_bindings = {
            "context_id": context["context_id"],
            "purpose_id": context["purpose_id"],
            "verification_policy_id": (
                profile["verification_policy_id"]
            ),
            "verification_policy_version": (
                profile["verification_policy_version"]
            ),
            "verification_binding": verification_binding,
        }

        if (
            response_key != evidence_key
            or any(
                type(response[field]) is not str
                or response[field] != expected
                for field, expected
                in expected_bindings.items()
            )
        ):
            reasons.append(
                "VERIFICATION_RESPONSE_MISMATCH"
            )
            continue

        time_reasons = evaluate_response_time(
            response,
            evidence,
            context,
        )

        if time_reasons:
            reasons.extend(time_reasons)
            continue

        check_result = response["result"]

        if (
            type(check_result) is not str
            or check_result
            not in VERIFICATION_CHECK_RESULTS
        ):
            reasons.append(
                "VERIFICATION_RESPONSE_INVALID"
            )
            continue

        verified_refs.append(
            response["response_id"]
        )

        if check_result == FAIL:

            reasons.append(
                "VERIFICATION_CHECK_FAILED"
            )

        elif check_result == UNKNOWN:

            reasons.append(
                "VERIFICATION_CHECK_UNKNOWN"
            )

        elif check_result == NOT_APPLICABLE:

            if not exemption_is_established(
                response,
                profile,
            ):
                reasons.append(
                    "VERIFICATION_EXEMPTION_UNSUPPORTED"
                )

        elif check_result == PASS:

            applicable_pass_count += 1

    if applicable_pass_count == 0:
        reasons.append(
            "NO_APPLICABLE_VERIFICATION_CHECKS"
        )

    claimed_refs = evidence["verification_checks"]

    if (
        not is_identifier_list(claimed_refs)
        or set(claimed_refs) != seen_response_ids
    ):
        reasons.append(
            "VERIFICATION_REFERENCE_MISMATCH"
        )

    return (
        verified_refs,
        unique_codes(reasons),
    )


# ============================================================
# 20. ADMISSION RESULT
#
# Quarantined evidence never contributes signed support.
# ============================================================

def build_admission_result(
    *,
    evidence_ref: dict | None,
    context_id: str | None,
    purpose_id: str | None,
    reasons: list[str],
    sign: str | None = None,
    origin_ids: list[str] | None = None,
    check_references: list[str] | None = None,
    all_prerequisites_evaluated: bool = False,
) -> dict[str, object]:

    blockers = unique_codes(reasons)

    admitted = (
        all_prerequisites_evaluated is True
        and not blockers
        and evidence_ref is not None
        and context_id is not None
        and purpose_id is not None
        and sign in PROPOSITION_SIGNS
        and bool(origin_ids)
        and bool(check_references)
    )

    if admitted:

        processing_state = ADMITTED
        verification_status = VERIFIED

    else:

        processing_state = (
            EXPIRED
            if blockers == ["EVIDENCE_EXPIRED"]
            else QUARANTINED
        )

        verification_status = (
            INSUFFICIENT_EVIDENCE
            if check_references
            else NOT_VERIFIED
        )

    return {
        "module_id": MODULE_ID,
        "module_version": MODULE_VERSION,
        "contract_status": CONTRACT_STATUS,

        "evidence_ref": (
            evidence_ref.copy()
            if evidence_ref is not None
            else None
        ),

        "context_id": context_id,
        "purpose_id": purpose_id,

        "verification_status": verification_status,
        "processing_state": processing_state,

        "eligible_support_sign": (
            sign if admitted else None
        ),

        "origin_ids": (
            list(origin_ids)
            if admitted
            else []
        ),

        "blocking_reason_codes": blockers,

        "check_references": list(
            check_references or []
        ),

        "limitations": list(
            STANDARD_LIMITATIONS
        ),

        "admission_established_within_fixture": admitted,

        "all_prerequisites_evaluated": (
            all_prerequisites_evaluated
        ),

        "proposition_truth_established": False,

        "knowledge_sufficiency_established": False,

        "source_authenticity_established": False,

        "independent_corroboration_established": False,

        **build_restricted_boundary(),
    }


# ============================================================
# 21. MAIN ADMISSION PIPELINE
# ============================================================

def evaluate_admission(
    evidence: object,
    context: object,
    source_manifest: object,
    verification_profile: object,
    verification_responses: object,
    *,
    evidence_records: object,
    trusted_configuration: object,
    material_integrity_status: object = "UNKNOWN",
) -> dict[str, object]:
    """
    Evaluate one direct synthetic observation.

    Trusted configuration, verification responses,
    source manifests and evidence snapshots must be
    obtained through separately governed authorities.

    The default integrity observation is UNKNOWN.
    """

    reasons = []
    evidence_ref = None
    context_id = None
    purpose_id = None
    sign = None
    origin_ids = []
    check_refs = []

    def finish(
        complete: bool = False,
    ) -> dict[str, object]:

        return build_admission_result(
            evidence_ref=evidence_ref,
            context_id=context_id,
            purpose_id=purpose_id,
            reasons=reasons,
            sign=sign,
            origin_ids=origin_ids,
            check_references=check_refs,
            all_prerequisites_evaluated=complete,
        )

    # --------------------------------------------------------
    # Stage 1: Current context validation.
    # --------------------------------------------------------

    context_result = validate_context(
        context,
        trusted_configuration,
        material_integrity_status=(
            material_integrity_status
        ),
    )

    if context_result["current_context_valid"] is not True:

        reasons.append("ADMISSION_CONTEXT_INVALID")

        reasons.extend(
            context_result["blocking_reason_codes"]
        )

        return finish()

    current_context = context_result["context_ref"]

    context_id = current_context["context_id"]
    purpose_id = current_context["purpose_id"]

    # --------------------------------------------------------
    # Stage 2: Evidence identity and envelope.
    # --------------------------------------------------------

    try:
        evidence_key = validate_evidence_identity(
            evidence
        )

        evidence_ref = build_evidence_reference(
            evidence_key
        )

    except (TypeError, ValueError):

        reasons.append("ADMISSION_IDENTITY_INVALID")
        return finish()

    if not validate_envelope_fields(evidence):

        reasons.append("ADMISSION_ENVELOPE_INVALID")
        return finish()

    sign = evidence["sign"]

    reasons.extend(
        validate_evidence_values(evidence)
    )

    # --------------------------------------------------------
    # Stage 3: Snapshot and lineage.
    # --------------------------------------------------------

    snapshot_reasons = evaluate_snapshot_membership(
        evidence,
        evidence_records,
        current_context,
    )

    reasons.extend(snapshot_reasons)

    # --------------------------------------------------------
    # Stage 4: Explicit temporal eligibility.
    # --------------------------------------------------------

    reasons.extend(
        evaluate_temporal_eligibility(
            evidence,
            current_context,
        )
    )

    # --------------------------------------------------------
    # Stage 5: Independent verification profile.
    # --------------------------------------------------------

    profile_reasons = validate_verification_profile(
        verification_profile,
        evidence,
        current_context,
    )

    reasons.extend(profile_reasons)

    if profile_reasons:
        return finish()

    # --------------------------------------------------------
    # Stage 6: Proposition identity.
    # --------------------------------------------------------

    proposition, proposition_reasons = (
        resolve_proposition(
            evidence["proposition_id"],
            verification_profile["proposition_catalog"],
        )
    )

    reasons.extend(proposition_reasons)

    if proposition is None:
        return finish()

    # --------------------------------------------------------
    # Stage 7: Source scope, authority and provenance.
    # --------------------------------------------------------

    origin_ids, source_reasons = (
        evaluate_source_eligibility(
            evidence,
            current_context,
            proposition,
            source_manifest,
        )
    )

    reasons.extend(source_reasons)

    # An unresolved snapshot or source cannot provide
    # a reliable verification binding.

    if snapshot_reasons or source_reasons:
        return finish()

    # --------------------------------------------------------
    # Stage 8: Independently bound verification responses.
    # --------------------------------------------------------

    try:
        binding = build_verification_binding(
            evidence,
            current_context,
            source_manifest,
            verification_profile,
            evidence_records,
        )

    except (
        TypeError,
        ValueError,
        OverflowError,
        RecursionError,
    ):
        reasons.append(
            "VERIFICATION_BINDING_UNAVAILABLE"
        )

        return finish()

    check_refs, verification_reasons = (
        evaluate_verification_responses(
            evidence,
            current_context,
            verification_profile,
            verification_responses,
            binding,
        )
    )

    reasons.extend(verification_reasons)

    # --------------------------------------------------------
    # Stage 9: Fail-closed admission disposition.
    # --------------------------------------------------------

    return finish(complete=True)


# ============================================================
# 22. MODULE METADATA
# ============================================================

def get_admission_metadata() -> dict[str, object]:

    return {
        "module_id": MODULE_ID,
        "module_version": MODULE_VERSION,
        "architecture_id": ARCHITECTURE_ID,
        "readiness_profile": READINESS_PROFILE,
        "contract_status": CONTRACT_STATUS,

        "required_checks": list(
            DEFAULT_REQUIRED_CHECKS
        ),

        "proposition_required_fields": list(
            PROPOSITION_REQUIRED_FIELDS
        ),

        "admission_output_fields": list(
            ADMISSION_OUTPUT_FIELDS
        ),

        "reason_codes": list(
            ADMISSION_REASON_CODES
        ),

        "uses_system_clock": False,
        "requires_external_dependencies": False,
        "authority_authentication_established": False,
        "runtime_security_established": False,
        "research_approval_implied": False,

        **build_restricted_boundary(),
    }


# ============================================================
# END OF QHT EVIDENCE ADMISSION ENGINE
# ============================================================
