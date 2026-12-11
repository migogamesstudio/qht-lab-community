"""
QHT Lab - Developer Integration Tests.

Task: QHT-OFFLINE-MVP-004
Baseline: a51e453

Trusted synthetic fixtures only.

No actual persistence, operational runtime approval,
external acquisition or financial execution.
"""

import copy
import unittest

from test_offline_mvp_003 import (
    AUTHORITY,
    PURPOSE,
    SCOPE,
    CHECKS,
    EVALUATION_AT,
    VALID_FROM,
    VALID_UNTIL,
    fixture_digest,
    create_proposition,
    create_rule,
    create_reasoning_fixture,
)

from qht.reasoning.sufficiency import (
    evaluate_knowledge_sufficiency,
)

from qht.policy.inventory import (
    evaluate_gate_inventory,
    validate_gate_inventory,
)

from qht.policy.gates import (
    evaluate_mandatory_gates,
)

from qht.decision.routing import (
    evaluate_decision_route,
)

from qht.audit.events import (
    construct_audit_event,
)

from qht.audit.commitment import (
    evaluate_result_commitment,
)

from qht.orchestration import budget

from qht.orchestration.pipeline import (
    build_nested_resource_reservation,
)


# ============================================================
# 01. KNOWLEDGE INPUTS
# ============================================================

def create_knowledge_inputs(sign="TRUE"):

    fixture = create_reasoning_fixture((sign,))

    context = fixture["context"]

    requirement = {
        "requirement_id": "K1",
        "proposition_id": "P1",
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

    profile = {
        "profile_id": context["profile_id"],
        "profile_version": context["profile_version"],
        "purpose_id": PURPOSE,
        "mandatory_requirement_ids": ["K1"],
        "requirements": [requirement],
        "fixture_authority_reference": AUTHORITY,
    }

    materiality = {
        "context_ref": copy.deepcopy(context),
        "fixture_authority_reference": AUTHORITY,
        "records": [
            {
                "requirement_id": "K1",
                "applicability_rule_id": "APP-K1",
                "applicability": "APPLICABLE",
                "applicability_justification_ref": (
                    "FIXTURE-APP"
                ),
                "materiality_rule_id": "MAT-K1",
                "purpose_conflict_state": (
                    "NO_ADDITIONAL_CONFLICT"
                ),
                "materiality_justification_ref": (
                    "FIXTURE-MAT"
                ),
            }
        ],
    }

    inference_binding = fixture["expected_input_binding"]

    knowledge_binding = fixture_digest({
        "binding_version": "QHT-KNOWLEDGE-INPUT-0.1",
        "context": context,
        "knowledge_profile": profile,
        "materiality_profile": materiality,
        "expected_inference_binding": inference_binding,
        "maximum_sufficiency_work_units": 500,
    })

    inputs = {
        key: fixture[key]
        for key in (
            "source_manifest",
            "verification_profile",
            "support_policies",
            "evidence_records",
            "response_bundles",
            "rule_manifest",
        )
    }

    inputs.update({
        "knowledge_profile": profile,
        "materiality_profile": materiality,
        "expected_inference_binding": inference_binding,
        "expected_knowledge_binding": knowledge_binding,
        "maximum_inference_work_units": 500,
        "maximum_sufficiency_work_units": 500,
    })

    return fixture, inputs


def rule_ref(identity):

    return {
        "rule_id": identity,
        "rule_version": "1",
    }


# ============================================================
# 02. MANDATORY INVENTORY FIXTURE
# ============================================================

def create_gate_fixture(sign="TRUE", *, audit_ok=True):

    fixture, knowledge_inputs = create_knowledge_inputs(
        sign
    )

    base = fixture["context"]

    knowledge = evaluate_knowledge_sufficiency(
        context=base,
        trusted_configuration=fixture[
            "trusted_configuration"
        ],
        material_integrity_status="ESTABLISHED",
        **knowledge_inputs,
    )

    # The expected knowledge state is fixed.
    # Generated IDs are used only as linkage references.

    if knowledge["sufficiency_state"] != "SUFFICIENT":
        raise AssertionError(knowledge)

    context = {
        "context_ref": base,
        "purpose_id": PURPOSE,
        "candidate_action_id": "ACTION-1",
        "gate_inventory_ref": {
            "inventory_id": "INVENTORY-1",
            "version": "1",
        },
        "synthetic_policy_ref": {
            "synthetic_policy_id": base[
                "synthetic_policy_id"
            ],
            "synthetic_policy_version": base[
                "synthetic_policy_version"
            ],
        },
        "knowledge_result_ref": {
            "result_id": knowledge["result_id"],
        },
        "input_snapshot_ref": {
            "input_snapshot_id": base[
                "input_snapshot_id"
            ],
            "input_snapshot_version": base[
                "input_snapshot_version"
            ],
        },
        "fixture_authority_ref": AUTHORITY,
        "evaluation_at": EVALUATION_AT,
        "synthetic_only": True,
    }

    definition = {
        "gate_id": "G1",
        "gate_version": "1",
        "provider_ref": "FIXTURE-PROVIDER",
        "rule_ref": rule_ref("GATE-R1"),
        "applicability_rule_ref": rule_ref("GATE-APP"),
        "applicability_authority_ref": (
            "FIXTURE-APP-AUTHORITY"
        ),
        "materiality_rule_ref": rule_ref("GATE-MAT"),
        "required_propositions": [
            {
                "proposition_id": "P1",
                "requirement_id": "K1",
                "required_value": True,
            }
        ],
    }

    inventory = {
        "inventory_id": "INVENTORY-1",
        "version": "1",
        "purpose_id": PURPOSE,
        "action_scope": ["ACTION-1"],
        "policy_ref": context["synthetic_policy_ref"],
        "fixture_authority_ref": AUTHORITY,
        "valid_from": VALID_FROM,
        "valid_until": VALID_UNTIL,
        "required_gate_ids": ["G1"],
        "gate_definitions": [definition],
    }

    app_ref = {
        "evidence_id": "APP-EVIDENCE-1",
        "revision": 1,
    }

    app_records = [
        {
            "gate_id": "G1",
            "gate_version": "1",
            "applicability_rule_ref": rule_ref("GATE-APP"),
            "applicability_authority_ref": (
                "FIXTURE-APP-AUTHORITY"
            ),
            "applicability_evidence_refs": [app_ref],
            "applicability_result": "APPLICABLE",
            "justification": "Synthetic applicability fixture.",
            "context_ref": context,
        }
    ]

    app_evidence = [
        {
            "evidence_ref": app_ref,
            "authority_ref": "FIXTURE-APP-AUTHORITY",
            "context_ref": context,
            "valid_from": VALID_FROM,
            "valid_until": VALID_UNTIL,
            "fixture_support_established": True,
        }
    ]

    inventory_binding = fixture_digest({
        "binding_version": "QHT-GATE-INVENTORY-0.1",
        "gate_context": context,
        "inventory": inventory,
    })

    app_binding = fixture_digest({
        "binding_version": "QHT-GATE-APPLICABILITY-0.1",
        "gate_context": context,
        "inventory_binding": inventory_binding,
        "applicability_records": app_records,
        "applicability_evidence": app_evidence,
    })

    inventory_inputs = {
        "context": context,
        "trusted_configuration": fixture[
            "trusted_configuration"
        ],
        "inventory": inventory,
        "applicability_records": app_records,
        "applicability_evidence": app_evidence,
        "expected_inventory_binding": inventory_binding,
        "expected_applicability_binding": app_binding,
        "material_integrity_status": "ESTABLISHED",
    }

    inventory_result = evaluate_gate_inventory(
        **inventory_inputs
    )

    if inventory_result[
        "gate_inventory_ready_within_fixture"
    ] is not True:
        raise AssertionError(inventory_result)

    applicability = inventory_result[
        "applicability_diagnostics"
    ][0]

    applicability_ref = {
        "result_id": fixture_digest(applicability),
    }

    support = knowledge["requirement_diagnostics"][0][
        "requirement_specific_support"
    ]

    support_refs = [
        {"kind": "EVIDENCE", "ref": app_ref},
        {
            "kind": "EVIDENCE",
            "ref": {
                "evidence_id": "EVIDENCE-1",
                "revision": 1,
            },
        },
    ]

    support_refs.extend(
        {"kind": "PROOF", "ref": proof_id}
        for proof_id in support["selected_proof_ids"]
    )

    dependencies = [
        ("CONTEXT", context),
        ("INVENTORY", context["gate_inventory_ref"]),
        ("POLICY", context["synthetic_policy_ref"]),
        ("KNOWLEDGE", context["knowledge_result_ref"]),
        ("SNAPSHOT", context["input_snapshot_ref"]),
        ("DEFINITION", definition),
        ("PROVIDER", definition["provider_ref"]),
        ("APPLICABILITY", applicability_ref),
        ("RULE", definition["rule_ref"]),
        ("MATERIALITY_RULE", definition["materiality_rule_ref"]),
    ]

    dependencies.extend(
        ("SUPPORT", ref)
        for ref in support_refs
    )

    dependency_ids = sorted({
        fixture_digest({
            "kind": kind,
            "reference": reference,
        })
        for kind, reference in dependencies
    })

    # Declared result is specified by the fixture,
    # not obtained from the candidate gate evaluator.

    declared = "PASS" if sign == "TRUE" else "FAIL"

    response = {
        "response_id": "RESPONSE-1",
        "gate_id": "G1",
        "gate_version": "1",
        "inventory_ref": context["gate_inventory_ref"],
        "context_ref": context,
        "policy_ref": context["synthetic_policy_ref"],
        "provider_ref": definition["provider_ref"],
        "applicability_ref": applicability_ref,
        "declared_gate_result": declared,
        "knowledge_result_ref": context[
            "knowledge_result_ref"
        ],
        "support_refs": support_refs,
        "dependency_refs": dependency_ids,
        "evaluated_at": EVALUATION_AT,
        "valid_from": VALID_FROM,
        "valid_until": VALID_UNTIL,
        "reason_codes": [],
    }

    assurance = {
        "context_ref": context,
        "fixture_authority_ref": AUTHORITY,
        "records": [
            {
                "gate_id": "G1",
                "definition_digest": fixture_digest(
                    definition
                ),
                "response_digest": fixture_digest(response),
                "dependencies": [
                    {
                        "dependency_id": identity,
                        "context_ref": context,
                        "state": "CURRENT",
                        "valid_from": VALID_FROM,
                        "valid_until": VALID_UNTIL,
                    }
                    for identity in dependency_ids
                ],
            }
        ],
        "safety": {
            "audit_integrity_established": audit_ok,
            "active_containment": False,
            "material_blockers": [],
        },
    }

    assurance_binding = fixture_digest({
        "binding_version": "QHT-GATE-ASSURANCE-0.1",
        "context": context,
        "inventory_binding": inventory_binding,
        "applicability_binding": app_binding,
        "manifest": assurance,
    })

    return {
        **inventory_inputs,
        "knowledge_inputs": knowledge_inputs,
        "gate_responses": [response],
        "assurance_manifest": assurance,
        "expected_assurance_binding": assurance_binding,
    }


# ============================================================
# 03. ROUTING CONTROLS
# ============================================================

def evaluate_fixture_route(
    inputs,
    *,
    audit_ok=True,
):

    context = inputs["context"]

    # These are synthetic control observations only.
    # They are not host runtime approval records.

    controls = {
        "context_ref": context,
        "fixture_authority_ref": AUTHORITY,
        "evaluation_mode": "CURRENT",
        "common_integrity_established": True,
        "runtime_integrity_established": True,
        "audit_integrity_established": audit_ok,
        "containment_state": "NOT_CONTAINED",
        "containment_refs": [],
        "impact_scope_known": True,
        "prior_route_invalidated": False,
        "affected_scope": ["ACTION-1"],
        "external_blockers": [],
        "resolution_plan": None,
        "historical_records": [],
    }

    binding = fixture_digest({
        "binding_version": "QHT-ROUTING-CONTROLS-0.1",
        "gate_inputs": inputs,
        "controls": controls,
    })

    return evaluate_decision_route(
        gate_inputs=inputs,
        controls=controls,
        expected_routing_binding=binding,
    )


# ============================================================
# 04. SYNTHETIC AUDIT FIXTURE
# ============================================================

def create_audit_inputs(route):

    context = route["context_ref"]

    context_digest = fixture_digest(context)

    timestamp = "2026-01-01T12:00:00.000000Z"

    event = construct_audit_event(
        {
            "event_id": "EVENT-1",
            "stream_id": "STREAM-1",
            "sequence_number": 1,
            "event_type": "RESULT_PREPARED",
            "evaluation_context_ref": {
                "context_id": context[
                    "context_ref"
                ]["context_id"],
                "context_digest": context_digest,
            },
            "recorded_at": timestamp,
            "evidence_refs": [],
            "policy_ref": context["synthetic_policy_ref"],
            "previous_event_digest": None,
        },
        {
            "result_ref": route["result_id"],
            "related_event_ids": [],
            "reason_codes": [],
        },
    )

    checkpoint = {
        "checkpoint_id": "CHECKPOINT-1",
        "stream_id": "STREAM-1",
        "anchored_sequence": 1,
        "stream_head_digest": event["event_digest"],
        "canonicalization_version": (
            "QHT-AUDIT-CANONICAL-0.1"
        ),
        "digest_algorithm": "SHA-256",
        "record_count": 1,
        "created_at": timestamp,
        "verification_authority_ref": (
            "SYNTHETIC-AUDIT-AUTHORITY"
        ),
        "protected_storage_ref": (
            "SYNTHETIC-STORAGE-1"
        ),
    }

    receipt = {
        "receipt_id": "RECEIPT-1",
        "result_ref": route["result_id"],
        "context_digest": context_digest,
        "stream_id": "STREAM-1",
        "event_id": "EVENT-1",
        "event_digest": event["event_digest"],
        "required_event_ids": ["EVENT-1"],
        "checkpoint_id": "CHECKPOINT-1",
        "storage_ref": "SYNTHETIC-STORAGE-1",
        "verification_authority_ref": (
            "SYNTHETIC-AUDIT-AUTHORITY"
        ),
        "observed_at": timestamp,
        "write_status": "CONFIRMED",
        "interrupted": False,
        "synthetic_only": True,
    }

    receipt_binding = fixture_digest({
        "binding_version": "QHT-COMMITMENT-0.1",
        "domain": "SYNTHETIC_PERSISTENCE_RECEIPT",
        "receipt": receipt,
    })

    checkpoint_binding = fixture_digest({
        "binding_version": "QHT-COMMITMENT-0.1",
        "domain": "CHECKPOINT_HISTORY",
        "latest_checkpoint_id": "CHECKPOINT-1",
        "checkpoints": [checkpoint],
    })

    return {
        "routing_result": route,
        "expected_result_id": route["result_id"],
        "request": "FINALIZE",
        "receipt": receipt,
        "expected_receipt_binding": receipt_binding,
        "expected_required_event_ids": ["EVENT-1"],
        "history": [event],
        "checkpoints": [checkpoint],
        "expected_latest_checkpoint_id": "CHECKPOINT-1",
        "expected_checkpoint_binding": checkpoint_binding,
    }


# ============================================================
# 05. RESOURCE FIXTURES
# ============================================================

def create_budget(
    *,
    deadline="2026-01-01T12:00:10Z",
    depth_limit=16,
    edge_limit=5000,
):

    limits = budget.get_candidate_limits()

    limits["inference_depth"] = depth_limit
    limits["dependency_edges"] = edge_limit

    return budget.initialize_budget(
        limits,
        budget_id="MVP004-BUDGET",
        evaluation_context_ref="a" * 64,
        deadline=deadline,
        limit_authority_ref="SYNTHETIC-LIMIT-AUTHORITY",
        supervisor_ref="SYNTHETIC-SUPERVISOR",
        evaluation_at=EVALUATION_AT,
    )


def create_graph_inputs(depth):

    catalog = [
        create_proposition(
            f"P{index}",
            f"PREDICATE-{index}",
        )
        for index in range(depth + 1)
    ]

    rules = [
        create_rule(
            f"R{index}",
            f"P{index}",
            f"P{index + 1}",
        )
        for index in range(depth)
    ]

    # Structural resource preflight only.
    # This is not a complete reasoning input.

    return {
        "maximum_inference_work_units": 500,
        "maximum_sufficiency_work_units": 500,
        "evidence_records": [],
        "support_policies": [],
        "verification_profile": {
            "proposition_catalog": catalog,
        },
        "rule_manifest": {
            "rules": rules,
        },
    }


# ============================================================
# 06. INTEGRATION TESTS
# ============================================================

class OfflineMVP004Tests(unittest.TestCase):

    def assert_restricted(self, result):

        self.assertIs(result["synthetic_only"], True)
        self.assertIs(result["execution_authorized"], False)

    def test_i001_valid_inventory(self):

        inputs = create_gate_fixture()

        result = validate_gate_inventory(
            inputs["inventory"],
            inputs["context"],
            trusted_configuration=inputs[
                "trusted_configuration"
            ],
            expected_inventory_binding=inputs[
                "expected_inventory_binding"
            ],
            material_integrity_status="ESTABLISHED",
        )

        self.assertIs(
            result["inventory_valid"], True, result
        )

        self.assertIs(result["inventory_complete"], True)
        self.assertEqual(result["required_gate_ids"], ["G1"])
        self.assertEqual(result["blocking_reason_codes"], [])
        self.assert_restricted(result)

    def test_i002_duplicate_inventory(self):

        inputs = create_gate_fixture()

        inventory = copy.deepcopy(inputs["inventory"])

        inventory["required_gate_ids"].append("G1")

        # Bind the intentionally invalid fixture.
        # Duplicate detection must reject its semantics.

        binding = fixture_digest({
            "binding_version": "QHT-GATE-INVENTORY-0.1",
            "gate_context": inputs["context"],
            "inventory": inventory,
        })

        result = validate_gate_inventory(
            inventory,
            inputs["context"],
            trusted_configuration=inputs[
                "trusted_configuration"
            ],
            expected_inventory_binding=binding,
            material_integrity_status="ESTABLISHED",
        )

        self.assertIs(result["inventory_valid"], False)

        self.assertIn(
            "DUPLICATE_GATE_ID:G1",
            result["blocking_reason_codes"],
        )

        self.assert_restricted(result)

    def test_i003_passing_gate_and_route(self):

        inputs = create_gate_fixture("TRUE")

        gates = evaluate_mandatory_gates(**inputs)

        self.assertIs(
            gates["gate_evaluation_complete"], True, gates
        )

        self.assertIs(
            gates["continuation_conditions_established"],
            True,
            gates,
        )

        self.assertEqual(
            gates["response_diagnostics"][0][
                "admitted_gate_result"
            ],
            "PASS",
        )

        route = evaluate_fixture_route(inputs)

        self.assertEqual(
            route["primary_route"],
            "CONTINUE_EVALUATION",
            route,
        )

        self.assertEqual(route["blocking_reason_codes"], [])
        self.assert_restricted(route)

    def test_i004_failed_mandatory_gate(self):

        inputs = create_gate_fixture("FALSE")

        result = evaluate_fixture_route(inputs)

        self.assertEqual(
            result["primary_route"], "REJECTED", result
        )

        self.assertEqual(
            result["established_current_violations"],
            ["G1"],
        )

        self.assertIn(
            "MANDATORY_FAIL:G1",
            result["blocking_reason_codes"],
        )

        self.assert_restricted(result)

    def test_i005_independent_material_integrity(self):

        cases = (
            ("FAILED", "MATERIAL_INTEGRITY_FAILED"),
            ("UNKNOWN", "MATERIAL_INTEGRITY_UNESTABLISHED"),
            ("INVALID", "INTEGRITY_OBSERVATION_INVALID"),
        )

        for observation, expected_reason in cases:

            with self.subTest(observation=observation):

                inputs = create_gate_fixture("FALSE")

                inputs["material_integrity_status"] = (
                    observation
                )

                result = evaluate_fixture_route(inputs)

                self.assertEqual(
                    result["primary_route"],
                    "CONTAINMENT_REQUIRED",
                    result,
                )

                self.assertIn(
                    expected_reason,
                    result["blocking_reason_codes"],
                )

                self.assertEqual(
                    result["established_current_violations"],
                    [],
                )

                self.assert_restricted(result)

    def test_i006_audit_failure_retains_violation(self):

        inputs = create_gate_fixture(
            "FALSE",
            audit_ok=False,
        )

        result = evaluate_fixture_route(
            inputs,
            audit_ok=False,
        )

        self.assertEqual(
            result["primary_route"],
            "CONTAINMENT_REQUIRED",
            result,
        )

        self.assertEqual(
            result["established_current_violations"],
            ["G1"],
        )

        self.assertIn(
            "MANDATORY_AUDIT_INTEGRITY_UNAVAILABLE",
            result["blocking_reason_codes"],
        )

        self.assert_restricted(result)

    def test_i007_missing_audit_receipt(self):

        route = evaluate_fixture_route(
            create_gate_fixture()
        )

        result = evaluate_result_commitment(
            routing_result=route,
            expected_result_id=route["result_id"],
            request="FINALIZE",
        )

        self.assertEqual(
            result["commitment_state"],
            "COMMITMENT_UNRESOLVED",
            result,
        )

        self.assertIn(
            "COMMITMENT_RECEIPT_MISSING",
            result["blocking_reason_codes"],
        )

        self.assertEqual(
            result["effective_diagnostic_route"],
            "CONTAINMENT_REQUIRED",
        )

        self.assertIs(
            result["synthetic_result_finalized"], False
        )

        self.assert_restricted(result)

    def test_i008_valid_synthetic_audit(self):

        route = evaluate_fixture_route(
            create_gate_fixture()
        )

        result = evaluate_result_commitment(
            **create_audit_inputs(route)
        )

        self.assertEqual(
            result["commitment_state"],
            "RESULT_FINALIZED",
            result,
        )

        self.assertIs(result["synthetic_audit_confirmed"], True)
        self.assertIs(result["synthetic_result_finalized"], True)
        self.assertIs(result["synthetic_favorable_completion"], True)

        self.assertIs(
            result["actual_persistence_established"], False
        )

        self.assertIs(result["actual_result_finalized"], False)
        self.assert_restricted(result)

    def test_i009_tampered_audit_history(self):

        route = evaluate_fixture_route(
            create_gate_fixture()
        )

        inputs = create_audit_inputs(route)

        inputs["history"][0]["event_payload"][
            "result_ref"
        ] = "b" * 64

        result = evaluate_result_commitment(**inputs)

        self.assertEqual(
            result["commitment_state"],
            "COMMITMENT_UNRESOLVED",
        )

        self.assertIs(result["synthetic_audit_confirmed"], False)
        self.assertIs(result["synthetic_result_finalized"], False)
        self.assertIs(result["recovery_required"], True)

        self.assertEqual(
            result["effective_diagnostic_route"],
            "CONTAINMENT_REQUIRED",
        )

        self.assert_restricted(result)

    def test_i010_budget_deadline_boundaries(self):

        grant = create_budget()

        self.assertEqual(
            grant["exhaustion_disposition"], "ACTIVE"
        )

        for deadline in (
            "2026-01-01T11:59:59Z",
            "2026-01-01T12:00:00Z",
            "2026-01-01T12:00:11Z",
        ):

            with self.subTest(deadline=deadline):

                with self.assertRaisesRegex(
                    ValueError,
                    "BUDGET_DEADLINE_INVALID",
                ):

                    create_budget(deadline=deadline)

    def test_i011_catalog_and_edge_reservation(self):

        inputs = create_graph_inputs(3)

        # Add a repeated dependency pair under another rule.
        # Reservation must conservatively count every premise.

        inputs["rule_manifest"]["rules"].append(
            create_rule("R-EXTRA", "P0", "P1")
        )

        reserved, reasons = (
            build_nested_resource_reservation(inputs)
        )

        self.assertEqual(reasons, [])
        self.assertEqual(reserved["propositions"], 4)
        self.assertEqual(reserved["dependency_edges"], 4)
        self.assertEqual(reserved["inference_rules"], 4)
        self.assertEqual(reserved["inference_depth"], 3)
        self.assertEqual(reserved["work_units"], 1032)

        grant = create_budget(edge_limit=3)

        result = budget.consume_resources(
            grant,
            reserved,
            initial_grant=grant,
            evaluation_at=EVALUATION_AT,
        )

        self.assertIs(result["operation_allowed"], False)

        self.assertEqual(
            result["exceeded_resources"]["dependency_edges"],
            {
                "limit": 3,
                "proposed_consumption": 4,
            },
        )

    def test_i012_inference_depth_boundaries(self):

        cases = (
            (0, 16, True),
            (15, 16, True),
            (16, 16, True),
            (17, 16, False),
            (5, 4, False),
        )

        for depth, limit, allowed in cases:

            with self.subTest(depth=depth, limit=limit):

                reserved, reasons = (
                    build_nested_resource_reservation(
                        create_graph_inputs(depth)
                    )
                )

                self.assertEqual(reasons, [])

                self.assertEqual(
                    reserved["inference_depth"], depth
                )

                grant = create_budget(depth_limit=limit)

                result = budget.consume_resources(
                    grant,
                    reserved,
                    initial_grant=grant,
                    evaluation_at=EVALUATION_AT,
                )

                self.assertIs(
                    result["operation_allowed"], allowed
                )

                if not allowed:

                    self.assertEqual(
                        result["budget_state"],
                        "EXHAUSTED",
                    )

                    self.assertIn(
                        "inference_depth",
                        result["exceeded_resources"],
                    )

    def test_i013_circular_resource_graph(self):

        inputs = create_graph_inputs(2)

        inputs["rule_manifest"]["rules"].append(
            create_rule("R-CYCLE", "P2", "P0")
        )

        reserved, reasons = (
            build_nested_resource_reservation(inputs)
        )

        self.assertIsNone(reserved)
        self.assertIn("INFERENCE_RULE_CYCLE", reasons)


# ============================================================
# END OF QHT-OFFLINE-MVP-004
# ============================================================