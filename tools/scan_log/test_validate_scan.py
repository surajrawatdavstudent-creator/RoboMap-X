import io
import unittest

from validate_scan import validate_stream


class ValidateScanTests(unittest.TestCase):
    def test_accepts_valid_samples(self):
        rows, errors = validate_stream(io.StringIO(
            "elapsed_ms,angle_deg,distance_mm\n0,-45,300\n150,0,1200\n"
        ))
        self.assertEqual(errors, [])
        self.assertEqual(len(rows), 2)

    def test_rejects_wrong_header(self):
        rows, errors = validate_stream(io.StringIO("time,angle,distance\n0,0,500\n"))
        self.assertEqual(rows, [])
        self.assertIn("expected columns", errors[0])

    def test_reports_non_increasing_timestamp(self):
        _, errors = validate_stream(io.StringIO(
            "elapsed_ms,angle_deg,distance_mm\n100,0,500\n100,5,510\n"
        ))
        self.assertTrue(any("must increase" in error for error in errors))

    def test_reports_out_of_range_angle_and_distance(self):
        _, errors = validate_stream(io.StringIO(
            "elapsed_ms,angle_deg,distance_mm\n0,181,10\n"
        ))
        self.assertTrue(any("angle_deg" in error for error in errors))
        self.assertTrue(any("distance_mm" in error for error in errors))

    def test_reports_non_numeric_row(self):
        _, errors = validate_stream(io.StringIO(
            "elapsed_ms,angle_deg,distance_mm\nzero,0,500\n"
        ))
        self.assertTrue(any("must be an integer" in error for error in errors))


if __name__ == "__main__":
    unittest.main()
