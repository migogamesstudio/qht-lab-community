
"""
QHT Lab - Proposition Reasoning Engine.

Module: qht.reasoning.propositions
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

Methodological inspiration:
    Verification before judgment.
    Recognition of the limits of knowledge.
    Objective evaluation of opposing evidence.
    Preservation of uncertainty.
    Accountability and traceability.

Responsibilities:
    Evaluate exact proposition identities.
    Reevaluate direct evidence admission.
    Separate positive and negative support.
    Prevent duplicated origin inflation.
    Preserve unresolved material opposition.
    Produce four-state epistemic determinations.

Preconditions:
    Bounded JSON parsing has been performed.
    Duplicate JSON properties have been rejected.
    Trusted configurations and fixture policies are
    obtained from separately governed authorities.
    Inputs remain unchanged during evaluation.

Restrictions:
    Synthetic direct observations only.
    No closed-world inference.
    No arbitrary inference from contradiction.
    No financial decisions or execution.
    No automatic policy modification.
    No external source authentication claim.

The four-state model expresses eligible support,
not absolute truth or statistical probability.
"""

from hashlib import sha256
from typing import Final

from ..core.contracts import (
    UNKNOWN,
    SUPPORTED_TRUE,
    SUPPORTED_FALSE,
    CONFLICTED,
    SIGN_TRUE,
    SIGN_FALSE,
    ADMITTED,
    VERIFIED,
    PROPOSITION_SIGNS,
    require_boolean,
    require_positive_integer,
    build_restricted_boundary,
)

from ..core.context import (
    validate_context,
    parse_explicit_utc,
)

from ..evidence.identity import (
    EvidenceKey,
    SOURCE_MANIFEST_REQUIRED_FIELDS,
    validate_revision_lineage,
    validate_evidence_identity,
    build_evidence_reference,
    parse_evidence_reference,
    build_comparison_representation,
    is_valid_identifier,
)

from ..evidence.admission import (
    PROPOSITION_REQUIRED_FIELDS,
    VERIFICATION_PROFILE_FIELDS,
    evaluate_admission,
    validate_verification_profile,
    resolve_proposition,
    has_exact_fields,
    is_identifier_list,
    is_limitations_list,
)


# ============================================================
# 01. MODULE IDENTITY
# ============================================================

MODULE_ID: Final[str] = "QHT-REASONING-PROPOSITIONS"

MODULE_VERSION: Final[str] = "0.1.0"

ARCHITECTURE_ID: Final[str] = "QHT-AR-002"

READINESS_PROFILE: Final[str] = "QHT-MC005-RP002"

CONTRACT_STATUS: Final[str] = "CANDIDATE_UNAPPROVED"


# ============================================================
# 02. INHERITED FOUR-STATE TRUTH TABLE
#
# Source: QHT-SR-002.
#
# T and F indicate sufficient eligible support.
# They are not probabilities.
# ============================================================

PROPOSITION_TRUTH_TABLE: Final[
    tuple[tuple[bool, bool, str], ...]
] = (
    (False, False, "UNKNOWN"),
    (True, False, "SUPPORTED_TRUE"),
    (False, True, "SUPPORTED_FALSE"),
    (True, True, "CONFLICTED"),
)

DEFAULT_MINIMUM_INDEPENDENT_ORIGINS: Final[int] = 1


# ============================================================
# 03. CANDIDATE SUPPORT POLICY CONTRACT
#
# This policy must be supplied independently of the
# received evidence.
#
# No missing threshold is silently replaced by 1.
# ============================================================

SUPPORT_POLICY_FIELDS: Final[tuple[str, ...]] = (
    "context_ref",
    "proposition_id",
    "minimum_independent_origins_per_sign",
    "fixture_authority_reference",
    "input_binding",
    "materiality_records",
)

MATERIALITY_RECORD_FIELDS: Final[tuple[str, ...]] = (
    "evidence_ref",
    "materiality",
    "justification_ref",
)

MATERIALITY_STATES: Final[tuple[str, ...]] = (
    "MATERIAL",
    "NON_MATERIAL",
    "UNKNOWN",
)

RESPONSE_BUNDLE_FIELDS: Final[tuple[str, ...]] = (
    "evidence_ref",
    "responses",
)


# ============================================================
# 04. CANDIDATE DIAGNOSTIC INVENTORY
# ============================================================

PROPOSITION_REASON_CODES: Final[tuple[str, ...]] = (
    "PROPOSITION_CONTEXT_INVALID",
    "SUPPORT_POLICY_INVALID",
    "SUPPORT_POLICY_CONTEXT_MISMATCH",
    "SUPPORT_AUTHORITY_UNESTABLISHED",
    "SUPPORT_THRESHOLD_INVALID",
    "PROPOSITION_CATALOG_INVALID",
    "PROPOSITION_NOT_FOUND",
    "PROPOSITION_MANIFEST_INVALID",
    "PROPOSITION_SNAPSHOT_INVALID",
    "PROPOSITION_INPUT_BINDING_INVALID",
    "PROPOSITION_INPUT_BINDING_MISMATCH",
    "PROPOSITION_IDENTITY_CONFLICT",
    "PROPOSITION_LINEAGE_UNRESOLVED",
    "RESPONSE_BUNDLE_INVALID",
    "RESPONSE_BUNDLE_DUPLICATE",
    "RESPONSE_BUNDLE_UNEXPECTED",
    "MATERIALITY_RECORD_INVALID",
    "MATERIALITY_RECORD_DUPLICATE",
    "MATERIALITY_RECORD_UNEXPECTED",
    "ADMISSION_RESULT_INCONSISTENT",
    "ORIGIN_INDEPENDENCE_UNRESOLVED",
    "SHARED_ORIGIN_SUPPORT",
    "INSUFFICIENT_POSITIVE_SUPPORT",
    "INSUFFICIENT_NEGATIVE_SUPPORT",
    "NO_ELIGIBLE_SUPPORT",
    "OPPOSING_ELIGIBLE_SUPPORT",
    "MATERIAL_CONFLICT",
    "MATERIAL_COUNTEREVIDENCE",
    "MATERIALITY_UNRESOLVED",
    "QUARANTINED_EVIDENCE_RETAINED",
)


STANDARD_LIMITATIONS: Final[tuple[str, ...]] = (
    "Restricted synthetic proposition evaluation only.",
    "Authority authentication remains external.",
    "Input fingerprints establish fixture binding only.",
    "Signed support does not establish absolute truth.",
    "Independent origin counting is conservative.",
    "Origin independence is conditional on fixture evidence.",
    "Grounded inference requires a separate module.",
    "Knowledge sufficiency requires separate evaluation.",
    "Resource limits and isolation require external controls.",
    "No religious ruling or financial eligibility is established.",
    "No operational or financial authority is granted.",
)


# ============================================================
# 05. COMMON HELPERS
# ============================================================

def unique_codes(codes: list[str]) -> list[str]:
    """Preserve distinct reason codes in encounter order."""

    return list(dict.fromkeys(codes))


def same_representation(
    left: object,
    right: object,
) -> bool:
    """
    Compare deterministic candidate representations.

    This is not approved audit canonicalization.
    """

    return (
        build_comparison_representation(left)
        == build_comparison_representation(right)
    )


# ============================================================
# 06. FOUR-STATE LOGICAL EVALUATION
# ============================================================

def determine_proposition_state(
    positive_support: object,
    negative_support: object,
) -> str:
    """
    Evaluate two independently established support flags.

    Missing positive support is not negative support.

    This function assumes a valid evaluation context.
    Invalid contexts must not reach this determination.
    """

    positive = require_boolean(
        positive_support,
        "positive_support",
    )

    negative = require_boolean(
        negative_support,
        "negative_support",
    )

    if positive and negative:
        return CONFLICTED

    if positive:
        return SUPPORTED_TRUE

    if negative:
        return SUPPORTED_FALSE

    return UNKNOWN


# ============================================================
# 07. INDEPENDENT INPUT BINDING
#
# The expected binding must originate independently.
#
# Recomputing a digest over received data and trusting
# that same digest would not establish integrity.
# ============================================================

def build_proposition_input_binding(
    context: dict,
    source_manifest: list,
    verification_profile: dict,
    evidence_records: list,
    response_bundles: list,
) -> str:
    """
    Bind all relevant synthetic input collections.

    The independently designated fixture authority
    must establish the expected binding before evaluation.
    """

    payload = {
        "binding_version": "QHT-PROPOSITION-INPUT-0.1",
        "context": context,
        "source_manifest": source_manifest,
        "verification_profile": verification_profile,
        "evidence_records": evidence_records,
        "response_bundles": response_bundles,
    }

    representation = build_comparison_representation(
        payload
    )

    return sha256(
        representation.encode("utf-8")
    ).hexdigest()


def is_valid_binding(value: object) -> bool:
    """Require an exact lowercase SHA-256 representation."""

    return (
        type(value) is str
        and len(value) == 64
        and all(
            character in "0123456789abcdef"
            for character in value
        )
    )


# ============================================================
# 08. SUPPORT POLICY VALIDATION
# ============================================================

def validate_support_policy(
    policy: object,
    context: dict,
) -> list[str]:
    """Validate candidate independent support policy."""

    if not has_exact_fields(
        policy,
        SUPPORT_POLICY_FIELDS,
    ):
        return ["SUPPORT_POLICY_INVALID"]

    reasons = []

    if not is_valid_identifier(
        policy["proposition_id"]
    ):
        reasons.append("PROPOSITION_NOT_FOUND")

    if not is_valid_identifier(
        policy["fixture_authority_reference"]
    ):
        reasons.append(
            "SUPPORT_AUTHORITY_UNESTABLISHED"
        )

    try:

        require_positive_integer(
            policy[
                "minimum_independent_origins_per_sign"
            ],
            "minimum_independent_origins_per_sign",
        )

    except (TypeError, ValueError):

        reasons.append(
            "SUPPORT_THRESHOLD_INVALID"
        )

    try:

        context_matches = same_representation(
            policy["context_ref"],
            context,
        )

    except (
        TypeError,
        ValueError,
        OverflowError,
        RecursionError,
    ):

        context_matches = False

    if not context_matches:

        reasons.append(
            "SUPPORT_POLICY_CONTEXT_MISMATCH"
        )

    if not is_valid_binding(
        policy["input_binding"]
    ):

        reasons.append(
            "PROPOSITION_INPUT_BINDING_INVALID"
        )

    if type(policy["materiality_records"]) is not list:

        reasons.append(
            "MATERIALITY_RECORD_INVALID"
        )

    return unique_codes(reasons)


# ============================================================
# 09. SOURCE MANIFEST STRUCTURE
#
# Validate the common manifest even when no evidence
# was supplied.
#
# Expiration of one source is evaluated separately by
# the admission engine.
# ============================================================

def validate_proposition_manifest(
    manifest: object,
) -> list[str]:

    if type(manifest) is not list:
        return ["PROPOSITION_MANIFEST_INVALID"]

    seen = set()

    for entry in manifest:

        if not has_exact_fields(
            entry,
            SOURCE_MANIFEST_REQUIRED_FIELDS,
        ):
            return ["PROPOSITION_MANIFEST_INVALID"]

        if not all(
            is_valid_identifier(entry[field])
            for field in (
                "source_id",
                "source_version",
                "authority_basis",
            )
        ):
            return ["PROPOSITION_MANIFEST_INVALID"]

        key = (
            entry["source_id"],
            entry["source_version"],
        )

        if key in seen:
            return ["PROPOSITION_MANIFEST_INVALID"]

        seen.add(key)

        if not is_identifier_list(
            entry["allowed_claim_scopes"]
        ):
            return ["PROPOSITION_MANIFEST_INVALID"]

        if not is_identifier_list(
            entry["allowed_purposes"]
        ):
            return ["PROPOSITION_MANIFEST_INVALID"]

        if not is_identifier_list(
            entry["origin_ids"],
            allow_empty=True,
        ):
            return ["PROPOSITION_MANIFEST_INVALID"]

        if not is_limitations_list(
            entry["limitations"]
        ):
            return ["PROPOSITION_MANIFEST_INVALID"]

        try:

            valid_from = parse_explicit_utc(
                entry["valid_from"]
            )

            valid_until = parse_explicit_utc(
                entry["valid_until"]
            )

        except (
            TypeError,
            ValueError,
            OverflowError,
        ):

            return ["PROPOSITION_MANIFEST_INVALID"]

        if valid_from >= valid_until:
            return ["PROPOSITION_MANIFEST_INVALID"]

    return []


# ============================================================
# 10. COMMON VERIFICATION PROFILE
#
# Validate mandatory inventory independently of the
# presence or absence of observations.
# ============================================================

def validate_common_verification_profile(
    profile: object,
    context: dict,
) -> list[str]:

    if not has_exact_fields(
        profile,
        VERIFICATION_PROFILE_FIELDS,
    ):
        return ["VERIFICATION_PROFILE_INVALID"]

    # Reuse existing profile validation without creating
    # a fictional evidence observation.

    profile_reference = {
        field: profile[field]
        for field in (
            "verification_policy_id",
            "verification_policy_version",
            "schema_version",
            "normalization_version",
        )
    }

    return validate_verification_profile(
        profile,
        profile_reference,
        context,
    )


# ============================================================
# 11. RESPONSE BUNDLE INDEX
#
# Each response bundle belongs to one exact evidence
# revision.
#
# Missing bundles remain missing verification evidence.
# Duplicate or unexpected bundles invalidate the
# common response inventory.
# ============================================================

def index_response_bundles(
    bundles: object,
    known_keys: set[EvidenceKey],
) -> tuple[dict, list[str]]:

    if type(bundles) is not list:
        return {}, ["RESPONSE_BUNDLE_INVALID"]

    indexed = {}
    reasons = []

    for bundle in bundles:

        if not has_exact_fields(
            bundle,
            RESPONSE_BUNDLE_FIELDS,
        ):

            reasons.append(
                "RESPONSE_BUNDLE_INVALID"
            )

            continue

        try:

            key = parse_evidence_reference(
                bundle["evidence_ref"]
            )

        except (TypeError, ValueError):

            reasons.append(
                "RESPONSE_BUNDLE_INVALID"
            )

            continue

        if key not in known_keys:

            reasons.append(
                "RESPONSE_BUNDLE_UNEXPECTED"
            )

            continue

        if key in indexed:

            reasons.append(
                "RESPONSE_BUNDLE_DUPLICATE"
            )

            continue

        if type(bundle["responses"]) is not list:

            reasons.append(
                "RESPONSE_BUNDLE_INVALID"
            )

            continue

        indexed[key] = bundle["responses"]

    return indexed, unique_codes(reasons)


# ============================================================
# 12. INDEPENDENT MATERIALITY INVENTORY
#
# Evidence cannot declare its own materiality.
#
# Missing materiality remains UNKNOWN.
# ============================================================

def index_materiality_records(
    records: object,
    known_keys: set[EvidenceKey],
) -> tuple[dict, list[str]]:

    if type(records) is not list:
        return {}, ["MATERIALITY_RECORD_INVALID"]

    indexed = {}
    reasons = []

    for record in records:

        if not has_exact_fields(
            record,
            MATERIALITY_RECORD_FIELDS,
        ):

            reasons.append(
                "MATERIALITY_RECORD_INVALID"
            )

            continue

        try:

            key = parse_evidence_reference(
                record["evidence_ref"]
            )

        except (TypeError, ValueError):

            reasons.append(
                "MATERIALITY_RECORD_INVALID"
            )

            continue

        if key not in known_keys:

            reasons.append(
                "MATERIALITY_RECORD_UNEXPECTED"
            )

            continue

        if key in indexed:

            reasons.append(
                "MATERIALITY_RECORD_DUPLICATE"
            )

            continue

        state = record["materiality"]

        if (
            type(state) is not str
            or state not in MATERIALITY_STATES
        ):

            reasons.append(
                "MATERIALITY_RECORD_INVALID"
            )

            continue

        justification = record["justification_ref"]

        if state != "UNKNOWN":

            if not is_valid_identifier(
                justification
            ):

                reasons.append(
                    "MATERIALITY_RECORD_INVALID"
                )

                continue

        elif (
            justification is not None
            and not is_valid_identifier(
                justification
            )
        ):

            reasons.append(
                "MATERIALITY_RECORD_INVALID"
            )

            continue

        indexed[key] = {
            "materiality": state,
            "justification_ref": justification,
        }

    return indexed, unique_codes(reasons)


# ============================================================
# 13. ADMISSION HANDOFF VALIDATION
#
# This function checks the result of a local admission
# evaluation. It must not be used to authenticate an
# arbitrary externally supplied admission result.
# ============================================================

def admission_result_is_eligible(
    result: dict,
    evidence: dict,
    context: dict,
) -> bool:

    if result.get("execution_authorized") is not False:
        return False

    if result.get("synthetic_only") is not True:
        return False

    if result.get(
        "admission_established_within_fixture"
    ) is not True:
        return False

    if result.get(
        "all_prerequisites_evaluated"
    ) is not True:
        return False

    if result.get("processing_state") != ADMITTED:
        return False

    if result.get("verification_status") != VERIFIED:
        return False

    if result.get("blocking_reason_codes") != []:
        return False

    if result.get("context_id") != context["context_id"]:
        return False

    if result.get("purpose_id") != context["purpose_id"]:
        return False

    if result.get("eligible_support_sign") != evidence["sign"]:
        return False

    if evidence["sign"] not in PROPOSITION_SIGNS:
        return False

    try:

        admitted_key = parse_evidence_reference(
            result.get("evidence_ref")
        )

        evidence_key = validate_evidence_identity(
            evidence
        )

    except (TypeError, ValueError):

        return False

    if admitted_key != evidence_key:
        return False

    origins = result.get("origin_ids")

    if not is_identifier_list(origins):
        return False

    if not is_identifier_list(
        result.get("check_references")
    ):
        return False

    return True


# ============================================================
# 14. SUPPORT OBSERVATION CONSTRUCTION
#
# Preserve both admitted and quarantined observations.
#
# Quarantined observations cannot contribute eligible
# signed support.
# ============================================================

def build_support_observation(
    evidence: dict,
    admission_result: dict,
    materiality_index: dict,
    context: dict,
) -> dict:

    key = validate_evidence_identity(
        evidence
    )

    eligible = admission_result_is_eligible(
        admission_result,
        evidence,
        context,
    )

    claimed_sign = evidence["sign"]

    if (
        type(claimed_sign) is not str
        or claimed_sign not in PROPOSITION_SIGNS
    ):
        claimed_sign = None

    materiality = materiality_index.get(
        key,
        {
            "materiality": "UNKNOWN",
            "justification_ref": None,
        },
    )

    reasons = list(
        admission_result["blocking_reason_codes"]
    )

    if (
        admission_result.get("processing_state")
        == ADMITTED
        and not eligible
    ):

        reasons.append(
            "ADMISSION_RESULT_INCONSISTENT"
        )

    return {
        "evidence_ref": build_evidence_reference(key),

        "proposition_id": evidence["proposition_id"],

        "claimed_sign": claimed_sign,

        "eligible_support_sign": (
            claimed_sign if eligible else None
        ),

        "eligible_for_support": eligible,

        "processing_state": (
            admission_result["processing_state"]
        ),

        "verification_status": (
            admission_result["verification_status"]
        ),

        "origin_ids": (
            list(admission_result["origin_ids"])
            if eligible
            else []
        ),

        "materiality": materiality["materiality"],

        "materiality_justification_ref": (
            materiality["justification_ref"]
        ),

        "check_references": list(
            admission_result["check_references"]
        ),

        "blocking_reason_codes": (
            unique_codes(reasons)
        ),
    }


# ============================================================
# 15. CONSERVATIVE INDEPENDENT ORIGIN EVALUATION
#
# A shared origin cannot count repeatedly.
#
# For multiple-origin observations, choose disjoint
# origin sets conservatively.
#
# The resulting count is a lower bound, not proof
# of maximum possible independent corroboration.
# ============================================================

def evaluate_independence(
    observations: list[dict],
    sign: str,
) -> dict:

    if sign not in PROPOSITION_SIGNS:
        raise ValueError(
            "Unsupported proposition sign."
        )

    candidates = [
        observation
        for observation in observations
        if (
            observation["eligible_for_support"] is True
            and observation["eligible_support_sign"] == sign
        )
    ]

    # Deterministic ordering favors smaller origin
    # sets before larger sets.

    candidates.sort(
        key=lambda observation: (
            len(observation["origin_ids"]),
            tuple(sorted(observation["origin_ids"])),
            parse_evidence_reference(
                observation["evidence_ref"]
            ),
        )
    )

    used_origins = set()
    seen_evidence = set()

    selected_refs = []
    overlapping_refs = []
    unresolved_refs = []

    for observation in candidates:

        key = parse_evidence_reference(
            observation["evidence_ref"]
        )

        if key in seen_evidence:
            continue

        seen_evidence.add(key)

        origins = observation["origin_ids"]

        if not is_identifier_list(origins):

            unresolved_refs.append(
                build_evidence_reference(key)
            )

            continue

        origin_set = set(origins)

        if origin_set.intersection(used_origins):

            overlapping_refs.append(
                build_evidence_reference(key)
            )

            continue

        used_origins.update(origin_set)

        selected_refs.append(
            build_evidence_reference(key)
        )

    return {
        "sign": sign,

        "eligible_observation_count": len(candidates),

        "conservative_independent_support_count": (
            len(selected_refs)
        ),

        "selected_evidence_refs": selected_refs,

        "overlapping_evidence_refs": overlapping_refs,

        "unresolved_origin_refs": unresolved_refs,

        "selected_origin_ids": sorted(used_origins),

        "support_count_is_lower_bound": True,

        "maximum_independent_count_established": False,

        "independence_established_outside_fixture": False,
    }


# ============================================================
# 16. MATERIAL OPPOSITION EVALUATION
#
# Material opposition remains distinct from the
# sufficient positive and negative support flags.
#
# A quarantined observation does not become support
# merely because its opposition may be material.
# ============================================================

def evaluate_material_opposition(
    observations: list[dict],
    *,
    positive_support: bool,
    negative_support: bool,
) -> dict:

    positive_claims = [
        observation
        for observation in observations
        if observation["claimed_sign"] == SIGN_TRUE
    ]

    negative_claims = [
        observation
        for observation in observations
        if observation["claimed_sign"] == SIGN_FALSE
    ]

    opposition_present = bool(
        positive_claims and negative_claims
    )

    if not opposition_present:

        opposing_observations = []

    elif positive_support and not negative_support:

        opposing_observations = negative_claims

    elif negative_support and not positive_support:

        opposing_observations = positive_claims

    else:

        opposing_observations = [
            *positive_claims,
            *negative_claims,
        ]

    material_refs = []
    unresolved_refs = []
    quarantined_opposition_refs = []

    for observation in opposing_observations:

        reference = observation["evidence_ref"]

        if observation["eligible_for_support"] is not True:

            quarantined_opposition_refs.append(
                reference.copy()
            )

        if observation["materiality"] == "MATERIAL":

            material_refs.append(reference.copy())

        elif observation["materiality"] == "UNKNOWN":

            unresolved_refs.append(reference.copy())

    reasons = []

    if positive_support and negative_support:

        reasons.append(
            "OPPOSING_ELIGIBLE_SUPPORT"
        )

    if material_refs:

        reasons.append("MATERIAL_CONFLICT")

        if not (
            positive_support and negative_support
        ):

            reasons.append(
                "MATERIAL_COUNTEREVIDENCE"
            )

    if unresolved_refs:

        reasons.append(
            "MATERIALITY_UNRESOLVED"
        )

    return {
        "opposing_claims_present": opposition_present,

        "material_conflict_present": bool(material_refs),

        "unresolved_opposition_materiality": (
            bool(unresolved_refs)
        ),

        "material_opposition_refs": material_refs,

        "unresolved_materiality_refs": unresolved_refs,

        "quarantined_opposition_refs": (
            quarantined_opposition_refs
        ),

        "blocking_reason_codes": reasons,
    }


# ============================================================
# 17. INVALID CONTEXT RESULT
#
# Invalid evaluation context is not UNKNOWN.
#
# No fresh proposition determination is issued.
# ============================================================

def build_invalid_proposition_result(
    reasons: list[str],
    *,
    context_id: str | None = None,
    proposition_id: str | None = None,
    identity_report: dict | None = None,
) -> dict[str, object]:

    return {
        "module_id": MODULE_ID,

        "module_version": MODULE_VERSION,

        "contract_status": CONTRACT_STATUS,

        "context_id": context_id,

        "proposition_id": proposition_id,

        "proposition_key": None,

        "current_context_valid": False,

        "proposition_state": None,

        "positive_support": None,

        "negative_support": None,

        "minimum_independent_origins_per_sign": None,

        "positive_support_details": None,

        "negative_support_details": None,

        "opposition": None,

        "observations": [],

        "excluded_evidence_refs": [],

        "identity_report": identity_report,

        "blocking_reason_codes": unique_codes(reasons),

        "fresh_determination_issued": False,

        "unconditional_reliance_established": False,

        "knowledge_sufficiency_established": False,

        "limitations": list(STANDARD_LIMITATIONS),

        **build_restricted_boundary(),
    }


# ============================================================
# 18. MAIN PROPOSITION EVALUATION
# ============================================================

def evaluate_proposition(
    *,
    context: object,
    trusted_configuration: object,
    source_manifest: object,
    verification_profile: object,
    support_policy: object,
    evidence_records: object,
    response_bundles: object,
    material_integrity_status: object = "UNKNOWN",
) -> dict[str, object]:
    """
    Evaluate one exact synthetic proposition.

    The evaluation consumes the complete independently
    bound input inventory.

    Current admission is recomputed for each relevant
    unique direct observation.

    Inference and final knowledge sufficiency are
    explicitly outside this function.
    """

    # --------------------------------------------------------
    # Stage 1: Validate current context.
    # --------------------------------------------------------

    context_result = validate_context(
        context,
        trusted_configuration,
        material_integrity_status=(
            material_integrity_status
        ),
    )

    if context_result["current_context_valid"] is not True:

        return build_invalid_proposition_result([
            "PROPOSITION_CONTEXT_INVALID",
            *context_result["blocking_reason_codes"],
        ])

    current_context = context_result["context_ref"]

    context_id = current_context["context_id"]

    # --------------------------------------------------------
    # Stage 2: Validate independent support policy.
    # --------------------------------------------------------

    policy_reasons = validate_support_policy(
        support_policy,
        current_context,
    )

    if policy_reasons:

        return build_invalid_proposition_result(
            policy_reasons,
            context_id=context_id,
        )

    proposition_id = support_policy["proposition_id"]

    threshold = support_policy[
        "minimum_independent_origins_per_sign"
    ]

    # --------------------------------------------------------
    # Stage 3: Validate common manifest and profile.
    # --------------------------------------------------------

    manifest_reasons = validate_proposition_manifest(
        source_manifest
    )

    profile_reasons = (
        validate_common_verification_profile(
            verification_profile,
            current_context,
        )
    )

    common_reasons = [
        *manifest_reasons,
        *profile_reasons,
    ]

    if common_reasons:

        return build_invalid_proposition_result(
            common_reasons,
            context_id=context_id,
            proposition_id=proposition_id,
        )

    # --------------------------------------------------------
    # Stage 4: Resolve exact proposition identity.
    # --------------------------------------------------------

    proposition, proposition_reasons = (
        resolve_proposition(
            proposition_id,
            verification_profile["proposition_catalog"],
        )
    )

    if proposition is None:

        return build_invalid_proposition_result(
            proposition_reasons,
            context_id=context_id,
            proposition_id=proposition_id,
        )

    # --------------------------------------------------------
    # Stage 5: Verify complete input binding.
    # --------------------------------------------------------

    if (
        type(evidence_records) is not list
        or type(response_bundles) is not list
    ):

        return build_invalid_proposition_result(
            ["PROPOSITION_SNAPSHOT_INVALID"],
            context_id=context_id,
            proposition_id=proposition_id,
        )

    try:

        actual_binding = build_proposition_input_binding(
            current_context,
            source_manifest,
            verification_profile,
            evidence_records,
            response_bundles,
        )

    except (
        TypeError,
        ValueError,
        OverflowError,
        RecursionError,
    ):

        return build_invalid_proposition_result(
            ["PROPOSITION_INPUT_BINDING_INVALID"],
            context_id=context_id,
            proposition_id=proposition_id,
        )

    if actual_binding != support_policy["input_binding"]:

        return build_invalid_proposition_result(
            ["PROPOSITION_INPUT_BINDING_MISMATCH"],
            context_id=context_id,
            proposition_id=proposition_id,
        )

    # --------------------------------------------------------
    # Stage 6: Validate snapshot identity and lineage.
    # --------------------------------------------------------

    lineage_result = validate_revision_lineage(
        evidence_records
    )

    if lineage_result["identity_stage_ready"] is not True:

        reason = (
            "PROPOSITION_IDENTITY_CONFLICT"
            if lineage_result[
                "identity_integrity_status"
            ] == "FAILED"
            else "PROPOSITION_LINEAGE_UNRESOLVED"
        )

        return build_invalid_proposition_result(
            [reason],
            context_id=context_id,
            proposition_id=proposition_id,
            identity_report=lineage_result,
        )

    candidates = lineage_result["identity_candidates"]

    index_by_key = {
        parse_evidence_reference(
            candidate["evidence_ref"]
        ): candidate["record_index"]
        for candidate in candidates
    }

    known_keys = set(index_by_key)

    # --------------------------------------------------------
    # Stage 7: Validate response and materiality inventories.
    # --------------------------------------------------------

    response_index, response_reasons = (
        index_response_bundles(
            response_bundles,
            known_keys,
        )
    )

    materiality_index, materiality_reasons = (
        index_materiality_records(
            support_policy["materiality_records"],
            known_keys,
        )
    )

    inventory_reasons = [
        *response_reasons,
        *materiality_reasons,
    ]

    if inventory_reasons:

        return build_invalid_proposition_result(
            inventory_reasons,
            context_id=context_id,
            proposition_id=proposition_id,
            identity_report=lineage_result,
        )

    # --------------------------------------------------------
    # Stage 8: Evaluate relevant direct observations.
    # --------------------------------------------------------

    observations = []
    excluded_refs = []

    for key in sorted(index_by_key):

        evidence = evidence_records[
            index_by_key[key]
        ]

        # Different propositions are not automatically
        # equivalent or logically opposite.

        if evidence["proposition_id"] != proposition_id:

            excluded_refs.append(
                build_evidence_reference(key)
            )

            continue

        admission_result = evaluate_admission(
            evidence,
            current_context,
            source_manifest,
            verification_profile,
            response_index.get(key, []),

            evidence_records=evidence_records,

            trusted_configuration=trusted_configuration,

            material_integrity_status=(
                material_integrity_status
            ),
        )

        observation = build_support_observation(
            evidence,
            admission_result,
            materiality_index,
            current_context,
        )

        if (
            "ADMISSION_RESULT_INCONSISTENT"
            in observation["blocking_reason_codes"]
        ):

            return build_invalid_proposition_result(
                ["ADMISSION_RESULT_INCONSISTENT"],
                context_id=context_id,
                proposition_id=proposition_id,
                identity_report=lineage_result,
            )

        observations.append(observation)

    # --------------------------------------------------------
    # Stage 9: Count eligible independent signed support.
    # --------------------------------------------------------

    positive_details = evaluate_independence(
        observations,
        SIGN_TRUE,
    )

    negative_details = evaluate_independence(
        observations,
        SIGN_FALSE,
    )

    positive_count = positive_details[
        "conservative_independent_support_count"
    ]

    negative_count = negative_details[
        "conservative_independent_support_count"
    ]

    positive_support = positive_count >= threshold

    negative_support = negative_count >= threshold

    # --------------------------------------------------------
    # Stage 10: Determine four-state epistemic result.
    # --------------------------------------------------------

    proposition_state = determine_proposition_state(
        positive_support,
        negative_support,
    )

    # --------------------------------------------------------
    # Stage 11: Preserve material opposition separately.
    # --------------------------------------------------------

    opposition = evaluate_material_opposition(
        observations,
        positive_support=positive_support,
        negative_support=negative_support,
    )

    # --------------------------------------------------------
    # Stage 12: Collect reasoning diagnostics.
    # --------------------------------------------------------

    reasons = []

    for observation in observations:

        reasons.extend(
            observation["blocking_reason_codes"]
        )

        if observation["eligible_for_support"] is not True:

            reasons.append(
                "QUARANTINED_EVIDENCE_RETAINED"
            )

    for details in (
        positive_details,
        negative_details,
    ):

        if details["overlapping_evidence_refs"]:

            reasons.append(
                "SHARED_ORIGIN_SUPPORT"
            )

        if details["unresolved_origin_refs"]:

            reasons.append(
                "ORIGIN_INDEPENDENCE_UNRESOLVED"
            )

    if not positive_support:

        reasons.append(
            "INSUFFICIENT_POSITIVE_SUPPORT"
        )

    if not negative_support:

        reasons.append(
            "INSUFFICIENT_NEGATIVE_SUPPORT"
        )

    if positive_count == 0 and negative_count == 0:

        reasons.append(
            "NO_ELIGIBLE_SUPPORT"
        )

    reasons.extend(
        opposition["blocking_reason_codes"]
    )

    # These are observations for subsequent reasoning.
    # Insufficient support for the opposite sign is not
    # automatically a mandatory knowledge blocker.

    material_blockers = []

    if proposition_state == CONFLICTED:

        material_blockers.append(
            "OPPOSING_ELIGIBLE_SUPPORT"
        )

    material_blockers.extend(
        opposition["blocking_reason_codes"]
    )

    # --------------------------------------------------------
    # Stage 13: Return non-operational reasoning result.
    # --------------------------------------------------------

    return {
        "module_id": MODULE_ID,

        "module_version": MODULE_VERSION,

        "contract_status": CONTRACT_STATUS,

        "context_id": context_id,

        "purpose_id": current_context["purpose_id"],

        "context_ref": current_context.copy(),

        "proposition_id": proposition_id,

        "proposition_key": proposition.copy(),

        "current_context_valid": True,

        "proposition_state": proposition_state,

        "positive_support": positive_support,

        "negative_support": negative_support,

        "minimum_independent_origins_per_sign": threshold,

        "positive_support_details": positive_details,

        "negative_support_details": negative_details,

        "opposition": opposition,

        "observations": observations,

        "excluded_evidence_refs": excluded_refs,

        "identity_report": lineage_result,

        "input_binding": actual_binding,

        "diagnostic_reason_codes": unique_codes(reasons),

        "blocking_reason_codes": unique_codes(
            material_blockers
        ),

        "fresh_determination_issued": True,

        "unconditional_reliance_established": False,

        "knowledge_sufficiency_established": False,

        "proposition_truth_guaranteed": False,

        "inference_evaluated": False,

        "limitations": list(STANDARD_LIMITATIONS),

        **build_restricted_boundary(),
    }


# ============================================================
# 19. MODULE METADATA
# ============================================================

def get_propositions_metadata() -> dict[str, object]:

    return {
        "module_id": MODULE_ID,

        "module_version": MODULE_VERSION,

        "architecture_id": ARCHITECTURE_ID,

        "readiness_profile": READINESS_PROFILE,

        "contract_status": CONTRACT_STATUS,

        "proposition_required_fields": list(
            PROPOSITION_REQUIRED_FIELDS
        ),

        "truth_table": [
            {
                "T": positive,
                "F": negative,
                "state": state,
            }
            for positive, negative, state
            in PROPOSITION_TRUTH_TABLE
        ],

        "default_minimum_independent_origins": (
            DEFAULT_MINIMUM_INDEPENDENT_ORIGINS
        ),

        "reason_codes": list(
            PROPOSITION_REASON_CODES
        ),

        "requires_external_dependencies": False,

        "uses_system_clock": False,

        "supports_direct_observation_evaluation": True,

        "supports_grounded_inference": False,

        "authority_authentication_established": False,

        "runtime_security_established": False,

        "research_approval_implied": False,

        **build_restricted_boundary(),
    }


# ============================================================
# END OF QHT PROPOSITION REASONING ENGINE
# ============================================================
