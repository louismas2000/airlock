# LAYER 0: LOGIC & FORMAL REASONING

Function: The grammar of reasoning. Minimum formal tools needed to
express physical laws and derive consequences. The model sees this
layer FIRST, before any physical or scientific content.

Concepts: 11
Target volume: 100-150 pages (this document is the seed text;
expansion pipeline generates variations)

===================================

CONCEPT: L0.1 — Logical operators (and, or, not, if-then)

GROUNDING LINK: Primitive — no lower dependency

MECHANISM:
A system contains propositions P, Q, R, each of which takes a value in {0, 1}, because each proposition is treated as a switch that takes value 0 or 1. A conjunction mechanism takes two inputs (P, Q) and produces an output C. C is defined as 1 only when P = 1 and Q = 1, therefore any case with P = 0 or Q = 0 produces C = 0. A disjunction mechanism takes (P, Q) and produces D. D is defined as 1 when at least one input is 1, therefore D = 0 occurs only when both inputs are 0. A negation mechanism takes one input P and produces N. N is defined as 1 when P = 0 and 0 when P = 1, therefore N inverts the value. A conditional mechanism takes (P, Q) and produces I. I is defined as 0 only in the case P = 1 and Q = 0, therefore all other cases produce I = 1. The constraint that makes this work is that each proposition is evaluated under the same assignment of values, because mixing assignments produces ambiguity.

OBSERVABLE CONSEQUENCE:
When conjunction operates, the output pattern is restrictive because it produces 1 only in the most constrained case, therefore conjunction reduces the set of assignments that keep the output at 1. When disjunction operates, the output pattern is permissive because it produces 1 in multiple cases. When negation operates, observed outputs invert because 0 becomes 1 and 1 becomes 0, therefore a statement and its negation cannot share the same value under the same assignment. When the conditional operates, the observable failure case is specific because it appears only when the first input is 1 while the second is 0. As a result, composite expressions built from these mechanisms create predictable truth patterns because each mechanism is a deterministic mapping from inputs to outputs.

INTERVENTION TEST:
Intervention example 1: Set P = 1 and Q = 0, and compute conjunction and disjunction. Conjunction output C is 0 because both inputs are not 1. Disjunction output D is 1 because at least one input is 1. Now intervene by setting Q := 1 while keeping P = 1. C becomes 1 (since P = 1 and Q = 1) and D remains 1 (since at least one is 1). The intervention on a single input changes conjunction but not disjunction, because conjunction requires both inputs while disjunction requires only one.

Intervention example 2: Set P = 1 and Q = 0 and compute the conditional output I. I is 0 because the specific failure case holds (P = 1 and Q = 0). Now intervene by setting P := 0 while keeping Q = 0. I becomes 1 since the failure case no longer holds. As a second intervention, set P := 1 and Q := 1. I becomes 1 since P = 1 and Q = 1 does not match the failure case.

THIS IS CALLED: Logical operators (and, or, not, if-then)

WORKED EXAMPLES:
Example 1: Let P = 0 and Q = 0. Conjunction C = 0 because at least one input is 0. Disjunction D = 0 because both inputs are 0. Negation of P gives N = 1 because P = 0. Conditional I(P→Q) = 1 because the failure case (1, 0) does not hold.

Example 2: Let P = 0 and Q = 1. Conjunction C = 0 because not both inputs are 1. Disjunction D = 1 because at least one input is 1. Negation of Q gives NQ = 0 because Q = 1. Conditional I(P→Q) = 1 because P = 0, therefore the failure case cannot occur.

Example 3: Let P = 1 and Q = 0. Conjunction C = 0 because Q = 0. Disjunction D = 1 because P = 1. Negation of Q gives NQ = 1 because Q = 0. Conditional I(P→Q) = 0 because the failure case holds.

Example 4: Let P = 1 and Q = 1. Conjunction C = 1 because both inputs are 1. Disjunction D = 1 because at least one input is 1. Negation of P gives NP = 0 because P = 1. Conditional I(P→Q) = 1 because the failure case does not hold.

COUNTERFACTUAL:
If conjunction sometimes produced 1 when (P, Q) = (1, 0), the output would not indicate joint satisfaction because it would be compatible with a missing input, therefore using conjunction to enforce simultaneous conditions would break. If negation did not flip values, a proposition and its negation could both be 1, therefore later consistency checks would fail without this separation. If the conditional lacked a specific failure case, implication would not constrain the relationship between P and Q because any assignment could satisfy it, therefore conditional reasoning would not imply anything.

CONNECTIONS UPWARD:
The next layer requires these mechanisms because it must combine constraints and derive consequences from multiple statements, therefore without these combination rules it cannot represent structured rule systems.

===================================

CONCEPT: L0.2 — Contradiction (P and not-P)

GROUNDING LINK: Primitive — no lower dependency

MECHANISM:
A system contains a proposition P that takes a value in {0, 1}, because P is treated as a binary variable. A second proposition NP is defined as the complement of P within the same assignment. A contradiction mechanism evaluates a pair (P, NP) under one assignment, because both refer to the same underlying variable state. The mechanism checks whether P = 1 and NP = 1 simultaneously. The constraint is that NP is interpreted as "P is 0" within the same assignment, because otherwise NP could refer to a different assignment and the pair would not be comparable. When the contradiction check receives (P, NP), it produces an output K in {0, 1} where K = 1 indicates inconsistency. K is defined to trigger when the system asserts both P and its complement as 1, therefore K = 1 occurs exactly when (P, NP) = (1, 1) given that NP is the complement of P. This produces a structural impossibility: if P = 1 then NP must be 0, and if P = 0 then NP must be 1, therefore the state (1, 1) cannot occur when the complement relation holds.

OBSERVABLE CONSEQUENCE:
When the complement relation holds, the observable pair values are restricted because only (P, NP) = (0, 1) or (1, 0) can appear, therefore any observation of (1, 1) indicates that at least one component is not being evaluated under the same assignment or not using the complement rule. As a result, inconsistency becomes detectable because it has a unique signature, therefore a system can flag impossible joint assertions. When a collection of propositions contains both P and NP asserted as 1, downstream derivations become unconstrained because anything can be "derived" from incompatible assumptions, therefore detecting this state prevents arbitrary outputs that follow from inconsistency.

INTERVENTION TEST:
Intervention example 1: Set P = 1 and define NP = 1 − P, because NP is constrained as a complement, therefore NP = 0. The pair is (1, 0), so K = 0 because the inconsistent pair (1, 1) is absent, therefore no contradiction is flagged. Now intervene by forcing NP := 1 while holding P = 1, because the intervention breaks the complement constraint, therefore the pair becomes (1, 1) and K = 1.

Intervention example 2: Set P = 0 and define NP = 1 − P, because NP complements P, therefore NP = 1. The pair is (0, 1), so K = 0 because the inconsistent pair is absent. Now intervene by redefining NP := P (so NP matches P instead of complementing it), therefore the pair becomes (0, 0). K remains 0 because (1, 1) is absent, however the system no longer represents a complement relation, which causes later consistency operations to produce incorrect results because NP no longer excludes P.

THIS IS CALLED: Contradiction (P and not-P)

WORKED EXAMPLES:
Example 1: Let P = 1 and NP = 0 under the complement constraint NP = 1 − P. The contradiction indicator K = 0 because (1, 1) does not hold, therefore the joint assertion is consistent.

Example 2: Let P = 0 and NP = 1 under NP = 1 − P. The contradiction indicator K = 0 because the joint assertion matches the complement relation, therefore no inconsistency is present.

Example 3: Let P = 1 and NP = 1 as stored assertions. K = 1 because the pair equals (1, 1), therefore the system flags inconsistency given that both a value and its complement are asserted as 1.

COUNTERFACTUAL:
If inconsistency were not detectable as a distinct joint pattern, a system could carry incompatible assertions without noticing because no check would trigger, therefore subsequent derivations could produce outputs that depend on which incompatible piece is used. If the complement relation were not enforced within one assignment, P and NP could both be 1 by referring to different assignments, therefore the check would be meaningless because it would compare unrelated states. Without an inconsistency flag, constraint propagation would break because constraints would not exclude impossible combinations, therefore any composite rule system would lose reliability.

CONNECTIONS UPWARD:
The next layer requires inconsistency detection because it must reject impossible joint constraints and keep derivations stable, therefore without an inconsistency signal it cannot maintain coherent rule-based updates.

===================================

CONCEPT: L0.3 — Sets and membership

GROUNDING LINK: Primitive — no lower dependency

MECHANISM:
A mechanism exists to distinguish between elements that satisfy a specific criterion and those that do not. This mechanism, denoted as S, acts as a boundary definition. For any given element x, the mechanism performs a binary test: if x satisfies the criterion, the membership status M(x, S) is 1. If x does not satisfy the criterion, M(x, S) is 0. Consequently, the mechanism partitions the universe of all possible elements into two distinct groups: those inside the boundary and those outside.

Operations can define new boundaries based on existing ones. A Union operation takes two boundaries A and B and defines a new boundary U where M(x, U) is 1 if M(x, A) is 1 OR M(x, B) is 1. Therefore, the Union creates a broader enclosure. An Intersection operation defines a boundary I where M(x, I) is 1 only if M(x, A) is 1 AND M(x, B) is 1. Therefore, the Intersection creates a narrower, more restrictive enclosure. A Complement operation defines a boundary C relative to a universal collection U, where M(x, C) is 1 if and only if M(x, A) is 0. This inverts the partition. The constraint that makes this work is that membership is definite; an element cannot be "half-in" or "vaguely in" a specific collection, because ambiguous membership would make the binary test undefined.

OBSERVABLE CONSEQUENCE:
When the membership mechanism operates, observable distinctness emerges. Elements sharing the membership property can be treated as a single unit for subsequent operations, whereas non-members are excluded. When the Union operation is applied, the count of included elements increases or stays the same, because it combines groups. When the Intersection operation is applied, the count decreases or stays the same, because it filters for simultaneous satisfaction of criteria. Consequently, complex filtering rules can be built by layering these operations, resulting in precise selection of elements that meet highly specific composite requirements.

INTERVENTION TEST:
Intervention example 1: Define Collection A containing elements {x, y} and Collection B containing {y, z}. Compute Union U. U contains {x, y, z} because y is in both and x, z are in at least one. Now intervene by removing y from Collection A. The Union U still contains {x, y, z} because y remains in B. This demonstrates that Union provides redundancy; removing an element from one source does not remove it from the output if it exists in another source.

Intervention example 2: Define Collection A as {x, y} and B as {y, z}. Compute Intersection I. I contains {y} because only y is present in both. Now intervene by adding z to Collection A. The Intersection I updates to include {y, z} because z is now present in both A and B. Consequently, the output of the intersection mechanism is highly sensitive to absent elements; a single "Out" status in any constituent collection blocks membership in the result.

THIS IS CALLED: Sets and membership

WORKED EXAMPLES:
Example 1: Let the universal collection be {1, 2, 3, 4, 5}. Let Collection A be defined by the rule "is even": {2, 4}. Let Collection B be defined by the rule "is greater than 3": {4, 5}. Intersection A ∩ B: the element must satisfy both rules. Only {4} qualifies. Union A ∪ B: the element must satisfy at least one rule. {2, 4, 5} qualifies. Complement of A: all elements not in A, therefore {1, 3, 5}.

Example 2: Let Collection X be {Alpha, Beta}. Let Collection Y be {Gamma}. Intersection X ∩ Y: empty collection. No element is in both. Union X ∪ Y: {Alpha, Beta, Gamma}. Membership check: Is Alpha in X? Yes (1). Is Alpha in Y? No (0). Is Alpha in X ∪ Y? Yes (1).

Example 3: Subset relationship. Let P = {1, 2} and Q = {1, 2, 3}. Test: For every element e in P, is e also in Q? 1 is in P and Q. 2 is in P and Q. Result: P is a subset of Q, because every member of P is also a member of Q. This implies that any property holding for all members of Q necessarily holds for all members of P.

COUNTERFACTUAL:
If the membership mechanism were ambiguous, such that M(x, A) could be "maybe," then boundaries would not effectively separate elements. Operations like Intersection would fail to produce determinate results, because "maybe" AND "yes" has no defined output. Consequently, systems relying on categorization would collapse because they could not reliably exclude invalid elements. If the Union operation excluded elements present in both collections (like an exclusive-or), combining resources would result in loss at the overlap, which contradicts the additive logic of inclusion.

CONNECTIONS UPWARD:
The next layer requires this concept to define distinct types of entities and to establish boundaries between different regions or systems. Without membership logic, it cannot distinguish between the components that belong to a system and those that belong to its surroundings, therefore classification and boundary-based reasoning become impossible.

===================================

CONCEPT: L0.4 — Functions and mappings (input → output)

GROUNDING LINK: Primitive — no lower dependency

MECHANISM:
A system contains a set of inputs X and a set of outputs Y. A mapping is defined only when inputs and outputs are drawn from specified domains, therefore the mechanism begins by specifying a domain DX and a codomain DY. A mapping mechanism is a rule F that takes an input x in DX and produces an output y in DY. F is a procedure that assigns an output to each permitted input, therefore evaluation is defined as y = F(x) given that x is in DX. The constraint that makes this mechanism well-formed is single-valuedness: for each x in DX, exactly one y in DY is produced. If one x produced multiple outputs then prediction would be ambiguous, therefore the mechanism enforces a unique output. A second constraint is closure: outputs must lie inside DY, because otherwise the mechanism would produce values outside its declared range and composition with other mappings would not be defined. Given a mapping F and an input x, the output is determined by the rule definition, therefore repeating the evaluation on the same x reproduces the same y under deterministic conditions.

OBSERVABLE CONSEQUENCE:
When a mapping is well-formed, outputs are predictable because the same input leads to the same output under fixed rules, therefore observed variability in y implies either x changed or the rule changed. When two inputs x1 and x2 produce the same output y, the mechanism is many-to-one because distinct inputs can map to one output, therefore observing y alone may not identify which input produced it. When distinct outputs correspond to distinct inputs, the mapping is one-to-one within the considered subset, therefore observing y identifies x within that subset given that the rule is fixed. As a result, mappings support composition: if G maps from DY to DZ and F maps from DX to DY, then G(F(x)) is defined because the output of F lies in the domain of G, therefore multi-step transformations become computable.

INTERVENTION TEST:
Intervention example 1 (input intervention): Define DX = integers and DY = integers, and define F(x) = 2x + 1. Evaluate at x = 3, because the rule specifies the computation, therefore y = F(3) = 2·3 + 1 = 7. Now intervene by setting x := 4, because this changes the input while keeping the rule fixed, therefore y becomes F(4) = 9. The observed change Δy = 2 occurs because the rule increases output by 2 when input increases by 1, therefore the mapping structure is revealed by the intervention.

Intervention example 2 (rule intervention): Keep DX and DY as integers and fix x = 3. Evaluate under F(x) = 2x + 1 to get y = 7, because the computation rule determines the output. Now intervene by replacing the rule with H(x) = 2x − 1 while holding the same input, therefore the output becomes H(3) = 5. The output shift occurs because the constant term changed, therefore rule interventions distinguish rule effects from input effects.

THIS IS CALLED: Functions and mappings (input → output)

WORKED EXAMPLES:
Example 1: Let DX be integers and DY be integers, and define F(x) = x + 3. For x = 0, y = 3 because adding 3 shifts the output. For x = 5, y = 8 because the same rule applies.

Example 2: Let DX be {0, 1} and DY be {0, 1}, and define F(0) = 1 and F(1) = 0. For x = 0, y = 1 because the rule assigns 1. For x = 1, y = 0 because the rule assigns 0.

Example 3: Let DX be integers and DY be integers, and define F(x) = x mod 3 (the remainder after dividing by 3). For x = 2, y = 2 because the remainder is 2. For x = 5, y = 2 because 5 and 2 differ by a multiple of 3, therefore the output collides at 2. This mapping is many-to-one because distinct inputs produce the same output.

Example 4: Let DX be integers and DY be integers, and define G(y) = y − 4. If F(x) = 2x + 1 and x = 3, then F(3) = 7, therefore G(F(3)) = G(7) = 3 because G subtracts 4. This composition works because F outputs an integer and G accepts an integer, therefore the combined mapping is defined.

COUNTERFACTUAL:
If a mapping were not single-valued, one input could produce multiple outputs because the rule would be ambiguous. Prediction would fail because output would not be determined by input and rule. If the domain and codomain were not specified, "valid inputs" would be unclear because membership would be undefined, therefore evaluation could not determine whether an input is permitted. If closure failed, outputs could fall outside the codomain, therefore subsequent compositions would break because the next mapping's domain would not include the produced output.

CONNECTIONS UPWARD:
The next layer requires deterministic input-to-output structure because it must express state update rules and compute consequences from given conditions, therefore without mappings it cannot represent systematic transformations.

===================================

CONCEPT: L0.5 — Equality and inequality

GROUNDING LINK: Primitive — no lower dependency

MECHANISM:
A comparison mechanism evaluates the relationship between two quantities or expressions, A and B. The mechanism of equality checks if the value of A is identical to that of B. If A − B = 0, the state is "Equal" (A = B), therefore this establishes a bidirectional constraint: because A is fixed, B is determined, and vice versa.

The mechanism of inequality evaluates the ordering of non-identical values. If A − B > 0, the state is "Greater Than" (A > B). If A − B < 0, the state is "Less Than" (A < B). Unlike equality, inequality imposes a directional constraint (a lower or upper bound) rather than a precise value. Transitivity is a structural property of this mechanism: if A > B and B > C, it necessitates that A > C. This allows ordering to propagate through a chain of variables without direct comparison of the endpoints.

OBSERVABLE CONSEQUENCE:
When equality operates, degrees of freedom in a system are reduced. For every equality constraint introduced, one independent variable becomes dependent on others. Consequently, a system with N variables and N independent equality constraints converges to a single unique state. When inequality operates, it creates permissible regions rather than specific points. The observable consequence is that variables remain free to change as long as they stay within the defined bounds. If a variable moves to violate the inequality (for example, A drops below B when A > B is required), the relationship is broken, which triggers a validity failure in the wider system.

INTERVENTION TEST:
Intervention example 1: System defined by X + Y = 10. Set X = 3. Because of the equality constraint, Y must be 7. Intervene to change X to 5. Y must shift to 5 to maintain the equality. The constraint forces correlation; Y cannot remain 7 when X changes, because the sum would no longer equal 10.

Intervention example 2: System defined by Z > 5. Set Z = 6. The state is valid. Intervene to decrease Z to 5.1. The state remains valid. Intervene to decrease Z to 4.9. The state becomes invalid. Unlike equality, the inequality allows variation in Z without consequence, until the threshold is crossed. This demonstrates that inequality defines a range of stability rather than a single point.

THIS IS CALLED: Equality and inequality

WORKED EXAMPLES:
Example 1: Substitution. Given A = B and B = C + 2. Since A and B are identical in value, B can be replaced with A in the second expression, therefore A = C + 2. If C = 3, then A must be 5. The equality chain transmits the value.

Example 2: Bounding. Given X < 10 and X > 2. X is constrained to the interval (2, 10). If Y = 2X, then Y is constrained to (4, 20). The inequalities scale with the transformation of the variable.

Example 3: Detecting inconsistency via inequality. Premise 1: P > Q. Premise 2: Q > P. By transitivity, if P > Q, then P − Q is positive. If Q > P, then Q − P is positive (which means P − Q is negative). A number cannot be both positive and negative, therefore Premise 1 and Premise 2 cannot both be true. The system is inconsistent.

COUNTERFACTUAL:
If equality did not imply mutual substitution (A = B does not mean A can replace B), then derivation would be impossible because knowing the value of one variable would tell nothing about a variable equal to it. If inequality lacked transitivity (A > B and B > C did not imply A > C), then ordering would be impossible. Chains of comparison would not compose, and consistent ranking of more than two elements would fail.

CONNECTIONS UPWARD:
 The next layer requires these mechanisms because it must enforce balance constraints and define directional ordering across quantities. Without equality, it cannot express constraints that force two expressions to take the same value across updates. Without inequality, it cannot define bounds or thresholds that separate permissible states from forbidden ones.


===================================

CONCEPT: L0.6 — Variables, constants, parameters

GROUNDING LINK: Primitive — no lower dependency

MECHANISM:
In describing a system, symbols are categorized based on their scope of change. A Constant is a symbol with a fixed value that never changes under any conditions within the defined universe; it serves as a reliable anchor because its value is guaranteed. A Parameter is a symbol that is fixed for a specific instance of a system but can differ between instances, therefore parameters define the configuration of the system. A Variable is a symbol that changes value during the operation of the system, because its value is determined by the system's state updates and interactions with constants and parameters.

The relationship is hierarchical: Constants structure the universe, Parameters structure the specific system, and Variables describe the system's current state. Consequently, the update rules operate on Variables, using Parameters and Constants as coefficients, because only Variables are permitted to change during a run.

OBSERVABLE CONSEQUENCE:
When observing a single system run over time, Variables fluctuate, but Parameters and Constants remain static. If you observe multiple distinct systems of the same type, Variables behave according to the same general rules, but the specific trajectories differ because the Parameters differ. Constants are observable as invariant numbers that appear identical across all systems and all times. Consequently, separating these scopes allows one to distinguish between a change in what is happening (Variable dynamics) and a change in what the system is (Parameter configuration).

INTERVENTION TEST:
Intervention example 1: System defined by Y = mX + b. Here X, Y are Variables; m, b are Parameters. Set m = 2, b = 0. Change X from 1 to 2. Y changes from 2 to 4. This is a Variable change — the state shifts within the same system. Now intervene to change the Parameter m to 3 (while X = 2). Y changes to 6. This is a Parameter change — the system itself has been reconfigured, therefore it responds differently to the same input.

Intervention example 2: Consider the value pi (approximately 3.14) as a Constant. Attempting to "set pi = 4" is an invalid operation because Constants are defined globally and cannot be modified by local intervention. If a symbol allows intervention, it is by definition a Parameter or Variable, not a Constant. The inability to intervene on a symbol is what distinguishes Constants from Parameters.

THIS IS CALLED: Variables, constants, and parameters

WORKED EXAMPLES:
Example 1: A generic update rule. V_next = V_current × R. V is the Variable — it changes every step. R is the Parameter. If R = 1.1, V grows by 10% per step. If R = 0.9, V shrinks by 10% per step. The same rule structure produces qualitatively different behavior because the Parameter differs, therefore the Parameter defines the type of system while the Variable tracks its state.

Example 2: Geometric calculation. C = 2 × pi × r. Here r and C are Variables (they depend on the specific instance). 2 and pi are Constants — they are part of the structural definition itself, not properties of any specific instance.

Example 3: Tuning. Output = G × (Input + B). A constraint is specified on the relationship between Input and Output, because the rule family includes multiple possible configurations. G and B (Parameters) are adjusted until observations satisfy the constraint for selected Inputs, therefore the same rule form can produce different behaviors across system instances. Once G and B are fixed for an instance, the system's variation across runs occurs through Input and Output (Variables), because Parameters no longer change within a run.


COUNTERFACTUAL:
If there were no distinction between Variables and Parameters, general rules could not be formulated. Every specific instance of a relationship would appear as a completely unique rule. One would have to specify "Rule for System_A" and "Rule for System_B" separately, rather than specifying "The General Rule" and noting that "Parameter_A = 2, Parameter_B = 3." Patterns shared across multiple instances could not be expressed as a single rule, because nothing could be treated as fixed context for the changing parts.

CONNECTIONS UPWARD:
The next layer requires this distinction to separate invariant rules from specific starting states and system configurations. Without it, one cannot distinguish between a universal rule and a particular instance, therefore general laws and specific cases would be indistinguishable.

===================================

CONCEPT: L0.7 — Rates of change (calculus intuition)

GROUNDING LINK: Primitive — no lower dependency

MECHANISM:
The mechanism involves tracking how one quantity, Y, alters in response to a step-wise alteration in another quantity, X (often representing an interval such as time or sequence position). Because the rate of change measures how much Y shifts per unit of X, it is defined as the difference in the output divided by the difference in the input:

R = (Y_new − Y_old) / (X_new − X_old)

If R is constant, the relationship is steady; every step in X adds the same increment to Y. If R is increasing, the change accelerates; each subsequent step adds more to Y than the previous one. If R is decreasing, the change decelerates; each subsequent step adds less. If R is zero, Y remains static regardless of changes in X. If R is negative, Y diminishes as X advances, because the numerator is negative while the denominator is positive.

This mechanism allows the prediction of future states: Y_future ≈ Y_current + (R × StepSize). This works because R captures the local trend, therefore the update rule extrapolates from the current state. The constraint is that the prediction is exact only when R is constant across the interval; when R varies, the prediction from a single rate value is an approximation that improves as the step size decreases.

A second mechanism — accumulation — is the inverse of rate. If the rate history is known across all steps, the total change in Y is the sum of all incremental changes: Total_ΔY = R_1 + R_2 + R_3 + … for unit steps. Consequently, knowing the rate at every step allows reconstruction of the total change, and knowing the total change across an interval constrains the average rate over that interval.

OBSERVABLE CONSEQUENCE:
When observing a positive rate, Y grows as X advances. When observing a negative rate, Y diminishes as X advances. The magnitude of the rate determines the steepness or speed of the transition. When the rate itself changes over steps, the trajectory curves: an increasing rate produces upward-curving growth, a decreasing rate produces growth that flattens. An accumulation consequence emerges: the total value of Y at a future point is the sum of the starting value plus all the incremental changes accumulated over the interval. Therefore, if you know the history of the rate, you can reconstruct the current state. Conversely, if you know the history of the state, you can reconstruct the rate at each step by taking successive differences.

INTERVENTION TEST:
Intervention example 1: A system has Y = 0 and a constant rate R = 5 per step. Step forward 3 times. Y becomes 0 + 5 + 5 + 5 = 15. Now intervene to change the rate to R = 10. Step forward 1 more time. Y becomes 15 + 10 = 25. The output state depends on the current rate at each step, therefore changing the rate mid-sequence changes the trajectory without changing the accumulated history.

Intervention example 2: A system has Y = 100 and a constant rate R = −8 per step. Step forward 2 times. Y becomes 100 + (−8) + (−8) = 84. The negative rate produces a declining trajectory. Now intervene to change the rate to R = 0. Step forward 3 more times. Y remains 84 because zero rate implies no change, therefore the decline stops precisely when the rate is set to zero.

Intervention example 3: Target a specific future state. A system has Y = 30. The target is Y = 50 in exactly 4 steps. Total change needed is +20. Required constant rate: 20 / 4 = 5 per step. Intervene to set R = 5. After 4 steps: Y = 30 + 5 + 5 + 5 + 5 = 50. Alternatively, a rate of 10 for 2 steps followed by 0 for 2 steps also reaches Y = 50, because 10 + 10 + 0 + 0 = 20. The same total change can result from different rate histories, therefore knowing the endpoint does not uniquely determine the rate path.

THIS IS CALLED: Rates of change

WORKED EXAMPLES:
Example 1: Constant rate. Y starts at 0. Rate is +2 per step. Step 1: Y = 2. Step 2: Y = 4. Step 3: Y = 6. The value grows linearly because R is constant.

Example 2: Zero rate. Y starts at 50. Rate is 0. Step 1: Y = 50. Step 2: Y = 50. The state is preserved. Zero rate implies no change in the current value.

Example 3: Variable rate (accelerating). Y starts at 0. Rate starts at 1 and increases by 1 each step. Step 1: R = 1, Y = 0 + 1 = 1. Step 2: R = 2, Y = 1 + 2 = 3. Step 3: R = 3, Y = 3 + 3 = 6. Step 4: R = 4, Y = 6 + 4 = 10. The value grows non-linearly because R is increasing. The trajectory curves upward.

Example 4: Negative rate (declining). Y starts at 100. Rate is −15 per step. Step 1: Y = 85. Step 2: Y = 70. Step 3: Y = 55. The value decreases linearly because R is constant and negative.

Example 5: Accumulation from rate history. Given rate history: R = [3, 3, 7, 7, 0] across 5 steps. Starting Y = 10. Total accumulated change = 3 + 3 + 7 + 7 + 0 = 20. Final Y = 10 + 20 = 30. Conversely, given state history Y = [10, 13, 16, 23, 30, 30], the rate history is reconstructed by successive differences: [3, 3, 7, 7, 0]. Rate and accumulated state are two views of the same information.

COUNTERFACTUAL:
If rates of change could not be defined, future states of any dynamic system could not be predicted. One would observe Y changing but have no metric to quantify how fast or in what direction. One could not distinguish between a slow drift and a rapid shift until the value actually became extreme. Accumulation would be impossible to calculate, therefore the total effect of a process over many steps could not be determined from its step-by-step behavior. If rates and accumulation were not inverses of each other, knowing the full rate history would not reconstruct the state trajectory, and knowing the state trajectory would not reveal the rates, therefore the two descriptions would be disconnected.

CONNECTIONS UPWARD:
The next layer requires this concept to describe how quantities evolve over intervals, therefore without rates, dynamic systems cannot be formalized. Accumulation and rate are the tools that connect a system's current state to its future state.

===================================

CONCEPT: L0.8 — Proportionality (linear, inverse, quadratic)

GROUNDING LINK: Primitive — no lower dependency

MECHANISM:
Proportionality describes the specific functional form of the relationship between two variables, Input X and Output Y, because the form determines how changes in X propagate to Y.

In Linear Proportionality, Y = k · X. The mechanism multiplies the input by a constant factor k. A doubling of X necessitates a doubling of Y. The ratio Y/X remains constant at k regardless of the value of X.

In Inverse Proportionality, Y = k / X. The mechanism divides a constant by the input. A doubling of X necessitates a halving of Y. The product Y · X remains constant at k regardless of the values.

In Quadratic Proportionality, Y = k · X^n. The mechanism scales the input non-linearly. If n = 2, a doubling of X causes a quadrupling of Y (because 2^2 = 4). The ratio Y / X^2 remains constant at k.

These relationships are identified by checking which ratio is constant. If Y/X is constant, the relationship is linear. If Y · X is constant, it is inverse. If Y/X^2 is constant, it is quadratic. Because each type produces a different invariant ratio, the proportionality type can be determined from observed data, therefore the underlying mechanism is revealed by the pattern of scaling.

OBSERVABLE CONSEQUENCE:
When a system is linear, the graph of Y versus X is a straight line through the origin, because effects are additive and predictable at every scale. When a system is inverse, as X grows large, Y approaches zero, and as X approaches zero, Y grows without bound; consequently, observable trade-offs occur where increasing X reduces Y by a predictable factor. When a system is quadratic, the effect dominates at high scales — small inputs produce negligible outputs, but large inputs produce massive outputs. This sensitivity to scale allows one to distinguish the underlying mechanism by observing the system at different magnitudes of X.

INTERVENTION TEST:
Intervention example 1: System Y = 3X. Current X = 2, Y = 6. Intervene to set X = 6 (triple the input). Prediction: since the relationship is linear, Y must triple. Y becomes 18. Check: 3 × 6 = 18.

Intervention example 2: System Y = 100/X. Current X = 10, Y = 10. Intervene to set X = 20 (double the input). Prediction: since the relationship is inverse, Y must halve. Y becomes 5. Check: 100 / 20 = 5.

Intervention example 3: System Y = X^2. Current X = 3, Y = 9. Intervene to set X = 6 (double the input). Prediction: Y must quadruple. Y becomes 36. Check: 6^2 = 36.

THIS IS CALLED: Proportionality (linear, inverse, quadratic)

WORKED EXAMPLES:
Example 1: Linear scaling. Rule: Y = 5X. X = 10 → Y = 50. X = 100 → Y = 500. The ratio Y/X remains constant (50/10 = 5, 500/100 = 5), therefore the relationship is confirmed as linear.

Example 2: Inverse scaling. Rule: Y = K/X. Let K = 10. X = 1 → Y = 10. X = 2 → Y = 5. X = 10 → Y = 1. As X increases, Y decreases. The product X · Y = 10 is constant, which confirms inverse proportionality.

Example 3: Quadratic scaling. Rule: Y = X^2. X = 1 → Y = 1. X = 2 → Y = 4. X = 10 → Y = 100. The ratio Y/X^2 = 1 is constant. The output grows much faster than the input, therefore doubling X produces four times the output.

Example 4: Identifying proportionality type from data. Given data points: (X = 2, Y = 12), (X = 4, Y = 48), (X = 6, Y = 108). Check linear: Y/X = 6, 12, 18 — not constant. Check quadratic: Y/X^2 = 3, 3, 3 — constant. Therefore the relationship is Y = 3X^2.

COUNTERFACTUAL:
If all relationships were assumed to be linear, predictions for non-linear systems would diverge catastrophically at large input values. For a quadratic system, if one observed inputs 1 and 2, a linear extrapolation to input 100 would predict a value far too low (approximately 200 instead of 10,000). If proportionality types could not be distinguished, systems where effects diminish, scale, or compound would all be treated identically, therefore any prediction beyond the observed range would be unreliable.

CONNECTIONS UPWARD:
The next layer requires this to identify the functional form governing how quantities relate. Without proportionality types, it cannot distinguish systems where effects scale uniformly from systems where effects amplify or diminish, therefore the shape of update rules cannot be characterized.

===================================

CONCEPT: L0.9 — Conservation (input = output + accumulation)

GROUNDING LINK: Primitive — no lower dependency

MECHANISM:
A system contains a quantity Q that can be counted over an interval. Conservation is defined over a bookkeeping quantity, therefore Q is represented as a scalar value in a register. The system also contains three process terms over an interval: In (the amount entering), Out (the amount leaving), and Acc (the change stored in the system). The bookkeeping identity relates these three terms, therefore they are defined over the same interval and same boundaries. The mechanism is an accounting update rule:

Acc = In − Out

which implies In = Out + Acc. Rearranging the identity preserves equality, therefore the same relation can be used to solve for any one term given the others. The constraint that makes this mechanism meaningful is consistent boundary definition: "entering" and "leaving" must refer to the same boundary and interval, because otherwise In and Out would measure different cuts and the identity would not match. A second constraint is consistent counting: Q must be measured in the same units for all terms, because mixing units makes subtraction invalid.

OBSERVABLE CONSEQUENCE:
When the bookkeeping identity holds, discrepancies become localizable because any mismatch between measured In, Out, and Acc indicates measurement error or boundary mismatch, therefore the relation functions as a consistency check. When In equals Out, Acc is 0 because Acc = In − Out, therefore the stored quantity does not change across the interval. When In exceeds Out, Acc is positive because the difference is positive, therefore the stored quantity increases. When Out exceeds In, Acc is negative because the difference is negative, therefore the stored quantity decreases. As a result, the mechanism predicts how internal storage changes because the net flow determines accumulation, therefore repeated intervals can be chained to track Q over time.

INTERVENTION TEST:
Intervention example 1: Suppose In = 10 and Out = 7 over an interval, therefore Acc = In − Out = 3. Now intervene by increasing Out := 9 while holding In = 10, therefore Acc becomes 1. The stored quantity increases less because more leaves, therefore the update reflects the intervention.

Intervention example 2: Suppose Acc is fixed at 0 for an interval (no storage change) and In = 12. Because Acc = 0 implies In = Out, therefore Out must be 12. Now intervene by decreasing In := 8 while maintaining Acc = 0, therefore Out must become 8. If instead Out is held at 12 while In is set to 8, then the identity fails because In ≠ Out + Acc, therefore at least one assumption must be wrong (either Acc is not 0, or the boundary definitions differ, or values are mismeasured).

THIS IS CALLED: Conservation (input = output + accumulation)

WORKED EXAMPLES:
Example 1: Let In = 5 and Out = 2 over an interval. Acc = 3 because Acc = In − Out, therefore storage increases by 3.

Example 2: Let In = 4 and Acc = −1 over an interval. Out = In − Acc = 4 − (−1) = 5, because rearranging gives Out = In − Acc, therefore more leaves than enters.

Example 3: Let Out = 9 and Acc = 0 over an interval. In = Out + Acc = 9, because the identity requires equality, therefore entering equals leaving.

Example 4: Chain two intervals. Interval 1: In_1 = 6, Out_1 = 6, so Acc_1 = 0 because net flow is zero, therefore Q does not change in interval 1. Interval 2: In_2 = 6, Out_2 = 4, so Acc_2 = 2 because net flow is positive, therefore Q increases by 2 in interval 2. The total change across both intervals is Acc_1 + Acc_2 = 2, because accumulation adds across intervals, therefore bookkeeping composes over time given consistent boundaries.

COUNTERFACTUAL:
If the bookkeeping identity did not hold, In, Out, and Acc could vary independently because no constraint would link them, therefore tracking a stored quantity would be impossible because storage could change without any corresponding flow. If boundary definitions were inconsistent, In could count entries across one cut and Out across another cut, therefore the identity would appear violated even when each measurement is correct under its own boundary. Without a conservation relation, consistency checks would fail because mismatches would not indicate which assumption is wrong, therefore later layers could not enforce stable accounting constraints across updates.

CONNECTIONS UPWARD:
The next layer requires bookkeeping constraints because it must track quantities through state updates and detect impossible transitions, therefore without this identity it cannot maintain consistent update accounting.

===================================

CONCEPT: L0.10 — Probability and distributions

GROUNDING LINK: Primitive — no lower dependency

MECHANISM:
In systems where the output is not strictly deterministic or where full information is missing, the likelihood of outcomes can be quantified. The probability of an outcome A, denoted P(A), is defined as the count of occurrences of A divided by the total count of all trials, in the limit of many trials. Because this ratio converges as the number of trials increases, P(A) ranges from 0 (impossible) to 1 (certain), therefore probability provides a stable measure of how often an outcome occurs.

A distribution is the complete assignment of probabilities to all possible mutually exclusive outcomes. The sum of the probabilities in a distribution must equal 1, because the system must produce some outcome. Consequently, increasing the probability of one outcome necessitates decreasing the probability of at least one other outcome.

The mechanism for combination: If two events A and B are independent (the occurrence of one does not alter the likelihood of the other), the probability of both occurring is P(A) × P(B). This multiplication rule necessitates that compound events are less likely than single events when each probability is less than 1, because multiplying numbers between 0 and 1 yields a smaller number. If the occurrence of A does alter the likelihood of B, the events are dependent and the multiplication rule does not apply; compound probabilities must then account for how one event changes the other's likelihood.

OBSERVABLE CONSEQUENCE:
When observing a system with a uniform distribution, all outcomes appear with roughly equal frequency over many trials; the pattern is flat. When observing a peaked distribution, one central outcome appears most often, with other outcomes becoming rarer as they deviate from the center. When observing a system over a short run, the frequencies may fluctuate, but as the sample size increases, the observed frequencies converge to the true probability values. This convergence allows prediction of aggregates (approximately 50% will be outcome X) even when specific individual instances cannot be predicted. Consequently, a distribution is a complete description of uncertainty — not just a single number, but the full shape of likelihoods across all possible outcomes.

INTERVENTION TEST:
Intervention example 1: A system produces outcome A or outcome B. Over 100 trials: 50 A's and 50 B's. Inferred P(A) = 0.5. Intervene to bias the system so A is generated by 3 independent pathways while B is generated by only 1 (total 4 equivalent paths). Prediction: A should now appear 3/4 of the time. P(A) shifts to 0.75.

Intervention example 2: Two independent subsystems S1 and S2, each have P(Active) = 0.5. Define compound outcome "Both Active." Current probability is 0.5 × 0.5 = 0.25. Intervene to replace S1 with a subsystem where P(Active) = 0.1. Prediction: probability of "Both Active" becomes 0.1 × 0.5 = 0.05. The compound probability is strictly controlled by the product of the components, therefore weakening one subsystem reduces the joint probability.

THIS IS CALLED: Probability and distributions

WORKED EXAMPLES:
Example 1: Binary uniform system. Outcomes: {A, B}. P(A) = 0.5. P(B) = 0.5. Sum = 1.0. Over 1000 trials, approximately 500 of each outcome.

Example 2: Six-outcome uniform system. Outcomes: {1, 2, 3, 4, 5, 6}. P(any single outcome) = 1/6. No outcome is favored. Over 600 trials, each outcome appears approximately 100 times.

Example 3: Non-uniform peaked system. Outcomes: {Low, Medium, High}. P(Low) = 0.1, P(Medium) = 0.8, P(High) = 0.1. The system strongly favors the central outcome. "Medium" is the dominant mode. Over 1000 trials, approximately 800 will be Medium, 100 Low, and 100 High.

Example 4: Compound independent events. Subsystem S1 has P(Active) = 0.3. Subsystem S2 has P(Active) = 0.5. P(Both Active) = 0.3 × 0.5 = 0.15. P(At least one Active) = 1 − P(Both Inactive) = 1 − (0.7 × 0.5) = 1 − 0.35 = 0.65. The compound probabilities follow from the components because the subsystems are independent.

COUNTERFACTUAL:
If probabilities did not sum to 1, the logic of certainty would break. If the sum were 1.5, it would imply that in 100 trials, 150 total outcomes could occur, which contradicts the count of events. If independent probabilities added instead of multiplied (0.5 + 0.5 = 1.0), then two uncertain events occurring together would become certain, which contradicts observation — compound uncertain events are harder, not easier, than single uncertain events. Without this framework, uncertainty could not be managed or quantified; rare events and common events would be treated identically, therefore no system could distinguish likely from unlikely.

CONNECTIONS UPWARD:
The next layer requires this to describe systems where individual outcomes are unpredictable but aggregate patterns are stable and computable. Without probability, only deterministic systems can be modeled, therefore any system with noise, fluctuation, or incomplete information would be beyond description.

===================================

CONCEPT: L0.11 — Sensitivity / dependence (how much Y changes when X changes)

GROUNDING LINK: Uses "input → output mappings" (L0.4) and "rates of change" (L0.7) → builds a dependence measure between variables

MECHANISM:
A system contains a mapping F that takes an input X and produces an output Y, because Y is determined by applying a rule to X, therefore Y = F(X) defines how outputs depend on inputs. The system also contains a notion of change ΔX and change ΔY, because a dependence measure compares how output changes when input changes, therefore the mechanism evaluates paired differences. The simplest sensitivity mechanism uses finite differences:

S = ΔY / ΔX

where ΔY = F(X + ΔX) − F(X), because the mapping defines outputs at different inputs, therefore subtracting outputs produces a change in Y. The constraint is ΔX ≠ 0, because division by zero is undefined, therefore S is defined only when the input change is nonzero. Another constraint is locality: if ΔX is large, S summarizes an average change across an interval because it divides total change by total input change, therefore fine-grained variation can be hidden. When the mapping is evaluated repeatedly with small changes, sensitivity approximates a local rate, because smaller ΔX reduces averaging across wide regions.

A secondary mechanism defines independence: when S = 0 across all inputs, Y does not respond to changes in X, because the mapping produces the same output regardless of the input. This indicates that X and Y are decoupled. When S ≠ 0, X and Y are coupled, and the magnitude of S quantifies how tightly, therefore large S implies strong dependence while small S implies weak dependence.

OBSERVABLE CONSEQUENCE:
When sensitivity is large in magnitude, small changes in X produce large changes in Y, therefore the output is highly responsive. When sensitivity is near zero, changing X produces little change in Y, therefore the output is insensitive in that region. When sensitivity is negative, increasing X produces a decrease in Y because ΔY and ΔX have opposite signs, therefore the mapping exhibits inverse dependence locally. When sensitivity varies across X, the dependence structure is non-uniform because S computed at different base points differs, therefore the mapping's response depends on where the input begins. At certain critical values of X, sensitivity may spike or change abruptly — the system is insensitive in most regions but hypersensitive at the transition point.

INTERVENTION TEST:
Intervention example 1: Define F(X) = 3X + 2 with X and Y as integers. Choose base X = 4 and choose ΔX = 1. Then Y_0 = F(4) = 14 and Y_1 = F(5) = 17, therefore ΔY = 3 and S = 3/1 = 3. Now intervene by choosing ΔX := 2 at the same base X = 4, therefore Y_2 = F(6) = 20 and ΔY = 6 and S = 6/2 = 3. The result is unchanged because the mapping is linear, therefore average sensitivity matches local sensitivity.

Intervention example 2: Define F(X) = X^2 with X and Y as integers. Choose base X = 4 and ΔX = 1. Then Y_0 = 16 and Y_1 = 25, therefore ΔY = 9 and S = 9. Now intervene by changing the base to X := 1 with the same ΔX = 1, therefore Y_0 = 1 and Y_1 = 4 and ΔY = 3 and S = 3. The sensitivity differs because the mapping is nonlinear, therefore dependence strength changes across the domain.

Intervention example 3: Define F(X) as a threshold mapping: F(X) = 0 when X < 5, F(X) = 1 when X ≥ 5. In the region X = 2 to X = 3, ΔY = 0, therefore S = 0 — the system is insensitive. At the transition X = 4.9 to X = 5.0, ΔY = 1 for a tiny ΔX, therefore S is extremely large. The dependence is non-uniform: the system is insensitive everywhere except at the critical value, where it is hypersensitive.

THIS IS CALLED: Sensitivity / dependence (how much Y changes when X changes)

WORKED EXAMPLES:
Example 1: Let F(X) = 10 − 2X. Choose base X = 3 and ΔX = 1. Y_0 = 4 and Y_1 = 2, therefore ΔY = −2 and S = −2. The negative value occurs because increasing X decreases Y, therefore the dependence is inverse.

Example 2: Let F(X) = X^2 and choose base X = 0 and ΔX = 2. Y_0 = 0 and Y_1 = 4, therefore ΔY = 4 and S = 4/2 = 2. This S is an average dependence across [0, 2] because ΔX is not small, therefore it summarizes change across an interval rather than reporting the dependence at a single point.

Example 3: Let F(X) = 5 for all X. Choose base X = 7 and ΔX = 3. Y_0 = 5 and Y_1 = 5, therefore ΔY = 0 and S = 0. This indicates insensitivity because the output does not change regardless of the input, therefore X and Y are fully decoupled.

Example 4: Threshold sensitivity. Define F(X) = 0 when X < 10, F(X) = 100 when X ≥ 10. At base X = 5, ΔX = 1: S = 0. At base X = 8, ΔX = 1: S = 0. At base X = 9, ΔX = 2: ΔY = 100, S = 50. The system stores all its responsiveness at a single critical transition, therefore sensitivity is a property of a specific region, not the mapping as a whole.

COUNTERFACTUAL:
If dependence could not be measured as a ratio between changes, comparing "how much output responds" would be impossible because only absolute values would exist, therefore systems could not distinguish a mapping that changes rapidly from one that changes slowly. If the mapping were not well-defined, then F(X + ΔX) could be ambiguous because one input could yield multiple outputs, therefore ΔY would not be determined and sensitivity would be undefined. Without a dependence measure, one could not identify which inputs matter and which are irrelevant, therefore selecting effective interventions would require exhaustive trial rather than targeted adjustment.

CONNECTIONS UPWARD:
The next layer requires dependence measures because it must quantify how outputs respond to input changes within update rules, therefore without sensitivity it cannot express how perturbations propagate through structured transformations or identify which variables are coupled and which are independent.

===================================

END OF LAYER 0
Total concepts: 11
Total seed pages (estimated): ~90-110
Ready for: expansion pipeline, linter validation, Layer 1 writing
