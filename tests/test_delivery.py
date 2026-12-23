"""Test the native chart, embedded workbook and financing bridge on synthetic data."""
from io import BytesIO
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest
from xml.etree import ElementTree
from zipfile import ZipFile

from pptx import Presentation
from pptx.chart.data import CategoryChartData
from runtime.deck import ROOT, read, render
from runtime.funding import reconcile


class Delivery(unittest.TestCase):
    def setUp(self):
        self.plan = read(ROOT/"fixtures/funding.json")

    def test_order_and_reduced_ask(self):
        result = reconcile(self.plan)
        self.assertEqual(result["first_gap"], "E1")
        self.assertEqual(result["minimum_support"], 3500)
        self.assertEqual(result["surplus_after_reserve"], 1400)
        events = self.plan["events"]
        events[0], events[1] = events[1], events[0]
        with self.assertRaisesRegex(ValueError, "unordered"):
            reconcile(self.plan)
        events[0]["order"], events[1]["order"] = 1, 2
        self.assertEqual(reconcile(self.plan)["minimum_support"], 0)
        self.plan["gross_ask"] = 2500
        with self.assertRaisesRegex(ValueError, "differ"):
            reconcile(self.plan)
        events[0]["amount"] = 2500
        self.assertEqual(reconcile(self.plan)["minimum_support"], 1100)

    def test_malformed_and_mixed_events(self):
        row = self.plan["events"][0]
        for value in ("", None, True, -1, 1.0):
            with self.subTest(value=value), self.assertRaises(ValueError):
                reconcile({**self.plan, "reserve": value})
        self.assertEqual(reconcile({**self.plan, "reserve": 0})["minimum_support"], 1500)
        for change in ({"kind": "mixed"}, {"receipt": 1}, {"id": " e2 "}, {"source": " - "}):
            with self.subTest(change=change), self.assertRaises(ValueError):
                reconcile({**self.plan, "events": [{**row, **change}, *self.plan["events"][1:]]})

    def test_title_chart_and_embedded_workbook_reopen(self):
        with TemporaryDirectory() as temp:
            output = Path(temp)/"test"
            render(read(ROOT/"fixtures/fictional.json"), output, funding=self.plan)
            self.assertEqual(read(output/"funding-check.json")["minimum_support"], 3500)
            self.assertEqual(len(read(output/"chart-inputs.json")), 2)
            ppt = Presentation(output/"deck.pptx")
            def chart(presentation):
                return next(s.chart for s in presentation.slides[4].shapes if s.has_chart)
            title = next(s for s in ppt.slides[0].shapes if s.has_text_frame and "Northline" in s.text)
            title.text = "Changed synthetic title"
            data = CategoryChartData()
            data.categories = ["Month 1", "Month 2", "Month 3"]
            data.add_series("Pilot demand", [0, 18, 30])
            chart(ppt).replace_data(data)
            ppt.save(output/"edited.pptx")
            reopened = Presentation(output/"edited.pptx")
            self.assertTrue(any(s.has_text_frame and s.text == title.text for s in reopened.slides[0].shapes))
            self.assertEqual(list(chart(reopened).series[0].values), [0, 18, 30])
            with ZipFile(BytesIO(chart(reopened).part.chart_workbook.xlsx_part.blob)) as workbook:
                sheet = ElementTree.fromstring(workbook.read("xl/worksheets/sheet1.xml"))
                self.assertEqual([int(sheet.find(f".//{{*}}c[@r='B{i}']/{{*}}v").text) for i in (2, 3, 4)],
                                 [0, 18, 30])
            self.assertEqual(list(chart(Presentation(output/"deck.pptx")).series[0].values), [12, 18, 24])

    def test_prompt_contract(self):
        prompt = (ROOT/"prompts/create-pitch-deck.md").read_text()
        self.assertTrue(prompt.startswith("Create a pitch deck from "))
        self.assertNotRegex(prompt, "[#*]")
        for word in ("published stable", "exact source commit", "standalone mode", "editable PPTX",
                     "chart inputs", "forecast", "ask", "reopen"):
            self.assertIn(word, prompt)

    def test_funding_edits_and_restoration(self):
        old = self.plan["gross_ask"]
        for value in (None, "", "six", False, -1):
            self.plan["gross_ask"] = value
            with self.subTest(value=value), self.assertRaises(ValueError):
                reconcile(self.plan)
        self.plan["gross_ask"] = old
        self.assertEqual(reconcile(self.plan)["minimum_support"], 3500)
        for name in ("prompts/create-pitch-deck.md", "workflows/create.md", "handbook/10-review.md"):
            text = (ROOT/name).read_text()
            self.assertIn("zero, blank, malformed and restored", text)
            self.assertIn("check every sheet for formula errors", text)
