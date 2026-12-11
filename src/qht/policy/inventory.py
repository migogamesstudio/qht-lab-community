
"""
QHT Lab - Mandatory Gate Inventory.

Module: qht.policy.inventory
Version: 0.1.0
Architecture: QHT-AR-002
Target profile: QHT-MC005-RP002
Status: CANDIDATE_UNAPPROVED

Research basis:
    QHT-M-001 - Prohibition of Riba
    QHT-M-002 - Prohibition of Gambling
    QHT-M-003 - Verification
    QHT-M-005 - Lawful and Fair Transactions
    QHT-M-007 - Justice and Objectivity
    QHT-M-009 - Avoiding Doubtful Matters
    QHT-SR-003
    QHT-SR-005
    QHT-AR-002, Section 24

Methodological inspiration:
    Consistent application of mandatory constraints.
    Independent verification before acceptance.
    No preferential weakening of requirements.
    Preservation of uncertainty.
    Accountability for exclusions.

Responsibilities:
    Validate the synthetic gate evaluation context.
    Validate the independent mandatory inventory.
    Preserve exact gate definitions and versions.
    Detect missing, duplicate and unexpected definitions.
    Validate independently declared applicability records.
    Prevent unsupported mandatory gate exclusions.
    Preserve unresolved applicability.

Trust boundary:
    Expected fingerprints and fixture declarations must
    originate from separately governed authorities.

    Fingerprint matching is not authority authentication.
    Applicability evidence records in this module represent
    independently supplied synthetic fixture assertions,
    not independently executed evidence verification.

Restrictions:
    No financial screening.
    No religious rulings.
    No strategy generation.
    No gate result conversion.
    No execution authorization.
    No broker integration.
    No automatic policy modification.
"""

from typing import Final

from ..core.context import (
    validate_context,
    parse_explicit_utc,
)

from ..evidence.identity import (
    is_valid_identifier,
    parse_evidence_reference,
    build_evidence_reference,
)

from ..evidence.admission import (
    has_exact_fields,
    is_identifier_list,
)

from ..reasoning.propositions import (
    is_valid_binding,
)

from ..reasoning.inference import (
    build_digest,
    same_representation,
)


# ============================================================
# 01. MODULE IDENTITY
# ============================================================

MODULE_ID: Final[str] = "QHT-POLICY-INVENTORY"
MODULE_VERSION: Final[str] = "0.1.0"
ARCHITECTURE_ID: Final[str] = "QHT-AR-002"
READINESS_PROFILE: Final[str] = "QHT-MC005-RP002"
CONTRACT_STATUS: Final[str] = "CANDIDATE_UNAPPROVED"


# ============================================================
# 02. INHERITED SR003 EVALUATION CONTEXT
# ============================================================

GATE_CONTEXT_REQUIRED_FIELDS: Final[tuple[str, ...]] = (
    "context_ref",
    "purpose_id",
    "candidate_action_id",
    "gate_inventory_ref",
    "synthetic_policy_ref",
    "knowledge_result_ref",
    "input_snapshot_ref",
    "fixture_authority_ref",
    "evaluation_at",
    "synthetic_only",
)


# ============================================================
# 03. INHERITED SR003 INVENTORY CONTRACT
# ============================================================

INVENTORY_REQUIRED_FIELDS: Final[tuple[str, ...]] = (
    "inventory_id",
    "version",
    "purpose_id",
    "action_scope",
    "policy_ref",
    "fixture_authority_ref",
    "valid_from",
    "valid_until",
    "required_gate_ids",
    "gate_definitions",
)


# ============================================================
# 04. INHERITED SR003 APPLICABILITY CONTRACT
# ============================================================

APPLICABILITY_REQUIRED_FIELDS: Final[tuple[str, ...]] = (
    "gate_id",
    "gate_version",
    "applicability_rule_ref",
    "applicability_authority_ref",
    "applicability_evidence_refs",
    "applicability_result",
    "justification",
    "context_ref",
)

APPLICABILITY_STATES: Final[tuple[str, ...]] = (
    "APPLICABLE",
    "NOT_APPLICABLE",
    "UNKNOWN",
)


# ============================================================
# 05. CANDIDATE LOCAL CONTRACTS
#
# Exact nested representations remain proposed.
#
# The initial candidate supports one explicit proposition
# condition per atomic gate. Compound reasoning belongs
# to the reasoning layer.
# ============================================================

GATE_DEFINITION_FIELDS: Final[tuple[str, ...]] = (
    "gate_id",
    "gate_version",
    "provider_ref",
    "rule_ref",
    "applicability_rule_ref",
    "applicability_authority_ref",
    "materiality_rule_ref",
    "required_propositions",
)

REQUIRED_PROPOSITION_FIELDS: Final[tuple[str, ...]] = (
    "proposition_id",
    "requirement_id",
    "required_value",
)

INVENTORY_REFERENCE_FIELDS: Final[tuple[str, ...]] = (
    "inventory_id",
    "version",
)

POLICY_REFERENCE_FIELDS: Final[tuple[str, ...]] = (
    "synthetic_policy_id",
    "synthetic_policy_version",
)

SNAPSHOT_REFERENCE_FIELDS: Final[tuple[str, ...]] = (
    "input_snapshot_id",
    "input_snapshot_version",
)

RULE_REFERENCE_FIELDS: Final[tuple[str, ...]] = (
    "rule_id",
    "rule_version",
)

KNOWLEDGE_REFERENCE_FIELDS: Final[tuple[str, ...]] = (
    "result_id",
)

APPLICABILITY_EVIDENCE_FIELDS: Final[tuple[str, ...]] = (
    "evidence_ref",
    "authority_ref",
    "context_ref",
    "valid_from",
    "valid_until",
    "fixture_support_established",
)

INVENTORY_BINDING_VERSION: Final[str] = (
    "QHT-GATE-INVENTORY-0.1"
)

APPLICABILITY_BINDING_VERSION: Final[str] = (
    "QHT-GATE-APPLICABILITY-0.1"
)


# ============================================================
# 06. DIAGNOSTIC INVENTORY
#
# Inherited SR003 codes retain their original meaning.
# Additional local codes require later diagnostic review.
# ============================================================

INVENTORY_REASON_CODES: Final[tuple[str, ...]] = (
    "COMMON_CONTEXT_INVALID",
    "CONTEXT_MISMATCH",
    "INVENTORY_MISSING",
    "INVENTORY_EMPTY",
    "INVENTORY_DEFINITION_MISMATCH",
    "DUPLICATE_GATE_ID",
    "UNEXPECTED_AUTHORITY",
    "APPLICABILITY_UNKNOWN",
    "APPLICABLE_SUBSET_EMPTY",
    "UNSUPPORTED_NOT_APPLICABLE",
    "MATERIAL_INTEGRITY_UNESTABLISHED",
    "GATE_CONTEXT_MALFORMED",
    "GATE_INVENTORY_REFERENCE_INVALID",
    "GATE_KNOWLEDGE_REFERENCE_INVALID",
    "INVENTORY_STRUCTURE_INVALID",
    "INVENTORY_POLICY_MISMATCH",
    "INVENTORY_PURPOSE_MISMATCH",
    "INVENTORY_ACTION_SCOPE_MISMATCH",
    "INVENTORY_AUTHORITY_MISMATCH",
    "INVENTORY_VALIDITY_INVALID",
    "INVENTORY_NOT_YET_VALID",
    "INVENTORY_EXPIRED",
    "INVENTORY_BINDING_INVALID",
    "INVENTORY_BINDING_MISMATCH",
    "GATE_DEFINITION_INVALID",
    "GATE_RULE_REFERENCE_INVALID",
    "GATE_REQUIRED_PROPOSITION_INVALID",
    "GATE_APPLICABILITY_AUTHORITY_NOT_INDEPENDENT",
    "APPLICABILITY_INVENTORY_INVALID",
    "APPLICABILITY_RECORD_MALFORMED",
    "APPLICABILITY_RECORD_MISSING",
    "APPLICABILITY_RECORD_DUPLICATE",
    "APPLICABILITY_RECORD_UNEXPECTED",
    "APPLICABILITY_RULE_MISMATCH",
    "APPLICABILITY_AUTHORITY_MISMATCH",
    "APPLICABILITY_EVIDENCE_INVALID",
    "APPLICABILITY_EVIDENCE_MISSING",
    "APPLICABILITY_EVIDENCE_DUPLICATE",
    "APPLICABILITY_EVIDENCE_EXPIRED",
    "APPLICABILITY_EVIDENCE_NOT_YET_VALID",
    "APPLICABILITY_SUPPORT_UNESTABLISHED",
    "APPLICABILITY_JUSTIFICATION_MISSING",
    "APPLICABILITY_BINDING_INVALID",
    "APPLICABILITY_BINDING_MISMATCH",
)

STANDARD_LIMITATIONS: Final[tuple[str, ...]] = (
    "Restricted synthetic mandatory inventory only.",
    "Authority authentication remains external.",
    "Inventory fingerprints do not establish authenticity.",
    "Applicability support records are fixture declarations.",
    "Actual evidence verification is not performed here.",
    "A referenced knowledge result is not validated here.",
    "Gate responses are not evaluated by this module.",
    "Materiality resolution belongs to subsequent evaluation.",
    "Hard resource limits and isolation remain unestablished.",
    "No religious or financial classification is established.",
    "No operational or financial authority is granted.",
)


# ============================================================
# 07. COMMON HELPERS
# ============================================================

def unique_codes(codes: list[str]) -> list[str]:
    return list(dict.fromkeys(codes))


def scoped_reason(code: str, gate_id: str) -> str:
    return f"{code}:{gate_id}"


def valid_versioned_reference(
    reference: object,
    fields: tuple[str, ...],
) -> bool:

    return (
        has_exact_fields(reference, fields)
        and all(
            is_valid_identifier(reference[field])
            for field in fields
        )
    )


def valid_justification(value: object) -> bool:

    return (
        type(value) is str
        and bool(value.strip())
        and len(value) <= 4096
    )


def build_inventory_reference(inventory: dict) -> dict:

    return {
        "inventory_id": inventory["inventory_id"],
        "version": inventory["version"],
    }


def build_safe_boundary() -> dict:

    return {
        "synthetic_only": True,
        "execution_authorized": False,
        "financial_execution_authorized": False,
        "authority_authentication_established": False,
        "runtime_security_established": False,
        "research_approval_implied": False,
    }


# ============================================================
# 08. EXPLICIT VALIDITY INTERVAL
#
# Inclusive start; exclusive expiry.
# Never use the host clock as a hidden input.
# ============================================================

def evaluate_validity_interval(
    valid_from: object,
    valid_until: object,
    evaluation_at: object,
) -> str:

    try:

        start = parse_explicit_utc(valid_from)
        end = parse_explicit_utc(valid_until)
        current = parse_explicit_utc(evaluation_at)

    except (TypeError, ValueError, OverflowError):

        return "INVALID"

    if start >= end:
        return "INVALID"

    if current < start:
        return "NOT_YET_VALID"

    if current >= end:
        return "EXPIRED"

    return "CURRENT"


# ============================================================
# 09. GATE EVALUATION CONTEXT
#
# Extend SR002 without modifying its original context.
#
# A knowledge reference is checked structurally here.
# Its actual result and dependencies must be validated
# by the subsequent gate evaluator.
# ============================================================

def validate_gate_context(
    context: object,
    trusted_configuration: object,
    *,
    material_integrity_status: object = "UNKNOWN",
) -> dict:

    reasons = []

    def result(valid: bool) -> dict:

        return {
            "current_context_valid": valid,

            "gate_context": (
                context if valid else None
            ),

            "blocking_reason_codes": unique_codes(
                reasons
            ),

            "knowledge_result_validated": False,

            **build_safe_boundary(),
        }

    if not has_exact_fields(
        context,
        GATE_CONTEXT_REQUIRED_FIELDS,
    ):

        reasons.append("GATE_CONTEXT_MALFORMED")
        return result(False)

    base_result = validate_context(
        context["context_ref"],
        trusted_configuration,

        material_integrity_status=(
            material_integrity_status
        ),
    )

    if base_result["current_context_valid"] is not True:

        reasons.append("COMMON_CONTEXT_INVALID")

        reasons.extend(
            base_result["blocking_reason_codes"]
        )

        return result(False)

    base = base_result["context_ref"]

    if context["synthetic_only"] is not True:

        reasons.append("GATE_CONTEXT_MALFORMED")

    if not is_valid_identifier(
        context["candidate_action_id"]
    ):

        reasons.append("GATE_CONTEXT_MALFORMED")

    if context["purpose_id"] != base["purpose_id"]:

        reasons.append("CONTEXT_MISMATCH")

    if not same_representation(
        context["context_ref"],
        base,
    ):

        reasons.append("CONTEXT_MISMATCH")

    if (
        context["fixture_authority_ref"]
        != base_result["fixture_authority_reference"]
    ):

        reasons.append("UNEXPECTED_AUTHORITY")

    if not valid_versioned_reference(
        context["gate_inventory_ref"],
        INVENTORY_REFERENCE_FIELDS,
    ):

        reasons.append(
            "GATE_INVENTORY_REFERENCE_INVALID"
        )

    expected_policy = {
        "synthetic_policy_id": (
            base["synthetic_policy_id"]
        ),

        "synthetic_policy_version": (
            base["synthetic_policy_version"]
        ),
    }

    if not same_representation(
        context["synthetic_policy_ref"],
        expected_policy,
    ):

        reasons.append("INVENTORY_POLICY_MISMATCH")

    expected_snapshot = {
        "input_snapshot_id": (
            base["input_snapshot_id"]
        ),

        "input_snapshot_version": (
            base["input_snapshot_version"]
        ),
    }

    if not same_representation(
        context["input_snapshot_ref"],
        expected_snapshot,
    ):

        reasons.append("CONTEXT_MISMATCH")

    knowledge_ref = context["knowledge_result_ref"]

    if (
        not has_exact_fields(
            knowledge_ref,
            KNOWLEDGE_REFERENCE_FIELDS,
        )
        or not is_valid_binding(
            knowledge_ref["result_id"]
        )
    ):

        reasons.append(
            "GATE_KNOWLEDGE_REFERENCE_INVALID"
        )

    try:

        time_matches = (
            parse_explicit_utc(context["evaluation_at"])
            == parse_explicit_utc(base["evaluation_at"])
        )

    except (TypeError, ValueError, OverflowError):

        time_matches = False

    if not time_matches:

        reasons.append("CONTEXT_MISMATCH")

    return result(not reasons)


# ============================================================
# 10. ATOMIC GATE DEFINITION
#
# No definition is derived from provider responses.
#
# Required value must be an exact boolean.
# Integers and strings cannot substitute for booleans.
# ============================================================

def validate_gate_definition(
    definition: object,
) -> list[str]:

    if not has_exact_fields(
        definition,
        GATE_DEFINITION_FIELDS,
    ):

        return ["GATE_DEFINITION_INVALID"]

    reasons = []

    identity_fields = (
        "gate_id",
        "gate_version",
        "provider_ref",
        "applicability_authority_ref",
    )

    if not all(
        is_valid_identifier(definition[field])
        for field in identity_fields
    ):

        reasons.append("GATE_DEFINITION_INVALID")

    rule_fields = (
        "rule_ref",
        "applicability_rule_ref",
        "materiality_rule_ref",
    )

    if not all(
        valid_versioned_reference(
            definition[field],
            RULE_REFERENCE_FIELDS,
        )
        for field in rule_fields
    ):

        reasons.append("GATE_RULE_REFERENCE_INVALID")

    # Conservative candidate separation:
    # The response provider must not independently
    # authorize the exclusion of its own gate.

    if (
        definition["provider_ref"]
        == definition["applicability_authority_ref"]
    ):

        reasons.append(
            "GATE_APPLICABILITY_AUTHORITY_NOT_INDEPENDENT"
        )

    propositions = definition[
        "required_propositions"
    ]

    if type(propositions) is not list or len(propositions) != 1:

        reasons.append(
            "GATE_REQUIRED_PROPOSITION_INVALID"
        )

        return unique_codes(reasons)

    condition = propositions[0]

    if not has_exact_fields(
        condition,
        REQUIRED_PROPOSITION_FIELDS,
    ):

        reasons.append(
            "GATE_REQUIRED_PROPOSITION_INVALID"
        )

        return unique_codes(reasons)

    if (
        not is_valid_identifier(
            condition["proposition_id"]
        )

        or not is_valid_identifier(
            condition["requirement_id"]
        )

        or type(condition["required_value"]) is not bool
    ):

        reasons.append(
            "GATE_REQUIRED_PROPOSITION_INVALID"
        )

    return unique_codes(reasons)


# ============================================================
# 11. INDEPENDENT INVENTORY BINDING
#
# The expected digest must be supplied independently.
# ============================================================

def build_inventory_binding(
    context: dict,
    inventory: dict,
) -> str:

    return build_digest({
        "binding_version": INVENTORY_BINDING_VERSION,
        "gate_context": context,
        "inventory": inventory,
    })


# ============================================================
# 12. MANDATORY INVENTORY STRUCTURE
#
# Do not convert lists into maps before checking
# duplicates and definition completeness.
# ============================================================

def inspect_inventory_structure(
    inventory: object,
    context: dict,
) -> tuple[list[str], list[dict], list[str]]:

    if inventory is None:

        return [], [], ["INVENTORY_MISSING"]

    if type(inventory) is not dict:

        return [], [], ["INVENTORY_STRUCTURE_INVALID"]

    if "required_gate_ids" not in inventory:

        return [], [], ["INVENTORY_MISSING"]

    if not has_exact_fields(
        inventory,
        INVENTORY_REQUIRED_FIELDS,
    ):

        return [], [], ["INVENTORY_STRUCTURE_INVALID"]

    reasons = []

    if not valid_versioned_reference(
        build_inventory_reference(inventory),
        INVENTORY_REFERENCE_FIELDS,
    ):

        reasons.append("INVENTORY_STRUCTURE_INVALID")

    if not same_representation(
        build_inventory_reference(inventory),
        context["gate_inventory_ref"],
    ):

        reasons.append("CONTEXT_MISMATCH")

    if inventory["purpose_id"] != context["purpose_id"]:

        reasons.append("INVENTORY_PURPOSE_MISMATCH")

    if not same_representation(
        inventory["policy_ref"],
        context["synthetic_policy_ref"],
    ):

        reasons.append("INVENTORY_POLICY_MISMATCH")

    if (
        inventory["fixture_authority_ref"]
        != context["fixture_authority_ref"]
    ):

        reasons.append("INVENTORY_AUTHORITY_MISMATCH")

    scope = inventory["action_scope"]

    if (
        not is_identifier_list(scope)
        or context["candidate_action_id"] not in scope
    ):

        reasons.append(
            "INVENTORY_ACTION_SCOPE_MISMATCH"
        )

    validity = evaluate_validity_interval(
        inventory["valid_from"],
        inventory["valid_until"],
        context["evaluation_at"],
    )

    validity_codes = {
        "INVALID": "INVENTORY_VALIDITY_INVALID",
        "NOT_YET_VALID": "INVENTORY_NOT_YET_VALID",
        "EXPIRED": "INVENTORY_EXPIRED",
    }

    if validity != "CURRENT":

        reasons.append(validity_codes[validity])

    required = inventory["required_gate_ids"]

    if type(required) is not list:

        reasons.append("INVENTORY_STRUCTURE_INVALID")
        return [], [], unique_codes(reasons)

    if not required:

        reasons.append("INVENTORY_EMPTY")

    required_ids = []
    required_seen = set()

    for gate_id in required:

        if not is_valid_identifier(gate_id):

            reasons.append("INVENTORY_STRUCTURE_INVALID")
            continue

        required_ids.append(gate_id)

        if gate_id in required_seen:

            reasons.append(
                scoped_reason(
                    "DUPLICATE_GATE_ID",
                    gate_id,
                )
            )

        required_seen.add(gate_id)

    definitions = inventory["gate_definitions"]

    if type(definitions) is not list:

        reasons.append(
            "INVENTORY_DEFINITION_MISMATCH"
        )

        return required_ids, [], unique_codes(reasons)

    valid_definitions = []
    definition_seen = set()

    for definition in definitions:

        definition_reasons = (
            validate_gate_definition(definition)
        )

        gate_id = (
            definition.get("gate_id")
            if type(definition) is dict
            else None
        )

        if is_valid_identifier(gate_id):

            if gate_id in definition_seen:

                reasons.append(
                    scoped_reason(
                        "DUPLICATE_GATE_ID",
                        gate_id,
                    )
                )

            definition_seen.add(gate_id)

            reasons.extend(
                scoped_reason(code, gate_id)
                for code in definition_reasons
            )

        else:

            reasons.extend(definition_reasons)

        if not definition_reasons:

            valid_definitions.append(definition)

    for missing in sorted(
        required_seen - definition_seen
    ):

        reasons.append(
            scoped_reason(
                "INVENTORY_DEFINITION_MISMATCH",
                missing,
            )
        )

    for unexpected in sorted(
        definition_seen - required_seen
    ):

        reasons.append(
            scoped_reason(
                "INVENTORY_DEFINITION_MISMATCH",
                unexpected,
            )
        )

    if len(definitions) != len(required):

        reasons.append(
            "INVENTORY_DEFINITION_MISMATCH"
        )

    return (
        required_ids,
        valid_definitions,
        unique_codes(reasons),
    )


# ============================================================
# 13. VALIDATE MANDATORY INVENTORY
#
# Inventory validity does not establish gate PASS.
#
# A structurally invalid inventory cannot produce
# a favorable aggregation.
# ============================================================

def validate_gate_inventory(
    inventory: object,
    context: object,
    *,
    trusted_configuration: object,
    expected_inventory_binding: object,
    material_integrity_status: object = "UNKNOWN",
) -> dict:

    context_result = validate_gate_context(
        context,
        trusted_configuration,

        material_integrity_status=(
            material_integrity_status
        ),
    )

    reasons = list(
        context_result["blocking_reason_codes"]
    )

    required_ids = []
    definitions = []
    binding = None

    context_valid = (
        context_result["current_context_valid"] is True
    )

    if context_valid:

        required_ids, definitions, structure_reasons = (
            inspect_inventory_structure(
                inventory,
                context,
            )
        )

        reasons.extend(structure_reasons)

        if not is_valid_binding(
            expected_inventory_binding
        ):

            reasons.append("INVENTORY_BINDING_INVALID")

        elif type(inventory) is dict:

            try:

                binding = build_inventory_binding(
                    context,
                    inventory,
                )

            except (
                TypeError,
                ValueError,
                OverflowError,
                RecursionError,
            ):

                reasons.append(
                    "INVENTORY_BINDING_INVALID"
                )

            else:

                if binding != expected_inventory_binding:

                    reasons.append(
                        "INVENTORY_BINDING_MISMATCH"
                    )

    valid = context_valid and not reasons

    return {
        "module_id": MODULE_ID,
        "module_version": MODULE_VERSION,

        "current_context_valid": context_valid,

        "inventory_valid": valid,

        "inventory_complete": valid,

        "inventory_ref": (
            build_inventory_reference(inventory)
            if valid else None
        ),

        "required_gate_ids": required_ids,

        "gate_definitions": (
            sorted(
                definitions,
                key=lambda item: item["gate_id"],
            )
            if valid else []
        ),

        "inventory_binding": binding,

        "blocking_reason_codes": unique_codes(reasons),

        "gate_responses_evaluated": False,

        "knowledge_result_validated": False,

        "continuation_established": False,

        **build_safe_boundary(),
    }


# ============================================================
# 14. APPLICABILITY INPUT BINDING
#
# Bind independent applicability declarations to the
# complete current inventory and evaluation context.
# ============================================================

def build_applicability_binding(
    *,
    context: dict,
    inventory_binding: str,
    applicability_records: list,
    applicability_evidence: list,
) -> str:

    return build_digest({
        "binding_version": (
            APPLICABILITY_BINDING_VERSION
        ),

        "gate_context": context,

        "inventory_binding": inventory_binding,

        "applicability_records": (
            applicability_records
        ),

        "applicability_evidence": (
            applicability_evidence
        ),
    })


# ============================================================
# 15. INDEPENDENT FIXTURE SUPPORT INDEX
#
# These records are independently governed fixture
# assertions, not raw provider claims.
#
# The gate evaluator and future authority layer must
# establish actual admissibility separately.
# ============================================================

def index_applicability_evidence(
    evidence_records: object,
    context: dict,
    allowed_authorities: set[str],
) -> tuple[dict, list[str]]:

    if type(evidence_records) is not list:

        return {}, ["APPLICABILITY_EVIDENCE_INVALID"]

    indexed = {}
    seen = set()
    duplicates = set()
    reasons = []

    for record in evidence_records:

        if not has_exact_fields(
            record,
            APPLICABILITY_EVIDENCE_FIELDS,
        ):

            reasons.append(
                "APPLICABILITY_EVIDENCE_INVALID"
            )

            continue

        authority = record["authority_ref"]

        if (
            not is_valid_identifier(authority)
            or authority not in allowed_authorities
        ):

            reasons.append(
                "APPLICABILITY_AUTHORITY_MISMATCH"
            )

            continue

        try:

            evidence_key = parse_evidence_reference(
                record["evidence_ref"]
            )

        except (TypeError, ValueError):

            reasons.append(
                "APPLICABILITY_EVIDENCE_INVALID"
            )

            continue

        key = (authority, evidence_key)

        if key in seen:

            duplicates.add(key)

            reasons.append(
                "APPLICABILITY_EVIDENCE_DUPLICATE"
            )

            continue

        seen.add(key)

        record_reasons = []

        if not same_representation(
            record["context_ref"],
            context,
        ):

            record_reasons.append(
                "CONTEXT_MISMATCH"
            )

        if record["fixture_support_established"] is not True:

            record_reasons.append(
                "APPLICABILITY_SUPPORT_UNESTABLISHED"
            )

        validity = evaluate_validity_interval(
            record["valid_from"],
            record["valid_until"],
            context["evaluation_at"],
        )

        if validity == "INVALID":

            record_reasons.append(
                "APPLICABILITY_EVIDENCE_INVALID"
            )

        elif validity == "EXPIRED":

            record_reasons.append(
                "APPLICABILITY_EVIDENCE_EXPIRED"
            )

        elif validity == "NOT_YET_VALID":

            record_reasons.append(
                "APPLICABILITY_EVIDENCE_NOT_YET_VALID"
            )

        indexed[key] = {
            "record": record,
            "reason_codes": record_reasons,
        }

    # Never resolve duplicate identities by arrival order.

    for key in duplicates:

        indexed.pop(key, None)

    return indexed, unique_codes(reasons)


# ============================================================
# 16. APPLICABILITY RECORD INVENTORY
#
# Missing records remain unknown.
# Duplicate records are quarantined as a group.
# ============================================================

def index_applicability_records(
    records: object,
    gate_ids: set[str],
) -> tuple[dict, set[str], list[str]]:

    if type(records) is not list:

        return {}, set(), [
            "APPLICABILITY_INVENTORY_INVALID"
        ]

    indexed = {}
    seen = set()
    duplicates = set()
    reasons = []

    for record in records:

        if not has_exact_fields(
            record,
            APPLICABILITY_REQUIRED_FIELDS,
        ):

            reasons.append(
                "APPLICABILITY_RECORD_MALFORMED"
            )

            continue

        gate_id = record["gate_id"]

        if not is_valid_identifier(gate_id):

            reasons.append(
                "APPLICABILITY_RECORD_MALFORMED"
            )

            continue

        if gate_id not in gate_ids:

            reasons.append(
                scoped_reason(
                    "APPLICABILITY_RECORD_UNEXPECTED",
                    gate_id,
                )
            )

            continue

        if gate_id in seen:

            duplicates.add(gate_id)

            reasons.append(
                scoped_reason(
                    "APPLICABILITY_RECORD_DUPLICATE",
                    gate_id,
                )
            )

            continue

        seen.add(gate_id)

        indexed[gate_id] = record

    for gate_id in duplicates:

        indexed.pop(gate_id, None)

    return (
        indexed,
        duplicates,
        unique_codes(reasons),
    )


# ============================================================
# 17. APPLICABILITY DIAGNOSTIC
# ============================================================

def build_applicability_diagnostic(
    definition: dict,
    *,
    state: str,
    declared_state: str | None = None,
    evidence_refs: list | None = None,
    reasons: list[str],
) -> dict:

    gate_id = definition["gate_id"]

    return {
        "gate_id": gate_id,

        "gate_version": definition["gate_version"],

        "declared_applicability": declared_state,

        "applicability_result": state,

        "applicability_established_within_fixture": (
            state in (
                "APPLICABLE",
                "NOT_APPLICABLE",
            )
            and not reasons
        ),

        "applicability_rule_ref": (
            definition["applicability_rule_ref"].copy()
        ),

        "applicability_authority_ref": (
            definition["applicability_authority_ref"]
        ),

        "applicability_evidence_refs": list(
            evidence_refs or []
        ),

        "blocking_reason_codes": unique_codes(
            [
                scoped_reason(code, gate_id)
                for code in reasons
            ]
        ),

        "gate_result_established": False,

        "execution_authorized": False,
    }


# ============================================================
# 18. SINGLE GATE APPLICABILITY
#
# Internal evaluator.
#
# Preconditions:
#   Current inventory has passed validation.
#   Complete applicability bundle matches the
#   independently supplied expected fingerprint.
#
# NOT_APPLICABLE never equals PASS.
# ============================================================

def evaluate_gate_applicability(
    definition: dict,
    context: dict,
    record: dict | None,
    evidence_index: dict,
) -> dict:

    if record is None:

        return build_applicability_diagnostic(
            definition,

            state="UNKNOWN",

            reasons=[
                "APPLICABILITY_RECORD_MISSING",
                "APPLICABILITY_UNKNOWN",
            ],
        )

    reasons = []

    state = record["applicability_result"]

    if (
        type(state) is not str
        or state not in APPLICABILITY_STATES
    ):

        return build_applicability_diagnostic(
            definition,

            state="UNKNOWN",

            reasons=[
                "APPLICABILITY_RECORD_MALFORMED",
                "APPLICABILITY_UNKNOWN",
            ],
        )

    if (
        record["gate_id"] != definition["gate_id"]

        or record["gate_version"]
        != definition["gate_version"]

        or not same_representation(
            record["context_ref"],
            context,
        )
    ):

        reasons.append("CONTEXT_MISMATCH")

    if not same_representation(
        record["applicability_rule_ref"],
        definition["applicability_rule_ref"],
    ):

        reasons.append(
            "APPLICABILITY_RULE_MISMATCH"
        )

    authority = definition[
        "applicability_authority_ref"
    ]

    if (
        record["applicability_authority_ref"]
        != authority
    ):

        reasons.append(
            "APPLICABILITY_AUTHORITY_MISMATCH"
        )

    references = record[
        "applicability_evidence_refs"
    ]

    evidence_keys = set()
    valid_references = []

    if type(references) is not list:

        reasons.append(
            "APPLICABILITY_EVIDENCE_INVALID"
        )

    else:

        for reference in references:

            try:

                key = parse_evidence_reference(
                    reference
                )

            except (TypeError, ValueError):

                reasons.append(
                    "APPLICABILITY_EVIDENCE_INVALID"
                )

                continue

            if key in evidence_keys:

                reasons.append(
                    "APPLICABILITY_EVIDENCE_DUPLICATE"
                )

                continue

            evidence_keys.add(key)

            valid_references.append(
                build_evidence_reference(key)
            )

            entry = evidence_index.get(
                (authority, key)
            )

            if entry is None:

                reasons.append(
                    "APPLICABILITY_EVIDENCE_MISSING"
                )

                continue

            reasons.extend(
                entry["reason_codes"]
            )

    if state == "UNKNOWN":

        reasons.append(
            "APPLICABILITY_UNKNOWN"
        )

    else:

        # Both applicability and exclusion require
        # independently declared supporting evidence.

        if not evidence_keys:

            reasons.append(
                "APPLICABILITY_EVIDENCE_MISSING"
            )

        if not valid_justification(
            record["justification"]
        ):

            reasons.append(
                "APPLICABILITY_JUSTIFICATION_MISSING"
            )

    if state == "NOT_APPLICABLE" and reasons:

        reasons.append(
            "UNSUPPORTED_NOT_APPLICABLE"
        )

    if reasons:

        state_result = "UNKNOWN"

        reasons.append(
            "APPLICABILITY_UNKNOWN"
        )

    else:

        state_result = state

    return build_applicability_diagnostic(
        definition,

        state=state_result,

        declared_state=state,

        evidence_refs=valid_references,

        reasons=unique_codes(reasons),
    )


# ============================================================
# 19. APPLICABILITY AGGREGATION
#
# Preserve all required gates, including exclusions.
# Require a nonempty applicable subset.
#
# No scores, weights or majority voting.
# ============================================================

def aggregate_applicability(
    diagnostics: list[dict],
    required_gate_ids: list[str],
) -> dict:

    applicable_ids = []
    excluded_ids = []
    unresolved_ids = []
    reasons = []

    for diagnostic in diagnostics:

        gate_id = diagnostic["gate_id"]

        reasons.extend(
            diagnostic["blocking_reason_codes"]
        )

        state = diagnostic["applicability_result"]

        established = (
            diagnostic[
                "applicability_established_within_fixture"
            ] is True
            and not diagnostic["blocking_reason_codes"]
        )

        if state == "APPLICABLE" and established:

            applicable_ids.append(gate_id)

        elif state == "NOT_APPLICABLE" and established:

            excluded_ids.append(gate_id)

        else:

            unresolved_ids.append(gate_id)

    observed = [
        *applicable_ids,
        *excluded_ids,
        *unresolved_ids,
    ]

    if (
        len(observed) != len(set(observed))

        or set(observed) != set(required_gate_ids)
    ):

        reasons.append(
            "INVENTORY_DEFINITION_MISMATCH"
        )

    if not required_gate_ids:

        reasons.append("INVENTORY_EMPTY")

    if unresolved_ids:

        reasons.append("APPLICABILITY_UNKNOWN")

    if (
        required_gate_ids
        and not applicable_ids
        and not unresolved_ids
    ):

        reasons.append(
            "APPLICABLE_SUBSET_EMPTY"
        )

    complete = (
        bool(applicable_ids)
        and not unresolved_ids
        and not reasons
    )

    return {
        "applicable_gate_ids": sorted(
            applicable_ids
        ),

        "excluded_gate_ids": sorted(
            excluded_ids
        ),

        "unresolved_gate_ids": sorted(
            unresolved_ids
        ),

        "applicability_complete": complete,

        "blocking_reason_codes": unique_codes(
            reasons
        ),
    }


# ============================================================
# 20. COMPLETE SYNTHETIC INVENTORY EVALUATION
#
# This stage establishes inventory and applicability
# readiness within the supplied fixture only.
#
# It does not establish continuation readiness.
# ============================================================

def evaluate_gate_inventory(
    *,
    context: object,
    trusted_configuration: object,
    inventory: object,
    applicability_records: object,
    applicability_evidence: object,
    expected_inventory_binding: object,
    expected_applicability_binding: object,
    material_integrity_status: object = "UNKNOWN",
) -> dict:

    inventory_result = validate_gate_inventory(
        inventory,

        context,

        trusted_configuration=(
            trusted_configuration
        ),

        expected_inventory_binding=(
            expected_inventory_binding
        ),

        material_integrity_status=(
            material_integrity_status
        ),
    )

    reasons = list(
        inventory_result["blocking_reason_codes"]
    )

    diagnostics = []

    applicability_binding = None

    required_ids = inventory_result[
        "required_gate_ids"
    ]

    aggregate = {
        "applicable_gate_ids": [],
        "excluded_gate_ids": [],
        "unresolved_gate_ids": list(
            dict.fromkeys(required_ids)
        ),
        "applicability_complete": False,
    }

    def finish() -> dict:

        ready = (
            inventory_result["inventory_valid"] is True
            and aggregate["applicability_complete"] is True
            and not reasons
        )

        result = {
            "module_id": MODULE_ID,

            "module_version": MODULE_VERSION,

            "contract_status": CONTRACT_STATUS,

            "context_ref": (
                context
                if inventory_result[
                    "current_context_valid"
                ] is True
                else None
            ),

            "inventory_ref": (
                inventory_result["inventory_ref"]
            ),

            "inventory_binding": (
                inventory_result["inventory_binding"]
            ),

            "applicability_binding": (
                applicability_binding
            ),

            "current_context_valid": (
                inventory_result[
                    "current_context_valid"
                ]
            ),

            "inventory_valid": (
                inventory_result["inventory_valid"]
            ),

            "inventory_complete": (
                inventory_result["inventory_complete"]
            ),

            "required_gate_ids": required_ids,

            "gate_definitions": (
                inventory_result["gate_definitions"]
            ),

            "applicability_diagnostics": diagnostics,

            **aggregate,

            "gate_inventory_ready_within_fixture": ready,

            "blocking_reason_codes": unique_codes(
                reasons
            ),

            "gate_responses_required": list(
                required_ids
            ),

            "gate_responses_evaluated": False,

            "knowledge_result_validated": False,

            "materiality_evaluated": False,

            "current_violations_established": False,

            "continuation_established": False,

            "limitations": list(
                STANDARD_LIMITATIONS
            ),

            **build_safe_boundary(),
        }

        return {
            "result_id": build_digest(result),
            **result,
        }

    # --------------------------------------------------------
    # Stage 1: Inventory prerequisite.
    # --------------------------------------------------------

    if inventory_result["inventory_valid"] is not True:

        return finish()

    definitions = inventory_result[
        "gate_definitions"
    ]

    # --------------------------------------------------------
    # Stage 2: Independent applicability bundle.
    # --------------------------------------------------------

    if (
        type(applicability_records) is not list

        or type(applicability_evidence) is not list
    ):

        reasons.append(
            "APPLICABILITY_INVENTORY_INVALID"
        )

        return finish()

    if not is_valid_binding(
        expected_applicability_binding
    ):

        reasons.append(
            "APPLICABILITY_BINDING_INVALID"
        )

        return finish()

    try:

        applicability_binding = (
            build_applicability_binding(
                context=context,

                inventory_binding=(
                    inventory_result["inventory_binding"]
                ),

                applicability_records=(
                    applicability_records
                ),

                applicability_evidence=(
                    applicability_evidence
                ),
            )
        )

    except (
        TypeError,
        ValueError,
        OverflowError,
        RecursionError,
    ):

        reasons.append(
            "APPLICABILITY_BINDING_INVALID"
        )

        return finish()

    if (
        applicability_binding
        != expected_applicability_binding
    ):

        reasons.append(
            "APPLICABILITY_BINDING_MISMATCH"
        )

        return finish()

    # --------------------------------------------------------
    # Stage 3: Index independent applicability evidence.
    # --------------------------------------------------------

    authorities = {
        definition["applicability_authority_ref"]
        for definition in definitions
    }

    evidence_index, evidence_reasons = (
        index_applicability_evidence(
            applicability_evidence,
            context,
            authorities,
        )
    )

    reasons.extend(evidence_reasons)

    # --------------------------------------------------------
    # Stage 4: Index all applicability declarations.
    # --------------------------------------------------------

    record_index, duplicate_ids, record_reasons = (
        index_applicability_records(
            applicability_records,
            set(required_ids),
        )
    )

    reasons.extend(record_reasons)

    # --------------------------------------------------------
    # Stage 5: Evaluate every declared gate.
    # --------------------------------------------------------

    for definition in definitions:

        gate_id = definition["gate_id"]

        if gate_id in duplicate_ids:

            diagnostic = build_applicability_diagnostic(
                definition,

                state="UNKNOWN",

                reasons=[
                    "APPLICABILITY_RECORD_DUPLICATE",
                    "APPLICABILITY_UNKNOWN",
                ],
            )

        else:

            diagnostic = evaluate_gate_applicability(
                definition,

                context,

                record_index.get(gate_id),

                evidence_index,
            )

        diagnostics.append(diagnostic)

    # --------------------------------------------------------
    # Stage 6: Aggregate without compensation.
    # --------------------------------------------------------

    aggregate = aggregate_applicability(
        diagnostics,
        required_ids,
    )

    reasons.extend(
        aggregate.pop("blocking_reason_codes")
    )

    return finish()


# ============================================================
# 21. MODULE METADATA
# ============================================================

def get_inventory_metadata() -> dict:

    return {
        "module_id": MODULE_ID,

        "module_version": MODULE_VERSION,

        "architecture_id": ARCHITECTURE_ID,

        "readiness_profile": READINESS_PROFILE,

        "contract_status": CONTRACT_STATUS,

        "gate_context_required_fields": list(
            GATE_CONTEXT_REQUIRED_FIELDS
        ),

        "inventory_required_fields": list(
            INVENTORY_REQUIRED_FIELDS
        ),

        "applicability_required_fields": list(
            APPLICABILITY_REQUIRED_FIELDS
        ),

        "applicability_states": list(
            APPLICABILITY_STATES
        ),

        "gate_definition_fields": list(
            GATE_DEFINITION_FIELDS
        ),

        "reason_codes": list(
            INVENTORY_REASON_CODES
        ),

        "mandatory_constraints_compensatory": False,

        "empty_inventory_success_allowed": False,

        "all_excluded_inventory_success_allowed": False,

        "unknown_applicability_success_allowed": False,

        "provider_can_exclude_own_gate": False,

        "excluded_gate_still_requires_response": True,

        "supports_atomic_proposition_gates": True,

        "supports_compound_gate_conditions": False,

        "requires_external_dependencies": False,

        "uses_system_clock": False,

        "actual_evidence_verification_performed": False,

        "knowledge_result_validated": False,

        "hard_resource_enforcement_established": False,

        "continuation_established": False,

        **build_safe_boundary(),
    }


# ============================================================
# END OF QHT MANDATORY GATE INVENTORY
# ============================================================
