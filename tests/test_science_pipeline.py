"""Unit tests for Inside & Beyond 3D Science Shorts Factory."""

import tempfile
import unittest
from pathlib import Path

from main import build_synced_caption_chunks, build_zero_gap_scenes
from src.generate_art import _clean_prompt
from src.generate_script import SCIENCE_PILLARS
from src.generate_voice import _clean_tts_text
from src.render_video import build_scifi_ambient_pad, pick_bgm_track


class TestScienceFactory(unittest.TestCase):
    def test_four_science_pillars(self) -> None:
        self.assertEqual(len(SCIENCE_PILLARS), 4)

    def test_zero_gap_scenes(self) -> None:
        imgs = [f"art/scene_{i+1}.jpg" for i in range(6)]
        timings = [{"start": i * 5.0, "end": i * 5.0 + 4.8, "duration": 4.8} for i in range(8)]
        payload = build_zero_gap_scenes(imgs, timings, 40.0)
        self.assertEqual(payload[0]["start"], 0.0)
        self.assertEqual(payload[-1]["end"], 40.0)
        for i in range(len(payload) - 1):
            self.assertEqual(payload[i]["end"], payload[i + 1]["start"])

    def test_live_caption_chunker(self) -> None:
        segs = ["What happens inside Saturn's rings?", "Ice rocks moving faster than bullets."]
        timings = [{"start": 0.0, "end": 2.5, "duration": 2.5}, {"start": 2.8, "end": 6.0, "duration": 3.2}]
        chunks = build_synced_caption_chunks(segs, timings, words_per_chunk=4)
        self.assertTrue(chunks[-1]["isClimax"])
        self.assertFalse(chunks[0]["isClimax"])

    def test_bgm_and_scifi_pad(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            bgm = Path(td) / "bgm"
            bgm.mkdir()
            self.assertIsNone(pick_bgm_track(bgm))
            wav_out = Path(td) / "pad.wav"
            build_scifi_ambient_pad(10.0, wav_out)
            self.assertGreater(wav_out.stat().st_size, 50_000)

    def test_sanitizers(self) -> None:
        self.assertGreater(len(_clean_prompt("")), 20)
        self.assertEqual(_clean_tts_text("11,000 meters\u2014crushing!"), "11,000 meters, crushing!")


if __name__ == "__main__":
    unittest.main()
