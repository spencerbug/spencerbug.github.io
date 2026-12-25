---
layout: page
title: "When early practice changes what a robot learns"
permalink: /research/cgr-experiment-4/
description: "Final report on Computational Genome Research Experiment 4. The two paired studies include downloadable outcomes for every start."
---

[Which Robot Would You Keep?]({{ '/blog/cgr-which-robot-would-you-keep/' | relative_url }}) follows the starting weights of fit 09 from a surprising two-lamp result to a series of three-lamp tests. This report covers the reader, the discovery of Seed 0 and the evidence about its descendants. The two final studies ask separate questions about choosing between beginnings and changing what one copy practices. Each used **240 fresh, deliberately difficult starts**. Each start counts once within its study. The two sets of starts are different.

[Download the selection results (CSV)]({{ '/assets/cgr4/selection.csv' | relative_url }}) · [Download the practice results (CSV)]({{ '/assets/cgr4/practice.csv' | relative_url }})

## Inside the reader

The article's two opening scores are measurements of the **shared Δz version of fit 09** before and after training, evaluated on the same fresh diagnostic set. Its two-lamp state at update zero became **Seed 0**. The earlier tray study supplied the question about learning from experience. The lamp experiments used a different task and model.

A two-lamp view contains 22 signs. Twelve describe the panel mark, two the lamps, four the background and four irrelevant variation. A shared encoder maps 22 inputs through 32 hidden units to a normalized 16-number code. Call the before and after codes **z** and **y**. The action stays attached as a button identity. Retrieval first uses only the views.

| Part | Input | Output |
|---|---|---|
| State | Starting code z | 12 numbers for comparing starts |
| Effect | z followed by y − z | 12 numbers for comparing changes |
| Predictor | Current code, button, average record | 16 numbers for the next view |

The two comparison networks each have 24 hidden units. They apply the same transformations to a request, substituting current for before and goal for after. Compare the directions of the two state vectors and the two effect vectors using cosine similarity. Multiply each similarity by six and add them. The button with the largest sum of exponentiated memory scores wins. The implementation works in logarithms. The measured leads in the lesson example are differences **before** exponentiation.

The button loss rewards the correct pooled action. For a separate random probe press, the predictor uses the state scores to weight only records showing that button. It receives the current code, a button indicator and the weighted start-and-change pair. It predicts the encoder's description of the observed next view. The target is held fixed for that gradient calculation. Training adds mean squared prediction error and button cross-entropy with equal coefficients. The prediction network has 32 hidden units and drops out of action selection. This is supervised action training with a JEPA-style prediction objective. These comparisons do not isolate the contribution of prediction training.

## The one run that worked

[Download all 48 original fits (CSV)]({{ '/assets/cgr4/discovery.csv' | relative_url }}). In 4D, each of 12 paired training histories supplied four models. **Tied** means sharing an encoder across stored views and current requests. **Untied** uses separate encoders initialized identically. **Delta** means giving the effect comparison and predictor the start and change. **End** gives them the start and end. Each model received 768 batches of 64 jobs.

For two lamps the four criteria were correct unique top memory at least 90%, correct button at least 95%, at least 80% fully correct question families and at least a 25 percentage point gain in top memory accuracy from initialization. The CSV columns are `top`, `button`, `whole` and `gain` in fractions. A complete family required 32 correct actions across four requests, four pairs of wirings and two orders. A run's `passed` flag reports all four thresholds together.

Only paired history 09 cleared those thresholds, in both Δz versions. The two passing models share a training history. Each completed 255 of 256 held families. Across histories, sharing with explicit Δz improved held retrieval by 17.07 percentage points (approximate paired 95% interval +13.26 to +20.87) and moved button accuracy by +0.004 points (−0.041 to +0.049). Giving a shared reader Δz instead of endpoints moved retrieval by +3.95 points (−5.27 to +13.16). The study did not establish a general advantage of explicit subtraction.

## Weights or lessons

[Download all 96 controlled retrainings (CSV)]({{ '/assets/cgr4/reruns.csv' | relative_url }}). Experiment 4E selected the shared Δz start **after observing 4D**. Each of 12 independent blocks paired eight conditions, with the same fresh initial values, lessons and tests wherever called for. Variants that split lessons used a boundary after 32 updates. Every fit started at update zero. The original replay was a separate check and is excluded from these 96.

| Arm | What came from 09 | Passes out of 12 |
|---|---|---:|
| B | Nothing | 1 |
| I | All initial weights | 12 |
| D | Lessons only | 1 |
| P | All initial weights and first 32 batches | 12 |
| T | All initial weights and last 736 batches | 12 |
| C | Initial encoder only | 2 |
| H | Initial comparisons and predictor only | 0 |
| E | All initial weights, with endpoints replacing the change | 0 |

The four two-lamp criteria above apply to each fit. Reusing the initial weights on fresh data improved mean action accuracy over fresh starts by 45.85 percentage points (approximate paired 95% interval +36.67 to +55.02). The Wilson 95% interval for 12 passes in 12 is about 76% to 100%, conditional on the selected initialization and training procedure. No estimate here describes the prevalence of good starting weights across other architectures.

To test the use of memory, we changed the outcomes of the two demonstrations on one panel, effectively swapping the wiring there. Arm I answered all 3,072 families correctly under both versions of the evidence (12 fits × 256 families). The column `whole_both` reports this fraction within each fit. When both sets of records appeared together in conflicting orders, accuracy on the changed panel fell to 50% (`conflict`). The reader receives no timestamps.

The endpoint control used the same numerical arrays on different inputs. For example, if one unit computes a weighted start plus a weighted difference, **A z + B (y − z)**, the same computation can be written **(A − B) z + B y**. That conversion would change the first block of weights. Arm E left it unchanged. Neither the initial computation nor the subsequent training trajectory is guaranteed to match. The result leaves open *why* these particular numbers worked.

## Reading a signal and using it

[Download checkpoint measurements (CSV)]({{ '/assets/cgr4/replay.csv' | relative_url }}). The original shared Δz run reproduced all five archived weight checkpoints and all 768 loss and gradient records. We then tested it at 15 training steps on a fresh set of 256 families. That explains why the final 100% accuracy and complete families in this replay differ from the original test. The other eleven starts have five snapshots each on the same diagnostic set. These are repeated measures of existing fits.

The `action` and `family` columns measure the robot. The `panel` and `lamp` columns ask separately whether the top memory matched the requested panel and whether it showed the right lamp changing. Among the eleven other shared Δz fits, all eleven went from below 85% on panel matching at step zero to above 97% at step 768. Each finished within 0.3 percentage points of chance (50%) on lamp matching.

For each snapshot we separately trained external classifiers on 4,096 labeled transitions and tested them on 4,096 new questions. The classifiers used individual features and their pairwise products. The `probe_delta` column decodes the changed lamp from Δz. The `probe_metric` column decodes it from the 12-number effect representation. None of these classifiers taught the robot.

At initialization, 10 of 11 other starts also exceeded 90% decoding from Δz. At the end, the other eleven averaged 78.58% from Δz and 49.81% from the effect representation. Fit 09 scored 98.80% and 100% respectively. These readouts see different features and have different capacities. A weak readout cannot prove information was destroyed. A strong readout cannot prove the robot used it.

**Was there a shortcut?** An exploratory test gave the trained original a goal with neither lamp changing. Every press changes a lamp, so no answer could be right. Across 12 test sets of 256 families with repeated orders and wirings, this one model always chose to change lamp two. Detecting a change to lamp one and otherwise defaulting to lamp two would fit these results. Behavior on invalid requests cannot establish the rule used on ordinary requests. A third lamp makes this particular rule insufficient. Even success on three could still involve elimination.

## The inheritance budget

Seed 0 comprises 18 arrays with 5,256 single-precision values, including the training predictor. Stored directly, that is 21,024 bytes or 168,192 bits. In the recorded CPU environment, random seed 497109 with the original initialization procedure reproduced the arrays exactly. The constructor, parameter order, generator and compatible software are part of that description unless shared in advance. Search for a candidate also costs computation.

The third-lamp child retained the original arrays and added a 32-value input column for the new lamp and a 32-value column for the probe button. Both additions are inactive on two-lamp data. Replaying two-lamp learning with this interface matched the parent on the original run and the twelve fresh arm I histories. This is a software compatibility check. The three-lamp studies test what this descendant could learn. They do not independently rediscover the initialization.

A future test of learning per inherited bit would need a specified family of tasks, a common decoder or a charge for it, alternative description lengths, comparable experience and compute, and measures of acquisition, retention and selective correction. This series establishes no minimum description length or intelligence score.

## The tied score

Start 026 in the selection data was chosen for illustration after scoring. Copies A and B had different early lessons and identical later lessons. They tied on the first held test. A separate diagnostic quiz supplied two measures. The memory count used one pair of requests per panel. Button accuracy used all three lamps on the same 512 panels across 36 wiring pairs and two presentation orders. That makes 110,592 button decisions, with repeated cases counting toward accuracy but no extra independent starts.

| Button accuracy | A | B |
|---|---:|---:|
| First test at 32 rounds | 68.82% | 68.82% |
| Separate quiz at 32 | 68.09% | 69.33% |
| First test at 128 | 66.61% | 99.87% |
| First test at 768 | 66.48% | 100% |
| Second test at 768 | 66.95% | 100% |

For each of 512 quiz panels, compare the top memories for two requests, one for lamp two and one for lamp three. Count a confusion if the same memory wins twice or if either request has a tie at the top. Pick the lower count, keeping A on equal counts. A had 450 confusions and B had 437. An alternative rule chose higher quiz accuracy, which requires knowing the answers. Both chose B. We saved the memory choice first, then the labeled choice, then measured the tied test scores.

## What a start contains

A simulated job supplies two distinctly marked panels. On each panel the buttons are assigned to lamps in a fresh random order. Each press toggles one lamp. The robot gets one isolated demonstration per button per panel, presented in shuffled order. It sees the current and desired views. It has to pick a single button.

The robot inherited the [Seed 0 child](#the-inheritance-budget), with 64 new weights for a third lamp and button. Its two-lamp training came before we copied it into A and B.

The robot learns two comparisons. One asks how well each remembered starting view matches the current view. The other compares the desired change with the remembered change, taking account of where each began. The changes are differences between numerical descriptions of views made by the same neural network. Add the two scores, exponentiate each sum and add the resulting votes for each button. The button with the largest total wins. A single top memory need not determine the action.

A training round updates the weights using 64 jobs. The simulator gives a correct button for each training request and shows what happens on a separate probe press for prediction practice. The program supplies the memory format and selection rules. On a test job the weights stay fixed. The robot uses the new demonstrations, then discards them.

For each start we trained eight copies from the same selected initialization on different two-lamp histories, 768 rounds each. We took the lowest scorer on a labeled three-lamp screening test, even if it had already failed the old task. Each strategy paid for this common screen of 6,144 rounds before spending 800 rounds on three lamps. The two-copy strategies spent 32 rounds on each beginning and 736 more on their pick. The study finished the other paths separately to score the alternatives. No future scores entered a choice.

## What counted as success

Success required passing **two independent three-lamp tests** and keeping the two-lamp skill. Each test used 256 families of questions with unfamiliar panel marks and backgrounds. Within each family we tried every pair of panel wirings and two memory orders. We also changed the consequences of presses on just one panel, giving the robot a second internally consistent set of demonstrations.

Each test required at least 90% correct unique top memories, 95% correct buttons, 90% correct buttons for each lamp and a 25 percentage point retrieval gain over the untrained reference. At least 80% of families had to have every button right, both on the original set and counting only families correct across both sets. Two lamps had to pass at entry and at the end, with losses in button accuracy and complete families each limited to five points.

This tests whether the robot can still use fresh evidence on an old task. If two contradictory sets of memories are mixed together, the reader has no way to tell which came last. Reversing a balanced two-lamp conflict changes the required answer while preserving its votes. It followed the newest evidence only half the time on the changed panel.

## Paying for a second beginning

**4K.** All 240 selected starts passed two lamps at entry. None of the 90 double failures was disqualified by a missing old skill.

The memory rule picked the winner in all 29 starts where just one copy succeeded. The exact 95% interval for that conditional rate is 88.06% to 100%. Neither choice helped in the 90 starts where both failed. Both succeeded in 121. Labeled quiz accuracy also won all 29 consequential choices. The two rules made different picks on 62 starts, always with the same final verdict.

**Did the result depend on scoring memory retrieval?** In a follow-up check for this article, I applied just the 95% button accuracy requirement on both three-lamp tests after 768 rounds. The same 271 copies passed and 209 failed. The 29 choices still went the same way. You can check this in the selection data by comparing each copy's `test768` and `other768` columns to 0.95. This is a retrospective check on the same runs. It leaves open how well the rule ranks smaller differences in accuracy.

The selected copies passed **150 times in 240**. For comparison, we trained each possible single path for the entire 800 rounds. A passed 135 times and B passed 136 times. Choosing a path at random in advance gives 135.5 expected successes. No path changed its verdict between 768 and 800. The resulting advantage was **6.04 percentage points** with a one-sided 95% lower bound of **3.66 points**.

In [selection.csv]({{ '/assets/cgr4/selection.csv' | relative_url }}), each row gives both confusion counts, quiz and held button accuracies as fractions, both pass indicators, the two choices, the memory choice's result and the expected single-path score. For the frozen lower bound, subtract `single` from `selected` in each row. Multiply each difference by 0.9 and add one. Multiply the 240 factors together, divide by 20, take the 240th root, subtract one and divide by 0.9. The corresponding same-stage test used 1.8 because the maximum possible loss there was half a success. Its lower bound was 3.74 points. No chosen failure missed a success available from either path at either stage. The exact one-sided 95% upper risk limit was 1.24%, below the required 10%.

## Changing the early lessons

**4L.** The same chooser compared an ordinary first copy A with each alternative second copy. The second copies started from the same two-lamp weights. They saw identical jobs, with only the request and its corresponding answer changed. All paths had the same later practice within a start.

| Second copy's first 32 rounds | Copy alone | After choosing |
|---|---:|---:|
| Ordinary (R) | 140 | 157 |
| Directed (D) | 161 | 197 |
| Shuffled (Y) | 176 | 198 |
| Fixed focus (F) | 188 | 192 |

The first copy passed 146 times. Directed practice froze A at round 32 to score all three requests for each new job. If two or more requests shared a top memory, the teacher chose among those requests by the smallest gap between first and second place. Ties used random priorities. Otherwise the ordinary request stood. The simulator supplied one correct button after the choice.

The first lesson in start 050 illustrates the rule. The request for lamp one favored record 2. Lamps two and three both favored record 5 by margins of 0.05844 and 0.04860 respectively over their runners-up. The teacher switched the random request from two to three. This example was picked after the study. The teacher changed 1,286 of 2,048 requests in this start. We cannot credit any one lesson for the final result.

Comparing second copies alone, D won 43 times and lost 22 against R. After the same later training, A covered three wins and all 22 losses. After selection the gain was **40 wins, zero losses**, or **16.67 percentage points** (conservative paired 95% interval +9.81 to +22.78). All 40 differences favored D, with a one-sided exact probability of 2 to the power −40 under equal chances. The memory rule picked the winner every time A and its alternative split, under all four strategies. The gain came from having more successful options. Choosing by labeled accuracy changed 49 picks under directed practice without changing a single success or failure.

On none of the 43 directed failures was success available among A, R and D. That was the prespecified comparison, with a one-sided 95% upper miss rate of 1.24% over all starts. **Ten of those failures had a success available from Y or F.** Of the 240 starts, 238 arrived passing two lamps and all 238 kept passing on all five paths. Both entry failures stayed in the analysis.

**Did precise assignment matter?** Y shuffled directed requests within groups sharing a round, panel position and original request. F replaced any request for lamp one with a fair choice of two or three. Comparing selected outcomes, D won eight and lost nine against Y (−0.42 points, 95% interval −6.24 to +5.42). It won eleven and lost six against F (+2.08 points, −3.74 to +7.81). Neither comparison established superiority or equivalence. The intervals subtract opposite endpoints of 97.5% exact binomial intervals for the paired win and loss rates.

In [practice.csv]({{ '/assets/cgr4/practice.csv' | relative_url }}), the single letters are individual pass indicators. Each `pick` and `selected` column identifies the choice and its success. A collision is a job where two requests share a top memory. Shuffling changed 140,977 assignments (`yoke_difference`), yet Y still practiced a colliding request in 234,634 of 246,702 such jobs. Looking back, 231,284 involved only lamps two and three (`only_23`). That's 93.75%. These job counts describe the lessons. They do not increase the number of independent starts.

## How we got here

- **4 and 4B.** In the original prediction task the robot chose correctly 33.37% of the time after six presses with informative prior practice, close to one-in-three guessing. Training directly on recall worked on familiar pictures. Only 36.72% of question families were fully correct on pictures withheld from reader training.
- **4C and 4D.** The proposed multistep study stopped at design and simulator checks. We focused on one press. Across 12 paired training runs, sharing an encoder for memories and goals with explicit change information helped retrieve the right record by 17.07 percentage points. Button accuracy moved by less than 0.01 point.
- **4E.** [Fit 09](#weights-or-lessons) led to a choice of starting weights. Reusing those untrained weights with fresh lessons worked in 12 of 12 runs. Reusing its lessons with fresh weights worked in one of 12. This tests a selected example. We have no general rule for constructing good starting weights.
- **4F and 4G.** With a small expansion for a third lamp, ten of twelve runs learned three after two, and all twelve kept two. In a fresh test, 57 of 60 passed both after resetting the optimizer, the bookkeeping used to update weights. Carrying that bookkeeping over gave 55. Starting directly on three gave eight three-lamp passes in 60 with the same three-lamp exposure and fewer total lessons.
- **4H and 4I.** Of 96 two-lamp models tried four times on three lamps, ten produced both successes and failures. An exploratory check of the 37 failing copies found perfect accuracy on lamp one. Lamps two and three retrieved the same top memory 98.55% of the time on average. That pattern motivated the later diagnostic. Among 40 fresh low scorers, changing just the first 32 rounds rescued seven under both later lesson sequences tried. Seven showed a rescue was possible. It would have taken nine to support a rate above 10%, so its frequency remained uncertain. The memory choice was exploratory here.
- **4J.** The first prospective test picked all eight winners in 72 starts. At an equal budget of 800 rounds, the gain was 5.56 percentage points. Its one-sided 95% lower bound was −0.0358 points. The rule required a bound above zero. We kept that inconclusive decision and tested the same rule again on the 240 new starts in 4K.

Two interrupted versions are part of the record. In 4E an exact replay succeeded, then a control check stopped the study. The revised study changed the control before running the planned 96 fits. In 4H an incorrect timer setting stopped the original version before any of the 96 starts. All 96 finished in the corrected version.

## Cost and scope

The expanded network has 5,320 weights, or 21,280 bytes at 32 bits each. A second live training state adds 63,920 bytes before working space. Both copies need a diagnostic read. Directed practice adds 6,144 candidate request scores per start. Equal training budgets leave total computation unequal. One reader runs at test time with six temporary records for three lamps.

These measurements apply to one selected family of networks, a simulator that supplies demonstrations, and hand-written rules for choosing what to do with the scores. The evidence supports a useful training procedure in this setting. We have yet to see whether a robot can use these memories to assemble a new sequence of actions.
