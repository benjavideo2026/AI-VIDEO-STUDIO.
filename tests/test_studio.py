import sys, shutil, subprocess, tempfile, unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import validate, new_project, advance, make_srt, manifest, check_export

class Studio(unittest.TestCase):
    def test_structure(self):
        self.assertEqual(validate.validate(), [])

    def test_pipeline(self):
        with tempfile.TemporaryDirectory() as d:
            p = new_project.create("Prueba Ñandú", Path(d))
            self.assertEqual(p.name, "prueba-nandu")
            with self.assertRaises(SystemExit):
                advance.advance(p)
            for stage in advance.STAGES:
                with (p / f"{stage}.md").open("a", encoding="utf-8") as f:
                    f.write("contenido de prueba\n")
                state = advance.advance(p)
            self.assertEqual(state["etapa"], "terminado")

    def test_srt(self):
        self.assertIn("00:00:01,500", make_srt.convert([{"inicio": 0, "fin": 1.5, "texto": "Hola"}]))
        with self.assertRaises(ValueError):
            make_srt.convert([{"inicio": 2, "fin": 1, "texto": "x"}])

    def test_duplicates(self):
        with tempfile.TemporaryDirectory() as d:
            for n in ("a.txt", "b.txt"):
                (Path(d) / n).write_text("igual")
            self.assertEqual(sum(bool(r["duplicado_de"]) for r in manifest.build(d)), 1)

    @unittest.skipUnless(shutil.which("ffmpeg") and shutil.which("ffprobe"), "sin FFmpeg")
    def test_export(self):
        with tempfile.TemporaryDirectory() as d:
            out = str(Path(d) / "v.mp4")
            subprocess.run(["ffmpeg", "-v", "error", "-f", "lavfi", "-i", "color=s=1080x1920:d=1", "-f", "lavfi", "-i",
                            "sine=d=1", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", out], check=True)
            self.assertEqual(check_export.check(out), [])
            self.assertTrue(check_export.check(out, 1920, 1080))

if __name__ == "__main__":
    unittest.main()
