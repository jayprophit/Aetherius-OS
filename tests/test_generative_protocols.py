import sys, unittest, struct, zlib, io, wave
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.generative_protocols import AIProtocolEngine, ProtocolError, PROTOCOL_SPECS


class GenerativeProtocolTests(unittest.TestCase):
    def setUp(self):
        self.engine = AIProtocolEngine()

    def test_protocol_specs_and_engine_structure(self):
        cov = self.engine.coverage()
        self.assertEqual(cov["protocols"], len(PROTOCOL_SPECS))
        self.assertEqual(cov["protocols"], len(self.engine.specs))
        self.assertEqual(cov["by_status"]["local_baseline"], 11)
        self.assertGreaterEqual(cov["by_status"]["contract_only"], 10)
        self.assertFalse(cov["live_model"])
        self.assertTrue(self.engine.SIMULATION_ONLY)
        # Contract-only protocols must not fabricate output.
        for p in ("translate", "chat", "speech_to_text", "text_to_speech", "image_to_text"):
            res = self.engine.execute(p, {"text": "hello"})
            self.assertEqual(res["status"], "MODEL_REQUIRED")
            self.assertFalse(res["implemented"])
        with self.assertRaises(ProtocolError):
            self.engine.execute("does_not_exist", {})

    def test_text_email_code_plan_summary_classify(self):
        t = self.engine.execute("generate_text", {"prompt": "draft a plan for solar mesh nodes", "max_words": 20})
        self.assertEqual(t["status"], "ok")
        self.assertEqual(t["engine"], "deterministic_local_baseline")
        self.assertEqual(len(t["text"].split()), 20)
        self.assertNotIn("LLM", t["engine"])
        e = self.engine.execute("generate_email", {"to": "a@example.test", "subject": "Status", "intent": "Ship is ready for review."})
        self.assertEqual(e["to"], "a@example.test")
        self.assertIn("Ship is ready for review.", e["body"])
        code = self.engine.execute("generate_code", {"spec": "add two numbers", "language": "python", "function_name": "add"})
        self.assertIn("def add():", code["text"])
        self.assertIn("NotImplementedError", code["text"])
        plan = self.engine.execute("generate_plan", {"goal": "launch pilot", "steps": 4})
        self.assertEqual(len(plan["steps"]), 4)
        summ = self.engine.execute("summarize", {"text": "First sentence. Second sentence. Third sentence.", "max_sentences": 2})
        self.assertEqual(summ["text"], "First sentence. Second sentence.")
        cls = self.engine.execute("classify", {"text": "payment invoice finance settlement", "labels": ["travel", "finance", "support"]})
        self.assertEqual(cls["label"], "finance")
        with self.assertRaises(ProtocolError):
            self.engine.execute("generate_text", {"prompt": "", "max_words": 20})

    def test_png_image_is_valid_and_deterministic(self):
        r1 = self.engine.execute("generate_image", {"width": 32, "height": 24, "pattern": "gradient"})
        r2 = self.engine.execute("generate_image", {"width": 32, "height": 24, "pattern": "gradient"})
        data = r1["data"]
        self.assertEqual(data, r2["data"])
        self.assertEqual(data[:8], b"\x89PNG\r\n\x1a\n")
        w, h, depth, ctype = struct.unpack(">IIBB", data[16:26])
        self.assertEqual((w, h, depth, ctype), (32, 24, 8, 2))
        self.assertIn(b"IEND", data)
        # Parse IDAT and verify decompressed RGB row payload length.
        pos = 8; idat = b""
        while pos < len(data):
            ln = struct.unpack(">I", data[pos:pos + 4])[0]; tag = data[pos + 4:pos + 8]
            chunk = data[pos + 8:pos + 8 + ln]
            if tag == b"IDAT": idat += chunk
            pos += 12 + ln
        raw = zlib.decompress(idat)
        self.assertEqual(len(raw), h * (1 + w * 3))
        with self.assertRaises(ProtocolError):
            self.engine.execute("generate_image", {"width": 1000, "height": 1000})
        with self.assertRaises(ProtocolError):
            self.engine.execute("generate_image", {"pattern": "unknown"})

    def test_wav_sound_and_music_are_valid(self):
        s = self.engine.execute("generate_sound", {"duration_s": 0.2, "frequency": 440, "rate": 8000})
        self.assertEqual(s["mime"], "audio/wav")
        self.assertTrue(s["data"].startswith(b"RIFF"))
        with wave.open(io.BytesIO(s["data"]), "rb") as w:
            self.assertEqual(w.getnchannels(), 1); self.assertEqual(w.getsampwidth(), 2); self.assertEqual(w.getframerate(), 8000)
            self.assertEqual(w.getnframes(), int(0.2 * 8000))
        m = self.engine.execute("generate_music", {"notes": [0, 4, 7, 12], "note_s": 0.08})
        with wave.open(io.BytesIO(m["data"]), "rb") as w:
            self.assertEqual(w.getnframes(), int(0.08 * 8000) * 4)
        with self.assertRaises(ProtocolError):
            self.engine.execute("generate_sound", {"duration_s": 99})

    def test_gif_video_storyboard_is_valid_header_and_trailer(self):
        v = self.engine.execute("generate_video", {"width": 16, "height": 12, "frames": 3, "delay_cs": 5})
        data = v["data"]
        self.assertEqual(v["mime"], "image/gif")
        self.assertTrue(data.startswith(b"GIF89a"))
        self.assertEqual(data[-1], 0x3B)
        self.assertIn(b"NETSCAPE2.0", data)
        self.assertEqual(v["frames"], 3)
        self.assertGreater(len(data), 100)
        with self.assertRaises(ProtocolError):
            self.engine.execute("generate_video", {"frames": 99})

    def test_cad_dxf_and_stl_outputs(self):
        dxf = self.engine.execute("ai_assisted_cad", {"format": "dxf", "shape": "rect", "width": 50, "height": 20})
        self.assertEqual(dxf["mime"], "image/vnd.dxf")
        for marker in ("SECTION", "ENTITIES", "LINE", "ENDSEC", "EOF"):
            self.assertIn(marker, dxf["text"])
        self.assertEqual(dxf["text"].count("LINE"), 4)
        circle = self.engine.execute("ai_assisted_cad", {"format": "dxf", "shape": "circle", "radius": 12.5})
        self.assertIn("CIRCLE", circle["text"])
        self.assertIn("12.5", circle["text"])
        stl = self.engine.execute("ai_assisted_cad", {"format": "stl", "width": 5, "height": 6, "depth": 7})
        self.assertEqual(stl["mime"], "model/stl")
        self.assertTrue(stl["text"].startswith("solid aetherius_cad"))
        self.assertTrue(stl["text"].rstrip().endswith("endsolid aetherius_cad"))
        self.assertEqual(stl["text"].count("facet normal"), 12)
        with self.assertRaises(ProtocolError):
            self.engine.execute("ai_assisted_cad", {"format": "obj"})
        with self.assertRaises(ProtocolError):
            self.engine.execute("ai_assisted_cad", {"format": "stl", "depth": -1})


if __name__ == "__main__":
    unittest.main()
