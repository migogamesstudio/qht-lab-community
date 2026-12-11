"""
QHT Lab - Audit Event and Integrity Engine.

Module: qht.audit.events
Version: 0.1.0
Architecture: QHT-AR-002
Component: QHT-AR002-C08
Readiness profile: QHT-MC005-RP002
Status: CANDIDATE_UNAPPROVED

Research basis:
    QHT-M-003 - Verification
    QHT-M-007 - Justice and Objectivity
    QHT-M-008 - Documentation and Accountability
    QHT-M-009 - Avoiding Doubtful Matters
    QHT-M-010 - Evaluation and Correction
    QHT-SR-004
    QHT-SR-005
    QHT-AR-002, Sections 31-35

Responsibilities:
    Construct synthetic audit events.
    Preserve independently assigned event identities.
    Canonicalize protected event fields.
    Calculate SHA-256 event digests.
    Detect duplicate and conflicting event identities.
    Validate historical event chains.
    Compare event history against independent checkpoints.
    Preserve historical accountability.

Restrictions:
    No persistent storage.
    No financial execution.
    No broker integration.
    No credential access.
    No automatic policy modification.
    No historical rewriting.
    No automatic commitment confirmation.

Trust boundary:
    Event metadata must originate from a governed caller.
    Checkpoints must originate from independently protected
    storage.

    Hash-chain consistency does not establish authenticity,
    durable persistence or evidence correctness.
"""

from datetime import datetime, timezone
from hashlib import sha256
from typing import Final
import json
import re


# ============================================================
# 01. MODULE IDENTITY
# ============================================================

MODULE_ID: Final[str] = "QHT-AUDIT-EVENTS"
MODULE_VERSION: Final[str] = "0.1.0"
ARCHITECTURE_ID: Final[str] = "QHT-AR-002"
READINESS_PROFILE: Final[str] = "QHT-MC005-RP002"
CONTRACT_STATUS: Final[str] = "CANDIDATE_UNAPPROVED"

SCHEMA_VERSION: Final[str] = "1.0.0"

CANONICALIZATION_VERSION: Final[str] = (
    "QHT-AUDIT-CANONICAL-0.1"
)

DIGEST_ALGORITHM: Final[str] = "SHA-256"

EVENT_DIGEST_DOMAIN: Final[bytes] = (
    b"QHT:AUDIT:EVENT:CANONICAL-0.1\x00"
)


# ============================================================
# 02. INHERITED SR004 AUDIT EVENT CONTRACT
# ============================================================

AUDIT_EVENT_REQUIRED_FIELDS: Final[tuple[str, ...]] = (
    "event_id",
    "stream_id",
    "sequence_number",
    "event_type",
    "schema_version",
    "evaluation_context_ref",
    "recorded_at",
    "evidence_refs",
    "policy_ref",
    "previous_event_digest",
    "event_payload",
    "event_digest",
    "synthetic_only",
)


# ============================================================
# 03. INHERITED CANONICAL REPRESENTATION CONTRACT
# ============================================================

CANONICAL_REPRESENTATION_FIELDS: Final[
    tuple[str, ...]
] = (
    "encoding",
    "schema_version",
    "canonicalization_version",
    "numeric_representation",
    "timestamp_representation",
    "object_key_order",
    "unicode_policy",
    "missing_value_policy",
    "duplicate_property_policy",
)


# ============================================================
# 04. INHERITED TRUSTED CHECKPOINT CONTRACT
# ============================================================

CHECKPOINT_REQUIRED_FIELDS: Final[tuple[str, ...]] = (
    "checkpoint_id",
    "stream_id",
    "anchored_sequence",
    "stream_head_digest",
    "canonicalization_version",
    "digest_algorithm",
    "record_count",
    "created_at",
    "verification_authority_ref",
    "protected_storage_ref",
)


# ============================================================
# 05. CANDIDATE LOCAL EVENT CONTRACTS
#
# The audit payload deliberately excludes arbitrary text,
# raw source content, credentials and executable data.
#
# Detailed reasoning records are referenced by digest.
# Their storage is a separate responsibility.
# ============================================================

EVENT_TYPES: Final[tuple[str, ...]] = (
    "EVALUATION_STARTED",
    "EVIDENCE_EVALUATED",
    "KNOWLEDGE_EVALUATED",
    "GATES_EVALUATED",
    "ROUTE_EVALUATED",
    "INVALIDATION_RECORDED",
    "CONTAINMENT_RECORDED",
    "RESULT_PREPARED",
    "FAILURE_RECORDED",
    "CORRECTION_PROPOSED",
    "CORRECTION_RECORDED",
    "REGRESSION_EVALUATED",
)

EVENT_CONTEXT_FIELDS: Final[tuple[str, ...]] = (
    "event_id",
    "stream_id",
    "sequence_number",
    "event_type",
    "evaluation_context_ref",
    "recorded_at",
    "evidence_refs",
    "policy_ref",
    "previous_event_digest",
)

CONTEXT_REFERENCE_FIELDS: Final[tuple[str, ...]] = (
    "context_id",
    "context_digest",
)

POLICY_REFERENCE_FIELDS: Final[tuple[str, ...]] = (
    "synthetic_policy_id",
    "synthetic_policy_version",
)

EVIDENCE_REFERENCE_FIELDS: Final[tuple[str, ...]] = (
    "evidence_id",
    "revision",
)

EVENT_PAYLOAD_FIELDS: Final[tuple[str, ...]] = (
    "result_ref",
    "related_event_ids",
    "reason_codes",
)

CORRECTION_EVENT_TYPES: Final[tuple[str, ...]] = (
    "CORRECTION_PROPOSED",
    "CORRECTION_RECORDED",
)


# ============================================================
# 06. PROVISIONAL PROCESSING LIMITS
# ============================================================

MAXIMUM_IDENTIFIER_LENGTH: Final[int] = 128
MAXIMUM_REASON_CODE_LENGTH: Final[int] = 128
MAXIMUM_EVENT_BYTES: Final[int] = 16_384
MAXIMUM_HISTORY_EVENTS: Final[int] = 4096
MAXIMUM_CHECKPOINTS: Final[int] = 256
MAXIMUM_REFERENCES: Final[int] = 128

MAXIMUM_INTEGER: Final[int] = 2**53 - 1

IDENTIFIER_PATTERN: Final[str] = (
    r"[A-Za-z0-9][A-Za-z0-9_.-]*"
)

DIGEST_PATTERN: Final[str] = (
    r"[0-9a-f]{64}"
)

REASON_CODE_PATTERN: Final[str] = (
    r"[A-Z][A-Z0-9_]*"
)

TIMESTAMP_PATTERN: Final[str] = (
    r"\d{4}-\d{2}-\d{2}T"
    r"\d{2}:\d{2}:\d{2}\.\d{6}Z"
)


# ============================================================
# 07. DIAGNOSTIC VOCABULARY
# ============================================================

AUDIT_REASON_CODES: Final[tuple[str, ...]] = (
    "AUDIT_EVENT_INVALID",
    "AUDIT_EVENT_TOO_LARGE",
    "AUDIT_EVENT_DIGEST_MISMATCH",
    "AUDIT_EVENT_IDENTITY_CONFLICT",
    "AUDIT_EVENT_DUPLICATE",
    "AUDIT_EVENT_ALREADY_RECORDED",
    "AUDIT_STREAM_MISMATCH",
    "AUDIT_SEQUENCE_MISMATCH",
    "AUDIT_PREVIOUS_DIGEST_MISMATCH",
    "AUDIT_TIMESTAMP_INVALID",
    "AUDIT_TIMESTAMP_REGRESSION",
    "AUDIT_HISTORY_INVALID",
    "AUDIT_HISTORY_EMPTY",
    "AUDIT_HISTORY_LIMIT_EXCEEDED",
    "AUDIT_RELATED_EVENT_UNRESOLVED",
    "AUDIT_CORRECTION_REFERENCE_MISSING",
    "AUDIT_CHECKPOINT_INVALID",
    "AUDIT_CHECKPOINT_DUPLICATE",
    "AUDIT_CHECKPOINT_MISMATCH",
    "AUDIT_CHECKPOINT_ROLLBACK",
    "AUDIT_CHECKPOINT_UNAVAILABLE",
    "AUDIT_CHECKPOINT_LATEST_UNESTABLISHED",
    "AUDIT_CHECKPOINT_ORDER_INVALID",
    "AUDIT_CANONICALIZATION_INVALID",
    "AUDIT_DUPLICATE_JSON_PROPERTY",
    "AUDIT_UNSUPPORTED_NUMBER",
    "MATERIAL_INTEGRITY_UNESTABLISHED",
)

STANDARD_LIMITATIONS: Final[tuple[str, ...]] = (
    "Restricted synthetic audit evaluation only.",
    "Canonical representation remains a candidate design.",
    "RFC 8785 conformance is not claimed.",
    "Unkeyed digests do not authenticate event writers.",
    "Checkpoint authenticity must be established externally.",
    "No durable storage or crash recovery is established.",
    "Event metadata must originate from a governed caller.",
    "Identifiers are not proven free of sensitive content.",
    "Detailed result records require separate storage.",
    "Processing limits are not hard operating-system limits.",
    "Audit records do not establish evidence correctness.",
    "No operational or financial authority is granted.",
)


# ============================================================
# 08. COMMON VALIDATION HELPERS
# ============================================================

def has_exact_fields(
    value: object,
    fields: tuple[str, ...],
) -> bool:

    return (
        type(value) is dict
        and set(value) == set(fields)
    )


def valid_identifier(value: object) -> bool:

    return (
        type(value) is str
        and 0 < len(value) <= MAXIMUM_IDENTIFIER_LENGTH
        and re.fullmatch(
            IDENTIFIER_PATTERN,
            value,
        ) is not None
    )


def valid_digest(value: object) -> bool:

    return (
        type(value) is str
        and re.fullmatch(
            DIGEST_PATTERN,
            value,
        ) is not None
    )


def valid_positive_integer(value: object) -> bool:

    return (
        type(value) is int
        and 1 <= value <= MAXIMUM_INTEGER
    )


def valid_reference_collection(value: object) -> bool:

    return (
        type(value) is list
        and len(value) <= MAXIMUM_REFERENCES
    )


def valid_reason_code(value: object) -> bool:

    return (
        type(value) is str
        and 0 < len(value) <= MAXIMUM_REASON_CODE_LENGTH
        and re.fullmatch(
            REASON_CODE_PATTERN,
            value,
        ) is not None
    )


def unique_codes(codes: list[str]) -> list[str]:

    return sorted(set(codes))


def build_safe_boundary() -> dict:

    return {
        "synthetic_only": True,
        "execution_authorized": False,
        "financial_execution_authorized": False,
        "research_approval_implied": False,
        "authority_authentication_established": False,
        "runtime_security_established": False,
        "durable_persistence_established": False,
    }


# ============================================================
# 09. EXPLICIT UTC TIMESTAMP
#
# Fixed representation:
# YYYY-MM-DDTHH:MM:SS.ffffffZ
#
# No hidden host-clock access.
# ============================================================

def parse_audit_timestamp(value: object) -> datetime:

    if (
        type(value) is not str
        or re.fullmatch(
            TIMESTAMP_PATTERN,
            value,
            flags=re.ASCII,
        ) is None
    ):
        raise ValueError("AUDIT_TIMESTAMP_INVALID")

    try:

        return datetime.strptime(
            value,
            "%Y-%m-%dT%H:%M:%S.%fZ",
        ).replace(tzinfo=timezone.utc)

    except ValueError:

        raise ValueError(
            "AUDIT_TIMESTAMP_INVALID"
        ) from None


# ============================================================
# 10. REFERENCE VALIDATION
# ============================================================

def valid_context_reference(reference: object) -> bool:

    return (
        has_exact_fields(
            reference,
            CONTEXT_REFERENCE_FIELDS,
        )

        and valid_identifier(
            reference["context_id"]
        )

        and valid_digest(
            reference["context_digest"]
        )
    )


def valid_policy_reference(reference: object) -> bool:

    return (
        has_exact_fields(
            reference,
            POLICY_REFERENCE_FIELDS,
        )

        and valid_identifier(
            reference["synthetic_policy_id"]
        )

        and valid_identifier(
            reference["synthetic_policy_version"]
        )
    )


def valid_evidence_reference(reference: object) -> bool:

    return (
        has_exact_fields(
            reference,
            EVIDENCE_REFERENCE_FIELDS,
        )

        and valid_identifier(
            reference["evidence_id"]
        )

        and valid_positive_integer(
            reference["revision"]
        )
    )


def validate_evidence_references(
    references: object,
) -> bool:

    if not valid_reference_collection(references):
        return False

    if not all(
        valid_evidence_reference(reference)
        for reference in references
    ):
        return False

    identities = [
        (
            reference["evidence_id"],
            reference["revision"],
        )
        for reference in references
    ]

    return len(identities) == len(set(identities))


# ============================================================
# 11. RESTRICTED AUDIT PAYLOAD
#
# No arbitrary messages or raw evidence content.
#
# A digest reference does not prove that its target
# is available, authentic or durably stored.
# ============================================================

def validate_event_payload(payload: object) -> bool:

    if not has_exact_fields(
        payload,
        EVENT_PAYLOAD_FIELDS,
    ):
        return False

    result_ref = payload["result_ref"]

    if result_ref is not None and not valid_digest(
        result_ref
    ):
        return False

    related = payload["related_event_ids"]
    reasons = payload["reason_codes"]

    if not valid_reference_collection(related):
        return False

    if not valid_reference_collection(reasons):
        return False

    if not all(
        valid_identifier(value)
        for value in related
    ):
        return False

    if not all(
        valid_reason_code(code)
        for code in reasons
    ):
        return False

    if len(related) != len(set(related)):
        return False

    if len(reasons) != len(set(reasons)):
        return False

    return True


# ============================================================
# 12. AUDIT EVENT BODY VALIDATION
# ============================================================

def validate_event_body(event: object) -> list[str]:

    expected_fields = tuple(
        field
        for field in AUDIT_EVENT_REQUIRED_FIELDS
        if field != "event_digest"
    )

    if not has_exact_fields(
        event,
        expected_fields,
    ):
        return ["AUDIT_EVENT_INVALID"]

    reasons = []

    if event["synthetic_only"] is not True:
        reasons.append("AUDIT_EVENT_INVALID")

    if event["schema_version"] != SCHEMA_VERSION:
        reasons.append("AUDIT_EVENT_INVALID")

    for field in ("event_id", "stream_id"):

        if not valid_identifier(event[field]):
            reasons.append("AUDIT_EVENT_INVALID")

    if event["event_type"] not in EVENT_TYPES:
        reasons.append("AUDIT_EVENT_INVALID")

    sequence = event["sequence_number"]

    if not valid_positive_integer(sequence):
        reasons.append("AUDIT_SEQUENCE_MISMATCH")

    previous = event["previous_event_digest"]

    if sequence == 1:

        if previous is not None:
            reasons.append(
                "AUDIT_PREVIOUS_DIGEST_MISMATCH"
            )

    elif not valid_digest(previous):

        reasons.append(
            "AUDIT_PREVIOUS_DIGEST_MISMATCH"
        )

    try:

        parse_audit_timestamp(event["recorded_at"])

    except ValueError:

        reasons.append("AUDIT_TIMESTAMP_INVALID")

    if not valid_context_reference(
        event["evaluation_context_ref"]
    ):
        reasons.append("AUDIT_EVENT_INVALID")

    if not valid_policy_reference(
        event["policy_ref"]
    ):
        reasons.append("AUDIT_EVENT_INVALID")

    if not validate_evidence_references(
        event["evidence_refs"]
    ):
        reasons.append("AUDIT_EVENT_INVALID")

    payload = event["event_payload"]

    if not validate_event_payload(payload):

        reasons.append("AUDIT_EVENT_INVALID")

    else:

        related = payload["related_event_ids"]

        if event["event_id"] in related:

            reasons.append(
                "AUDIT_RELATED_EVENT_UNRESOLVED"
            )

        if (
            event["event_type"]
            in CORRECTION_EVENT_TYPES

            and not related
        ):

            reasons.append(
                "AUDIT_CORRECTION_REFERENCE_MISSING"
            )

    return unique_codes(reasons)


# ============================================================
# 13. CANONICAL REPRESENTATION PROFILE
#
# This is a restricted project representation,
# not a general-purpose JSON canonicalization standard.
# ============================================================

def get_canonical_representation() -> dict:

    return {
        "encoding": "UTF-8",
        "schema_version": SCHEMA_VERSION,

        "canonicalization_version": (
            CANONICALIZATION_VERSION
        ),

        "numeric_representation": (
            "VALIDATED_POSITIVE_INTEGERS_ONLY"
        ),

        "timestamp_representation": (
            "YYYY-MM-DDTHH:MM:SS.ffffffZ"
        ),

        "object_key_order": (
            "LEXICOGRAPHIC_ASCENDING"
        ),

        "unicode_policy": (
            "RESTRICTED_ASCII_VALUES_NO_NORMALIZATION"
        ),

        "missing_value_policy": (
            "MISSING_REQUIRED_FIELDS_REJECTED"
        ),

        "duplicate_property_policy": (
            "REJECT"
        ),
    }


# ============================================================
# 14. CANONICALIZE PROTECTED EVENT FIELDS
#
# The event digest is excluded from its own hash input.
# All other fields remain protected.
# ============================================================

def canonicalize_event(event: object) -> bytes:

    if type(event) is not dict:

        raise ValueError(
            "AUDIT_CANONICALIZATION_INVALID"
        )

    body = {
        key: value
        for key, value in event.items()
        if key != "event_digest"
    }

    reasons = validate_event_body(body)

    if reasons:

        raise ValueError(reasons[0])

    try:

        encoded = json.dumps(
            body,
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
            allow_nan=False,
        ).encode(
            "utf-8",
            errors="strict",
        )

    except (
        TypeError,
        ValueError,
        UnicodeError,
        RecursionError,
    ):

        raise ValueError(
            "AUDIT_CANONICALIZATION_INVALID"
        ) from None

    if len(encoded) > MAXIMUM_EVENT_BYTES:

        raise ValueError(
            "AUDIT_EVENT_TOO_LARGE"
        )

    return encoded


# ============================================================
# 15. DOMAIN-SEPARATED EVENT DIGEST
# ============================================================

def calculate_event_digest(
    canonical_event: bytes,
) -> str:

    if type(canonical_event) is not bytes:

        raise TypeError(
            "Canonical event must be bytes."
        )

    if (
        not canonical_event
        or len(canonical_event) > MAXIMUM_EVENT_BYTES
    ):

        raise ValueError(
            "AUDIT_EVENT_TOO_LARGE"
        )

    return sha256(
        EVENT_DIGEST_DOMAIN + canonical_event
    ).hexdigest()


# ============================================================
# 16. AUDIT EVENT CONSTRUCTION
#
# Metadata is supplied by a governed caller.
# Payload cannot override authoritative event fields.
#
# Event construction is not identity registration
# or successful persistence.
# ============================================================

def construct_audit_event(
    event_context: object,
    payload: object,
) -> dict:

    if not has_exact_fields(
        event_context,
        EVENT_CONTEXT_FIELDS,
    ):

        raise ValueError(
            "AUDIT_EVENT_INVALID"
        )

    body = {
        **event_context,
        "schema_version": SCHEMA_VERSION,
        "event_payload": payload,
        "synthetic_only": True,
    }

    canonical = canonicalize_event(body)

    # Reconstruct from canonical JSON to avoid returning
    # references to mutable caller-owned dictionaries.

    event = json.loads(canonical)

    event["event_digest"] = calculate_event_digest(
        canonical
    )

    return event


# ============================================================
# 17. COMPLETE EVENT VERIFICATION
# ============================================================

def verify_audit_event(event: object) -> dict:

    reasons = []

    if not has_exact_fields(
        event,
        AUDIT_EVENT_REQUIRED_FIELDS,
    ):

        reasons.append("AUDIT_EVENT_INVALID")

    else:

        try:

            if not valid_digest(event["event_digest"]):

                reasons.append(
                    "AUDIT_EVENT_DIGEST_MISMATCH"
                )

            canonical = canonicalize_event(event)

            expected = calculate_event_digest(
                canonical
            )

            if event["event_digest"] != expected:

                reasons.append(
                    "AUDIT_EVENT_DIGEST_MISMATCH"
                )

        except (
            TypeError,
            ValueError,
            OverflowError,
            RecursionError,
        ) as error:

            code = str(error)

            reasons.append(
                code
                if code in AUDIT_REASON_CODES
                else "AUDIT_EVENT_INVALID"
            )

    return {
        "event_valid": not reasons,

        "event_digest_verified": not reasons,

        "blocking_reason_codes": unique_codes(
            reasons
        ),

        "identity_uniqueness_established": False,
        "event_persisted": False,

        **build_safe_boundary(),
    }


# ============================================================
# 18. STRICT JSON INPUT PARSING
#
# Duplicate keys must be rejected before dictionaries
# can silently overwrite them.
# ============================================================

def reject_duplicate_properties(
    pairs: list[tuple],
) -> dict:

    result = {}

    for key, value in pairs:

        if key in result:

            raise ValueError(
                "AUDIT_DUPLICATE_JSON_PROPERTY"
            )

        result[key] = value

    return result


def reject_unsupported_number(value: str):

    raise ValueError(
        "AUDIT_UNSUPPORTED_NUMBER"
    )


def parse_integer(value: str) -> int:

    if len(value) > 16:

        raise ValueError(
            "AUDIT_UNSUPPORTED_NUMBER"
        )

    parsed = int(value)

    if not valid_positive_integer(parsed):

        raise ValueError(
            "AUDIT_UNSUPPORTED_NUMBER"
        )

    return parsed


def parse_audit_event(raw: object) -> dict:

    if type(raw) is not bytes:

        raise ValueError("AUDIT_EVENT_INVALID")

    if len(raw) > MAXIMUM_EVENT_BYTES:

        raise ValueError(
            "AUDIT_EVENT_TOO_LARGE"
        )

    try:

        event = json.loads(
            raw.decode(
                "utf-8",
                errors="strict",
            ),

            object_pairs_hook=(
                reject_duplicate_properties
            ),

            parse_float=(
                reject_unsupported_number
            ),

            parse_constant=(
                reject_unsupported_number
            ),

            parse_int=parse_integer,
        )

    except (
        UnicodeError,
        json.JSONDecodeError,
        RecursionError,
    ):

        raise ValueError(
            "AUDIT_EVENT_INVALID"
        ) from None

    verification = verify_audit_event(event)

    if verification["event_valid"] is not True:

        raise ValueError(
            verification[
                "blocking_reason_codes"
            ][0]
        )

    return event


# ============================================================
# 19. VERIFY HISTORICAL HASH CHAIN
#
# The restricted candidate expects a complete stream
# starting at sequence 1.
#
# No compaction or partial-history restoration.
# ============================================================

def verify_history(
    history: object,
    *,
    expected_stream_id: object,
) -> dict:

    reasons = []
    duplicate_ids = set()
    conflicting_ids = set()

    seen_events = {}

    previous_digest = None
    previous_time = None

    verified_count = 0

    def finish() -> dict:

        valid = not reasons

        return {
            "history_valid": valid,

            "chain_integrity_established": (
                valid and verified_count > 0
            ),

            "stream_id": (
                expected_stream_id
                if valid_identifier(expected_stream_id)
                else None
            ),

            "verified_event_count": (
                verified_count
            ),

            "stream_head_digest": (
                previous_digest if valid else None
            ),

            "duplicate_event_ids": sorted(
                duplicate_ids
            ),

            "conflicting_event_ids": sorted(
                conflicting_ids
            ),

            "authenticated_history_established": False,

            "blocking_reason_codes": unique_codes(
                reasons
            ),

            **build_safe_boundary(),
        }

    if not valid_identifier(expected_stream_id):

        reasons.append("AUDIT_STREAM_MISMATCH")
        return finish()

    if type(history) is not list:

        reasons.append("AUDIT_HISTORY_INVALID")
        return finish()

    if len(history) > MAXIMUM_HISTORY_EVENTS:

        reasons.append(
            "AUDIT_HISTORY_LIMIT_EXCEEDED"
        )

        return finish()

    for position, event in enumerate(
        history,
        start=1,
    ):

        verification = verify_audit_event(event)

        if verification["event_valid"] is not True:

            reasons.extend(
                verification[
                    "blocking_reason_codes"
                ]
            )

            reasons.append("AUDIT_HISTORY_INVALID")

            # Do not continue a broken verified prefix.

            break

        event_id = event["event_id"]
        digest = event["event_digest"]

        if event_id in seen_events:

            duplicate_ids.add(event_id)

            reasons.append(
                "AUDIT_EVENT_DUPLICATE"
            )

            if seen_events[event_id] != digest:

                conflicting_ids.add(event_id)

                reasons.append(
                    "AUDIT_EVENT_IDENTITY_CONFLICT"
                )

        if event["stream_id"] != expected_stream_id:

            reasons.append(
                "AUDIT_STREAM_MISMATCH"
            )

        if event["sequence_number"] != position:

            reasons.append(
                "AUDIT_SEQUENCE_MISMATCH"
            )

        if (
            event["previous_event_digest"]
            != previous_digest
        ):

            reasons.append(
                "AUDIT_PREVIOUS_DIGEST_MISMATCH"
            )

        current_time = parse_audit_timestamp(
            event["recorded_at"]
        )

        if (
            previous_time is not None
            and current_time < previous_time
        ):

            reasons.append(
                "AUDIT_TIMESTAMP_REGRESSION"
            )

        related_ids = event[
            "event_payload"
        ]["related_event_ids"]

        if any(
            reference not in seen_events
            for reference in related_ids
        ):

            reasons.append(
                "AUDIT_RELATED_EVENT_UNRESOLVED"
            )

        if reasons:

            break

        seen_events[event_id] = digest

        previous_digest = digest
        previous_time = current_time

        verified_count += 1

    return finish()


# ============================================================
# 20. VERIFY EVENT IDENTITY BEFORE CANDIDATE APPEND
#
# Duplicate identical events are not new events.
# Same identity with different content is a conflict.
#
# This function does not append or persist anything.
# ============================================================

def verify_event_identity(
    event: object,
    history: object,
) -> dict:

    def result(
        status: str,
        reasons: list[str],
        append_eligible: bool = False,
    ) -> dict:

        return {
            "identity_status": status,

            "candidate_append_eligible": (
                append_eligible
            ),

            "blocking_reason_codes": unique_codes(
                reasons
            ),

            "identity_reserved": False,

            "event_persisted": False,

            "atomic_append_established": False,

            **build_safe_boundary(),
        }

    verification = verify_audit_event(event)

    if verification["event_valid"] is not True:

        return result(
            "INVALID_EVENT",

            verification[
                "blocking_reason_codes"
            ],
        )

    checked = verify_history(
        history,

        expected_stream_id=(
            event["stream_id"]
        ),
    )

    if checked["history_valid"] is not True:

        return result(
            "INVALID_HISTORY",

            checked[
                "blocking_reason_codes"
            ],
        )

    for previous in history:

        if (
            previous["event_id"]
            != event["event_id"]
        ):

            continue

        if (
            previous["event_digest"]
            == event["event_digest"]
        ):

            return result(
                "DUPLICATE_IDENTICAL",

                ["AUDIT_EVENT_ALREADY_RECORDED"],
            )

        return result(
            "IDENTITY_CONFLICT",

            ["AUDIT_EVENT_IDENTITY_CONFLICT"],
        )

    if len(history) >= MAXIMUM_HISTORY_EVENTS:

        return result(
            "HISTORY_LIMIT_EXCEEDED",

            ["AUDIT_HISTORY_LIMIT_EXCEEDED"],
        )

    # Verify the candidate extension without mutating
    # the caller's history.

    candidate_history = [
        *history,
        event,
    ]

    checked = verify_history(
        candidate_history,

        expected_stream_id=(
            event["stream_id"]
        ),
    )

    if checked["history_valid"] is not True:

        return result(
            "INVALID_EXTENSION",

            checked[
                "blocking_reason_codes"
            ],
        )

    return result(
        "NEW_VALID_CANDIDATE",

        [],

        append_eligible=True,
    )


# ============================================================
# 21. TRUSTED CHECKPOINT STRUCTURE
#
# Structure validation is not authority authentication.
# ============================================================

def validate_checkpoint(
    checkpoint: object,
) -> list[str]:

    if not has_exact_fields(
        checkpoint,
        CHECKPOINT_REQUIRED_FIELDS,
    ):

        return ["AUDIT_CHECKPOINT_INVALID"]

    identifiers = (
        "checkpoint_id",
        "stream_id",
        "verification_authority_ref",
        "protected_storage_ref",
    )

    if not all(
        valid_identifier(checkpoint[field])
        for field in identifiers
    ):

        return ["AUDIT_CHECKPOINT_INVALID"]

    sequence = checkpoint["anchored_sequence"]
    count = checkpoint["record_count"]

    if (
        not valid_positive_integer(sequence)
        or not valid_positive_integer(count)
        or sequence != count
    ):

        return ["AUDIT_CHECKPOINT_INVALID"]

    if not valid_digest(
        checkpoint["stream_head_digest"]
    ):

        return ["AUDIT_CHECKPOINT_INVALID"]

    if (
        checkpoint["canonicalization_version"]
        != CANONICALIZATION_VERSION

        or checkpoint["digest_algorithm"]
        != DIGEST_ALGORITHM
    ):

        return ["AUDIT_CHECKPOINT_INVALID"]

    try:

        parse_audit_timestamp(
            checkpoint["created_at"]
        )

    except ValueError:

        return ["AUDIT_CHECKPOINT_INVALID"]

    return []


# ============================================================
# 22. INDEPENDENT CHECKPOINT COMPARISON
#
# Preconditions:
#   Checkpoint records originate from a separate,
#   protected authority.
#
# This module compares records but cannot independently
# establish that those preconditions are satisfied.
# ============================================================

def verify_checkpoint_history(
    history: object,
    checkpoints: object,
    *,
    expected_stream_id: object,
    expected_latest_checkpoint_id: object,
) -> dict:

    reasons = []

    matched_checkpoint_ids = []

    anchored_sequence = 0

    history_result = verify_history(
        history,

        expected_stream_id=(
            expected_stream_id
        ),
    )

    def finish() -> dict:

        matched = (
            bool(matched_checkpoint_ids)
            and not reasons
        )

        return {
            "history_valid": (
                history_result["history_valid"]
            ),

            "chain_integrity_established": (
                history_result[
                    "chain_integrity_established"
                ]
            ),

            "independent_checkpoint_match": matched,

            "matched_checkpoint_ids": list(
                matched_checkpoint_ids
            ),

            "anchored_sequence": (
                anchored_sequence if matched else 0
            ),

            "verified_event_count": (
                history_result[
                    "verified_event_count"
                ]
            ),

            "checkpoint_covers_complete_history": (
                matched
                and anchored_sequence == len(history)
            ),

            "authenticated_history_established": False,

            "checkpoint_authority_authenticated": False,

            "rollback_detected_against_supplied_anchor": (
                "AUDIT_CHECKPOINT_ROLLBACK"
                in reasons
            ),

            "containment_required_within_candidate": (
                not matched
            ),

            "blocking_reason_codes": unique_codes(
                reasons
            ),

            **build_safe_boundary(),
        }

    if history_result["history_valid"] is not True:

        reasons.extend(
            history_result[
                "blocking_reason_codes"
            ]
        )

        reasons.append(
            "MATERIAL_INTEGRITY_UNESTABLISHED"
        )

        return finish()

    if (
        type(checkpoints) is not list

        or len(checkpoints) > MAXIMUM_CHECKPOINTS
    ):

        reasons.append(
            "AUDIT_CHECKPOINT_INVALID"
        )

        return finish()

    if not checkpoints:

        reasons.extend((
            "AUDIT_CHECKPOINT_UNAVAILABLE",
            "MATERIAL_INTEGRITY_UNESTABLISHED",
        ))

        return finish()

    if not valid_identifier(
        expected_latest_checkpoint_id
    ):

        reasons.append(
            "AUDIT_CHECKPOINT_LATEST_UNESTABLISHED"
        )

        return finish()

    seen_ids = set()

    previous_sequence = 0
    previous_time = None

    latest_id = None

    for checkpoint in checkpoints:

        checkpoint_reasons = validate_checkpoint(
            checkpoint
        )

        if checkpoint_reasons:

            reasons.extend(checkpoint_reasons)
            continue

        checkpoint_id = checkpoint["checkpoint_id"]

        if checkpoint_id in seen_ids:

            reasons.append(
                "AUDIT_CHECKPOINT_DUPLICATE"
            )

            continue

        seen_ids.add(checkpoint_id)

        sequence = checkpoint[
            "anchored_sequence"
        ]

        created_at = parse_audit_timestamp(
            checkpoint["created_at"]
        )

        latest_id = checkpoint_id

        if (
            sequence <= previous_sequence

            or (
                previous_time is not None
                and created_at < previous_time
            )
        ):

            reasons.append(
                "AUDIT_CHECKPOINT_ORDER_INVALID"
            )

        previous_sequence = sequence
        previous_time = created_at

        if (
            checkpoint["stream_id"]
            != expected_stream_id
        ):

            reasons.append(
                "AUDIT_STREAM_MISMATCH"
            )

            continue

        if sequence > len(history):

            reasons.append(
                "AUDIT_CHECKPOINT_ROLLBACK"
            )

            continue

        anchored_event = history[sequence - 1]

        if (
            anchored_event["event_digest"]
            != checkpoint["stream_head_digest"]
        ):

            reasons.append(
                "AUDIT_CHECKPOINT_MISMATCH"
            )

            continue

        if created_at < parse_audit_timestamp(
            anchored_event["recorded_at"]
        ):

            reasons.append(
                "AUDIT_CHECKPOINT_INVALID"
            )

            continue

        matched_checkpoint_ids.append(
            checkpoint_id
        )

        anchored_sequence = sequence

    if latest_id != expected_latest_checkpoint_id:

        reasons.append(
            "AUDIT_CHECKPOINT_LATEST_UNESTABLISHED"
        )

    if reasons:

        reasons.append(
            "MATERIAL_INTEGRITY_UNESTABLISHED"
        )

    return finish()


# ============================================================
# 23. MODULE METADATA
# ============================================================

def get_audit_events_metadata() -> dict:

    return {
        "module_id": MODULE_ID,

        "module_version": MODULE_VERSION,

        "architecture_id": ARCHITECTURE_ID,

        "readiness_profile": READINESS_PROFILE,

        "contract_status": CONTRACT_STATUS,

        "schema_version": SCHEMA_VERSION,

        "canonicalization_version": (
            CANONICALIZATION_VERSION
        ),

        "digest_algorithm": DIGEST_ALGORITHM,

        "audit_event_required_fields": list(
            AUDIT_EVENT_REQUIRED_FIELDS
        ),

        "canonical_representation_fields": list(
            CANONICAL_REPRESENTATION_FIELDS
        ),

        "checkpoint_required_fields": list(
            CHECKPOINT_REQUIRED_FIELDS
        ),

        "event_types": list(EVENT_TYPES),

        "reason_codes": list(
            AUDIT_REASON_CODES
        ),

        "maximum_event_bytes": (
            MAXIMUM_EVENT_BYTES
        ),

        "maximum_history_events": (
            MAXIMUM_HISTORY_EVENTS
        ),

        "canonical_representation": (
            get_canonical_representation()
        ),

        "supports_domain_separated_digests": True,

        "supports_duplicate_identity_detection": True,

        "supports_identity_conflict_detection": True,

        "supports_checkpoint_comparison": True,

        "historical_rewriting_allowed": False,

        "automatic_persistence_allowed": False,

        "arbitrary_payload_content_allowed": False,

        "checkpoint_authentication_established": False,

        "atomic_append_established": False,

        "canonicalization_approved": False,

        "rfc8785_conformance_established": False,

        "hard_resource_enforcement_established": False,

        "requires_external_dependencies": False,

        "uses_system_clock": False,

        "limitations": list(
            STANDARD_LIMITATIONS
        ),

        **build_safe_boundary(),
    }


# ============================================================
# END OF QHT AUDIT EVENT AND INTEGRITY ENGINE
# ============================================================