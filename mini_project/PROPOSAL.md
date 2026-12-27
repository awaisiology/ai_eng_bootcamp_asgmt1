# Project proposal (show your instructor on Sunday before 5:00)

**Team:** Module 2 mini-project
**Question (one sentence):** What ride and customer characteristics predict a higher tip amount in synthetic ride-hailing data?
**Why it matters (one sentence):** Understanding tip patterns can inform payment options and driver scheduling, while acknowledging that these are synthetic associations.

| Source | Link | Licence | Rows | How it joins to the others |
| --- | --- | --- | --- | --- |
| Synthetic customers | Generated locally | Assignment-generated synthetic data | 3,000 | One customer row joins to many rides by customer_id |
| Synthetic rides | Generated locally | Assignment-generated synthetic data | 15,000 | Ride customer_id joins to customer data |
| | | | | |

**Target for Module 3** (what a model could predict, and why that's useful):
Predict `tip_pkr` or `tip_rate` from customer and ride features. This could help demonstrate a tabular regression workflow.

**Risks** (missing data, size, licence, anything you're unsure about):
The data are synthetic and may encode simplified assumptions rather than real rider behavior; no real-world causal conclusions should be made.

**Who builds what:**
The pipeline, data, tests, EDA, and documentation are implemented as one complete assignment deliverable.
