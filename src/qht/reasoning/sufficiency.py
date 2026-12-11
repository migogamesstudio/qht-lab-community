
"""
QHT Lab - Knowledge Sufficiency Engine.

Module: qht.reasoning.sufficiency
Version: 0.1.0
Architecture: QHT-AR-002
Target profile: QHT-MC005-RP002
Status: CANDIDATE_UNAPPROVED

Research basis:
    QHT-M-003 - Verification
    QHT-M-004 - Evidence-Based Decisions
    QHT-M-007 - Justice and Objectivity
    QHT-M-008 - Documentation and Accountability
    QHT-M-009 - Avoiding Doubtful Matters
    QHT-SR-002
    QHT-SR-005
    QHT-AR-002, Section 22

Methodological inspiration:
    Evidence before judgment.
    Recognition of the limits of knowledge.
    Preservation of uncertainty.
    Objective evaluation of conflicting information.
    Abstention when mandatory knowledge is insufficient.

Responsibilities:
    Validate independent knowledge profiles.
    Preserve mandatory requirement inventories.
    Evaluate requirement-specific evidence restrictions.
    Distinguish missing knowledge from known negative facts.
    Preserve material contradictions.
    Evaluate purpose-specific knowledge sufficiency.

Restrictions:
    Synthetic reasoning only.
    No religious rulings.
    No financial eligibility classification.
    No trading decisions.
    No execution authorization.
    No autonomous policy modification.

Trust boundary:
    Profiles, rules, materiality assessments and expected
    bindings originate from independently governed authorities.

    Reference matching and hashing do not authenticate
    those authorities.

Resource boundary:
    Logical counters are candidate engineering controls.
    They do not enforce operating-system isolation,
    hard CPU limits or hard memory limits.
"""

from typing import Final

from ..core.context import (
    validate_context,
    parse_explicit_utc,
)

from ..evidence.identity import (
    validate_evidence_identity,
    parse_evidence_reference,
    build_evidence_reference,
    is_valid_identifier,
)

from ..evidence.admission import (
    has_exact_fields,
    is_identifier_list,
)

from .propositions import (
    determine_proposition_state,
    is_valid_binding,
)

from .inference import (
    evaluate_inference,
    build_digest,
    same_representation,
    build_work_budget,
    charge_work,
    describe_budget,
    select_disjoint_proofs,
)


# ============================================================
# 01. MODULE IDENTITY
# ============================================================

MODULE_ID: Final[str] = "QHT-REASONING-SUFFICIENCY"
MODULE_VERSION: Final[str] = "0.1.0"
ARCHITECTURE_ID: Final[str] = "QHT-AR-002"
READINESS_PROFILE: Final[str] = "QHT-MC005-RP002"
CONTRACT_STATUS: Final[str] = "CANDIDATE_UNAPPROVED"

SUFFICIENT: Final[str] = "SUFFICIENT"
INSUFFICIENT: Final[str] = "INSUFFICIENT"
CONTRADICTORY: Final[str] = "CONTRADICTORY"
INVALID_CONTEXT: Final[str] = "INVALID_CONTEXT"


# ============================================================
# 02. INHERITED SR002 DIAGNOSTIC PRECEDENCE
# ============================================================

SUFFICIENCY_PRECEDENCE: Final[tuple[str, ...]] = (
    "INVALID_CONTEXT",
    "CONTRADICTORY",
    "INSUFFICIENT",
    "SUFFICIENT",
)


# ============================================================
# 03. INHERITED KNOWLEDGE PROFILE CONTRACT
# ============================================================

KNOWLEDGE_PROFILE_FIELDS: Final[tuple[str, ...]] = (
    "profile_id",
    "profile_version",
    "purpose_id",
    "mandatory_requirement_ids",
    "requirements",
    "fixture_authority_reference",
)

KNOWLEDGE_REQUIREMENT_FIELDS: Final[tuple[str, ...]] = (
    "requirement_id",
    "proposition_id",
    "required_determination",
    "minimum_independent_origins_per_sign",
    "allowed_source_scopes",
    "allowed_evidence_types",
    "allowed_rule_versions",
    "required_verification_checks",
    "temporal_constraints",
    "applicability_rule_id",
    "materiality_rule_id",
)

REQUIRED_DETERMINATIONS: Final[tuple[str, ...]] = (
    "DETERMINE_TRUTH",
    "ESTABLISH_TRUE",
    "ESTABLISH_FALSE",
)


# ============================================================
# 04. INHERITED SR002 OUTPUT BOUNDARY
# ============================================================

SUFFICIENCY_OUTPUT_FIELDS: Final[tuple[str, ...]] = (
    "result_id",
    "context_id",
    "input_snapshot_ref",
    "profile_ref",
    "policy_ref",
    "rule_set_ref",
    "proposition_results",
    "requirement_diagnostics",
    "sufficiency_state",
    "current_context_valid",
    "blocking_reason_codes",
    "evidence_and_derivation_refs",
    "limitations",
    "synthetic_only",
    "execution_authorized",
)


# ============================================================
# 05. CANDIDATE LOCAL CONTRACTS
#
# These representations require independent approval.
# ============================================================

APPLICABILITY_STATES: Final[tuple[str, ...]] = (
    "APPLICABLE",
    "NOT_APPLICABLE",
    "UNKNOWN",
)

PURPOSE_CONFLICT_STATES: Final[tuple[str, ...]] = (
    "NO_ADDITIONAL_CONFLICT",
    "MATERIAL_CONFLICT",
    "UNRESOLVED",
)

REQUIREMENT_STATES: Final[tuple[str, ...]] = (
    "SATISFIED",
    "UNSATISFIED",
    "CONTRADICTORY",
    "NOT_APPLICABLE",
    "APPLICABILITY_UNKNOWN",
    "NOT_EVALUATED",
)

EVIDENCE_TYPES: Final[tuple[str, ...]] = (
    "DIRECT",
    "DERIVED",
)

RULE_REFERENCE_FIELDS: Final[tuple[str, ...]] = (
    "rule_id",
    "rule_version",
)

TEMPORAL_CONSTRAINT_FIELDS: Final[tuple[str, ...]] = (
    "maximum_available_age_seconds",
    "maximum_verification_age_seconds",
)

MATERIALITY_PROFILE_FIELDS: Final[tuple[str, ...]] = (
    "context_ref",
    "fixture_authority_reference",
    "records",
)

MATERIALITY_RECORD_FIELDS: Final[tuple[str, ...]] = (
    "requirement_id",
    "applicability_rule_id",
    "applicability",
    "applicability_justification_ref",
    "materiality_rule_id",
    "purpose_conflict_state",
    "materiality_justification_ref",
)


# ============================================================
# 06. DIAGNOSTIC INVENTORY
# ============================================================

SUFFICIENCY_REASON_CODES: Final[tuple[str, ...]] = (
    "SUFFICIENCY_CONTEXT_INVALID",
    "KNOWLEDGE_PROFILE_INVALID",
    "KNOWLEDGE_PROFILE_CONTEXT_MISMATCH",
    "KNOWLEDGE_AUTHORITY_MISMATCH",
    "KNOWLEDGE_INVENTORY_MISSING",
    "KNOWLEDGE_INVENTORY_EMPTY",
    "KNOWLEDGE_REQUIREMENT_INVALID",
    "KNOWLEDGE_REQUIREMENT_DUPLICATE",
    "KNOWLEDGE_REQUIREMENT_MISSING",
    "KNOWLEDGE_MATERIALITY_PROFILE_INVALID",
    "KNOWLEDGE_MATERIALITY_RECORD_INVALID",
    "KNOWLEDGE_MATERIALITY_RECORD_DUPLICATE",
    "KNOWLEDGE_INPUT_BINDING_INVALID",
    "KNOWLEDGE_INPUT_BINDING_MISMATCH",
    "KNOWLEDGE_BUDGET_INVALID",
    "KNOWLEDGE_WORK_BUDGET_EXHAUSTED",
    "KNOWLEDGE_INFERENCE_INCOMPLETE",
    "KNOWLEDGE_INFERENCE_RESULT_INVALID",
    "KNOWLEDGE_PROPOSITION_MISSING",
    "KNOWLEDGE_PROOF_INVALID",
    "KNOWLEDGE_EVIDENCE_TYPE_NOT_ALLOWED",
    "KNOWLEDGE_SOURCE_SCOPE_NOT_ALLOWED",
    "KNOWLEDGE_RULE_VERSION_NOT_ALLOWED",
    "KNOWLEDGE_VERIFICATION_CHECK_MISSING",
    "KNOWLEDGE_TEMPORAL_CONSTRAINT_FAILED",
    "KNOWLEDGE_THRESHOLD_NOT_MET",
    "KNOWLEDGE_PREEXISTING_CONFLICT",
    "KNOWLEDGE_PREEXISTING_BLOCKER",
    "APPLICABILITY_UNKNOWN",
    "UNSUPPORTED_NOT_APPLICABLE",
    "APPLICABLE_SUBSET_EMPTY",
    "KNOWN_REQUIRED_VALUE_MISMATCH",
    "MATERIAL_CONFLICT",
    "MATERIALITY_UNRESOLVED",
    "KNOWLEDGE_INSUFFICIENT",
    "OPPOSING_ELIGIBLE_SUPPORT",
    "REMAINING_MATERIAL_BLOCKER",
)

STANDARD_LIMITATIONS: Final[tuple[str, ...]] = (
    "Restricted synthetic knowledge evaluation only.",
    "Knowledge sufficiency is purpose-specific.",
    "Supported knowledge does not guarantee absolute truth.",
    "Authority authentication remains external.",
    "Independent origin selection is conservative.",
    "Purpose-level materiality requires independent review.",
    "Temporal restrictions are candidate local contracts.",
    "Logical counters do not establish hard resource limits.",
    "Revocation and invalidation require separate integration.",
    "No persistent audit or operating-system isolation is established.",
    "No religious ruling or financial eligibility is established.",
    "No operational or financial authority is granted.",
)


# ============================================================
# 07. GENERAL VALIDATION HELPERS
# ============================================================

def unique_codes(codes: list[str]) -> list[str]:
    return list(dict.fromkeys(codes))


def valid_positive_integer(value: object) -> bool:
    return type(value) is int and value > 0


def valid_optional_age_limit(value: object) -> bool:
    return (
        value is None
        or (
            type(value) is int
            and value >= 0
        )
    )


def parse_rule_reference(
    reference: object,
) -> tuple[str, str]:

    if not has_exact_fields(
        reference,
        RULE_REFERENCE_FIELDS,
    ):
        raise ValueError(
            "Invalid rule reference structure."
        )

    rule_id = reference["rule_id"]
    rule_version = reference["rule_version"]

    if (
        not is_valid_identifier(rule_id)
        or not is_valid_identifier(rule_version)
    ):
        raise ValueError(
            "Invalid rule identity."
        )

    return rule_id, rule_version


# ============================================================
# 08. REQUIRED DETERMINATION
#
# A known negative fact can answer a factual question.
#
# It cannot satisfy ESTABLISH_TRUE.
# ============================================================

def determination_is_satisfied(
    required_determination: str,
    proposition_state: str,
) -> bool:

    if required_determination == "DETERMINE_TRUTH":

        return proposition_state in (
            "SUPPORTED_TRUE",
            "SUPPORTED_FALSE",
        )

    if required_determination == "ESTABLISH_TRUE":

        return proposition_state == "SUPPORTED_TRUE"

    if required_determination == "ESTABLISH_FALSE":

        return proposition_state == "SUPPORTED_FALSE"

    raise ValueError(
        "Unsupported required determination."
    )


def known_value_mismatch(
    required_determination: str,
    proposition_state: str,
) -> bool:

    return (
        (
            required_determination == "ESTABLISH_TRUE"
            and proposition_state == "SUPPORTED_FALSE"
        )
        or (
            required_determination == "ESTABLISH_FALSE"
            and proposition_state == "SUPPORTED_TRUE"
        )
    )


# ============================================================
# 09. DIAGNOSTIC PRECEDENCE
#
# Precedence selects a label.
# It must not erase simultaneous reasons.
# ============================================================

def determine_sufficiency_state(
    *,
    context_valid: bool,
    material_conflict: bool,
    unmet_requirements: bool,
) -> str:

    if any(
        type(value) is not bool
        for value in (
            context_valid,
            material_conflict,
            unmet_requirements,
        )
    ):
        raise TypeError(
            "Sufficiency flags must be exact booleans."
        )

    if not context_valid:
        return INVALID_CONTEXT

    if material_conflict:
        return CONTRADICTORY

    if unmet_requirements:
        return INSUFFICIENT

    return SUFFICIENT


# ============================================================
# 10. KNOWLEDGE REQUIREMENT VALIDATION
# ============================================================

def validate_knowledge_requirement(
    requirement: object,
) -> list[str]:

    if not has_exact_fields(
        requirement,
        KNOWLEDGE_REQUIREMENT_FIELDS,
    ):
        return ["KNOWLEDGE_REQUIREMENT_INVALID"]

    identifier_fields = (
        "requirement_id",
        "proposition_id",
        "applicability_rule_id",
        "materiality_rule_id",
    )

    if not all(
        is_valid_identifier(requirement[field])
        for field in identifier_fields
    ):
        return ["KNOWLEDGE_REQUIREMENT_INVALID"]

    determination = requirement[
        "required_determination"
    ]

    if (
        type(determination) is not str
        or determination not in REQUIRED_DETERMINATIONS
    ):
        return ["KNOWLEDGE_REQUIREMENT_INVALID"]

    if not valid_positive_integer(
        requirement["minimum_independent_origins_per_sign"]
    ):
        return ["KNOWLEDGE_REQUIREMENT_INVALID"]

    if not is_identifier_list(
        requirement["allowed_source_scopes"]
    ):
        return ["KNOWLEDGE_REQUIREMENT_INVALID"]

    evidence_types = requirement[
        "allowed_evidence_types"
    ]

    if (
        not is_identifier_list(evidence_types)
        or not set(evidence_types).issubset(
            EVIDENCE_TYPES
        )
    ):
        return ["KNOWLEDGE_REQUIREMENT_INVALID"]

    allowed_rules = requirement[
        "allowed_rule_versions"
    ]

    if type(allowed_rules) is not list:
        return ["KNOWLEDGE_REQUIREMENT_INVALID"]

    try:

        rule_keys = [
            parse_rule_reference(reference)
            for reference in allowed_rules
        ]

    except (TypeError, ValueError):

        return ["KNOWLEDGE_REQUIREMENT_INVALID"]

    if len(rule_keys) != len(set(rule_keys)):
        return ["KNOWLEDGE_REQUIREMENT_INVALID"]

    if not is_identifier_list(
        requirement["required_verification_checks"]
    ):
        return ["KNOWLEDGE_REQUIREMENT_INVALID"]

    temporal = requirement["temporal_constraints"]

    if not has_exact_fields(
        temporal,
        TEMPORAL_CONSTRAINT_FIELDS,
    ):
        return ["KNOWLEDGE_REQUIREMENT_INVALID"]

    if not all(
        valid_optional_age_limit(value)
        for value in temporal.values()
    ):
        return ["KNOWLEDGE_REQUIREMENT_INVALID"]

    return []


# ============================================================
# 11. INDEPENDENT KNOWLEDGE PROFILE VALIDATION
#
# No empty inventory.
# No deriving mandatory requirements from evidence.
# ============================================================

def validate_knowledge_profile(
    profile: object,
    context: dict,
    authority_ref: str,
) -> tuple[dict, list[str]]:

    if type(profile) is not dict:

        return {}, ["KNOWLEDGE_PROFILE_INVALID"]

    if "mandatory_requirement_ids" not in profile:

        return {}, ["KNOWLEDGE_INVENTORY_MISSING"]

    if not has_exact_fields(
        profile,
        KNOWLEDGE_PROFILE_FIELDS,
    ):
        return {}, ["KNOWLEDGE_PROFILE_INVALID"]

    reasons = []

    if any(
        profile[field] != context[field]
        for field in (
            "profile_id",
            "profile_version",
            "purpose_id",
        )
    ):
        reasons.append(
            "KNOWLEDGE_PROFILE_CONTEXT_MISMATCH"
        )

    if (
        profile["fixture_authority_reference"]
        != authority_ref
    ):
        reasons.append(
            "KNOWLEDGE_AUTHORITY_MISMATCH"
        )

    mandatory = profile[
        "mandatory_requirement_ids"
    ]

    if type(mandatory) is list and not mandatory:

        reasons.append(
            "KNOWLEDGE_INVENTORY_EMPTY"
        )

        return {}, unique_codes(reasons)

    if not is_identifier_list(mandatory):

        reasons.append(
            "KNOWLEDGE_PROFILE_INVALID"
        )

        return {}, unique_codes(reasons)

    requirements = profile["requirements"]

    if type(requirements) is not list:

        reasons.append(
            "KNOWLEDGE_PROFILE_INVALID"
        )

        return {}, unique_codes(reasons)

    indexed = {}

    for requirement in requirements:

        requirement_reasons = (
            validate_knowledge_requirement(
                requirement
            )
        )

        reasons.extend(requirement_reasons)

        if requirement_reasons:
            continue

        requirement_id = requirement[
            "requirement_id"
        ]

        if requirement_id in indexed:

            reasons.append(
                "KNOWLEDGE_REQUIREMENT_DUPLICATE"
            )

            continue

        indexed[requirement_id] = requirement

    if not set(mandatory).issubset(indexed):

        reasons.append(
            "KNOWLEDGE_REQUIREMENT_MISSING"
        )

    return indexed, unique_codes(reasons)


# ============================================================
# 12. INDEPENDENT APPLICABILITY AND MATERIALITY
#
# Missing applicability remains UNKNOWN.
#
# A known exclusion requires a justification.
# Materiality cannot erase observed contradictions.
# ============================================================

def validate_materiality_profile(
    profile: object,
    requirements: dict,
    context: dict,
    authority_ref: str,
) -> tuple[dict, list[str]]:

    if not has_exact_fields(
        profile,
        MATERIALITY_PROFILE_FIELDS,
    ):
        return {}, [
            "KNOWLEDGE_MATERIALITY_PROFILE_INVALID"
        ]

    reasons = []

    if not same_representation(
        profile["context_ref"],
        context,
    ):

        reasons.append(
            "KNOWLEDGE_PROFILE_CONTEXT_MISMATCH"
        )

    if (
        profile["fixture_authority_reference"]
        != authority_ref
    ):

        reasons.append(
            "KNOWLEDGE_AUTHORITY_MISMATCH"
        )

    records = profile["records"]

    if type(records) is not list:

        reasons.append(
            "KNOWLEDGE_MATERIALITY_PROFILE_INVALID"
        )

        return {}, unique_codes(reasons)

    indexed = {}
    seen = set()

    for record in records:

        if not has_exact_fields(
            record,
            MATERIALITY_RECORD_FIELDS,
        ):

            reasons.append(
                "KNOWLEDGE_MATERIALITY_RECORD_INVALID"
            )

            continue

        requirement_id = record[
            "requirement_id"
        ]

        if (
            not is_valid_identifier(requirement_id)
            or requirement_id not in requirements
        ):

            reasons.append(
                "KNOWLEDGE_MATERIALITY_RECORD_INVALID"
            )

            continue

        if requirement_id in seen:

            reasons.append(
                "KNOWLEDGE_MATERIALITY_RECORD_DUPLICATE"
            )

            continue

        seen.add(requirement_id)

        requirement = requirements[
            requirement_id
        ]

        if any(
            record[field] != requirement[field]
            for field in (
                "applicability_rule_id",
                "materiality_rule_id",
            )
        ):

            reasons.append(
                "KNOWLEDGE_MATERIALITY_RECORD_INVALID"
            )

            continue

        applicability = record[
            "applicability"
        ]

        conflict = record[
            "purpose_conflict_state"
        ]

        if (
            type(applicability) is not str
            or applicability not in APPLICABILITY_STATES
            or type(conflict) is not str
            or conflict not in PURPOSE_CONFLICT_STATES
        ):

            reasons.append(
                "KNOWLEDGE_MATERIALITY_RECORD_INVALID"
            )

            continue

        applicability_ref = record[
            "applicability_justification_ref"
        ]

        materiality_ref = record[
            "materiality_justification_ref"
        ]

        if (
            applicability != "UNKNOWN"
            and not is_valid_identifier(
                applicability_ref
            )
        ):

            reasons.append(
                "UNSUPPORTED_NOT_APPLICABLE"
                if applicability == "NOT_APPLICABLE"
                else "KNOWLEDGE_MATERIALITY_RECORD_INVALID"
            )

            continue

        if (
            conflict != "UNRESOLVED"
            and not is_valid_identifier(
                materiality_ref
            )
        ):

            reasons.append(
                "KNOWLEDGE_MATERIALITY_RECORD_INVALID"
            )

            continue

        if any(
            value is not None
            and not is_valid_identifier(value)
            for value in (
                applicability_ref,
                materiality_ref,
            )
        ):

            reasons.append(
                "KNOWLEDGE_MATERIALITY_RECORD_INVALID"
            )

            continue

        indexed[requirement_id] = record.copy()

    return indexed, unique_codes(reasons)


# ============================================================
# 13. KNOWLEDGE INPUT BINDING
#
# The expected digest must be independently established.
#
# The inference binding already covers its own input
# snapshot, manifests, policies, rules and budget.
# ============================================================

def build_knowledge_input_binding(
    *,
    context: dict,
    knowledge_profile: dict,
    materiality_profile: dict,
    expected_inference_binding: str,
    maximum_sufficiency_work_units: int,
) -> str:

    return build_digest({
        "binding_version": "QHT-KNOWLEDGE-INPUT-0.1",

        "context": context,

        "knowledge_profile": knowledge_profile,

        "materiality_profile": materiality_profile,

        "expected_inference_binding": (
            expected_inference_binding
        ),

        "maximum_sufficiency_work_units": (
            maximum_sufficiency_work_units
        ),
    })


# ============================================================
# 14. EVIDENCE AND VERIFICATION INDEXES
#
# These indexes are constructed only after a complete
# successful local inference evaluation.
#
# They are not independent authentication mechanisms.
# ============================================================

def build_evidence_index(
    evidence_records: list,
    budget: dict,
) -> dict:

    indexed = {}

    for record in evidence_records:

        charge_work(budget)

        key = validate_evidence_identity(
            record
        )

        if key in indexed:

            if not same_representation(
                indexed[key],
                record,
            ):
                raise ValueError(
                    "Conflicting evidence identity."
                )

            continue

        indexed[key] = record

    return indexed


def build_verification_index(
    response_bundles: list,
    budget: dict,
) -> dict:

    indexed = {}

    for bundle in response_bundles:

        charge_work(budget)

        key = parse_evidence_reference(
            bundle["evidence_ref"]
        )

        if key in indexed:

            raise ValueError(
                "Duplicate response bundle."
            )

        responses = {}

        for response in bundle["responses"]:

            charge_work(budget)

            # Invalid responses cannot establish a
            # verification check for sufficiency.

            if type(response) is not dict:
                continue

            response_id = response.get(
                "response_id"
            )

            if not is_valid_identifier(
                response_id
            ):
                continue

            if response_id in responses:

                raise ValueError(
                    "Duplicate verification response."
                )

            responses[response_id] = response

        indexed[key] = responses

    return indexed


# ============================================================
# 15. REQUIREMENT-SPECIFIC TEMPORAL RESTRICTIONS
#
# Explicit None means no additional age limit.
#
# Base admission expiry restrictions remain mandatory.
# ============================================================

def evaluate_temporal_constraints(
    evidence: dict,
    requirement: dict,
    evaluation_at,
) -> bool:

    constraints = requirement[
        "temporal_constraints"
    ]

    try:

        available_at = parse_explicit_utc(
            evidence["available_at"]
        )

        verified_at = parse_explicit_utc(
            evidence["verified_at"]
        )

        valid_until = parse_explicit_utc(
            evidence["valid_until"]
        )

    except (
        TypeError,
        ValueError,
        OverflowError,
        KeyError,
    ):

        return False

    if not (
        available_at
        <= verified_at
        <= evaluation_at
        < valid_until
    ):

        return False

    available_age = (
        evaluation_at - available_at
    ).total_seconds()

    verification_age = (
        evaluation_at - verified_at
    ).total_seconds()

    available_limit = constraints[
        "maximum_available_age_seconds"
    ]

    verification_limit = constraints[
        "maximum_verification_age_seconds"
    ]

    if (
        available_limit is not None
        and available_age > available_limit
    ):

        return False

    if (
        verification_limit is not None
        and verification_age > verification_limit
    ):

        return False

    return True


# ============================================================
# 16. REQUIREMENT-SPECIFIC VERIFICATION CHECKS
#
# Only PASS responses count for this candidate.
#
# NOT_APPLICABLE is not silently treated as PASS.
# ============================================================

def required_checks_are_satisfied(
    evidence_key: tuple,
    evidence: dict,
    required_checks: list[str],
    verification_index: dict,
    proof_verification_refs: set,
    budget: dict,
) -> bool:

    responses = verification_index.get(
        evidence_key,
        {},
    )

    passed_checks = set()

    for reference in evidence["verification_checks"]:

        charge_work(budget)

        if reference not in proof_verification_refs:
            continue

        response = responses.get(reference)

        if response is None:
            continue

        if response.get("result") != "PASS":
            continue

        check_id = response.get("check_id")

        if not is_valid_identifier(check_id):
            continue

        passed_checks.add(check_id)

    return set(required_checks).issubset(
        passed_checks
    )


# ============================================================
# 17. PROOF ELIGIBILITY FOR A KNOWLEDGE REQUIREMENT
#
# A generally admitted proof may still fail a
# stricter purpose-specific knowledge requirement.
# ============================================================

def evaluate_proof_eligibility(
    proof: dict,
    requirement: dict,
    evidence_index: dict,
    verification_index: dict,
    catalog: dict,
    source_index: dict,
    evaluation_at,
    budget: dict,
) -> list[str]:

    charge_work(budget)

    reasons = []

    if (
        proof["signed_key"]["proposition_id"]
        != requirement["proposition_id"]
    ):

        return ["KNOWLEDGE_PROOF_INVALID"]

    if proof["proof_type"] not in requirement[
        "allowed_evidence_types"
    ]:

        reasons.append(
            "KNOWLEDGE_EVIDENCE_TYPE_NOT_ALLOWED"
        )

    if not is_identifier_list(
        proof["root_origin_ids"]
    ):

        reasons.append(
            "KNOWLEDGE_PROOF_INVALID"
        )

    if not proof["evidence_refs"]:

        reasons.append(
            "KNOWLEDGE_PROOF_INVALID"
        )

    allowed_rules = {
        parse_rule_reference(reference)
        for reference in requirement[
            "allowed_rule_versions"
        ]
    }

    if (
        proof["proof_type"] == "DERIVED"
        and not proof["rule_refs"]
    ):

        reasons.append(
            "KNOWLEDGE_PROOF_INVALID"
        )

    for reference in proof["rule_refs"]:

        charge_work(budget)

        if (
            parse_rule_reference(reference)
            not in allowed_rules
        ):

            reasons.append(
                "KNOWLEDGE_RULE_VERSION_NOT_ALLOWED"
            )

    verification_refs = set(
        proof["verification_refs"]
    )

    for reference in proof["evidence_refs"]:

        charge_work(budget)

        key = parse_evidence_reference(
            reference
        )

        evidence = evidence_index.get(key)

        if evidence is None:

            reasons.append(
                "KNOWLEDGE_PROOF_INVALID"
            )

            continue

        root_proposition = catalog.get(
            evidence["proposition_id"]
        )

        source = source_index.get((
            evidence["source_id"],
            evidence["source_version"],
        ))

        if root_proposition is None or source is None:

            reasons.append(
                "KNOWLEDGE_PROOF_INVALID"
            )

            continue

        scope_id = root_proposition[
            "scope_id"
        ]

        if (
            scope_id not in requirement[
                "allowed_source_scopes"
            ]
            or scope_id not in source[
                "allowed_claim_scopes"
            ]
        ):

            reasons.append(
                "KNOWLEDGE_SOURCE_SCOPE_NOT_ALLOWED"
            )

        if not required_checks_are_satisfied(
            key,
            evidence,
            requirement[
                "required_verification_checks"
            ],
            verification_index,
            verification_refs,
            budget,
        ):

            reasons.append(
                "KNOWLEDGE_VERIFICATION_CHECK_MISSING"
            )

        if not evaluate_temporal_constraints(
            evidence,
            requirement,
            evaluation_at,
        ):

            reasons.append(
                "KNOWLEDGE_TEMPORAL_CONSTRAINT_FAILED"
            )

    return unique_codes(reasons)


# ============================================================
# 18. FILTERED SIGNED SUPPORT
#
# Preserve every rejected proof and its reasons.
#
# Multiple derivations sharing roots cannot inflate
# independent corroboration.
# ============================================================

def evaluate_requirement_support(
    requirement: dict,
    proofs: list[dict],
    evidence_index: dict,
    verification_index: dict,
    catalog: dict,
    source_index: dict,
    evaluation_at,
    budget: dict,
) -> dict:

    eligible = []
    rejected = []

    for proof in proofs:

        charge_work(budget)

        if (
            proof["signed_key"]["proposition_id"]
            != requirement["proposition_id"]
        ):
            continue

        reasons = evaluate_proof_eligibility(
            proof,
            requirement,
            evidence_index,
            verification_index,
            catalog,
            source_index,
            evaluation_at,
            budget,
        )

        if reasons:

            rejected.append({
                "proof_id": proof["proof_id"],
                "reason_codes": reasons,
            })

        else:

            eligible.append(proof)

    threshold = requirement[
        "minimum_independent_origins_per_sign"
    ]

    selected_by_sign = {}

    for sign in ("TRUE", "FALSE"):

        candidates = [
            proof
            for proof in eligible
            if proof["signed_key"]["sign"] == sign
        ]

        selected = select_disjoint_proofs(
            candidates,
            budget,
        )

        direct_selected = select_disjoint_proofs(
            [
                proof
                for proof in candidates
                if proof["proof_type"] == "DIRECT"
            ],
            budget,
        )

        # Adding derived proofs must not reduce the
        # conservative direct-observation lower bound.

        if len(direct_selected) > len(selected):

            selected = direct_selected

        selected_by_sign[sign] = selected

    positive = selected_by_sign["TRUE"]
    negative = selected_by_sign["FALSE"]

    positive_support = len(positive) >= threshold
    negative_support = len(negative) >= threshold

    state = determine_proposition_state(
        positive_support,
        negative_support,
    )

    selected_proofs = [
        *positive,
        *negative,
    ]

    evidence_keys = set()

    for proof in selected_proofs:

        for reference in proof["evidence_refs"]:

            charge_work(budget)

            evidence_keys.add(
                parse_evidence_reference(reference)
            )

    return {
        "proposition_state": state,

        "positive_support": positive_support,

        "negative_support": negative_support,

        "positive_support_count": len(positive),

        "negative_support_count": len(negative),

        "required_threshold": threshold,

        "eligible_proof_ids": sorted(
            proof["proof_id"]
            for proof in eligible
        ),

        "selected_proof_ids": sorted(
            proof["proof_id"]
            for proof in selected_proofs
        ),

        "selected_evidence_refs": [
            build_evidence_reference(key)
            for key in sorted(evidence_keys)
        ],

        "rejected_proofs": rejected,

        "support_count_is_lower_bound": True,
    }


# ============================================================
# 19. REQUIREMENT DIAGNOSTIC RECORD
# ============================================================

def build_requirement_diagnostic(
    requirement: dict,
    *,
    status: str,
    applicability: str,
    reasons: list[str],
    materiality_record: dict | None = None,
    proposition_result: dict | None = None,
    filtered_support: dict | None = None,
    material_conflict: bool = False,
) -> dict:

    return {
        "requirement_id": requirement[
            "requirement_id"
        ],

        "proposition_id": requirement[
            "proposition_id"
        ],

        "required_determination": requirement[
            "required_determination"
        ],

        "applicability": applicability,

        "status": status,

        "satisfied": status == "SATISFIED",

        "material_conflict": material_conflict,

        "original_proposition_state": (
            proposition_result["proposition_state"]
            if proposition_result is not None
            else None
        ),

        "requirement_specific_support": filtered_support,

        "applicability_and_materiality": (
            materiality_record.copy()
            if materiality_record is not None
            else None
        ),

        "blocking_reason_codes": unique_codes(
            reasons
        ),

        "execution_authorized": False,
    }


# ============================================================
# 20. SINGLE MANDATORY REQUIREMENT EVALUATION
#
# Unknown applicability does not satisfy a requirement.
#
# Existing contradictions cannot be erased by filtering
# unfavorable evidence from the support inventory.
# ============================================================

def evaluate_knowledge_requirement(
    requirement: dict,
    materiality_record: dict | None,
    proposition_results: dict,
    proofs: list[dict],
    evidence_index: dict,
    verification_index: dict,
    catalog: dict,
    source_index: dict,
    evaluation_at,
    budget: dict,
) -> dict:

    charge_work(budget)

    proposition = proposition_results.get(
        requirement["proposition_id"]
    )

    if materiality_record is None:

        applicability = "UNKNOWN"
        purpose_conflict = "UNRESOLVED"

    else:

        applicability = materiality_record[
            "applicability"
        ]

        purpose_conflict = materiality_record[
            "purpose_conflict_state"
        ]

    # An independently established exclusion is retained
    # in the diagnostic inventory, never counted as PASS.

    if applicability == "NOT_APPLICABLE":

        return build_requirement_diagnostic(
            requirement,

            status="NOT_APPLICABLE",

            applicability=applicability,

            reasons=[],

            materiality_record=materiality_record,

            proposition_result=proposition,
        )

    reasons = []

    if applicability == "UNKNOWN":

        reasons.append(
            "APPLICABILITY_UNKNOWN"
        )

    material_conflict = (
        purpose_conflict == "MATERIAL_CONFLICT"
    )

    if material_conflict:

        reasons.append(
            "MATERIAL_CONFLICT"
        )

    if purpose_conflict == "UNRESOLVED":

        reasons.append(
            "MATERIALITY_UNRESOLVED"
        )

    filtered = None

    if proposition is None:

        reasons.append(
            "KNOWLEDGE_PROPOSITION_MISSING"
        )

    else:

        if proposition["current_context_valid"] is not True:

            raise ValueError(
                "Invalid proposition context."
            )

        filtered = evaluate_requirement_support(
            requirement,
            proofs,
            evidence_index,
            verification_index,
            catalog,
            source_index,
            evaluation_at,
            budget,
        )

        opposition = proposition[
            "opposition"
        ]

        if opposition["material_conflict_present"]:

            material_conflict = True

            reasons.append(
                "MATERIAL_CONFLICT"
            )

        if opposition[
            "unresolved_opposition_materiality"
        ]:

            reasons.append(
                "MATERIALITY_UNRESOLVED"
            )

        # Conservative candidate policy:
        # Two qualifying signs for a mandatory proposition
        # constitute a contradiction requiring resolution.

        if (
            proposition["proposition_state"]
            == "CONFLICTED"
            or filtered["proposition_state"]
            == "CONFLICTED"
        ):

            material_conflict = True

            reasons.extend([
                "KNOWLEDGE_PREEXISTING_CONFLICT",
                "OPPOSING_ELIGIBLE_SUPPORT",
            ])

        if proposition["blocking_reason_codes"]:

            reasons.append(
                "KNOWLEDGE_PREEXISTING_BLOCKER"
            )

            reasons.extend(
                proposition["blocking_reason_codes"]
            )

        state = filtered["proposition_state"]

        determination = requirement[
            "required_determination"
        ]

        if known_value_mismatch(
            determination,
            state,
        ):

            reasons.append(
                "KNOWN_REQUIRED_VALUE_MISMATCH"
            )

        elif not determination_is_satisfied(
            determination,
            state,
        ):

            reasons.append(
                "KNOWLEDGE_THRESHOLD_NOT_MET"
            )

    if material_conflict:

        status = "CONTRADICTORY"

    elif applicability == "UNKNOWN":

        status = "APPLICABILITY_UNKNOWN"

    elif reasons:

        status = "UNSATISFIED"

    else:

        status = "SATISFIED"

    return build_requirement_diagnostic(
        requirement,

        status=status,

        applicability=applicability,

        reasons=reasons,

        materiality_record=materiality_record,

        proposition_result=proposition,

        filtered_support=filtered,

        material_conflict=material_conflict,
    )


# ============================================================
# 21. MANDATORY REQUIREMENT AGGREGATION
#
# No weighted compensation.
# No empty-pass behavior.
# ============================================================

def aggregate_requirement_diagnostics(
    diagnostics: list[dict],
) -> tuple[str, list[str]]:

    if not diagnostics:

        return INVALID_CONTEXT, [
            "KNOWLEDGE_INVENTORY_EMPTY"
        ]

    applicable = [
        record
        for record in diagnostics
        if record["applicability"] == "APPLICABLE"
    ]

    unresolved = [
        record
        for record in diagnostics
        if record["applicability"] == "UNKNOWN"
    ]

    reasons = []

    for record in diagnostics:

        reasons.extend(
            record["blocking_reason_codes"]
        )

    if not applicable and not unresolved:

        reasons.append(
            "APPLICABLE_SUBSET_EMPTY"
        )

        return INVALID_CONTEXT, unique_codes(
            reasons
        )

    material_conflict = any(
        record["material_conflict"] is True
        for record in diagnostics
    )

    unmet = any(
        record["status"] not in (
            "SATISFIED",
            "NOT_APPLICABLE",
        )
        for record in diagnostics
    )

    if unmet:

        reasons.append(
            "KNOWLEDGE_INSUFFICIENT"
        )

    state = determine_sufficiency_state(
        context_valid=True,
        material_conflict=material_conflict,
        unmet_requirements=unmet,
    )

    return state, unique_codes(reasons)


# ============================================================
# 22. VERSIONED CONTEXT REFERENCE
# ============================================================

def build_context_reference(
    context: dict | None,
    identity_field: str,
    version_field: str,
) -> dict | None:

    if context is None:
        return None

    return {
        identity_field: context[identity_field],

        version_field: context[version_field],
    }


# ============================================================
# 23. NON-OPERATIONAL SUFFICIENCY RESULT
#
# A result fingerprint is not an audit signature.
# ============================================================

def build_sufficiency_result(
    *,
    state: str,
    reasons: list[str],
    context: dict | None = None,
    proposition_results: list | None = None,
    requirement_diagnostics: list | None = None,
    proof_inventory: list | None = None,
    evaluation_complete: bool = False,
    budget: dict | None = None,
    input_binding: str | None = None,
    inference_diagnostics: list | None = None,
) -> dict:

    if state not in SUFFICIENCY_PRECEDENCE:

        raise ValueError(
            "Unsupported sufficiency state."
        )

    diagnostics = list(
        requirement_diagnostics or []
    )

    if state == SUFFICIENT:

        if (
            context is None
            or evaluation_complete is not True
            or not diagnostics
            or not any(
                item["status"] == "SATISFIED"
                for item in diagnostics
            )
            or any(
                item["status"] not in (
                    "SATISFIED",
                    "NOT_APPLICABLE",
                )
                for item in diagnostics
            )
            or reasons
        ):

            raise ValueError(
                "Unjustified sufficient result."
            )

    evidence_keys = set()
    proof_ids = set()

    for proof in proof_inventory or []:

        proof_ids.add(proof["proof_id"])

        for reference in proof["evidence_refs"]:

            evidence_keys.add(
                parse_evidence_reference(reference)
            )

    valid_context = (
        context is not None
        and state != INVALID_CONTEXT
    )

    # Invalid contexts never issue fresh proposition
    # determinations.

    visible_propositions = (
        list(proposition_results or [])
        if valid_context
        else []
    )

    result = {
        "module_id": MODULE_ID,

        "module_version": MODULE_VERSION,

        "contract_status": CONTRACT_STATUS,

        "context_id": (
            context["context_id"]
            if context is not None
            else None
        ),

        "input_snapshot_ref": build_context_reference(
            context,
            "input_snapshot_id",
            "input_snapshot_version",
        ),

        "profile_ref": build_context_reference(
            context,
            "profile_id",
            "profile_version",
        ),

        "policy_ref": build_context_reference(
            context,
            "synthetic_policy_id",
            "synthetic_policy_version",
        ),

        "rule_set_ref": build_context_reference(
            context,
            "rule_set_id",
            "rule_set_version",
        ),

        "proposition_results": visible_propositions,

        "requirement_diagnostics": diagnostics,

        "sufficiency_state": state,

        "current_context_valid": valid_context,

        "blocking_reason_codes": unique_codes(
            reasons
        ),

        "evidence_and_derivation_refs": {
            "evidence_refs": [
                build_evidence_reference(key)
                for key in sorted(evidence_keys)
            ],

            "proof_ids": sorted(proof_ids),
        },

        "input_binding": input_binding,

        "inference_diagnostic_reason_codes": list(
            inference_diagnostics or []
        ),

        "evaluation_complete": evaluation_complete,

        "knowledge_sufficiency_established_within_fixture": (
            state == SUFFICIENT
            and evaluation_complete is True
        ),

        "resource_budget": describe_budget(
            budget
        ),

        "limitations": list(
            STANDARD_LIMITATIONS
        ),

        "synthetic_only": True,

        "execution_authorized": False,

        "financial_execution_authorized": False,

        "religious_eligibility_established": False,

        "authority_authentication_established": False,

        "runtime_security_established": False,
    }

    return {
        "result_id": build_digest(result),
        **result,
    }


# ============================================================
# 24. MAIN KNOWLEDGE SUFFICIENCY PIPELINE
#
# The function reevaluates inference locally.
#
# It never accepts a caller's unsupported claim that
# knowledge is already sufficient.
# ============================================================

def evaluate_knowledge_sufficiency(
    *,
    context: object,
    trusted_configuration: object,
    source_manifest: object,
    verification_profile: object,
    support_policies: object,
    evidence_records: object,
    response_bundles: object,
    rule_manifest: object,
    knowledge_profile: object,
    materiality_profile: object,
    expected_inference_binding: object,
    expected_knowledge_binding: object,
    maximum_inference_work_units: object,
    maximum_sufficiency_work_units: object,
    material_integrity_status: object = "UNKNOWN",
) -> dict:

    # --------------------------------------------------------
    # Stage 1: Explicit resource budget.
    # --------------------------------------------------------

    try:

        budget = build_work_budget(
            maximum_sufficiency_work_units
        )

    except (TypeError, ValueError):

        return build_sufficiency_result(
            state=INVALID_CONTEXT,
            reasons=["KNOWLEDGE_BUDGET_INVALID"],
        )

    # --------------------------------------------------------
    # Stage 2: Common context verification.
    # --------------------------------------------------------

    context_result = validate_context(
        context,
        trusted_configuration,
        material_integrity_status=(
            material_integrity_status
        ),
    )

    if context_result["current_context_valid"] is not True:

        return build_sufficiency_result(
            state=INVALID_CONTEXT,

            reasons=[
                "SUFFICIENCY_CONTEXT_INVALID",
                *context_result["blocking_reason_codes"],
            ],

            budget=budget,
        )

    current_context = context_result[
        "context_ref"
    ]

    authority_ref = context_result[
        "fixture_authority_reference"
    ]

    diagnostics = []
    validated_requirements = {}
    mandatory_ids = []
    materiality_index = {}
    inference = None
    actual_binding = None
    common_validated = False
    stage_reasons = []

    def invalid(reasons: list[str]) -> dict:

        return build_sufficiency_result(
            state=INVALID_CONTEXT,

            reasons=reasons,

            context=current_context,

            requirement_diagnostics=diagnostics,

            budget=budget,

            input_binding=actual_binding,
        )

    try:

        charge_work(budget)

        # ----------------------------------------------------
        # Stage 3: Independent mandatory knowledge profile.
        # ----------------------------------------------------

        validated_requirements, profile_reasons = (
            validate_knowledge_profile(
                knowledge_profile,
                current_context,
                authority_ref,
            )
        )

        if profile_reasons:

            return invalid(profile_reasons)

        mandatory_ids = sorted(
            knowledge_profile[
                "mandatory_requirement_ids"
            ]
        )

        charge_work(
            budget,
            len(validated_requirements),
        )

        # ----------------------------------------------------
        # Stage 4: Applicability and materiality records.
        # ----------------------------------------------------

        materiality_index, materiality_reasons = (
            validate_materiality_profile(
                materiality_profile,
                validated_requirements,
                current_context,
                authority_ref,
            )
        )

        if materiality_reasons:

            return invalid(
                materiality_reasons
            )

        charge_work(
            budget,
            1 + len(materiality_index),
        )

        # ----------------------------------------------------
        # Stage 5: Independently frozen input binding.
        # ----------------------------------------------------

        if (
            not is_valid_binding(
                expected_knowledge_binding
            )
            or not is_valid_binding(
                expected_inference_binding
            )
        ):

            return invalid([
                "KNOWLEDGE_INPUT_BINDING_INVALID"
            ])

        try:

            actual_binding = (
                build_knowledge_input_binding(
                    context=current_context,

                    knowledge_profile=knowledge_profile,

                    materiality_profile=materiality_profile,

                    expected_inference_binding=(
                        expected_inference_binding
                    ),

                    maximum_sufficiency_work_units=(
                        maximum_sufficiency_work_units
                    ),
                )
            )

        except (
            TypeError,
            ValueError,
            OverflowError,
            RecursionError,
        ):

            return invalid([
                "KNOWLEDGE_INPUT_BINDING_INVALID"
            ])

        if actual_binding != expected_knowledge_binding:

            return invalid([
                "KNOWLEDGE_INPUT_BINDING_MISMATCH"
            ])

        # ----------------------------------------------------
        # Stage 6: Reevaluate grounded inference.
        # ----------------------------------------------------

        charge_work(budget)

        inference = evaluate_inference(
            context=current_context,

            trusted_configuration=(
                trusted_configuration
            ),

            source_manifest=source_manifest,

            verification_profile=verification_profile,

            support_policies=support_policies,

            evidence_records=evidence_records,

            response_bundles=response_bundles,

            rule_manifest=rule_manifest,

            expected_input_binding=(
                expected_inference_binding
            ),

            maximum_work_units=(
                maximum_inference_work_units
            ),

            material_integrity_status=(
                material_integrity_status
            ),
        )

        if (
            inference.get("execution_authorized")
            is not False
            or inference.get("synthetic_only")
            is not True
        ):

            return invalid([
                "KNOWLEDGE_INFERENCE_RESULT_INVALID"
            ])

        stage_reasons = list(
            inference["blocking_reason_codes"]
        )

        if inference["current_context_valid"] is not True:

            return invalid([
                "KNOWLEDGE_INFERENCE_RESULT_INVALID",
                *stage_reasons,
            ])

        common_validated = True

        if inference["evaluation_complete"] is not True:

            diagnostics = [
                build_requirement_diagnostic(
                    validated_requirements[requirement_id],

                    status="NOT_EVALUATED",

                    applicability=materiality_index.get(
                        requirement_id,
                        {},
                    ).get(
                        "applicability",
                        "UNKNOWN",
                    ),

                    reasons=[
                        "KNOWLEDGE_INFERENCE_INCOMPLETE"
                    ],

                    materiality_record=materiality_index.get(
                        requirement_id
                    ),
                )
                for requirement_id in mandatory_ids
            ]

            return build_sufficiency_result(
                state=INSUFFICIENT,

                reasons=[
                    "KNOWLEDGE_INFERENCE_INCOMPLETE",
                    *stage_reasons,
                ],

                context=current_context,

                requirement_diagnostics=diagnostics,

                budget=budget,

                input_binding=actual_binding,
            )

        if (
            inference.get("fresh_determination_issued")
            is not True
            or inference.get("input_binding")
            != expected_inference_binding
            or not same_representation(
                inference.get("context_ref"),
                current_context,
            )
            or stage_reasons
        ):

            return invalid([
                "KNOWLEDGE_INFERENCE_RESULT_INVALID",
                *stage_reasons,
            ])

        # ----------------------------------------------------
        # Stage 7: Index complete current reasoning results.
        # ----------------------------------------------------

        proposition_results = {}

        for result in inference[
            "proposition_results"
        ]:

            charge_work(budget)

            proposition_id = result[
                "proposition_id"
            ]

            if (
                proposition_id in proposition_results
                or result["current_context_valid"]
                is not True
                or result.get("execution_authorized")
                is not False
                or result["context_id"]
                != current_context["context_id"]
                or result["purpose_id"]
                != current_context["purpose_id"]
            ):

                return invalid([
                    "KNOWLEDGE_INFERENCE_RESULT_INVALID"
                ])

            proposition_results[
                proposition_id
            ] = result

        proofs = inference[
            "proof_inventory"
        ]

        seen_proofs = set()

        for proof in proofs:

            charge_work(budget)

            proof_id = proof["proof_id"]

            if (
                proof_id in seen_proofs
                or proof["input_binding"]
                != expected_inference_binding
                or proof["context_id"]
                != current_context["context_id"]
                or proof["signed_key"]["proposition_id"]
                not in proposition_results
            ):

                return invalid([
                    "KNOWLEDGE_PROOF_INVALID"
                ])

            seen_proofs.add(proof_id)

        evidence_index = build_evidence_index(
            evidence_records,
            budget,
        )

        verification_index = build_verification_index(
            response_bundles,
            budget,
        )

        catalog = {
            item["proposition_id"]: item
            for item in verification_profile[
                "proposition_catalog"
            ]
        }

        source_index = {
            (
                item["source_id"],
                item["source_version"],
            ): item
            for item in source_manifest
        }

        evaluation_at = parse_explicit_utc(
            current_context["evaluation_at"]
        )

        # ----------------------------------------------------
        # Stage 8: Evaluate every mandatory requirement.
        # ----------------------------------------------------

        for requirement_id in mandatory_ids:

            diagnostic = evaluate_knowledge_requirement(
                validated_requirements[
                    requirement_id
                ],

                materiality_index.get(
                    requirement_id
                ),

                proposition_results,

                proofs,

                evidence_index,

                verification_index,

                catalog,

                source_index,

                evaluation_at,

                budget,
            )

            diagnostics.append(
                diagnostic
            )

        # ----------------------------------------------------
        # Stage 9: Non-compensatory aggregation.
        # ----------------------------------------------------

        state, reasons = (
            aggregate_requirement_diagnostics(
                diagnostics
            )
        )

        # ----------------------------------------------------
        # Stage 10: Return final synthetic knowledge result.
        # ----------------------------------------------------

        return build_sufficiency_result(
            state=state,

            reasons=reasons,

            context=current_context,

            proposition_results=(
                inference["proposition_results"]
            ),

            requirement_diagnostics=diagnostics,

            proof_inventory=proofs,

            evaluation_complete=True,

            budget=budget,

            input_binding=actual_binding,

            inference_diagnostics=inference.get(
                "diagnostic_reason_codes",
                [],
            ),
        )

    except TimeoutError as error:

        if str(error) != (
            "INFERENCE_WORK_BUDGET_EXHAUSTED"
        ):

            raise

        completed_ids = {
            record["requirement_id"]
            for record in diagnostics
        }

        # Preserve incomplete obligations.
        # Do not allow interrupted processing to appear
        # as a completed favorable evaluation.

        for requirement_id in mandatory_ids:

            if requirement_id in completed_ids:
                continue

            diagnostics.append(
                build_requirement_diagnostic(
                    validated_requirements[
                        requirement_id
                    ],

                    status="NOT_EVALUATED",

                    applicability=materiality_index.get(
                        requirement_id,
                        {},
                    ).get(
                        "applicability",
                        "UNKNOWN",
                    ),

                    reasons=[
                        "KNOWLEDGE_WORK_BUDGET_EXHAUSTED"
                    ],

                    materiality_record=materiality_index.get(
                        requirement_id
                    ),
                )
            )

        reasons = [
            "KNOWLEDGE_WORK_BUDGET_EXHAUSTED",
            *stage_reasons,
        ]

        for record in diagnostics:

            reasons.extend(
                record["blocking_reason_codes"]
            )

        state = determine_sufficiency_state(
            context_valid=common_validated,

            material_conflict=any(
                record["material_conflict"] is True
                for record in diagnostics
            ),

            unmet_requirements=True,
        )

        return build_sufficiency_result(
            state=state,

            reasons=unique_codes(reasons),

            context=current_context,

            requirement_diagnostics=diagnostics,

            budget=budget,

            input_binding=actual_binding,
        )

    except (
        TypeError,
        ValueError,
        KeyError,
        OverflowError,
        RecursionError,
    ):

        # A malformed contract or unresolved processing
        # problem cannot produce a favorable result.
        #
        # This disposition is not a confirmed root-cause
        # diagnosis. Independent evaluation remains required.

        return invalid([
            "KNOWLEDGE_INFERENCE_RESULT_INVALID",
            *stage_reasons,
        ])


# ============================================================
# 25. MODULE METADATA
# ============================================================

def get_sufficiency_metadata() -> dict:

    return {
        "module_id": MODULE_ID,

        "module_version": MODULE_VERSION,

        "architecture_id": ARCHITECTURE_ID,

        "readiness_profile": READINESS_PROFILE,

        "contract_status": CONTRACT_STATUS,

        "knowledge_profile_fields": list(
            KNOWLEDGE_PROFILE_FIELDS
        ),

        "knowledge_requirement_fields": list(
            KNOWLEDGE_REQUIREMENT_FIELDS
        ),

        "required_determinations": list(
            REQUIRED_DETERMINATIONS
        ),

        "sufficiency_precedence": list(
            SUFFICIENCY_PRECEDENCE
        ),

        "required_output_fields": list(
            SUFFICIENCY_OUTPUT_FIELDS
        ),

        "reason_codes": list(
            SUFFICIENCY_REASON_CODES
        ),

        "mandatory_constraints_compensatory": False,

        "empty_inventory_success_allowed": False,

        "unknown_applicability_success_allowed": False,

        "known_negative_can_answer_truth_question": True,

        "requires_explicit_resource_budget": True,

        "requires_external_dependencies": False,

        "uses_system_clock": False,

        "hard_resource_enforcement_established": False,

        "authority_authentication_established": False,

        "runtime_security_established": False,

        "research_approval_implied": False,

        "synthetic_only": True,

        "execution_authorized": False,
    }


# ============================================================
# END OF QHT KNOWLEDGE SUFFICIENCY ENGINE
# ============================================================
