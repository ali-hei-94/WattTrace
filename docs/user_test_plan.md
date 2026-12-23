# User test plan

This file plans the usability test of WattTrace (proposal phase 6, Evaluation, and
quality requirement Q4 in [requirements.md](requirements.md)). It answers research
question 4: *How easy is the tool to use?*

## 1. Goal

- Can people use WattTrace alone to find the numbers they need?
- How easy do they find it? (SUS score)
- What should be better?

## 2. What I measure

| Measure | How | Goal |
|---|---|---|
| Task success | The person writes the number they found; I check it against the right answer (section 5). Success = right number and no help. | At least 8 of 10 people finish each task |
| Time per task | I measure the time with a stopwatch, from reading the task to the answer. | Each task in less than 3 minutes |
| SUS score | The person fills in the 10 SUS statements after the tasks (section 6). | Mean SUS above 68 (the average, grade C) |
| Comments | Two open questions at the end, and my notes. | Find the biggest problems |

## 3. Participants

- About 10 people (proposal). The SUS gives stable results with small groups: in
  Tullis and Stetson (2004), the SUS reached the right conclusion in 75% of cases with
  8 people and in 100% with 12 people (Lewis, 2018).
- A mix of the three user types: students, analysts (energy or climate) and researchers.
- People who did not help to build the tool.
- Each person gets a code (P01, P02, ...). No names are saved.

## 4. Setup and steps (about 20 minutes per person)

The tool runs on my laptop (`streamlit run app.py`). Before each person, I reload the
page so that it starts with the default values.

| Step | What happens | Time |
|---|---|---|
| 1 | Welcome. I read the short consent text (section 8). The person says yes. | 2 min |
| 2 | I say in two sentences what the tool does. I do not show how to use it. | 1 min |
| 3 | The person does the three tasks alone (section 5). I measure the time and write notes. I help only if the person is stuck for more than 3 minutes (then the task counts as not finished). | 10 min |
| 4 | The person fills in the online form (made by `docs/forms/user_test_form.gs`): task answers, SUS and two open questions. | 5 min |
| 5 | Thank you. | 1 min |

Before the real test, I do one pilot test with one person to check the tasks and the time.

## 5. The three tasks

The tasks cover the most important user stories (US1, US2, US3, US4). The right answers
are checked by automatic tests (`tests/test_sus.py`).

| Task | Text for the person | Right answer | User stories |
|---|---|---|---|
| 1 | Find the greenhouse gas emissions of the data centers in Texas (state rate). | 7.63 Mt CO2e | US1 |
| 2 | Choose Virginia. Set the share of AI to 20%. How large is the AI part? | 1.66 Mt CO2e | US3, US4 |
| 3 | A new report says that data centers in Virginia use 10,000,000 MWh. Use this number. What are the total emissions? Then download the results as a file. | 2.45 Mt CO2e, and a CSV file is saved | US2, US8 |

## 6. The SUS questionnaire

The System Usability Scale (Brooke, 1996) has 10 statements. The person answers each one
from 1 (strongly disagree) to 5 (strongly agree). I use the standard version as shown in
Lewis (2018, Figure 1), with "awkward" in place of "cumbersome" in item 8. In the form,
"the system" means WattTrace.

1. I think that I would like to use this system frequently.
2. I found the system unnecessarily complex.
3. I thought the system was easy to use.
4. I think that I would need the support of a technical person to be able to use this system.
5. I found the various functions in this system were well integrated.
6. I thought there was too much inconsistency in this system.
7. I would imagine that most people would learn to use this system very quickly.
8. I found the system very awkward to use.
9. I felt very confident using the system.
10. I needed to learn a lot of things before I could get going with this system.

**Score** (Lewis, 2018): for items 1, 3, 5, 7, 9 take the answer minus 1. For items 2, 4,
6, 8, 10 take 5 minus the answer. Add all 10 numbers and multiply by 2.5. The result is
between 0 and 100. The code is in `src/ghgtool/sus.py`.

**What the score means** (Sauro-Lewis curved grading scale, in Lewis, 2018, Table 1):

| SUS | Grade | SUS | Grade |
|---|---|---|---|
| 84.1-100 | A+ | 71.1-72.5 | C+ |
| 80.8-84.0 | A | 65.0-71.0 | C |
| 78.9-80.7 | A- | 62.7-64.9 | C- |
| 77.2-78.8 | B+ | 51.7-62.6 | D |
| 74.1-77.1 | B | 0.0-51.6 | F |
| 72.6-74.0 | B- | | |

68 is the centre of this scale (an average result).

## 7. Analysis

1. Download the answers of the online form as a CSV file.
2. Run `scores_from_form_csv()` and `summary()` from `src/ghgtool/sus.py`: SUS and grade
   for each person, mean, lowest and highest score.
3. Count the task successes and the median time per task.
4. Group the comments and my notes into problems. Fix the biggest problems in the tool.

## 8. Consent and privacy

Text I read to each person:

> "Thank you for taking part. I test the tool, not you. There are no wrong answers.
> The test takes about 20 minutes. I do not save your name, and I do not record video
> or sound. Your answers are only used for my seminar project. You can stop at any time.
> Is this OK for you?"

The form does not ask for names or e-mail addresses.

## Sources

- Brooke, J. (1996). SUS: A "quick and dirty" usability scale. In P. Jordan, B. Thomas, &
  B. Weerdmeester (Eds.), *Usability evaluation in industry* (pp. 189-194). Taylor & Francis.
  (Original source of the SUS, cited as Lewis, 2018 asks. I did not read this chapter myself.)
- Lewis, J. R. (2018). The System Usability Scale: Past, present, and future.
  *International Journal of Human-Computer Interaction*.
  https://doi.org/10.1080/10447318.2018.1455307
