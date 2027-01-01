<!--
## Resumen
- Tarea: N4, actualización del borrador tras la decisión de cancelar N5 y M7.
- Qué hice: ajusté el método, el acuerdo, el desempate, la sensibilidad, los límites y la declaración de AI al diseño aprobado de 2 AIs y un tercero para desacuerdos.
- Dato clave: 1,105 reseñas, 2 flujos de codificación y un tercer AI para desempatar; el kappa preliminar de `ads` es .93 (100 reseñas; `analisis/kappa.md`), no una validación humana.
- Cómo lo revisé: cotejé DECISIONES, TAREAS, feedback, esquema, plan de análisis, plan original, N3 y kappa; comprobé los conteos del piloto contra el JSON y la verificación de Mark. Se conservaron las fuentes académicas del borrador anterior.
- Qué NO pude confirmar: M4, M5 y M6, modelo del tercer AI y contexto pendiente de Henry. No hay muestra humana independiente; los resultados finales quedan marcados. Algunos DOI del borrador anterior no abrieron directamente; las alternativas constan en fuentes.md.
- Decisión para Jaime: revisar el método actualizado y completar referencias a clase. N4 sigue abierta hasta recibir M5.
-->

# When ChatGPT Introduced Ads: What Google Play Reviews Can and Cannot Tell OpenAI

Nessim Betesh, Jaime Fridzon, Mark Benzaquen, and Henry Kafif

Yeshiva University · Applied Research

January 4, 2027

*Working draft for team review. The preliminary results are from the keyword pilot; final results, recommendations, and the conclusion will be completed after the verified M5 analysis.*

## Executive Summary

We study whether negative Google Play reviews of ChatGPT became more likely to complain about ads after the U.S. test began on February 9, 2026, and whether repeated text changes the answer. Our preliminary keyword counts suggest that average ratings hide a small change in advertising mentions and that repeated text makes that change look much larger. These are not confirmed complaints. [M5: Insert confirmed complaint rates, effect size, sensitivity result, and key recommendation.]

## Introduction and Business Problem

ChatGPT began testing ads in the United States on February 9, 2026, for Free and Go users. Go cost $8 a month in the U.S. at the time (Perez, 2026a). Advertising helps fund access, but it changes the experience for users who valued an ad-free app. OpenAI's product team must decide whether ads should remain in Go, how to show them, and how to monitor customer response.

Star ratings hide different complaints, including wrong answers, usage limits, app failures, and advertising. Repeated text can distort ratings further. Our unit of analysis is a review, not a user, impression, or subscription. We distinguish ads from other complaints but cannot observe ad exposure or cancellations. The U.S. launch marks our comparison date, not worldwide exposure.

## Literature Review

Goli et al. (2025) studied almost 35 million Pandora listeners in a randomized field experiment. More ads reduced listening but increased the likelihood of an ad-free subscription. This trade-off between revenue and engagement matters to OpenAI, although audio ads and Pandora's pricing differ from ChatGPT. Xia et al. (2004) explain that price fairness depends on comparisons with a reference transaction. A Go subscriber might compare a paid plan containing ads with the free version. We examine complaints from people who explicitly say they pay, without assuming they use Go.

Tang et al. (2025) studied 179 people using an experimental chatbot containing advertisements in responses. Some noticed products without recognizing the advertising. ChatGPT's labeled ads are separated from its answers (OpenAI, 2026). Few complaints do not necessarily mean an ad was seen or accepted. Gao et al. (2022) classified advertising issues across 32 apps and identified the amount and frequency of ads as common concerns among reviews with advertising issues. Gui et al. (2015) examined the technical costs of mobile ads and negative app reviews. Both studies support distinguishing actual ad complaints from technical and general product complaints.

Hu et al. (2017) explain that reviews can be affected by self-selection in both product acquisition and posting. Reviews do not represent all users. He et al. (2022) documented incentivized positive reviews on Amazon, demonstrating that manipulation can occur. Their evidence does not establish that our repeated 1-star reviews were manipulated. Kozinets (2002) supports studying naturally occurring online comments and protecting the authors. Our approach is structured content analysis of public reviews, not a full netnographic study of an online community.

## Research Objectives and Hypotheses

Our objectives are to:

1. Compare the share of negative reviews that complain about ChatGPT ads before and after the test.
2. Distinguish actual ad complaints, praise for no ads, willingness to accept ads, and unrelated ad mentions.
3. Describe whether reviewers complaining about ads explicitly say they pay.
4. Measure the influence of repeated reviews on the conclusion.

**H1.** After February 9, 2026, a greater proportion of 1- and 2-star reviews complain about ads in ChatGPT.

**H2.** Among reviews discussing ads in ChatGPT, a smaller proportion praise the absence of ads after February 9, 2026.

**RQ1.** How much does the estimated change in ad complaints depend on including repeated reviews?

Payment is exploratory because the dataset has no subscription field. H1 and H2 were informed by the keyword pilot, rather than independently registered before looking at the data.

## Method

### Research design and data

We combine content analysis of existing reviews with a quantitative comparison using chi-square. The reviews were written at the time, not in response to our questions. This avoids asking users to remember past feelings, but we cannot ask why a person posted a review. [CLASE: secondary research and content analysis.]

The source is Kumar's (2026) Kaggle dataset, version 814, covering reviews through December 23, 2026 (CC BY-NC-SA 4.0, as recorded in the repository). It contains text, rating, date, and app version, not country, language label, or subscription plan. We retain the first stored record per review ID, which the dataset verification identified as the latest version, and exclude records without review text. We select reviews from January 1, 2025, through December 23, 2026, and keep those with at least 5 words. The same rules apply to both periods.

**Table 1**

*Sample construction*

| Stage | Reviews |
|---|---:|
| Original dataset rows | 1,278,681 |
| Unique review IDs | 1,267,368 |
| Reviews within the study dates | 954,666 |
| Reviews with at least 5 words | 263,314 |
| Flagged by repeated-sentence rule | 3,312 |
| Primary analysis frame | 260,002 |
| Before February 9, 2026 | 188,965 |
| On or after February 9, 2026 | 71,037 |

*Note.* Counts are from the fixed analysis snapshot in `analisis/piloto-resultados.json` and the independent reproduction in `analisis/verificacion.md`. The 260,002 records form the cleaned analytical frame, not a representative sample of all Android users.

### Repeated reviews and data quality

We flag reviews containing a sentence of at least 5 words repeated in at least 20 reviews in the same month. In August 2026, 3,146 of 3,302 reviews met this rule, all rating the app 1 star. Only 156 remained. Another 166 flagged reviews were from April and June 2025; 148 of those had 5 stars. This illustrates that the rule can flag genuine-looking reviews as well. A flag does not prove that a review is false. We exclude flagged records from the main analysis and show the result with them retained. Mark's independent reproduction matched the pilot outputs. In the original keyword test, changing the threshold from 20 to 10 produced a similar post-period rate (0.56% versus 0.55%), while changing it to 50 raised the rate to 1.26% because more August reviews remained. This is why we report sensitivity to the threshold rather than claiming that one rule identifies all unreliable reviews.

### Sampling and recruitment

Our population is Android users who post ChatGPT reviews on Google Play during the study period. Our accessible frame is the cleaned dataset. We do not recruit new participants. To study rare ad mentions, the original plan selected every one of the 551 keyword matches and randomly sampled 400 low-rating reviews not matching the original terms (200 before and 200 after). Verification found 154 additional matches when we added singular “ad” and “no adds.” The revised coding set contains 705 keyword-matched reviews and 400 random negative reviews, totaling 1,105.

The 705 keyword matches identify actual in-app ad complaints; the 400 random reviews describe other complaints and check for missed mentions. The groups have different selection rates, so 1,105 is not the H1 denominator. H1 uses all eligible 1- and 2-star reviews: 27,251 before and 11,172 after. The random group excluded the original keywords, not every possible discussion of ads. We report any missed mentions separately and recognize the limited precision of 200 reviews per period for rare categories.

### Coding instrument and validation

The coding instrument assigns one category for each of 5 variables:

| Variable | Categories |
|---|---|
| What the review says about ads | Complains; praises no ads; would accept ads in exchange for extra use; other context; not mentioned |
| Whether the reviewer pays | Yes; no; not stated |
| Main complaint | Ads; price or limits; wrong answers; app failure; images; privacy or trust; other; none |
| Emotion | Angry; disappointed; feels cheated; worried; happy; none |
| Stated action | Leaves or uninstalls; changes to another AI; asks for a change; none |

We code text without the separate rating or date fields. We distinguish ad complaints from general dissatisfaction and price or usage-limit complaints. The most prominent complaint is selected; ties go to the first mentioned. We code the attitude toward ads separately. Mentioning limits or a payment screen does not establish payment status; ads of other apps and in-app Plus promotions are other-context mentions. Unclear reviews receive a separate cannot-determine code across the five variables; ambiguous cases may also carry notes. The AI files retain the exact coder model and a short supporting quotation. These quotations help audit coding in the internal data; examples in the final report will be paraphrased. [CLASE: measurement, reliability, and validity.]

**Change from the original plan.** Originally we planned 651 manual reviews and 300 AI-coded random reviews, with a 100-review human reliability check. In practice, Mark coded review 1, Claude coded the other 99, and ChatGPT coded all 100. After this initial agreement check, the team chose two separate AI coding streams for the full set of 1,105 reviews and a third AI to resolve disagreements. This provides a consistent way to handle the expanded set, but it does not provide the independent human validation promised in the original plan. The proposed human validation sample was canceled. For reviews 101–1105, the revised rules clarify nonpayment, ads of other apps, and promotions for Plus. The first 100 original labels are retained for the reliability audit.

ChatGPT (OpenAI, GPT-6.2) completed IDs 101–1105. Its file contains 1,105 unique IDs and passed the official Python validator (PR #6). Format and completeness do not establish accuracy. Mark's remaining coding and final agreement calculations were not yet available.

The two coding streams classify the same reviews without seeing each other's answers. The intended inputs contain the review text, not the separate date or star rating. For disagreements, the team will use a third AI in a new conversation with the same rules, without showing the original codes, dates, or ratings. A model from another provider is preferred if available. [M5: identify the third model actually used and confirm the final coding status.]

**Table 2**

*Initial coding agreement (100 reviews; not a human reliability test)*

| Code | Agreement | Cohen's kappa |
|---|---:|---:|
| Ads | 96% | .93 |
| Pays | 97% | .66 |
| Complaint | 98% | .96 |
| Emotion | 94% | .88 |
| Action | 97% | .89 |

*Note.* From `analisis/kappa.md`, before resolving the differences. The initial passes produced 18 differing code values. Claude had inadvertently seen rating and date metadata for reviews 1–4; Mark personally coded review 1. These preliminary values describe agreement between the 2 coding streams, which were almost entirely AI-coded. They do not measure accuracy against human judgments.

We calculate Cohen's kappa for each of the 5 variables using the original 2 coding streams across all 1,105 reviews, before resolving disagreements. We retain matching codes. Where the original streams differ, the third AI classifies the review independently; the final code for each variable is the one selected by at least 2 of the 3 coders. If all 3 select different values, we use `cant_tell` rather than forcing agreement. We retain the original codes and record each disagreement and its resolution in `analisis/desacuerdos.csv`. We report kappa, agreement, sample size and the number of differences by variable. If the `ads` kappa between the 2 original streams is below .70, we clarify the coding rule and consult the team leader before continuing. We interpret `pays` cautiously and keep it descriptive if agreement remains below .70 after the rule change. Agreement and majority voting measure consistency, not whether a label is correct. There is no independent human benchmark.

### Statistical analysis

H1 compares the coded count of complaints about ads among eligible negative reviews in each period. The ad-keyword matches provide the numerator, and the total number of eligible negative reviews provides the denominator. H2 compares praise for no ads among reviews discussing in-app ads, excluding unrelated contexts, no ad mention, and unclear cases. Both use 2-by-2 chi-square tests, reporting counts, proportions, absolute percentage-point differences, p values and phi. We will check expected cell counts and flag sparse results rather than overstating their precision. We will examine complaint categories in the 400 randomly selected negative reviews, combining sparse categories when necessary. The payment analysis describes counts, not verified subscription conversion or cancellation rates; fewer than 20 observed cases will be treated as descriptive only.

For RQ1, we compare the cleaned and retained-review estimates. The AIs will classify the 10 text variations shared by the 324 flagged August ad mentions, then count the number of reviews each coded phrase represents. The after denominator with repeated reviews is 14,318; the before denominator with flagged reviews retained is 27,259. Only classified ad complaints will enter the numerator; 324 keyword mentions do not automatically equal 324 complaints. We report exact counts and the phrase-level method.

Robustness checks include each AI separately, excluding February 28–March 18, ending the pre-period January 15 before the announcement, checking random reviews for missed ads, retaining only the 551 original matches, and varying the repeated-text threshold to 10 and 50. If available, a comparison app without ads will use equivalent dates, filters, and keywords. We compare changes in keyword mentions across apps, not coded complaints against keyword mentions or absolute levels. Apps differ in users, countries, and prices, so this is not a randomized control. [H4/M6: report the comparison or why no suitable data exist.]

## Preliminary Results: Why Ratings and Keywords Are Not Enough

The average rating across all reviews changed only from 4.48 before the test to 4.47 afterward. The keyword pilot shows that the repeated-text rule can substantially affect the estimated share of low ratings mentioning ads.

**Table 3**

*Preliminary keyword mentions among negative reviews*

| Search rule | Before, cleaned | After, cleaned | After, including flagged reviews |
|---|---:|---:|---:|
| Original words | 72/27,251 (0.26%) | 62/11,172 (0.55%) | 386/14,318 (2.70%) |
| Expanded words | 88/27,251 (0.32%) | 72/11,172 (0.64%) | 396/14,318 (2.77%) |

*Note.* From `analisis/piloto-resultados.json` and `analisis/verificacion.md`. These are keyword mentions, not confirmed complaints. For the original and expanded cleaned keyword comparisons, chi-square statistics were 19.3 and 19.8, respectively (both p < .001), but phi was about .02 in each case. The cleaned expanded search increased by about 0.32 percentage points. Retaining flagged reviews raises the after-period estimate from 0.64% to 2.77%, approximately 4.3 times as high. A keyword match is not necessarily negative sentiment.

![Preliminary average stars by month; the unusually low August score is associated with a concentration of repeated text.](../analisis/graficos/estrellas-por-mes.png)

*Figure 1.* Preliminary monthly average ratings. Source: repository pilot chart. The study cannot establish who posted the repeated reviews or why.

## Final Results [M5]

- H1: [M5: report the confirmed counts and rates, chi-square, degrees of freedom, p value and phi; state whether the direction supports H1.]
- H2: [M5: report the confirmed eligible denominators and praise rates, chi-square, degrees of freedom, p value and phi; state whether the direction supports H2.]
- RQ1: [M5: report cleaned and retained-review rates, including the classified phrase counts, and explain the difference in percentage points.]
- Exploratory payment question: [M5: counts of paying/nonpaying/unknown reviewers among confirmed complaints; identify plan only if directly stated.]
- Reliability and robustness: [M5: original coding-stream kappas and agreement by variable, number of disagreements per variable, third-AI model and majority-vote outcomes (including `cant_tell`), sensitivity tests, alternative app comparison if available, and major non-ad complaint categories.]
- Context: [Henry H1/H2: confirmed August context and concurrent product events, or state that no explanation was established.]

## Project Milestones

Data preparation and the pilot preceded instrument refinement. The 2 independent coding streams, original agreement checks and third-AI resolution must be completed before final analysis, review, and report and slide preparation. The report and presentation are due January 4, 2027, as confirmed in the project brief. Dates for intermediate stages follow the team leader's schedule.

## Ethics, Validity, and Limitations

We use existing public reviews for educational research. We omit usernames and mask emails, links, handles and number-like identifiers. Masking may miss personal information in free text, so we paraphrase examples and omit identifying details. Public access does not establish consent. We credit the data source and do not identify or accuse reviewers. [CLASE: research ethics and privacy.]

Self-selection, incomplete data (157 of 722 study days have no reviews), and the exclusion of reviews shorter than 5 words limit external validity. No independent human coder validated the AI labels. The original plan proposed a human benchmark, but it was canceled. Agreement, majority voting and successful file validation alone do not establish accuracy. The AIs may share biases, misunderstand sarcasm or ambiguous language, or make similar errors on the same review. A third model can break ties, but it cannot establish ground truth. A separate blinded human-coded sample would be needed to estimate coding accuracy. We report the AI-derived results with this limitation and check whether H1 and H2 change when using each original stream separately.

The U.S. advertising test began on February 9, but the dataset cannot identify country or ad exposure. Ads were announced earlier, and other controversies and product changes may have affected reviews. For example, reporting on the Department of Defense agreement described a large rise in U.S. uninstalls (Perez, 2026b). Our sensitivity checks and potential comparison app do not establish that ads caused any change.

The rule for repeated text may flag genuine reviews or miss other unusual patterns. The cleaned August sample is small, and we cannot determine who wrote the repeated text. Neither review sentiment nor stars measure ad revenue, actual impressions, retention, or Go cancellations.

## Managerial Implications and Recommendations [M5]

The preliminary evidence shows why OpenAI should track confirmed ad complaints separately from star ratings and investigate concentrations of repeated text. [M5: choose evidence-based recommendations for Go, ad frequency or placement, and continued monitoring.] [H3: relate verified company comparisons to the recommended action.]

To test the financial trade-off directly, OpenAI could randomly assign comparable Go users to an ad-free or existing ad experience, then measure cancellation, engagement, satisfaction, and revenue. Our review study cannot replace that experiment.

## Conclusion [M5]

[M5: summarize the confirmed direction, absolute size, sensitivity to repeated reviews, and actionable recommendation in 3–4 sentences. State clearly what cannot be inferred about causation or all users.]

## AI Use Disclosure

We used Claude and ChatGPT to develop the research workflow, review academic sources, generate and check code, classify reviews, and draft parts of this report. ChatGPT (OpenAI, GPT-6.2) generated the N2 and N3 coding stream and helped prepare this report; the first Claude coding round used Claude Opus 5.6. The initial agreement test included one review coded by Mark. We changed the planned coding method to 2 independent AI coding streams and a third AI to settle disagreements by majority vote. The proposed human validation was canceled. No person independently verified the AI classifications; the single review initially coded by Mark is not a validation sample. The original labels are retained for the agreement calculation. We will report which models were used and how many differences were resolved. The project repository records the contributions of team members and AI systems. [M5: complete this paragraph using the verified models and final audit in `USO-DE-AI.md`.]

## References

Gao, C., Zeng, J., Lo, D., Xia, X., King, I., & Lyu, M. R. (2022). Understanding in-app advertising issues based on large scale app review analysis. *Information and Software Technology, 142*, Article 106741. https://doi.org/10.1016/j.infsof.2021.106741

Goli, A., Huang, J., Reiley, D., & Riabov, N. M. (2025). Measuring consumer sensitivity to audio advertising: A long-run field experiment on Pandora internet radio. *Quantitative Marketing and Economics, 23*(3), 347–377. https://doi.org/10.1007/s11129-025-09294-7

Gui, J., McIlroy, S., Nagappan, M., & Halfond, W. G. J. (2015). Truth in advertising: The hidden cost of mobile ads for software developers. In *2015 IEEE/ACM 37th IEEE International Conference on Software Engineering* (Vol. 1, pp. 100–110). IEEE. https://doi.org/10.1109/ICSE.2015.32

He, S., Hollenbeck, B., & Proserpio, D. (2022). The market for fake reviews. *Marketing Science, 41*(5), 896–921. https://doi.org/10.1287/mksc.2022.1353

Hu, N., Pavlou, P. A., & Zhang, J. (2017). On self-selection biases in online product reviews. *MIS Quarterly, 41*(2), 449–471. https://doi.org/10.25300/MISQ/2017/41.2.06

Kozinets, R. V. (2002). The field behind the screen: Using netnography for marketing research in online communities. *Journal of Marketing Research, 39*(1), 61–72. https://doi.org/10.1509/jmkr.39.1.61.18935

Kumar, A. (2026). *ChatGPT reviews [Daily updated]* [Data set]. Kaggle. https://www.kaggle.com/datasets/ashishkumarak/chatgpt-reviews-daily-updated

OpenAI. (2026, August 11). *Testing ads in ChatGPT*. https://openai.com/index/testing-ads-in-chatgpt/

Perez, S. (2026a, February 9). *ChatGPT rolls out ads*. TechCrunch. https://techcrunch.com/2026/02/09/chatgpt-rolls-out-ads/

Perez, S. (2026b, March 2). *ChatGPT uninstalls surged by 295% after DoD deal*. TechCrunch. https://techcrunch.com/2026/03/02/chatgpt-uninstalls-surged-by-295-after-dod-deal/

Tang, B. J., Sun, K., Curran, N. T., Schaub, F., & Shin, K. G. (2025). Ads that talk back: Implications and perceptions of injecting personalized advertising into LLM chatbots. *Proceedings of the ACM on Interactive, Mobile, Wearable and Ubiquitous Technologies, 9*(4), Article 213. https://doi.org/10.1145/3770640

Xia, L., Monroe, K. B., & Cox, J. L. (2004). The price is unfair! A conceptual framework of price fairness perceptions. *Journal of Marketing, 68*(4), 1–15. https://doi.org/10.1509/jmkg.68.4.1.42733
