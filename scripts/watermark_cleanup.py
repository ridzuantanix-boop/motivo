"""Offline, explicit-region cleanup candidate; FFmpeg interpolation, not AI restoration."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import tempfile


def run(args):
    result = subprocess.run(args, capture_output=True, text=True)
    if result.returncode:
        raise ValueError(result.stderr[-1800:] or 'Media command failed')
    return result.stdout


def probe(path):
    return json.loads(run(['ffprobe', '-v', 'error', '-show_streams', '-show_format',
                           '-of', 'json', str(path)]))


def video_stream(data):
    return next(s for s in data['streams'] if s['codec_type'] == 'video')


def region_value(value):
    try:
        box = tuple(int(n) for n in value.split(','))
    except ValueError as exc:
        raise argparse.ArgumentTypeError('Use integer x,y,width,height') from exc
    if len(box) != 4 or min(box[:2]) < 1 or min(box[2:]) < 4:
        raise argparse.ArgumentTypeError('Use x,y >= 1 and width,height >= 4')
    return box


def validate(source, output, box, stream):
    if source.resolve() == output.resolve():
        raise ValueError('Original and output must be different files')
    if output.exists():
        raise ValueError('Output already exists; choose a new path')
    x, y, w, h = box
    if x + w >= stream['width'] - 1 or y + h >= stream['height'] - 1:
        raise ValueError('Region needs a surrounding pixel border inside the image')
    if w * h > stream['width'] * stream['height'] * .1:
        raise ValueError('Region exceeds 10% of the frame; inspect coordinates')


def audio_hash(path):
    return run(['ffmpeg', '-v', 'error', '-i', str(path), '-map', '0:a',
                '-c', 'copy', '-f', 'hash', '-hash', 'sha256', '-']).strip()


def file_hash(path):
    digest = hashlib.sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda: stream.read(1024 * 1024), b''):
            digest.update(block)
    return digest.hexdigest()


def cleanup(source, output, box, apply=False, image=False):
    source, output = Path(source), Path(output)
    if not source.is_file():
        raise ValueError('Input file does not exist')
    if '://' in str(source):
        raise ValueError('Only local files are supported')
    if output.suffix.lower() != ('.png' if image else '.mp4'):
        raise ValueError('Use .png for --image, otherwise .mp4')
    before = probe(source)
    stream = video_stream(before)
    validate(source, output, box, stream)
    report_path = Path(str(output) + '.review')
    if report_path.exists():
        raise ValueError('Review directory already exists; choose a new output path')
    x, y, w, h = box
    method = f'delogo=x={x}:y={y}:w={w}:h={h}'
    plan = {'source': str(source.resolve()), 'output': str(output.resolve()),
            'region': list(box), 'method': 'FFmpeg delogo spatial interpolation',
            'status': 'dry-run', 'limitations': 'May soften texture; no automatic watermark detection or quality approval.'}
    if not apply:
        return plan
    output.parent.mkdir(parents=True, exist_ok=True)
    # Temporary output is validated before being copied to an exclusive new file.
    with tempfile.TemporaryDirectory(prefix='motivo-cleanup-', dir=output.parent) as temp:
        candidate = Path(temp) / output.name
        command = ['ffmpeg', '-v', 'error', '-nostdin', '-n', '-threads', '2',
                   '-i', str(source), '-map', '0:v:0', '-vf', method, '-filter_threads', '1']
        if image:
            command += ['-frames:v', '1', '-c:v', 'png', '-threads', '1']
        else:
            command += ['-map', '0:a?', '-c:v', 'libx264', '-preset', 'fast',
                        '-crf', '18', '-threads', '2', '-pix_fmt', 'yuv420p',
                        '-fps_mode', 'passthrough', '-c:a', 'copy', '-movflags', '+faststart']
        run(command + [str(candidate)])
        after = probe(candidate)
        result_stream = video_stream(after)
        for key in ('width', 'height'):
            if stream[key] != result_stream[key]:
                raise ValueError('Output dimensions changed')
        has_audio = any(s['codec_type'] == 'audio' for s in before['streams']) and not image
        duration = float(before.get('format', {}).get('duration', 0))
        if not image:
            if stream['r_frame_rate'] != result_stream['r_frame_rate']:
                raise ValueError('Output frame rate changed')
            if abs(duration - float(after['format']['duration'])) > .1:
                raise ValueError('Output duration changed by more than 0.1 seconds')
        if has_audio and audio_hash(source) != audio_hash(candidate):
            raise ValueError('Original encoded audio was not preserved')
        review_temp = Path(temp) / 'review'
        review_temp.mkdir()
        times = [0] if image else [0, duration / 2, max(0, duration - .2)]
        # Full-frame before/after samples are useful for spotting an incorrect region.
        for i, when in enumerate(times):
            for name, path in [('before', source), ('after', candidate)]:
                run(['ffmpeg', '-v', 'error', '-threads', '2', '-ss', str(when),
                     '-i', str(path), '-frames:v', '1', '-threads', '1',
                     str(review_temp / f'{i}-{name}.png')])
        plan.update(status='candidate-needs-visual-review', audio_bitstream_preserved=has_audio,
                    audio_present=has_audio, dimensions=[stream['width'], stream['height']],
                    sample_times=times, duration=duration,
                    source_sha256=file_hash(source))
        (review_temp / 'report.json').write_text(json.dumps(plan, indent=2), encoding='utf-8')
        # xb refuses overwrite, even if a file appears after validation.
        with output.open('xb') as dest, candidate.open('rb') as src:
            shutil.copyfileobj(src, dest)
        shutil.copytree(review_temp, report_path)
    return plan


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    parser.add_argument('--region', type=region_value, required=True, help='Inspected pixel x,y,width,height')
    parser.add_argument('--image', action='store_true', help='One still image, output PNG')
    parser.add_argument('--apply', action='store_true', help='Produce candidate and review frames; default is dry-run')
    args = parser.parse_args()
    try:
        result = cleanup(args.input, args.output, args.region, args.apply, args.image)
        print(json.dumps(result, indent=2))
    except (ValueError, OSError, StopIteration, KeyError) as exc:
        parser.exit(1, f'Cleanup failed: {exc}\n')


if __name__ == '__main__':
    main()
