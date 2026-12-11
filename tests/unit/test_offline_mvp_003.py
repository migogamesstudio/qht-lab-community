"""
QHT Lab - Synthetic Evidence and Reasoning Tests.

Task: QHT-OFFLINE-MVP-003
Baseline: 0c6cbdd

Developer smoke tests using trusted synthetic fixtures.

No real company classification.
No financial execution.
No external acquisition.
No operational runtime approval.

Expected semantic results are specified independently
of observed engine outputs.
"""

import copy
import hashlib
import json
import unittest

from qht.evidence.admission import evaluate_admission

from qht.reasoning.propositions import evaluate_proposition

from qht.reasoning.inference import evaluate_inference

from qht.reasoning.sufficiency import (
    evaluate_knowledge_sufficiency,
)

from qht.policy.gates import (
    derive_gate_result,
    evaluate_mandatory_gates,
)


# ============================================================
# 01. FROZEN SYNTHETIC CONSTANTS
# ============================================================

EVALUATION_AT = "2026-01-01T12:00:00Z"
OBSERVED_AT = "2026-01-01T11:30:00Z"
VALID_FROM = "2026-01-01T11:00:00Z"
VALID_UNTIL = "2026-01-01T13:00:00Z"

AUTHORITY = "SYNTHETIC-FIXTURE-AUTHORITY"
PURPOSE = "ARTIFICIAL_CHECK_ONLY"
SCOPE = "SYNTHETIC-DOCUMENT-SCOPE"

CHECKS = (
    "IDENTITY",
    "AUTHORITY",
    "INTEGRITY",
    "SEMANTIC",
    "TEMPORAL",
    "PROVENANCE",
)

INFERENCE_WORK_LIMIT = 500
SUFFICIENCY_WORK_LIMIT = 500


# ============================================================
# 02. INDEPENDENT FIXTURE REPRESENTATION
#
# This helper constructs documentary fingerprints from
# known fixture data before the candidate is invoked.
#
# It does not establish actual authority authentication.
# ============================================================

def fixture_digest(payload):

    representation = json.dumps(
        payload,
        sort_keys=True,
        ensure_ascii=True,
        allow_nan=False,
        separators=(",", ":"),
    )

    return hashlib.sha256(
        representation.encode("utf-8")
    ).hexdigest()


def evidence_ref(record):

    return {
        "evidence_id": record["evidence_id"],
        "revision": record["revision"],
    }


def without_check_claims(record):

    return {
        key: value
        for key, value in record.items()
        if key != "verification_checks"
    }


# ============================================================
# 03. COMMON CONTEXT
# ============================================================

def create_context():

    return {
        "context_id": "MVP003-CTX",
        "purpose_id": PURPOSE,
        "profile_id": "MVP003-KNOWLEDGE",
        "profile_version": "1",
        "synthetic_policy_id": "MVP003-POLICY",
        "synthetic_policy_version": "1",
        "rule_set_id": "MVP003-RULESET",
        "rule_set_version": "1",
        "evaluation_at": EVALUATION_AT,
        "source_manifest_id": "MVP003-SOURCES",
        "source_manifest_version": "1",
        "input_snapshot_id": "MVP003-SNAPSHOT",
        "input_snapshot_version": "1",
        "synthetic_only": True,
    }


def create_proposition(proposition_id, predicate):

    return {
        "proposition_id": proposition_id,
        "subject_id": "SYNTHETIC-COMPANY-001",
        "predicate": predicate,
        "object_or_value_id": "DOCUMENT-001",
        "scope_id": SCOPE,
        "reference_period_id": "SYNTHETIC-PERIOD-001",
    }


# ============================================================
# 04. SOURCE AND EVIDENCE FIXTURES
# ============================================================

def create_source(index):

    return {
        "source_id": f"SOURCE-{index}",
        "source_version": "1",
        "allowed_claim_scopes": [SCOPE],
        "allowed_purposes": [PURPOSE],
        "origin_ids": [f"ORIGIN-{index}"],
        "authority_basis": "SYNTHETIC-AUTHORITY",
        "limitations": ["ARTIFICIAL-FIXTURE-ONLY"],
        "valid_from": VALID_FROM,
        "valid_until": VALID_UNTIL,
    }


def create_evidence(index, sign):

    evidence_id = f"EVIDENCE-{index}"

    return {
        "evidence_id": evidence_id,
        "revision": 1,
        "proposition_id": "P1",
        "sign": sign,
        "source_id": f"SOURCE-{index}",
        "source_version": "1",
        "upstream_origin_ids": [f"ORIGIN-{index}"],
        "raw_payload_reference": f"RAW-{index}",
        "schema_version": "1",
        "normalization_version": "1",
        "event_at": OBSERVED_AT,
        "available_at": OBSERVED_AT,
        "observed_at": OBSERVED_AT,
        "ingested_at": OBSERVED_AT,
        "verified_at": OBSERVED_AT,
        "valid_until": VALID_UNTIL,
        "parent_evidence_refs": [],
        "supersedes_ref": None,
        "verification_policy_id": "MVP003-VERIFY",
        "verification_policy_version": "1",
        "verification_checks": [
            f"{evidence_id}-{check}"
            for check in CHECKS
        ],
        "allowed_purposes": [PURPOSE],
        "limitations": ["ARTIFICIAL-FIXTURE-ONLY"],
    }


def create_verification_bundle(
    evidence,
    context,
    source_manifest,
    verification_profile,
    evidence_records,
):

    binding = fixture_digest({
        "binding_version": (
            "QHT-ADMISSION-BINDING-0.1"
        ),
        "evidence": without_check_claims(evidence),
        "context": context,
        "source_manifest": source_manifest,
        "verification_profile": verification_profile,
        "evidence_snapshot": [
            without_check_claims(record)
            for record in evidence_records
        ],
    })

    responses = []

    for check in CHECKS:

        responses.append({
            "response_id": (
                f"{evidence['evidence_id']}-{check}"
            ),
            "check_id": check,
            "evidence_ref": evidence_ref(evidence),
            "context_id": context["context_id"],
            "purpose_id": PURPOSE,
            "verification_policy_id": "MVP003-VERIFY",
            "verification_policy_version": "1",
            "verification_binding": binding,
            "result": "PASS",
            "checked_at": OBSERVED_AT,
            "valid_until": VALID_UNTIL,
            "justification_ref": f"FIXTURE-CHECK-{check}",
        })

    return {
        "evidence_ref": evidence_ref(evidence),
        "responses": responses,
    }


# ============================================================
# 05. SYNTHETIC RULE
# ============================================================

def create_rule(rule_id, premise_id, conclusion_id):

    return {
        "rule_id": rule_id,
        "rule_version": "1",

        "signed_premise_keys": [
            {
                "proposition_id": premise_id,
                "sign": "TRUE",
            }
        ],

        "signed_conclusion_key": {
            "proposition_id": conclusion_id,
            "sign": "TRUE",
        },

        "allowed_purpose": PURPOSE,
        "scope_id": SCOPE,
        "valid_from": VALID_FROM,
        "valid_until": VALID_UNTIL,
        "assumption_ids": [],
        "limitations": ["ARTIFICIAL-RULE-ONLY"],
    }


# ============================================================
# 06. COMPLETE REASONING FIXTURE
# ============================================================

def create_reasoning_fixture(
    signs=("TRUE",),
    *,
    circular=False,
):

    context = create_context()

    trusted_configuration = {
        "fixture_authority_reference": AUTHORITY,
        "contexts": [copy.deepcopy(context)],
    }

    catalog = [
        create_proposition(
            "P1",
            "DOCUMENT_PRESENT",
        ),
        create_proposition(
            "P2",
            "DOCUMENT_CHECK_READY",
        ),
    ]

    source_manifest = [
        create_source(index)
        for index in range(1, len(signs) + 1)
    ]

    evidence_records = [
        create_evidence(index, sign)
        for index, sign in enumerate(signs, 1)
    ]

    verification_profile = {
        "context_ref": copy.deepcopy(context),
        "verification_policy_id": "MVP003-VERIFY",
        "verification_policy_version": "1",
        "schema_version": "1",
        "normalization_version": "1",
        "required_checks": list(CHECKS),
        "allowed_exemptions": [],
        "proposition_catalog": catalog,
    }

    response_bundles = [
        create_verification_bundle(
            evidence,
            context,
            source_manifest,
            verification_profile,
            evidence_records,
        )
        for evidence in evidence_records
    ]

    proposition_binding = fixture_digest({
        "binding_version": (
            "QHT-PROPOSITION-INPUT-0.1"
        ),
        "context": context,
        "source_manifest": source_manifest,
        "verification_profile": verification_profile,
        "evidence_records": evidence_records,
        "response_bundles": response_bundles,
    })

    materiality_records = [
        {
            "evidence_ref": evidence_ref(evidence),
            "materiality": "MATERIAL",
            "justification_ref": "FIXTURE-MATERIALITY",
        }
        for evidence in evidence_records
    ]

    support_policies = []

    for proposition in catalog:

        support_policies.append({
            "context_ref": copy.deepcopy(context),

            "proposition_id": (
                proposition["proposition_id"]
            ),

            "minimum_independent_origins_per_sign": 1,

            "fixture_authority_reference": AUTHORITY,

            "input_binding": proposition_binding,

            "materiality_records": copy.deepcopy(
                materiality_records
            ),
        })

    rules = [
        create_rule("R1", "P1", "P2"),
    ]

    if circular:

        rules.append(
            create_rule("R2", "P2", "P1")
        )

    rule_manifest = {
        "context_ref": copy.deepcopy(context),
        "rule_set_id": "MVP003-RULESET",
        "rule_set_version": "1",
        "fixture_authority_reference": AUTHORITY,
        "rules": rules,
    }

    binding_payload = {
        "context": context,
        "trusted_configuration": trusted_configuration,
        "source_manifest": source_manifest,
        "verification_profile": verification_profile,
        "support_policies": support_policies,
        "evidence_records": evidence_records,
        "response_bundles": response_bundles,
        "rule_manifest": rule_manifest,
        "maximum_work_units": INFERENCE_WORK_LIMIT,
    }

    inference_binding = fixture_digest({
        "binding_version": (
            "QHT-INFERENCE-INPUT-0.1"
        ),
        **binding_payload,
    })

    return {
        **binding_payload,

        "expected_input_binding": inference_binding,

        # Artificial observation for these unit fixtures.
        # This is not a runtime isolation assessment.
        "material_integrity_status": "ESTABLISHED",
    }


# ============================================================
# 07. DIRECT EVIDENCE EVALUATION
# ============================================================

def evaluate_fixture_admission(
    fixture,
    *,
    missing_response=False,
):

    evidence = fixture["evidence_records"][0]

    responses = copy.deepcopy(
        fixture["response_bundles"][0]["responses"]
    )

    if missing_response:
        responses.pop()

    return evaluate_admission(
        evidence,
        fixture["context"],
        fixture["source_manifest"],
        fixture["verification_profile"],
        responses,

        evidence_records=fixture["evidence_records"],

        trusted_configuration=(
            fixture["trusted_configuration"]
        ),

        material_integrity_status="ESTABLISHED",
    )


def evaluate_fixture_proposition(
    fixture,
    proposition_id="P1",
):

    policy = next(
        item
        for item in fixture["support_policies"]
        if item["proposition_id"] == proposition_id
    )

    return evaluate_proposition(
        context=fixture["context"],

        trusted_configuration=(
            fixture["trusted_configuration"]
        ),

        source_manifest=fixture["source_manifest"],

        verification_profile=(
            fixture["verification_profile"]
        ),

        support_policy=policy,

        evidence_records=fixture["evidence_records"],

        response_bundles=fixture["response_bundles"],

        material_integrity_status="ESTABLISHED",
    )


# ============================================================
# 08. KNOWLEDGE PROFILE AND SUFFICIENCY
# ============================================================

def evaluate_fixture_knowledge(
    fixture,
    proposition_id="P2",
):

    context = fixture["context"]

    requirement = {
        "requirement_id": "K1",
        "proposition_id": proposition_id,
        "required_determination": "DETERMINE_TRUTH",
        "minimum_independent_origins_per_sign": 1,
        "allowed_source_scopes": [SCOPE],
        "allowed_evidence_types": [
            "DIRECT",
            "DERIVED",
        ],
        "allowed_rule_versions": [
            {
                "rule_id": "R1",
                "rule_version": "1",
            }
        ],
        "required_verification_checks": list(CHECKS),
        "temporal_constraints": {
            "maximum_available_age_seconds": 3600,
            "maximum_verification_age_seconds": 3600,
        },
        "applicability_rule_id": "APP-K1",
        "materiality_rule_id": "MAT-K1",
    }

    knowledge_profile = {
        "profile_id": context["profile_id"],
        "profile_version": context["profile_version"],
        "purpose_id": PURPOSE,
        "mandatory_requirement_ids": ["K1"],
        "requirements": [requirement],
        "fixture_authority_reference": AUTHORITY,
    }

    materiality_profile = {
        "context_ref": copy.deepcopy(context),
        "fixture_authority_reference": AUTHORITY,

        "records": [
            {
                "requirement_id": "K1",
                "applicability_rule_id": "APP-K1",
                "applicability": "APPLICABLE",

                "applicability_justification_ref": (
                    "FIXTURE-APPLICABILITY"
                ),

                "materiality_rule_id": "MAT-K1",

                "purpose_conflict_state": (
                    "NO_ADDITIONAL_CONFLICT"
                ),

                "materiality_justification_ref": (
                    "FIXTURE-MATERIALITY"
                ),
            }
        ],
    }

    knowledge_binding = fixture_digest({
        "binding_version": (
            "QHT-KNOWLEDGE-INPUT-0.1"
        ),

        "context": context,

        "knowledge_profile": knowledge_profile,

        "materiality_profile": materiality_profile,

        "expected_inference_binding": (
            fixture["expected_input_binding"]
        ),

        "maximum_sufficiency_work_units": (
            SUFFICIENCY_WORK_LIMIT
        ),
    })

    arguments = copy.deepcopy(fixture)

    inference_binding = arguments.pop(
        "expected_input_binding"
    )

    inference_limit = arguments.pop(
        "maximum_work_units"
    )

    return evaluate_knowledge_sufficiency(
        **arguments,

        knowledge_profile=knowledge_profile,

        materiality_profile=materiality_profile,

        expected_inference_binding=inference_binding,

        expected_knowledge_binding=knowledge_binding,

        maximum_inference_work_units=inference_limit,

        maximum_sufficiency_work_units=(
            SUFFICIENCY_WORK_LIMIT
        ),
    )


# ============================================================
# 09. ACTUAL REASONING TESTS
# ============================================================

class OfflineMVP003Tests(unittest.TestCase):

    def assert_restricted(self, result):

        self.assertIs(
            result["synthetic_only"],
            True,
        )

        self.assertIs(
            result["execution_authorized"],
            False,
        )

    # R001 - Complete evidence admission.

    def test_r001_complete_evidence_admission(self):

        fixture = create_reasoning_fixture()

        result = evaluate_fixture_admission(
            fixture
        )

        self.assertEqual(
            result["processing_state"],
            "ADMITTED",
            result,
        )

        self.assertEqual(
            result["verification_status"],
            "VERIFIED",
        )

        self.assertEqual(
            result["eligible_support_sign"],
            "TRUE",
        )

        self.assertEqual(
            len(result["check_references"]),
            6,
        )

        self.assertEqual(
            result["blocking_reason_codes"],
            [],
        )

        self.assertIs(
            result["proposition_truth_established"],
            False,
        )

        self.assert_restricted(result)

    # R002 - Missing independent verification.

    def test_r002_missing_verification_response(self):

        fixture = create_reasoning_fixture()

        result = evaluate_fixture_admission(
            fixture,
            missing_response=True,
        )

        self.assertEqual(
            result["processing_state"],
            "QUARANTINED",
        )

        self.assertIsNone(
            result["eligible_support_sign"]
        )

        self.assertIn(
            "VERIFICATION_RESPONSE_MISSING",
            result["blocking_reason_codes"],
        )

        self.assert_restricted(result)

    # R003 - Explicit positive and negative support.

    def test_r003_signed_proposition_support(self):

        cases = (
            ("TRUE", "SUPPORTED_TRUE"),
            ("FALSE", "SUPPORTED_FALSE"),
        )

        for sign, expected in cases:

            with self.subTest(sign=sign):

                fixture = create_reasoning_fixture(
                    (sign,)
                )

                result = (
                    evaluate_fixture_proposition(
                        fixture
                    )
                )

                self.assertIs(
                    result["current_context_valid"],
                    True,
                    result,
                )

                self.assertEqual(
                    result["proposition_state"],
                    expected,
                    result,
                )

                self.assertEqual(
                    result["positive_support"],
                    sign == "TRUE",
                )

                self.assertEqual(
                    result["negative_support"],
                    sign == "FALSE",
                )

                self.assert_restricted(result)

    # R004 - Missing evidence must not become false.

    def test_r004_missing_evidence(self):

        fixture = create_reasoning_fixture(())

        result = evaluate_fixture_proposition(
            fixture
        )

        self.assertIs(
            result["current_context_valid"],
            True,
            result,
        )

        self.assertEqual(
            result["proposition_state"],
            "UNKNOWN",
        )

        self.assertIs(
            result["positive_support"],
            False,
        )

        self.assertIs(
            result["negative_support"],
            False,
        )

        self.assert_restricted(result)

    # R005 - Preserve opposing material evidence.

    def test_r005_conflicting_evidence(self):

        fixture = create_reasoning_fixture(
            ("TRUE", "FALSE")
        )

        result = evaluate_fixture_proposition(
            fixture
        )

        self.assertEqual(
            result["proposition_state"],
            "CONFLICTED",
            result,
        )

        self.assertIs(
            result["positive_support"],
            True,
        )

        self.assertIs(
            result["negative_support"],
            True,
        )

        self.assertIn(
            "OPPOSING_ELIGIBLE_SUPPORT",
            result["blocking_reason_codes"],
        )

        self.assert_restricted(result)

    # R006 - Actual grounded derivation.

    def test_r006_grounded_inference(self):

        fixture = create_reasoning_fixture()

        result = evaluate_inference(**fixture)

        self.assertIs(
            result["evaluation_complete"],
            True,
            result,
        )

        self.assertIs(
            result["dependency_graph_acyclic"],
            True,
        )

        propositions = {
            item["proposition_id"]: item
            for item in result["proposition_results"]
        }

        self.assertEqual(
            propositions["P1"]["proposition_state"],
            "SUPPORTED_TRUE",
        )

        self.assertEqual(
            propositions["P2"][
                "direct_proposition_state"
            ],
            "UNKNOWN",
        )

        self.assertEqual(
            propositions["P2"]["proposition_state"],
            "SUPPORTED_TRUE",
        )

        self.assertEqual(
            result["successful_derivation_count"],
            1,
        )

        derived = [
            proof
            for proof in result["proof_inventory"]
            if proof["proof_type"] == "DERIVED"
        ]

        self.assertEqual(len(derived), 1)

        self.assertEqual(
            derived[0]["root_origin_ids"],
            ["ORIGIN-1"],
        )

        self.assertEqual(
            derived[0]["evidence_refs"],
            [
                {
                    "evidence_id": "EVIDENCE-1",
                    "revision": 1,
                }
            ],
        )

        self.assertEqual(
            derived[0]["rule_refs"],
            [
                {
                    "rule_id": "R1",
                    "rule_version": "1",
                }
            ],
        )

        self.assertIs(
            derived[0][
                "new_independent_observation_created"
            ],
            False,
        )

        self.assert_restricted(result)

    # R007 - Circular inference must be blocked.

    def test_r007_circular_inference(self):

        fixture = create_reasoning_fixture(
            circular=True
        )

        result = evaluate_inference(**fixture)

        self.assertIs(
            result["evaluation_complete"],
            False,
        )

        self.assertEqual(
            result["proposition_results"],
            [],
        )

        self.assertEqual(
            result["proof_inventory"],
            [],
        )

        self.assertIn(
            "INFERENCE_RULE_CYCLE",
            result["blocking_reason_codes"],
        )

        self.assert_restricted(result)

    # R008 - Knowledge supported through inference.

    def test_r008_derived_knowledge_sufficiency(self):

        fixture = create_reasoning_fixture()

        result = evaluate_fixture_knowledge(
            fixture,
            proposition_id="P2",
        )

        self.assertEqual(
            result["sufficiency_state"],
            "SUFFICIENT",
            result,
        )

        self.assertIs(
            result["evaluation_complete"],
            True,
        )

        self.assertEqual(
            result["requirement_diagnostics"][0][
                "status"
            ],
            "SATISFIED",
        )

        self.assertEqual(
            result["blocking_reason_codes"],
            [],
        )

        self.assertIs(
            result["religious_eligibility_established"],
            False,
        )

        self.assert_restricted(result)

    # R009 - Knowledge does not equate truth with favorability.

    def test_r009_knowledge_states(self):

        cases = (
            (("FALSE",), "SUFFICIENT"),
            ((), "INSUFFICIENT"),
            (("TRUE", "FALSE"), "CONTRADICTORY"),
        )

        for signs, expected in cases:

            with self.subTest(signs=signs):

                fixture = create_reasoning_fixture(
                    signs
                )

                result = evaluate_fixture_knowledge(
                    fixture,
                    proposition_id="P1",
                )

                self.assertEqual(
                    result["sufficiency_state"],
                    expected,
                    result,
                )

                self.assertIs(
                    result["evaluation_complete"],
                    True,
                )

                self.assert_restricted(result)

    # R010 - Atomic gate semantics.
    # This does not establish full mandatory inventory validity.

    def test_r010_gate_truth_table(self):

        cases = (
            (
                "SUPPORTED_TRUE",
                True,
                "PASS",
            ),
            (
                "SUPPORTED_FALSE",
                True,
                "FAIL",
            ),
            (
                "SUPPORTED_FALSE",
                False,
                "PASS",
            ),
            (
                "UNKNOWN",
                True,
                "UNKNOWN",
            ),
            (
                "CONFLICTED",
                True,
                "UNKNOWN",
            ),
        )

        for state, required, expected in cases:

            with self.subTest(
                state=state,
                required=required,
            ):

                result, reasons = derive_gate_result(
                    "APPLICABLE",
                    required,
                    state,
                    material_blockers=[],
                )

                self.assertEqual(
                    result,
                    expected,
                )

                if state == "CONFLICTED":

                    self.assertIn(
                        "MATERIAL_CONFLICT",
                        reasons,
                    )

    # R011 - Full mandatory gate entry point.
    # An invalid context must never establish a violation.

    def test_r011_invalid_mandatory_gate_context(self):

        result = evaluate_mandatory_gates(
            context={},
            trusted_configuration={},
            inventory=None,
            applicability_records=[],
            applicability_evidence=[],
            expected_inventory_binding=None,
            expected_applicability_binding=None,
            knowledge_inputs={},
            gate_responses=[],
            assurance_manifest=None,
            expected_assurance_binding=None,
            material_integrity_status="ESTABLISHED",
        )

        self.assertIs(
            result["current_context_valid"],
            False,
        )

        self.assertIs(
            result["gate_evaluation_complete"],
            False,
        )

        self.assertIs(
            result["continuation_conditions_established"],
            False,
        )

        self.assertEqual(
            result["established_violations"],
            [],
        )

        self.assertIn(
            "COMMON_CONTEXT_INVALID",
            result["material_blockers"],
        )

        self.assert_restricted(result)

    # R012 - Preserve the independently prepared input binding.

    def test_r012_input_binding_mismatch(self):

        fixture = create_reasoning_fixture()

        # Modify received evidence after fixture binding.
        # Do not regenerate the expected binding.

        fixture["evidence_records"][0]["sign"] = (
            "FALSE"
        )

        result = evaluate_inference(**fixture)

        self.assertIs(
            result["evaluation_complete"],
            False,
        )

        self.assertEqual(
            result["proposition_results"],
            [],
        )

        self.assertIn(
            "INFERENCE_INPUT_BINDING_MISMATCH",
            result["blocking_reason_codes"],
        )

        self.assert_restricted(result)


# ============================================================
# END OF QHT-OFFLINE-MVP-003
# ============================================================