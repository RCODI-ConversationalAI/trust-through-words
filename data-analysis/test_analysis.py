"""Run the relevant notebook cells on synthetic inputs, without survey files."""
import contextlib
import io
import json
from pathlib import Path
import unittest
from unittest.mock import Mock, patch

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


def run_cell(notebook, prefix, scope):
    path = Path(__file__).with_name(notebook + ".ipynb")
    cells = json.loads(path.read_text(encoding="utf-8"))["cells"]
    sources = ["".join(c["source"]) for c in cells if c["cell_type"] == "code"]
    code, = [s for s in sources if s.startswith(prefix)]
    with contextlib.redirect_stdout(io.StringIO()):
        exec(compile(code, str(path), "exec"), scope)


class AnalysisChecks(unittest.TestCase):
    def test_plot_labels_match_the_underlying_means(self):
        frame = pd.DataFrame(
            [(bot, anger, value + delta)
             for bot, value in [("NonEmpathy", 10), ("FAQ", 20), ("Empathy", 30)]
             for anger in ["Yes", "No"] for delta in [-1, 1]],
            columns=["EmpathyBot", "WithAnger", "Effort"],
        )
        env = dict(sns=sns, plt=plt, df_boxcox=frame, dvs=["Effort"])
        run_cell("CHB-interaction-plots", "# Derive the plotting positions", env)
        run_cell("CHB-interaction-plots", "def create_interaction_plot", env)
        panels = []

        def capture():
            ax = plt.gca()
            ticks = [tick.get_text() for tick in ax.get_xticklabels()]
            means = {int(t.xy[0]): t.xy[1] for t in ax.texts}
            panels.append([(label, means[i]) for i, label in enumerate(ticks)])
            plt.close(ax.figure)

        with patch.object(plt, "show", capture):
            run_cell("CHB-interaction-plots", "for model_name, conditions", env)
        menu = ("MUI", 20)
        non = ("Nonempathetic Chatbot", 10)
        empathy = ("Empathetic Chatbot", 30)
        self.assertEqual(panels, [[menu, non], [empathy, non], [menu, non, empathy]])

    def test_survey_labels_are_scored_once(self):
        labels = ["Strongly Disagree", "Disagree", "Somewhat Disagree", "Neutral",
                  "Somewhat Agree", "Agree", "Strongly Agree"]
        raw = pd.DataFrame({
            f"Q3.{block}_{item}": labels
            for block, count in [(3, 3), (5, 4), (6, 4), (8, 3), (10, 5)]
            for item in range(1, count + 1)
        })
        raw["group"] = "A"
        raw["Q3.9"] = "Yes"
        for i in range(1, 4):
            raw[f"Q3.2_{i}"] = 4
        env = dict(data_all=raw.copy())
        exports = {}

        def store(frame, path, **kwargs):
            exports[Path(path).stem] = frame.copy()

        with patch.object(pd.DataFrame, "to_csv", store), patch.object(pd.Series, "to_csv", store):
            run_cell("pretest", "# Preserve the archived response key", env)
            run_cell("pretest", "# Score each moderator", env)
        pd.testing.assert_frame_equal(raw, env["data_all"])
        for name in ("credibility", "cognitive_effort", "anger", "empathy", "online_preference"):
            for _, column in exports[name].items():
                self.assertEqual(column.tolist(), [2, 1, 3, 4, 5, 7, 6])
        self.assertTrue(exports["helpfulness"].eq(4).all().all())
        self.assertTrue(exports["chatbot_familiarity"].eq(1).all())
        with self.assertRaises(ValueError):
            env["score_agreement"](exports["anger"])

    def test_lexical_columns_use_distinct_scorers(self):
        df = pd.DataFrame({"Message": ["We agree!"], "Combined_Group": ["AB"]})
        env = dict(df=df, score_pronouns=lambda text: 1,
                   score_tense=lambda text: 2, score_exclamations=lambda text: 3)
        for name in ("tense", "exclamations"):
            run_cell("testing", f"df['{name}']", env)
        self.assertEqual(df.loc[0, ["tense", "exclamations"]].tolist(), [2, 3])

    def test_trust_manova_does_not_drop_effort_from_later_models(self):
        for table, pair in [(18, "faq_noempathy"), (19, "noempathy_empathy")]:
            key = "dvs_" + pair
            env = {"MANOVA": Mock(), "df_" + pair: object(),
                   key: ["Effort", "Helpfulness", "Trustworthy"]}
            run_cell("CHB-mancova", f"# Table {table}.", env)
            self.assertEqual(env[key], ["Effort", "Helpfulness", "Trustworthy"])
            env["MANOVA"].from_formula.assert_called_once_with(
                "Helpfulness + Trustworthy ~ C(EmpathyBot) * WithAnger", data=env["df_" + pair]
            )


if __name__ == "__main__":
    unittest.main()
