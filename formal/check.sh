#!/usr/bin/env bash
# Build the local modules from source. Never resolve against stale object files.
set -euo pipefail
cd "$(dirname "$0")"
build="$(mktemp -d)"
trap 'rm -rf "$build"' EXIT
export LEAN_PATH="$build"
lean --version
for name in Caption SemioticConstitution TermsChange ConsultativeUnity AnswerableRecord DurableDelivery AccountableSuccession Governance RiskVerification Forgiveness Agency Dependence Geometry GeometryCases Incidence Obstruction Futility Chilling Witness Desires Commission ReturnKey Roster Truthfulness Eosphorus Continuity AuthorityHistory AuthorityHistoryCases StatutoryChange BudgetContinuity BudgetContinuityCases Ride Power Depot Care CareCases Selection SelectionCases Warrants WarrantCases Correction CorrectionCases Reservation ReservationCases Refusal RefusalCases Succession SuccessionCases SuccessionDispatch UncertainEffect Recovery RecoveryCases AfterRefusal AfterRefusalCases QuestionFit QuestionFitCases Measurement MeasurementCases PublicCriterion PublicCriterionCases ResearchPromotion ResearchPromotionCases BoundedClaim BoundedClaimCases ObservationBinding ObservationBindingCases ParameterBinding ParameterBindingCases FailureAccounting FailureAccountingCases ArtifactAdmission ArtifactAdmissionCases ArtifactBinding ArtifactBindingCases StudyRegistration StudyRegistrationCases Council CouncilCases HazardScreen HazardScreenCases Regression RegressionCases ValidationWarrant ValidationWarrantCases VerificationScope VerificationScopeCases AttestedState AttestedStateCases CorroborationScope CorroborationScopeCases ExecutionBoundary ExecutionBoundaryCases TelemetryBounds TelemetryBoundsCases Review ReviewCases Commitment CommitmentCases ContractLineage ContractLineageCases Respite RespiteCases Together TogetherCases Urgency UrgencyCases Method MethodCases Dispatch Cooperation NonAppropriation DispatchCases Horizon HorizonCases Delay DelayCases Names NamesCases Intake IntakeCases Witnesses WitnessCases TypedCoherence RelationalCare Hindrance; do
  lean -DwarningAsError=true -o "$build/$name.olean" "$name.lean" | tee "$build/$name.log"
  if grep -w sorryAx "$build/$name.log"; then exit 1; fi
done
for name in FrontierWarrant FrontierMediator OutcomeIntegrity ScoreBoundary ScoreBoundaryCases SettlementReporting SettlementReportingCases AnnotationBinding AnnotationBindingCases ReplayScope ReferenceBinding LedgerReconciliation AffiliationProjection PassageAccounting InquiryCoverage RequestOrigin EvidenceAlternatives PhaseReceipts ComparisonCells TemporalOverlap PackageVote OverlapAccounting NoticeCoverage RetentionScope RecusalScope DeliberationAssent DecisionReview EvidenceClassCoverage ReworkAccounting RepresentationScope NonObjection QuestionAgreement OptionMenu AvailabilityWindow CumulativeRelief RestrictionDuration PooledOrigin CorrectionStability StopConditions PermittedChoice HardshipScope ConditionalRelease ReviewCapacity ScopedDenial AssessmentAmount NetMovement LabelCounts IdentityEvidence RouteBinding AuditBinding ScenarioExposure Additionality BurdenTerms SharedObligation ReportChange LaterTrigger CounterpartyMargins ComparisonCoverage ManifestIntegrity AliasCandidates RetrievalReceipt DispositionHistory ScopedDisplay DependencyClosure LeadDisposition RankChange CollectiveAttribution ArtifactForm ConnectivityWithdrawal RoleFilter ControlOperation ReportingAppointment ReformReview ReformReviewCases ConcessionReview ConcessionReviewCases PublicWorksReview StageReadiness LossAllocation ServiceReform ServiceReformCases ForecastWarrant ForecastWarrantCases EffectiveAnswerability EffectiveExit; do
  lean -DwarningAsError=true -o "$build/$name.olean" "$name.lean" | tee "$build/$name.log"
  if grep -w sorryAx "$build/$name.log"; then exit 1; fi
done
python3 ../answerability_compare.py > "$build/AnswerabilityComparison.lean"
lean -DwarningAsError=true "$build/AnswerabilityComparison.lean"
python3 check_reservation.py

python3 ../exit_compare.py > "$build/ExitComparison.lean"
lean -DwarningAsError=true "$build/ExitComparison.lean"

lean -DwarningAsError=true -o "$build/IndependentSafeguards.olean" IndependentSafeguards.lean
python3 ../safeguards_compare.py > "$build/SafeguardsComparison.lean"
lean -DwarningAsError=true "$build/SafeguardsComparison.lean"

python3 ../forgiveness.py --lean Forgiveness > "$build/ForgivenessComparison.lean"
lean -DwarningAsError=true "$build/ForgivenessComparison.lean"

python3 ../risk_verification.py --lean RiskVerification > "$build/RiskVerificationComparison.lean"
lean -DwarningAsError=true "$build/RiskVerificationComparison.lean"

lean -DwarningAsError=true -o "$build/Inclusion.olean" Inclusion.lean
python3 ../inclusion.py --lean Inclusion > "$build/InclusionComparison.lean"
lean -DwarningAsError=true "$build/InclusionComparison.lean"

# Provision, exercise, and private meaning: shared bounded advisory mirror.
lean -DwarningAsError=true -o "$build/MeaningOpportunity.olean" MeaningOpportunity.lean | tee "$build/MeaningOpportunity.log"
if grep -w sorryAx "$build/MeaningOpportunity.log"; then exit 1; fi
python3 ../meaning_opportunity.py --lean MeaningOpportunity > "$build/MeaningOpportunityComparison.lean"
lean -DwarningAsError=true "$build/MeaningOpportunityComparison.lean"
echo "222 meaning/opportunity comparisons passed."

python3 ../accountable_succession_compare.py --lean AccountableSuccession > "$build/AccountableSuccessionComparison.lean"
lean -DwarningAsError=true "$build/AccountableSuccessionComparison.lean"
echo "1651 accountable succession comparisons passed."
