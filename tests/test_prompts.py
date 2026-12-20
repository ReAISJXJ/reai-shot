"""Offline behavior checks. Run with python -m unittest discover -s tests."""
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT / "skills" / "reai-shot" / "scripts"
sys.path.insert(0, str(SCRIPTS))
from check_prompt import check  # noqa: E402


def read_example(name):
    return (ROOT / "examples" / f"{name}.txt").read_text(encoding="utf-8")


class TimelineTests(unittest.TestCase):
    def test_channel_limits(self):
        for model, minimum, maximum in (("seedance", 4, 30), ("kling", 3, 45),
                                        ("pixverse", 3, 60), ("happywan", 2, 45)):
            for secs in (minimum - 1, minimum, maximum, maximum + 1):
                with self.subTest(model=model, seconds=secs):
                    _, errors = check(f"0–{secs}秒｜窗上水汽缓慢散去。", model, secs)
                    self.assertEqual(not errors, minimum <= secs <= maximum)

    def test_mixed_timecodes_to_one_minute(self):
        text = "SHOT 01 — 00:00–00:03.6｜跟上。\n镜头 2｜3.6s 至 01:00｜停稳。"
        self.assertEqual(check(text, "pixverse", 60), (2, []))

    def test_phases_in_one_take(self):
        text = "阶段 1｜0-0.1秒 亮起\nPHASE 2 — 0.1～0.3 s 暗下\n[0.3–6s] 风停。"
        self.assertEqual(check(text, "kling", 6, one_take=True), (3, []))

    def test_invalid_timing(self):
        for text in ("无时间表", "1-6s｜晚起", "0-5s｜早收", "0-7s｜超长", "0–6s",
                     "0-3s｜甲\n4-6s｜空档", "0-3s｜甲\n2-6s｜重叠",
                     "0-3s｜甲\n3-3s｜零时长\n3-6s｜乙",
                     "0-4s｜甲\n4-2s｜倒序\n2-6s｜乙",
                     "00:00–00:61｜坏时间码\n0–6s｜乙", "0–3.2.1s｜坏格式\n0–6s｜甲"):
            with self.subTest(text=text):
                self.assertTrue(check(text, "seedance", 6)[1])

    def test_title_and_inline_cues_are_not_ranges(self):
        text = "12 秒，16:9，0–12 秒完整。\n0–12s｜在 @3.6s 突然抬头，@7s停住。"
        self.assertEqual(check(text, "pixverse", 12, refs=[]), (1, []))

    def test_declared_shots_and_cuts(self):
        for text in ("SHOT 1 — 0-2s｜进门\nSHOT 2 — 2-6s｜走近",
                     "0–6s｜切至手部。", "0–6s｜Cut to a wide shot."):
            with self.subTest(text=text):
                self.assertTrue(check(text, "kling", 6, one_take=True)[1])
                self.assertFalse(check(text, "kling", 6)[1])

    def test_spoken_cut_and_negative(self):
        text = '0–6s｜导演在场外说“切至远景。” No cut to black.'
        self.assertFalse(check(text, "kling", 6, one_take=True)[1])

    def test_duplicates_and_line_order(self):
        expected = ["等等。", "等等。", "Good."]
        text = '0–8s｜“等等。” 她又说「等等。」 他答 "Good."'
        self.assertFalse(check(text, "seedance", 8, lines=expected)[1])
        for altered in ([expected[0], expected[2]], list(reversed(expected)), expected + ["再见。"],
                        ["等等！", "等等。", "Good."]):
            self.assertTrue(check(text, "seedance", 8, lines=altered)[1])

    def test_reference_sets(self):
        text = "0–8s｜@图片1 的人按 @视频2 的动作节奏起身。@图片1 只给外观。"
        self.assertFalse(check(text, "seedance", 8, refs=["@图片1", "@视频2"])[1])
        for refs in ([], ["@视频2"], ["@图片1", "@视频2", "@图片11"]):
            self.assertTrue(check(text, "seedance", 8, refs=refs)[1])
        self.assertTrue(check(text, "kling", 8)[1])

    def test_fusion_only(self):
        text = "0–8s｜@Ring_1 的银圈落在桌上。"
        self.assertFalse(check(text, "pixverse", 8, refs=["@Ring_1"], fusion=True)[1])
        self.assertTrue(check(text, "pixverse", 8, refs=["@ring_1"], fusion=True)[1])
        self.assertTrue(check(text.replace(" 的", "的"), "pixverse", 8, fusion=True)[1])
        self.assertFalse(check(text.replace(" 的", "的"), "pixverse", 8)[1])
        self.assertTrue(check(text, "seedance", 8, fusion=True)[1])


class HappyWanTests(unittest.TestCase):
    def test_numbered_shots_and_nested_cues(self):
        text = ("01｜0.0–2.5秒｜侧面\n先听见脚步。\n"
                "02｜2.5–5.0秒｜移动跟拍\n2.5至3.0秒，她停了一下。\n"
                "03 | 5–6s | 停稳。")
        self.assertEqual(check(text, "happywan", 6), (3, []))
        self.assertTrue(check(text, "happywan", 6, one_take=True)[1])
        for bad in ("2.4至3.0秒", "2.5至5.1秒", "2.6至2.5秒"):
            with self.subTest(cue=bad):
                self.assertTrue(check(text.replace("2.5至3.0秒", bad), "happywan", 6)[1])
        for bad in ("2.6–5.0", "2.4–5.0", "2.5–x", "2.5–2.5"):
            with self.subTest(span=bad):
                self.assertTrue(check(text.replace("2.5–5.0", bad), "happywan", 6)[1])

    def test_unmarked_ranges_still_detect_overlaps(self):
        self.assertTrue(check("0–4秒，起身。\n2–5秒，停住。", "happywan", 5)[1])
        self.assertTrue(check("01｜0–4秒｜甲\n02｜3–5秒｜乙", "happywan", 5)[1])
        self.assertTrue(check("01｜0–4秒｜甲\n2–3秒｜乙", "happywan", 4)[1])

    def test_reference_classes_and_literal_text(self):
        text = ("@图1 管造型，@视频1 管动作，@音频1 管音色。\n"
                "阶段 1｜0–3s｜说“@图2”。\n阶段 2｜3–4s｜听着。")
        refs = ["@图1", "@视频1", "@音频1"]
        self.assertEqual(check(text, "happywan", 4, one_take=True, lines=["@图2"],
                               refs=refs), (2, []))
        self.assertTrue(check(text, "happywan", 4, refs=refs[:-1])[1])
        self.assertTrue(check(text, "happywan", 4, lines=["@图1"])[1])
        self.assertTrue(check(text, "happywan", 4, fusion=True)[1])

    def test_reference_limits_and_character_budget(self):
        for tag, maximum in (("图", 50), ("图片", 50), ("Image", 50),
                             ("视频", 10), ("Video", 10), ("音频", 10), ("Audio", 10)):
            for index in (0, 1, maximum, maximum + 1):
                ref = f"@{tag}{index}"
                with self.subTest(ref=ref):
                    errs = check(f"0–2秒｜{ref} 参考。", "happywan", 2, refs=[ref])[1]
                    self.assertEqual(not errs, 1 <= index <= maximum)
        short = "0–2秒｜".ljust(25_000, "字")
        self.assertFalse(check(short, "happywan", 2)[1])
        self.assertTrue(check(short + "。", "happywan", 2)[1])

    def test_cli_works_with_stdin_and_detects_a_changed_line(self):
        cli = [sys.executable, "-X", "utf8", str(SCRIPTS / "check_prompt.py"), "-",
               "--model", "happywan", "--seconds", "45", "--ref", "@图1", "--line", "好。"]
        for line, expected in (("好。", 0), ("好！", 1)):
            text = f"01｜0–20秒｜@图1 外观。\n02｜20–45秒｜说“{line}”。"
            result = subprocess.run(cli, input=text.encode(), capture_output=True)
            self.assertEqual(result.returncode, expected, result.stderr.decode())


class ExampleTests(unittest.TestCase):
    def test_same_dialogue_across_models_and_split(self):
        lines = ["要扔吗？", "留着，补给我。"]
        cases = [("kiln-kling-45", "kling", 45, lines),
                 ("kiln-pixverse-v7", "pixverse", 45, lines),
                 ("kiln-seedance-26-a", "seedance", 24, lines[:1]),
                 ("kiln-seedance-26-b", "seedance", 21, lines[1:])]
        for name, model, secs, words in cases:
            with self.subTest(name=name):
                self.assertFalse(check(read_example(name), model, secs, lines=words, refs=[])[1])
        self.assertEqual(sum(secs for _, model, secs, _ in cases if model == "seedance"), 45)

    def test_one_takes_and_long_generation(self):
        cases = [("relay-pixverse-v7", "pixverse", 60, False, [], []),
                 ("bell-kling-45", "kling", 36, True, ["还在这儿。"], []),
                 ("lamp-seedance-26", "seedance", 12, True, ["亮了。"], ["@图片1", "@视频1", "@音频1"]),
                 ("label-pixverse-fusion", "pixverse", 15, True, [], ["@Tin", "@Move", "@Beat"])]
        for name, model, secs, single, words, refs in cases:
            with self.subTest(name=name):
                _, errors = check(read_example(name), model, secs, one_take=single,
                                  lines=words, refs=refs, fusion=name.endswith("fusion"))
                self.assertEqual(errors, [])

    def test_detect_modified_example(self):
        original = read_example("kiln-seedance-26-a")
        changed = original.replace("要扔吗？", "要扔？").replace("9–16秒", "8–16秒")
        _, errors = check(changed, "seedance", 24, lines=["要扔吗？"])
        self.assertEqual(len(errors), 2)


class CliTests(unittest.TestCase):
    def call(self, path="-", data=None, extra=()):
        return subprocess.run([sys.executable, "-X", "utf8", str(SCRIPTS / "check_prompt.py"),
                               str(path), "--model", "kling", "--seconds", "6", *extra],
                              input=data, capture_output=True, check=False)

    def test_non_ascii_filename_and_bom(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "测试 场景.txt"
            path.write_bytes("0–6s｜她说“请进。”\r\n".encode("utf-8-sig"))
            before = path.read_bytes()
            self.assertEqual(self.call(path, extra=["--line", "请进。"]).returncode, 0)
            self.assertEqual(before, path.read_bytes())

    def test_stdin_and_exit_codes(self):
        self.assertEqual(self.call(data=b"0-6s | OK").returncode, 0)
        self.assertEqual(self.call(data=b"0-5s | Short").returncode, 1)
        self.assertEqual(self.call(data=b"\xff").returncode, 2)
        self.assertEqual(self.call(data=b"", extra=["--ref", "no-at"]).returncode, 2)
        self.assertEqual(self.call(data=b"", extra=["--seconds", "6.5"]).returncode, 2)


if __name__ == "__main__":
    unittest.main()
