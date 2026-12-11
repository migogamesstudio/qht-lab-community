
"""
QHT Lab - Evidence Identity Engine.

Module: qht.evidence.identity
Version: 0.1.0
Architecture: QHT-AR-002
Target profile: QHT-MC005-RP002
Status: CANDIDATE_UNAPPROVED

Research basis:
    QHT-M-003
    QHT-M-004
    QHT-M-008
    QHT-M-009
    QHT-SR-002
    QHT-SR-005

Methodological inspiration:
    Verification before judgment.
    Preservation of original evidence.
    Recognition of uncertainty.
    Prevention of unsupported conclusions.
    Historical accountability.

Responsibilities:
    Validate evidence identity.
    Detect identical and conflicting duplicates.
    Preserve revision lineage.
    Validate exact dependency references.
    Check source identity against supplied manifests.
    Distinguish source identity from upstream origins.

Preconditions:
    Input has passed bounded JSON parsing.
    Duplicate JSON properties have been rejected.
    Manifest authority is established externally.

This module does not establish evidence admission,
source authenticity, independent corroboration,
proposition truth or financial authorization.
"""

import json
import math
from collections import deque
from typing import Final

from ..core.contracts import build_restricted_boundary


# ============================================================
# 01. MODULE IDENTITY
# ============================================================

MODULE_ID: Final[str] = "QHT-EVIDENCE-IDENTITY"

MODULE_VERSION: Final[str] = "0.1.0"

ARCHITECTURE_ID: Final[str] = "QHT-AR-002"

READINESS_PROFILE: Final[str] = "QHT-MC005-RP002"

CONTRACT_STATUS: Final[str] = "CANDIDATE_UNAPPROVED"


# ============================================================
# 02. INHERITED EVIDENCE ENVELOPE
#
# Source: QHT-SR-002.
# ============================================================

EVIDENCE_REQUIRED_FIELDS: Final[tuple[str, ...]] = (
    "evidence_id",
    "revision",
    "proposition_id",
    "sign",
    "source_id",
    "source_version",
    "upstream_origin_ids",
    "raw_payload_reference",
    "schema_version",
    "normalization_version",
    "event_at",
    "available_at",
    "observed_at",
    "ingested_at",
    "verified_at",
    "valid_until",
    "parent_evidence_refs",
    "supersedes_ref",
    "verification_policy_id",
    "verification_policy_version",
    "verification_checks",
    "allowed_purposes",
    "limitations",
)


# ============================================================
# 03. INHERITED SOURCE MANIFEST CONTRACT
# ============================================================

SOURCE_MANIFEST_REQUIRED_FIELDS: Final[
    tuple[str, ...]
] = (
    "source_id",
    "source_version",
    "allowed_claim_scopes",
    "allowed_purposes",
    "origin_ids",
    "authority_basis",
    "limitations",
    "valid_from",
    "valid_until",
)


# ============================================================
# 04. LOCAL REFERENCE CONTRACT
#
# This representation is a candidate implementation choice.
# References identify exact evidence revisions.
# ============================================================

EVIDENCE_REFERENCE_FIELDS: Final[
    tuple[str, ...]
] = (
    "evidence_id",
    "revision",
)

EvidenceKey = tuple[str, int]

MAX_COMPARISON_DEPTH: Final[int] = 32


# ============================================================
# 05. CANDIDATE IDENTITY DIAGNOSTIC CODES
#
# These local codes require later diagnostic normalization.
# They do not replace inherited SR003 reason codes.
# ============================================================

IDENTITY_REASON_CODES: Final[tuple[str, ...]] = (
    "EVIDENCE_IDENTITY_INVALID",
    "EVIDENCE_ENVELOPE_INVALID",
    "EVIDENCE_CONTENT_UNCOMPARABLE",
    "IDENTICAL_EVIDENCE_DUPLICATE",
    "CONFLICTING_EVIDENCE_IDENTITY",
    "SUPERSESSION_REFERENCE_INVALID",
    "SUPERSESSION_REFERENCE_MISSING",
    "SUPERSESSION_LINEAGE_MISMATCH",
    "SUPERSESSION_REVISION_INVALID",
    "SUPERSESSION_FORK_UNRESOLVED",
    "PARENT_REFERENCE_INVALID",
    "PARENT_REFERENCE_MISSING",
    "DEPENDENCY_IDENTITY_UNRESOLVED",
    "DEPENDENCY_CYCLE_OR_BLOCKED_CHAIN",
    "SOURCE_REFERENCE_INVALID",
    "SOURCE_MANIFEST_INVALID",
    "SOURCE_REFERENCE_NOT_FOUND",
    "SOURCE_REFERENCE_AMBIGUOUS",
    "UPSTREAM_ORIGIN_UNKNOWN",
    "UPSTREAM_ORIGIN_MISMATCH",
)


# ============================================================
# 06. STRICT IDENTIFIER VALIDATION
# ============================================================

def is_valid_identifier(value: object) -> bool:
    """
    Validate an opaque textual identifier.

    Never silently trim, normalize or change its case.
    """

    return (
        type(value) is str
        and bool(value)
        and value == value.strip()
        and value.isprintable()
    )


def require_identifier(
    value: object,
    field_name: str,
) -> str:
    """Require a valid opaque identifier."""

    if not is_valid_identifier(value):
        raise ValueError(
            f"{field_name}: invalid identifier."
        )

    return value


def require_revision(value: object) -> int:
    """
    Require an exact positive integer revision.

    Boolean values are not integer revisions.
    """

    if type(value) is not int:
        raise TypeError(
            "Revision must be an exact integer."
        )

    if value <= 0:
        raise ValueError(
            "Revision must be positive."
        )

    return value


# ============================================================
# 07. EVIDENCE IDENTITY
# ============================================================

def validate_evidence_identity(
    evidence: object,
) -> EvidenceKey:
    """
    Return the exact evidence identity.

    Identity validation does not establish content truth.
    """

    if type(evidence) is not dict:
        raise TypeError(
            "Evidence must be an object."
        )

    return (
        require_identifier(
            evidence.get("evidence_id"),
            "evidence_id",
        ),
        require_revision(
            evidence.get("revision")
        ),
    )


def build_evidence_reference(
    key: EvidenceKey,
) -> dict[str, object]:
    """Construct a version-specific evidence reference."""

    if type(key) is not tuple or len(key) != 2:
        raise ValueError(
            "Invalid evidence identity key."
        )

    return {
        "evidence_id": require_identifier(
            key[0],
            "evidence_id",
        ),
        "revision": require_revision(
            key[1]
        ),
    }


def parse_evidence_reference(
    reference: object,
) -> EvidenceKey:
    """Read an exact evidence revision reference."""

    if type(reference) is not dict:
        raise TypeError(
            "Evidence reference must be an object."
        )

    if set(reference) != set(EVIDENCE_REFERENCE_FIELDS):
        raise ValueError(
            "Invalid evidence reference fields."
        )

    return validate_evidence_identity(reference)


# ============================================================
# 08. JSON VALUE VALIDATION
#
# Candidate comparison representation only.
#
# Not approved audit canonicalization.
# Not a cryptographic proof of content authenticity.
# ============================================================

def validate_comparison_value(
    value: object,
    depth: int = 0,
) -> None:
    """Reject unsupported or ambiguous Python values."""

    if depth > MAX_COMPARISON_DEPTH:
        raise ValueError(
            "Comparison depth limit exceeded."
        )

    value_type = type(value)

    if value is None:
        return

    if value_type in (bool, int, str):
        return

    if value_type is float:

        if not math.isfinite(value):
            raise ValueError(
                "Non-finite number is prohibited."
            )

        return

    if value_type is list:

        for item in value:
            validate_comparison_value(
                item,
                depth + 1,
            )

        return

    if value_type is dict:

        for key, item in value.items():

            if type(key) is not str:
                raise TypeError(
                    "JSON property names must be strings."
                )

            validate_comparison_value(
                item,
                depth + 1,
            )

        return

    raise TypeError(
        "Unsupported comparison value."
    )


def build_comparison_representation(
    evidence: object,
) -> str:
    """
    Create deterministic documentary content comparison.

    Dictionary property ordering is ignored.
    Array ordering is preserved.
    """

    validate_comparison_value(evidence)

    return json.dumps(
        evidence,
        sort_keys=True,
        ensure_ascii=True,
        allow_nan=False,
        separators=(",", ":"),
    )


# ============================================================
# 09. LOCAL DIAGNOSTIC CONSTRUCTION
# ============================================================

def build_identity_diagnostic(
    reason_code: str,
    *,
    record_index: int | None = None,
) -> dict[str, object]:
    """
    Construct an identity-stage observation.

    Raw evidence content is not copied into diagnostics.
    """

    if reason_code not in IDENTITY_REASON_CODES:
        raise ValueError(
            "Unsupported identity reason code."
        )

    return {
        "reason_code": reason_code,
        "affected_component": MODULE_ID,
        "record_index": record_index,
        "materiality": "UNKNOWN",
    }


# ============================================================
# 10. ENVELOPE FIELD INVENTORY
#
# Full field semantics belong to later validation stages.
# ============================================================

def validate_envelope_fields(
    evidence: dict,
) -> bool:
    """Check the exact candidate envelope field inventory."""

    return (
        type(evidence) is dict
        and set(evidence) == set(
            EVIDENCE_REQUIRED_FIELDS
        )
    )


# ============================================================
# 11. DUPLICATE AND CONFLICT DETECTION
# ============================================================

def detect_identity_conflicts(
    evidence_records: object,
) -> dict[str, object]:
    """
    Group evidence by exact identity and revision.

    Identical content is represented once for further
    processing, while original occurrence indices remain
    visible.

    Conflicting identities are never resolved by selecting
    the last record.
    """

    if type(evidence_records) is not list:
        raise TypeError(
            "Evidence inventory must be a JSON array."
        )

    groups: dict[EvidenceKey, list[dict]] = {}

    diagnostics = []

    invalid_indices = []

    for index, evidence in enumerate(evidence_records):

        try:

            key = validate_evidence_identity(
                evidence
            )

        except (TypeError, ValueError):

            invalid_indices.append(index)

            diagnostics.append(
                build_identity_diagnostic(
                    "EVIDENCE_IDENTITY_INVALID",
                    record_index=index,
                )
            )

            continue

        envelope_valid = validate_envelope_fields(
            evidence
        )

        if not envelope_valid:

            invalid_indices.append(index)

            diagnostics.append(
                build_identity_diagnostic(
                    "EVIDENCE_ENVELOPE_INVALID",
                    record_index=index,
                )
            )

        representation = None

        try:

            representation = (
                build_comparison_representation(
                    evidence
                )
            )

        except (
            TypeError,
            ValueError,
            OverflowError,
            RecursionError,
        ):

            invalid_indices.append(index)

            diagnostics.append(
                build_identity_diagnostic(
                    "EVIDENCE_CONTENT_UNCOMPARABLE",
                    record_index=index,
                )
            )

        groups.setdefault(key, []).append({
            "record_index": index,
            "representation": representation,
            "envelope_valid": envelope_valid,
        })

    unique_records = {}

    conflicting_groups = []

    identical_duplicate_groups = []

    unresolved_groups = []

    for key in sorted(groups):

        occurrences = groups[key]

        indices = [
            item["record_index"]
            for item in occurrences
        ]

        representations = {
            item["representation"]
            for item in occurrences
            if item["representation"] is not None
        }

        if len(representations) > 1:

            conflicting_groups.append({
                "evidence_ref": (
                    build_evidence_reference(key)
                ),
                "record_indices": indices,
            })

            diagnostics.append(
                build_identity_diagnostic(
                    "CONFLICTING_EVIDENCE_IDENTITY"
                )
            )

            continue

        if any(
            item["representation"] is None
            or not item["envelope_valid"]
            for item in occurrences
        ):

            unresolved_groups.append({
                "evidence_ref": (
                    build_evidence_reference(key)
                ),
                "record_indices": indices,
            })

            continue

        if len(occurrences) > 1:

            identical_duplicate_groups.append({
                "evidence_ref": (
                    build_evidence_reference(key)
                ),
                "record_indices": indices,
                "additional_support_allowed": False,
            })

            diagnostics.append(
                build_identity_diagnostic(
                    "IDENTICAL_EVIDENCE_DUPLICATE"
                )
            )

        unique_records[key] = indices[0]

    # This result concerns identity integrity only.
    # It does not establish overall context integrity.

    if conflicting_groups:

        identity_integrity_status = "FAILED"

    elif invalid_indices or unresolved_groups:

        identity_integrity_status = "UNKNOWN"

    else:

        identity_integrity_status = "ESTABLISHED"

    return {
        "received_record_count": len(evidence_records),

        "distinct_identity_count": len(groups),

        "identity_integrity_status": (
            identity_integrity_status
        ),

        "unique_record_indices": [
            {
                "evidence_ref": (
                    build_evidence_reference(key)
                ),
                "record_index": index,
            }
            for key, index in unique_records.items()
        ],

        "identical_duplicate_groups": (
            identical_duplicate_groups
        ),

        "conflicting_groups": conflicting_groups,

        "unresolved_groups": unresolved_groups,

        "invalid_record_indices": sorted(
            set(invalid_indices)
        ),

        "diagnostics": diagnostics,

        **build_restricted_boundary(),
    }


# ============================================================
# 12. REVISION AND DEPENDENCY LINEAGE
# ============================================================

def validate_revision_lineage(
    evidence_records: object,
) -> dict[str, object]:
    """
    Validate exact supersession and parent relationships.

    Candidate restrictions:
        Revision 1 has no supersession reference.
        Later revisions require an existing older revision.
        Supersession remains inside the same lineage.
        Unresolved branching blocks affected lineage.
        Dependency cycles are conservatively rejected.

    Historical evidence is not deleted.
    """

    identity_result = detect_identity_conflicts(
        evidence_records
    )

    diagnostics = list(
        identity_result["diagnostics"]
    )

    index_by_key = {
        parse_evidence_reference(
            item["evidence_ref"]
        ): item["record_index"]
        for item in identity_result[
            "unique_record_indices"
        ]
    }

    dependencies: dict[
        EvidenceKey,
        set[EvidenceKey]
    ] = {
        key: set()
        for key in index_by_key
    }

    successors: dict[
        EvidenceKey,
        set[EvidenceKey]
    ] = {}

    blocked: set[EvidenceKey] = set()

    def report(
        key: EvidenceKey,
        reason_code: str,
    ) -> None:

        blocked.add(key)

        diagnostics.append(
            build_identity_diagnostic(
                reason_code,
                record_index=index_by_key[key],
            )
        )

    for key in sorted(index_by_key):

        evidence = evidence_records[
            index_by_key[key]
        ]

        evidence_id, revision = key

        supersedes = evidence["supersedes_ref"]

        if supersedes is None:

            if revision != 1:

                report(
                    key,
                    "SUPERSESSION_REFERENCE_MISSING",
                )

        else:

            try:

                previous = parse_evidence_reference(
                    supersedes
                )

            except (TypeError, ValueError):

                report(
                    key,
                    "SUPERSESSION_REFERENCE_INVALID",
                )

            else:

                if previous[0] != evidence_id:

                    report(
                        key,
                        "SUPERSESSION_LINEAGE_MISMATCH",
                    )

                elif previous[1] >= revision:

                    report(
                        key,
                        "SUPERSESSION_REVISION_INVALID",
                    )

                elif previous not in index_by_key:

                    report(
                        key,
                        "SUPERSESSION_REFERENCE_MISSING",
                    )

                else:

                    dependencies[key].add(previous)

                    successors.setdefault(
                        previous,
                        set(),
                    ).add(key)

        # Preserve exact parent revision dependencies.

        parent_refs = evidence[
            "parent_evidence_refs"
        ]

        if type(parent_refs) is not list:

            report(
                key,
                "PARENT_REFERENCE_INVALID",
            )

            continue

        seen_parents = set()

        for parent_ref in parent_refs:

            try:

                parent = parse_evidence_reference(
                    parent_ref
                )

            except (TypeError, ValueError):

                report(
                    key,
                    "PARENT_REFERENCE_INVALID",
                )

                continue

            if parent in seen_parents:

                report(
                    key,
                    "PARENT_REFERENCE_INVALID",
                )

                continue

            seen_parents.add(parent)

            if parent not in index_by_key:

                report(
                    key,
                    "PARENT_REFERENCE_MISSING",
                )

                continue

            dependencies[key].add(parent)

    # A lineage may not silently choose between
    # competing superseding revisions.

    for previous, revisions in successors.items():

        if len(revisions) <= 1:
            continue

        report(
            previous,
            "SUPERSESSION_FORK_UNRESOLVED",
        )

        for key in sorted(revisions):

            report(
                key,
                "SUPERSESSION_FORK_UNRESOLVED",
            )

    # Construct reverse dependency relationships.

    dependents = {
        key: set()
        for key in index_by_key
    }

    pending_counts = {}

    for key, parents in dependencies.items():

        pending_counts[key] = len(parents)

        for parent in parents:

            dependents[parent].add(key)

    # Topological traversal identifies dependency cycles
    # without unrestricted recursive graph evaluation.

    queue = deque(
        key
        for key in sorted(index_by_key)
        if pending_counts[key] == 0
    )

    processed = set()

    while queue:

        key = queue.popleft()

        processed.add(key)

        for dependent in sorted(dependents[key]):

            pending_counts[dependent] -= 1

            if pending_counts[dependent] == 0:

                queue.append(dependent)

    unresolved_chain = (
        set(index_by_key) - processed
    )

    for key in sorted(unresolved_chain):

        report(
            key,
            "DEPENDENCY_CYCLE_OR_BLOCKED_CHAIN",
        )

    # Propagate unresolved identity conditions to all
    # dependent records.

    blocked_queue = deque(sorted(blocked))

    while blocked_queue:

        key = blocked_queue.popleft()

        for dependent in sorted(dependents[key]):

            if dependent in blocked:
                continue

            report(
                dependent,
                "DEPENDENCY_IDENTITY_UNRESOLVED",
            )

            blocked_queue.append(dependent)

    # Conservative first-prototype rule:
    # unresolved snapshot identity or lineage blocks
    # the entire identity handoff.

    identity_stage_ready = (
        identity_result[
            "identity_integrity_status"
        ] == "ESTABLISHED"
        and not blocked
    )

    candidates = []

    if identity_stage_ready:

        candidates = [
            {
                "evidence_ref": (
                    build_evidence_reference(key)
                ),
                "record_index": index_by_key[key],
            }
            for key in sorted(index_by_key)
        ]

    return {
        "identity_integrity_status": (
            identity_result[
                "identity_integrity_status"
            ]
        ),

        "lineage_valid": not blocked
        and identity_result[
            "identity_integrity_status"
        ] == "ESTABLISHED",

        "identity_stage_ready": identity_stage_ready,

        "blocked_evidence_refs": [
            build_evidence_reference(key)
            for key in sorted(blocked)
        ],

        "identity_candidates": candidates,

        "identity_report": identity_result,

        "dependency_inventory": [
            {
                "evidence_ref": (
                    build_evidence_reference(key)
                ),
                "dependency_refs": [
                    build_evidence_reference(parent)
                    for parent in sorted(
                        dependencies[key]
                    )
                ],
            }
            for key in sorted(dependencies)
        ],

        "diagnostics": diagnostics,

        "evidence_admission_established": False,

        "proposition_truth_established": False,

        **build_restricted_boundary(),
    }


# ============================================================
# 13. SOURCE IDENTITY
#
# A source identity is not an upstream origin identity.
# ============================================================

def validate_source_reference(
    evidence: object,
    source_manifest: object,
) -> dict[str, object]:
    """
    Match an evidence source against the supplied manifest.

    The manifest is assumed to originate from the
    designated configuration authority.

    This function does not authenticate that authority.
    """

    def result(
        matched: bool,
        reason_code: str | None,
    ) -> dict[str, object]:

        return {
            "source_reference_matched": matched,

            "reason_code": reason_code,

            "source_authenticity_established": False,

            "source_authority_established": False,

            **build_restricted_boundary(),
        }

    if type(evidence) is not dict:

        return result(
            False,
            "SOURCE_REFERENCE_INVALID",
        )

    source_id = evidence.get("source_id")

    source_version = evidence.get(
        "source_version"
    )

    if (
        not is_valid_identifier(source_id)
        or not is_valid_identifier(source_version)
    ):

        return result(
            False,
            "SOURCE_REFERENCE_INVALID",
        )

    if type(source_manifest) is not list:

        return result(
            False,
            "SOURCE_MANIFEST_INVALID",
        )

    seen_sources = set()

    matches = []

    for entry in source_manifest:

        if (
            type(entry) is not dict
            or set(entry) != set(
                SOURCE_MANIFEST_REQUIRED_FIELDS
            )
        ):

            return result(
                False,
                "SOURCE_MANIFEST_INVALID",
            )

        entry_id = entry["source_id"]

        entry_version = entry["source_version"]

        if (
            not is_valid_identifier(entry_id)
            or not is_valid_identifier(entry_version)
        ):

            return result(
                False,
                "SOURCE_MANIFEST_INVALID",
            )

        key = (entry_id, entry_version)

        if key in seen_sources:

            return result(
                False,
                "SOURCE_REFERENCE_AMBIGUOUS",
            )

        seen_sources.add(key)

        if key == (source_id, source_version):

            matches.append(entry)

    if not matches:

        return result(
            False,
            "SOURCE_REFERENCE_NOT_FOUND",
        )

    return result(True, None)


# ============================================================
# 14. UPSTREAM ORIGIN DECLARATIONS
# ============================================================

def resolve_origin_groups(
    evidence: object,
    source_manifest: object,
) -> dict[str, object]:
    """
    Check declared origins against a source manifest.

    Matching declarations do not independently establish
    observation-level provenance or corroboration.
    """

    source_result = validate_source_reference(
        evidence,
        source_manifest,
    )

    def result(
        matched: bool,
        origins: list[str],
        reason_code: str | None,
    ) -> dict[str, object]:

        return {
            "source_reference_matched": (
                source_result[
                    "source_reference_matched"
                ]
            ),

            "origin_declarations_matched": matched,

            "candidate_origin_ids": origins,

            "independence_established": False,

            "independent_support_count": None,

            "reason_code": reason_code,

            **build_restricted_boundary(),
        }

    if not source_result[
        "source_reference_matched"
    ]:

        return result(
            False,
            [],
            source_result["reason_code"],
        )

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

    declared_origins = evidence.get(
        "upstream_origin_ids"
    )

    manifest_origins = source["origin_ids"]

    if (
        type(manifest_origins) is not list
        or not all(
            is_valid_identifier(value)
            for value in manifest_origins
        )
        or len(manifest_origins)
        != len(set(manifest_origins))
    ):

        return result(
            False,
            [],
            "SOURCE_MANIFEST_INVALID",
        )

    if (
        type(declared_origins) is not list
        or not declared_origins
        or not all(
            is_valid_identifier(value)
            for value in declared_origins
        )
        or not manifest_origins
    ):

        return result(
            False,
            [],
            "UPSTREAM_ORIGIN_UNKNOWN",
        )

    if not set(declared_origins).issubset(
        manifest_origins
    ):

        return result(
            False,
            [],
            "UPSTREAM_ORIGIN_MISMATCH",
        )

    return result(
        True,
        sorted(set(declared_origins)),
        None,
    )


# ============================================================
# 15. MODULE METADATA
# ============================================================

def get_identity_metadata() -> dict[str, object]:
    """Return documentary module information."""

    return {
        "module_id": MODULE_ID,
        "module_version": MODULE_VERSION,
        "architecture_id": ARCHITECTURE_ID,
        "readiness_profile": READINESS_PROFILE,
        "contract_status": CONTRACT_STATUS,

        "evidence_required_fields": list(
            EVIDENCE_REQUIRED_FIELDS
        ),

        "source_manifest_required_fields": list(
            SOURCE_MANIFEST_REQUIRED_FIELDS
        ),

        "identity_fields": list(
            EVIDENCE_REFERENCE_FIELDS
        ),

        "reason_codes": list(
            IDENTITY_REASON_CODES
        ),

        "requires_external_dependencies": False,

        "evidence_authentication_established": False,

        "runtime_security_established": False,

        "research_approval_implied": False,

        **build_restricted_boundary(),
    }


# ============================================================
# END OF QHT EVIDENCE IDENTITY ENGINE
# ============================================================
