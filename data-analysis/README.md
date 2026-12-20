# Statistical Analyses
This repository contains the code and selected outputs for the statistical analyses conducted for the study "Trust through Words: The Systemize-Empathize-Effect of Language in Task-oriented Conversational Agents".

## Reproducing the analysis

Run the notebooks from this directory. The public CSV contains 167 message-level ratings. Participant records, the survey export and the weighted outcomes are not distributed here. Keep local inputs in `data/` and generated exports in `results/`. Review notebook outputs before sharing.

### Public checks

With Python 3.10 or newer, run these checks on synthetic inputs. They cover the axis labels, the archived response key, the lexical functions and the outcome lists for the regressions. No participant files or NLTK downloads are needed for the tests.

```sh
python -m pip install "pandas>=1.5" "seaborn>=0.12" matplotlib
python -m unittest -v test_analysis
```

For Table 10, install Jupyter, NLTK and regex. Run the imports, resource setup and message-loading cells in `testing.ipynb`, then the linguistic rules and summaries. The WordNet emotion counts are separate and optional. The public file uses FAQ for the menu condition, displayed as EF in the summaries. The statistics use each message as one observation and report sample standard deviations.

The public CSV and the archived analysis input differ in two message strings. With NLTK 3.9.4, the differences affect two AB summaries. The notebook reports the public values. Do not change the scoring functions to force agreement.

| AB indicator | Public mean (SD) | Archived mean (SD) |
| --- | ---: | ---: |
| Present-tense verb tags | 1.52 (1.44) | 1.55 (1.42) |
| Imperative verb proxy | 3.27 (2.31) | 3.21 (2.32) |

### Checks with authorized local inputs

- `pretest.ipynb` reads `data/All.tsv` as UTF-16. Groups A, C and E received no anger induction. B, D and F received the induction. Self-reported anger is a separate measure. Each agreement scale is now scored exactly once from its raw labels. The archived key assigns **2, 1, 3, 4, 5, 7, 6** from strongly disagree through strongly agree. This nonmonotonic order is retained for replication pending verification of the questionnaire key. A change in the scoring rule requires a fresh analysis.
- `CHB-interaction-plots.ipynb` reads `data/all_weights.csv`. The unadjusted plots use a Box–Cox transformation of the original positive scores. The annotated values are means ± sample SDs. The bars are 30% bootstrap intervals with a fixed seed. In Figure 4, the empathetic chatbot is on the left in all three panels. The numeric positions on a plot do not define a regression contrast.
- `CHB-mancova.ipynb` also reads `data/all_weights.csv`. It shifts each outcome by subtracting the full-sample minimum and adding one before the Box–Cox transformation. Tables 8 and 9 include comprehension count. The two trust outcomes in Tables 18 and 19 are analyzed jointly with MANOVA. The Type II ANOVAs in Tables 20 and 21 include all three outcomes separately. These four appendix tables omit comprehension count.

| Regression | Comparison minus reference | N | Main-effects estimate for trustworthiness |
| --- | --- | ---: | ---: |
| Table 8 | Nonempathetic chatbot minus menu | 183 | b = −5.97, p = .061 |
| Table 9 | Empathetic chatbot minus nonempathetic chatbot | 185 | b = 5.81, p = .069 |

The 91 participants in groups C and D enter both comparisons. H1a predicts an increase. Neither trust measure supports that prediction. With the archived scores the Table 9 trustworthiness interaction has p = .011. The unadjusted within-anger comparison in Table 22 has p = .680, so the data do not establish a reversal. These are nominal p values.

## Files
- `CHB-Descriptors-and-Sampling.ipynb`: This Jupyter Notebook contains code for generating descriptive statistics and conducting sampling analyses.
- `CHB-TypeErrors.ipynb`: This Jupyter Notebook contains code for analyzing type errors.
- `CHB-interaction-plots.ipynb`: This Jupyter Notebook contains code for generating interaction plots.
- `CHB-mancova.ipynb`: This Jupyter Notebook contains code for fitting regression models, MANOVAs, ANOVAs and sensitivity checks.
- `CHB_LexicalParsing.py`: This Python script contains code for lexical parsing.
- `EQ_Summary_Statistics_ChatbotVFAQ.py`: This Python script contains code for generating summary statistics for the EQ measure.
- `Expert Human Evaluation_All.csv`: This CSV file contains data from the expert human evaluation.
- `SensitivityAnalyses_ForSB.py`: This Python script contains code for conducting sensitivity analyses.
- `cfa.ipynb`: This Jupyter Notebook contains code for conducting confirmatory factor analysis (CFA).
- `loadings_to_weights.ipynb`: This Jupyter Notebook contains code for converting loadings to weights.
- `pca.ipynb`: This Jupyter Notebook contains code for conducting principal component analysis (PCA).
- `pretest.ipynb`: This Jupyter Notebook contains code for conducting pretest analyses.
- `testing.ipynb`: This Jupyter Notebook contains code for conducting various statistical tests.

## Analyses

The following statistical analyses were conducted:

- **Descriptive statistics:** Descriptive statistics were generated to summarize the data.
- **Sampling analyses:** Sampling analyses were conducted to ensure that the data was representative of the population.
- **Type error analysis:** Type error analysis was conducted to identify and correct any errors in the data.
- **Interaction plots:** Interaction plots were generated to visualize the relationships between variables.
- **Multivariate models:** The notebook includes both unadjusted MANOVA and additional covariate-adjusted checks.
- **Lexical parsing:** Lexical parsing was conducted to analyze the text data.
- **EQ summary statistics:** Summary statistics were generated for the EQ measure.
- **Expert human evaluation:** Data from the expert human evaluation was analyzed.
- **Sensitivity analyses:** Sensitivity analyses were conducted to assess the robustness of the findings.
- **CFA:** The archived CFA fit has negative residual variances for helpfulness and usefulness. It cannot establish measurement validity. The regression scores use exploratory loadings.
- **Loadings to weights:** Loadings were converted to weights for use in subsequent analyses.
- **PCA:** PCA was conducted to reduce the dimensionality of the data.
- **Pretest analyses:** Pretest analyses were conducted to assess the feasibility of the study.
- **Statistical tests:** Various statistical tests were conducted to examine the relationships between variables.

## Dependencies

The following dependencies are required to run the code:

- Python 3.10 or higher
- Jupyter Notebook
- NumPy
- Pandas 1.5 or newer
- SciPy
- Statsmodels
- Matplotlib
- Seaborn 0.12 or newer
- Pingouin, NLTK and regex for the relevant notebooks
