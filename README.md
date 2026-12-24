# Term Assurance Pricing Model

**Actuarial pricing, sensitivity analysis and independent model
validation using Excel, R and Python**

## Project Overview

This project develops an illustrative pricing model for a 20-year level
term assurance contract. It calculates the expected present value (EPV)
of death benefits and expenses, derives net and gross annual premiums,
and examines how premiums respond to changes in selected assumptions.

The model is built in **Microsoft Excel** and independently recalculated
in **R** and **Python**. The three implementations provide a cross-check
of the pricing calculations using different computational approaches.

> **Scope:** This is an educational actuarial modelling project, not a
> commercial insurance quotation or a recommendation of market premium
> rates.

## Objectives

-   Apply life-contingency and present-value principles to a term
    assurance contract.
-   Calculate net and gross annual premiums under an annual
    premium-paying structure.
-   Model death benefits, renewal expenses and commission using explicit
    cash-flow timings.
-   Analyse premium sensitivity to interest, mortality, policy term,
    renewal expenses and entry age.
-   Independently validate Excel results using R and Python.

## Product Design and Base Assumptions

  Assumption                                                                   Base value
  -------------------------------------- ------------------------------------------------
  Entry age                                                                            30
  Policy term                                                                    20 years
  Sum assured                                                                  ₹10,00,000
  Annual effective interest rate                                                       6%
  Mortality basis used in the workbook                           IALM 2012--14 male basis
  Initial expense                                                        ₹3,000 at time 0
  Renewal expense                          ₹500 at the beginning of policy years 2 onward
  Commission                                                        10% of gross premiums
  Mortality multiplier                                                               1.00

**Cash-flow timing**

-   Annual level premiums are payable at the beginning of each policy
    year while the policyholder is alive (annuity-due).
-   The death benefit is payable at the end of the policy year of death.
-   The initial expense is incurred at time 0.
-   Renewal expenses are incurred from the beginning of policy year 2
    onward while the policy remains in force.
-   Commission is assumed to be a proportion of gross premiums and
    payable at the same times as premiums.

The expense and commission assumptions are illustrative modelling
inputs. The mortality rates entered in the workbook should be checked
against the original source publication and the intended product basis
before any practical use.

## Actuarial Methodology

Let (q_x) denote the probability of death during the year at age (x),
and (p_x = 1-q_x) the corresponding one-year survival probability. The
adjusted mortality rate under multiplier (m) is:

\[ q_x\^\* = `\min`{=tex}(1, m q_x) \]

The annual discount factor is:

\[ v = `\frac{1}{1+i}`{=tex} \]

The model calculates:

1.  **EPV of death benefits** --- the sum of discounted death-benefit
    cash flows, weighted by the probability of being alive at the start
    of each policy year and dying during that year.
2.  **Premium annuity-due factor** --- the sum of discounted
    probabilities of being alive at the beginning of each premium-paying
    year.
3.  **Net annual premium** --- EPV of death benefits divided by the
    premium annuity-due factor.
4.  **Gross annual premium** --- allows for the EPV of initial and
    renewal expenses and commission on gross premiums.

The premium equations are:

\[ P\_{`\text{net}`{=tex}} =
`\frac{\operatorname{EPV}(\text{death benefits})}`{=tex}
{`\ddot{a}`{=tex}} \]

\[ P\_{`\text{gross}`{=tex}} =
`\frac{\operatorname{EPV}(\text{benefits})+
\operatorname{EPV}(\text{expenses})}`{=tex} {`\ddot{a}`{=tex}(1-c)} \]

where (`\ddot{a}`{=tex}) is the premium annuity-due factor and (c) is
the commission rate. Renewal expenses are valued from policy year 2
onward; the initial expense is valued at time 0.

## Tools and Implementation

  -----------------------------------------------------------------------
  Tool                                Role
  ----------------------------------- -----------------------------------
  Microsoft Excel                     Assumptions, mortality table,
                                      policy-year calculator, premium
                                      summary, age analysis, sensitivity
                                      analysis and workbook validation

  R                                   Independent year-by-year actuarial
                                      pricing calculations and comparison
                                      with Excel

  Python                              Independent pricing using backward
                                      recursion and comparison with Excel
  -----------------------------------------------------------------------

### Independent validation approaches

-   **R:** Reads the mortality rates from the workbook and independently
    calculates survival probabilities, discounted benefit values, the
    premium annuity-due, expenses and premiums using year-by-year
    calculations.
-   **Python:** Reads the mortality rates from the workbook and uses
    backward recursion to calculate the EPV of benefits and the
    annuity-due factor before deriving net and gross premiums.

The validation scripts recalculate the pricing rather than simply
importing the premium outputs from Excel.

## Key Base-Case Results

  Measure                                        Result
  ---------------------------------------- ------------
  EPV of death benefits                      ₹18,635.30
  EPV of renewal expenses                     ₹5,517.64
  Initial expense                             ₹3,000.00
  Premium annuity-due factor                   12.03528
  Net annual premium                          ₹1,548.39
  Gross annual premium                        ₹2,506.79
  Gross-over-net annual loading                 ₹958.40
  Loading as a percentage of net premium         61.90%

## Sensitivity Analysis

Selected gross annual premium results:

  Scenario                      Gross annual premium
  --------------------------- ----------------------
  Base case                                ₹2,506.79
  Interest rate 4%                         ₹2,592.24
  Interest rate 8%                         ₹2,434.65
  Mortality multiplier 0.80                ₹2,163.40
  Mortality multiplier 1.20                ₹2,849.61
  15-year term                             ₹2,262.39
  25-year term                             ₹2,887.38
  Renewal expense ₹250                     ₹2,252.09
  Renewal expense ₹750                     ₹2,761.49

The model also compares net and gross premiums across selected entry
ages from 20 to 60. Under the mortality rates used, the calculated
premiums increase with entry age.

## Validation Results

The reported independent validation runs completed with:

  Implementation     Checks passed Status
  ---------------- --------------- --------
  R                        36 / 36 PASS
  Python                   34 / 34 PASS

The checks cover base premiums, selected policy terms, interest-rate
scenarios, mortality scenarios, renewal-expense scenarios, entry-age
scenarios, and probability reconciliation.

The probability reconciliation check verifies that the probability of
death during the term plus the probability of survival to the end of the
term equals 1. It does **not** mean that the probability of death during
the term itself equals 1.

## Repository Structure

``` text
Term_Assurance_Pricing_Model/
│
├── Excel_Model/
│   └── Term_Assurance_Pricing_Model.xlsx
│
├── R_Validation/
│   └── 01_term_assurance_validation.R
│
├── Python_Validation/
│   └── Term_assurance_pricing_model.py
│
├── Mortality_Data/
│   └── Mortality source/data files
│
├── Documentation/
│   └── Term_Assurance_Pricing_Model_Project_Report.docx
│
└── README.md
```

File names and contents in the repository should be adjusted to match
the final files actually committed.

## Limitations

-   The model is illustrative and is not intended for commercial
    pricing.
-   The mortality data source, version and exact table rates should be
    verified against the original publication before practical use.
-   Expense and commission assumptions are illustrative rather than
    based on an insurer's experience.
-   The model does not explicitly allow for profit margins, tax, capital
    costs, reinsurance, lapses, underwriting selection or policy
    alterations.
-   The analysis is deterministic, and tests selected one-at-a-time
    changes; it is not a stochastic risk model.
-   Results depend on the specified annual premium and benefit payment
    timings.

## Conclusion

This project demonstrates the application of life-contingency concepts
to an illustrative term assurance pricing problem. It combines an Excel
cash-flow model with independent R and Python implementations, and uses
sensitivity analysis to explore the impact of selected assumptions. The
reported validation checks provide evidence of consistency across the
three implementations.

------------------------------------------------------------------------

**Author:** \[Garima Sengar\]\
**Project:** Term Assurance Pricing Model\
**Tools:** Excel · R · Python
