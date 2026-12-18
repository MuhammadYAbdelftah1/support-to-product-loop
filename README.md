# Support-to-Product Loop

Repeated complaints become a product decision, not another week of the same tickets.

From the complaint line to the product roadmap.

## The problem
Support answers the same complaint every day. The agent burns out, the customer waits, and product never hears the pattern. The ticket closes, the cause stays.

## Frameworks in 3 points
1. Understand the job and the expectation: [Jobs To Be Done](https://www.christenseninstitute.org/video/what-is-jobs-to-be-done-theory/) names the progress the customer wants in their situation. [Kano](https://www.mindtools.com/pages/article/newCT_97.htm) separates must-be basics that only stop anger from delighters. A repeated complaint is usually a broken must-be.
2. Map before you build: [Opportunity Solution Tree](https://www.producttalk.org/glossary-discovery-opportunity-solution-tree/) connects outcome, customer opportunities in their words, several solutions, and assumption tests. No solution jumps the queue without a test.
3. Rank with numbers: [RICE](https://www.tempo.io/guides/rice-score-prioritization-framework-product-management) scores Reach, Impact, Confidence, Effort. Confidence comes from ticket evidence, not opinion.

## How it works, 15 minutes a week
1. Export last week tickets. Count repeats by cause, not by wording.
2. Write the top complaint in customer words. Add the JTBD line: When..., I want..., so I can...
3. Tag Kano: must-be, performance, or attractive.
4. Put it on the Opportunity Solution Tree. Write 3 solutions, cheapest test first.
5. Score RICE. Decide: fix now, test, or watch. Name an owner and a date.
6. After shipping, measure: did repeat tickets for this cause fall in 14 days?

## Assumed example, not a benchmark
Assumed example only: 400 tickets a week, 92 ask where the order is. JTBD: When my order is late, I want to know where it is, so I can plan my day. Kano: must-be. Solutions: tracking link in WhatsApp, proactive delay message, order page status. RICE picks the tracking link first: Reach 92 a week, Impact 2, Confidence 80%, Effort 0.5 person-months, score 294.4. Success check: where-is-my-order tickets down in 14 days, or the decision was wrong.

## Hidden gems
- Count silence too: customers who stop asking may have left, not healed. Pair ticket counts with repeat purchase or churn.
- The angriest ticket is rarely the biggest leak. Volume times cost beats volume of voice.
- Agent workaround notes are product specs in disguise. Mine macros and internal notes weekly.
- A complaint in WhatsApp Gulf Arabic often carries the real job in dialect. Keep the verbatim line, translate second.

## Secret sauces
- One cause, one owner, one date. A loop without a name is a report.
- Kill rule: if repeat rate does not fall in 14 days, reopen the tree. Do not defend the shipped fix.
- Confidence discount: no ticket evidence, Confidence capped at 50% in RICE.
- Must-be first: Kano must-be broken beats attractive feature, every time.

## Best practices
- Classify by cause, not department. Keep taxonomy under 20 causes.
- Verbatim customer words in every opportunity. No summaries only.
- Weekly voice-of-customer one page: top 3 causes, counts, verbatim, decision, owner.
- Reply templates buy time, they do not fix causes. Track template use per cause as a leak signal.
- Privacy: strip names, phones, order numbers before sharing samples.


## Godfather additions
- 5 Whys before any solution: treat the root cause, not the symptom.
- Silence cost: a customer who leaves without complaining costs more than one who complains.
- Agent loop: every week the agent nominates one cause that burns them. Early warning.
- Cheapest test: a manual WhatsApp message for one week before building a system.
- Decision log: why each decision was taken, how it was measured, did it live or die.
- Red line: a cause over 10% of tickets escalates at once to a product owner.

## Practical tools
- Live calculator on the project page: repeat tickets x minutes x hourly cost = monthly repeat cost.
- `python3 run_loop.py` counts causes in the assumed 100-ticket sample, flags the red line, estimates monthly cost. Top cause in sample: where_is_my_order, 34 of 100.
- templates/decision-card.md one-page decision: cause, owner, date, 14-day measure.
- Silence alert: a cause that drops suddenly gets checked against repeat purchase, not celebrated.

## Files
- run_loop.py, templates/weekly-loop.md, templates/opportunity-card.md, templates/decision-card.md, templates/rice-score.csv
- templates/ar/ Arabic versions
- sample/tickets_sample.csv assumed sample, 100 tickets

## العربية
الشكوى المتكررة تتحول لقرار منتج، مش أسبوع تاني من نفس التذاكر.
الأطر في 3 نقط: افهم مهمة العميل وتوقعه بـ JTBD وKano، ارسم الشجرة قبل البناء، ورتب بالأرقام بـ RICE.
مثال افتراضي معلن، مش معيار سوق. القوالب العربية في templates/ar.

Mo-yf.me, HECTORIAL PRODUCT MANAGER
