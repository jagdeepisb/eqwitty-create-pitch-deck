import copy
import shutil
import tempfile
import unittest
from pathlib import Path
from pptx import Presentation
from runtime.deck import ROOT, read, validate, render, fmt

class TestRuntime(unittest.TestCase):
    def setUp(self):
        self.data=read(ROOT/"fixtures/fictional.json")
    def test_valid(self):
        validate("render-spec",self.data)
    def test_bad_reference(self):
        d=copy.deepcopy(self.data); d["slides"][3]["metric_ids"][0]="missing"
        with self.assertRaises(ValueError): validate("render-spec",d)
    def test_fictional_claim(self):
        d=copy.deepcopy(self.data); d["metrics"][0]["status"]="verified"
        with self.assertRaises(ValueError): validate("render-spec",d)
    def test_contrast(self):
        d=copy.deepcopy(self.data); d["theme"]["ink"]="FFFFFF"
        with self.assertRaises(ValueError): validate("render-spec",d)
    def test_full_business_record(self):
        d=read(ROOT/"fixtures/business-record.json")
        validate("deck-record",d)
        missing=copy.deepcopy(d); missing["model_records"]=[]
        with self.assertRaises(ValueError): validate("deck-record",missing)
        wrong=copy.deepcopy(d); wrong["model_records"][0]["engine_id"]="unknown"
        with self.assertRaises(ValueError): validate("deck-record",wrong)
        ref=copy.deepcopy(d)
        ref["model_records"][0]["fields"]["opening_arr"]={"status":"available","claim_ids":["absent"],"metric_ids":[],"note":"Unresolved claim"}
        with self.assertRaises(ValueError): validate("deck-record",ref)
    def test_duplicate_json_keys(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"bad.json"; p.write_text('{"a":1,"a":2}')
            with self.assertRaises(ValueError): read(p)
    def test_metric_format(self):
        self.assertEqual(fmt({"value":1234567.25,"unit":"USD"}),"1,234,567.25 USD")
    def test_chart_theme(self):
        d=copy.deepcopy(self.data)
        d["theme"]={"background":"101010","ink":"FFFFFF","accent":"DDFFDD"}
        with self.assertRaises(ValueError): validate("render-spec",d)
    def test_render(self):
        with tempfile.TemporaryDirectory() as t:
            a=Path(t)/"out"
            render(self.data,a,pdf=bool(shutil.which("libreoffice")))
            p=Presentation(a/"deck.pptx")
            self.assertEqual(len(p.slides),8)
            for num in (4,5):
                chart=next(s.chart for s in p.slides[num].shapes if s.has_chart)
                self.assertEqual(list(chart.series[0].values),[12,18,24])
            self.assertEqual(read(a/"manifest.json")["status"],"draft")
            with self.assertRaises(FileExistsError):
                render(self.data,a)

if __name__=="__main__":
    unittest.main()
