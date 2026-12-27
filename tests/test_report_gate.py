import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import pandas as pd

from scripts import build_pm_site, report_gate


def kst(text):
    return pd.Timestamp(text, tz="Asia/Seoul")


class ReportGateTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        (self.root / "data").mkdir()
        for target, name, value in [
            (report_gate, "REPORTS_DIR", self.root),
            (report_gate, "STATUS_PATH", self.root / "data" / "report_status.json"),
            (build_pm_site, "ROOT", self.root),
        ]:
            patcher = mock.patch.object(target, name, value)
            patcher.start()
            self.addCleanup(patcher.stop)

    def decide(self, now, manual=False, ready=True):
        self.probe = mock.Mock(return_value=(ready, [] if ready else ["DXY"]))
        state, self.missing = report_gate.decide(kst(now), manual, self.probe)
        return state

    def test_late_then_ready(self):
        self.assertEqual(self.decide("2026-12-23 10:00", ready=False), "LATE")
        self.assertEqual(self.missing, ["DXY"])
        self.assertEqual(self.decide("2026-12-23 16:17", ready=True), "RUN")

    def test_retry_never_recomputes_a_finished_day(self):
        (self.root / "daily_report_2026-12-23.md").touch()
        self.assertEqual(self.decide("2026-12-23 16:17"), "DONE")
        self.probe.assert_not_called()
        self.assertEqual(self.decide("2026-12-23 16:17", manual=True), "RUN")

    def test_open_session_is_not_used(self):
        # 2026-12-16 05:16 KST is 15:16 in New York, before the close.
        self.assertEqual(self.decide("2026-12-16 05:16"), "TOO_EARLY")
        self.assertEqual(self.decide("2026-12-16 07:00"), "RUN")
        # Summer time closes an hour earlier in KST.
        self.assertEqual(self.decide("2026-07-15 05:59"), "TOO_EARLY")
        self.assertEqual(self.decide("2026-07-15 06:00"), "RUN")

    def test_holidays(self):
        for now in ("2026-11-27 10:00", "2026-12-26 10:00", "2026-12-28 10:00"):
            self.assertEqual(self.decide(now), "HOLIDAY")
        for day in ("2026-04-03", "2026-06-19", "2026-07-03", "2027-12-24"):
            self.assertTrue(report_gate.is_market_holiday(pd.Timestamp(day).date()), day)
        # Columbus Day, Veterans Day, and Friday before a Saturday New Year.
        for day in ("2026-10-12", "2026-11-11", "2027-12-31"):
            self.assertFalse(report_gate.is_market_holiday(pd.Timestamp(day).date()), day)

    def test_notice_shows_until_the_report_exists(self):
        self.assertEqual(build_pm_site.report_status_notice("2026-12-22"), "")
        report_gate.write_status(kst("2026-12-23 13:17"), "LATE", ["DXY", "SPY"])
        notice = build_pm_site.report_status_notice("2026-12-22")
        self.assertIn("Data Status: Delayed", notice)
        self.assertIn("U.S. Dollar Index (DXY), S&amp;P 500 (SPY)", notice)
        self.assertIn("2026-12-23 13:17", notice)
        self.assertEqual(build_pm_site.report_status_notice("2026-12-23"), "")

    def test_probe_names_lagging_data_with_the_production_guard(self):
        from scripts import fetch_macro_data as fetcher

        def download(ticker, **_):
            day = "2026-12-21" if ticker in lagging else "2026-12-22"
            return pd.DataFrame({"Close": [1.0]}, index=pd.to_datetime([day]))

        day = pd.Timestamp("2026-12-22").date()
        with (
            mock.patch.object(fetcher, "INDICATORS", dict(fetcher.INDICATORS)),
            mock.patch.object(fetcher, "FALLBACK_TICKERS", {}),
            mock.patch.object(fetcher, "_expected_market_date_kst", return_value=str(day)),
            mock.patch.object(fetcher.yf, "download", side_effect=download),
        ):
            lagging = {"DX-Y.NYB"}
            # One late series is enough to hold the report.
            self.assertEqual(report_gate.probe_closing_data(day), (False, ["DXY"]))
            lagging = set()
            self.assertEqual(report_gate.probe_closing_data(day), (True, []))
            lagging = {"DX-Y.NYB", "CL=F", "^VIX", "HYG", "LQD"}
            self.assertEqual(
                report_gate.probe_closing_data(day),
                (False, ["DXY", "WTI", "VIX", "HYG", "LQD"]),
            )

    def test_broken_status_file_does_not_break_the_page(self):
        for text in ("", "[]", json.dumps({"state": "LATE"})):
            report_gate.STATUS_PATH.write_text(text)
            self.assertEqual(build_pm_site.report_status_notice("2026-12-22"), "")


if __name__ == "__main__":
    unittest.main()
