import importlib.util
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

SPEC = importlib.util.spec_from_file_location('cleanup', Path(__file__).resolve().parents[1] / 'scripts/watermark_cleanup.py')
cleanup = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(cleanup)


class RegionSafetyTests(unittest.TestCase):
    def test_refuses_original_and_existing_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'source.mp4'
            path.touch()
            for output in (path, path.parent / 'existing.mp4'):
                output.touch(exist_ok=True)
                with self.assertRaises(ValueError):
                    cleanup.validate(path, output, (4, 4, 8, 8), {'width': 100, 'height': 100})

    def test_refuses_edge_or_large_region(self):
        for box in [(90, 90, 10, 10), (1, 1, 80, 80)]:
            with self.assertRaises(ValueError):
                cleanup.validate(Path('source.mp4'), Path('missing-output.mp4'), box, {'width': 100, 'height': 100})


@unittest.skipUnless(shutil.which('ffmpeg') and shutil.which('ffprobe'), 'FFmpeg tools not installed')
class MediaTests(unittest.TestCase):
    def test_real_video_keeps_audio_and_outputs_review(self):
        with tempfile.TemporaryDirectory() as tmp:
            source, output = Path(tmp) / 'raw.mp4', Path(tmp) / 'candidate.mp4'
            subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i',
                            'color=c=gray:s=128x128:r=12:d=1', '-f', 'lavfi', '-i',
                            'sine=frequency=440:duration=1', '-vf', 'drawbox=x=94:y=94:w=10:h=10:color=white:t=fill',
                            '-c:v', 'libx264', '-threads', '1', '-c:a', 'aac', '-shortest', str(source)], check=True)
            plan = cleanup.cleanup(source, output, (90, 90, 20, 20))
            self.assertFalse(output.exists())
            self.assertEqual(plan['status'], 'dry-run')
            result = cleanup.cleanup(source, output, (90, 90, 20, 20), apply=True)
            self.assertTrue(result['audio_bitstream_preserved'])
            self.assertEqual(cleanup.audio_hash(source), cleanup.audio_hash(output))
            self.assertTrue(Path(str(output) + '.review/2-after.png').exists())
            # A known solid watermark on a gray field should return toward gray.
            def center(path):
                raw = subprocess.check_output(['ffmpeg', '-v', 'error', '-i', str(path),
                    '-vf', 'format=rgb24,crop=1:1:99:99', '-frames:v', '1',
                    '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'])
                return sum(raw) / 3
            self.assertGreater(center(source), 220)
            self.assertLess(abs(center(output) - 128), 15)
            with self.assertRaises(ValueError):
                cleanup.cleanup(source, output, (90, 90, 20, 20), apply=True)

    def test_still_image_and_no_audio_route(self):
        with tempfile.TemporaryDirectory() as tmp:
            source, output = Path(tmp) / 'raw.png', Path(tmp) / 'candidate.png'
            subprocess.run(['ffmpeg', '-v', 'error', '-f', 'lavfi', '-i',
                'color=c=gray:s=128x128', '-vf', 'drawbox=x=94:y=94:w=10:h=10:color=white:t=fill',
                '-frames:v', '1', '-threads', '1', str(source)], check=True)
            result = cleanup.cleanup(source, output, (90, 90, 20, 20), apply=True, image=True)
            self.assertFalse(result['audio_present'])
            self.assertEqual(result['dimensions'], [128, 128])
            self.assertTrue(Path(str(output) + '.review/0-after.png').exists())


if __name__ == '__main__':
    unittest.main()
