"""Measure a finished video file before a person judges it.
Python standard library, plus ffmpeg and ffprobe when they are installed.

Usage:
    python inspect_video.py final.mp4
    python inspect_video.py final.mp4 --ratio 9:16 --length 20 --sheets sheets

It prints the shape, frame rate, length, size and codecs of the file, the
loudness and true peak of the sound, and the times of black pictures, frozen
pictures and silences. With --sheets it also saves two contact sheets, one of
the first 3 seconds and one of the whole video, so every frame named in a
finding has been looked at.

--ratio and --length are what the brief asked for. The script holds no
platform limits, because they change. Look them up on the day.

It points at places. It does not say whether they are faults.
Exit code 0 when the file was measured, 2 when it could not be.
"""
import argparse
import json
import math
import re
import shutil
import subprocess
import sys
from pathlib import Path


def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")


def stamp(t):
    m = int(t // 60)
    return f"{m}:{t - 60 * m:05.2f}"


def fraction(text):
    top, _, bottom = (text or "0/1").partition("/")
    return float(top) / float(bottom or 1) if float(bottom or 1) else 0.0


def shown_size(video):
    """Width and height as the viewer sees them, after any rotation flag."""
    w, h = video.get("width", 0), video.get("height", 0)
    turn = 0
    for side in video.get("side_data_list", []):
        turn = abs(int(side.get("rotation", 0))) or turn
    return (h, w) if turn in (90, 270) else (w, h)


def spans(log, name, length):
    """Pair up start and end lines. A span still open at the end runs to the end."""
    starts = [float(x) for x in re.findall(rf"{name}_start:\s*(-?[\d.]+)", log)]
    ends = [float(x) for x in re.findall(rf"{name}_end:\s*(-?[\d.]+)", log)]
    ends += [length] * (len(starts) - len(ends))
    return [(max(a, 0.0), b) for a, b in zip(starts, ends)]


def make_sheet(ffmpeg, video, out, step, cells, columns, seconds=None):
    rows = math.ceil(cells / columns)
    cmd = [ffmpeg, "-v", "error", "-y"]
    if seconds:
        cmd += ["-t", str(seconds)]
    cmd += ["-i", video, "-vf",
            f"fps=1/{step}:round=up:start_time=0,scale=240:-2,tile={columns}x{rows}:padding=6:color=white",
            "-frames:v", "1", str(out)]
    return run(cmd).returncode == 0 and out.exists()


def main():
    ap = argparse.ArgumentParser(description="Measure a finished video file before the pre-publish check.")
    ap.add_argument("file")
    ap.add_argument("--ratio", help="the shape the brief asked for, such as 9:16")
    ap.add_argument("--length", type=float, help="the length the brief asked for, in seconds")
    ap.add_argument("--sheets", help="folder to save the two contact sheets in")
    ap.add_argument("--silence", type=float, default=1.0, help="shortest silence to list, in seconds")
    ap.add_argument("--freeze", type=float, default=2.0, help="shortest frozen picture to list, in seconds")
    args = ap.parse_args()

    if not Path(args.file).is_file():
        print(f"Cannot find {args.file}.")
        return 2
    ffmpeg, ffprobe = shutil.which("ffmpeg"), shutil.which("ffprobe")
    if not ffmpeg or not ffprobe:
        print("ffmpeg and ffprobe are not installed, so nothing was measured.")
        print("Mark the format and sound measurements not checked, or read them from the editing tool.")
        return 2

    probe = run([ffprobe, "-v", "error", "-show_format", "-show_streams", "-of", "json", args.file])
    try:
        info = json.loads(probe.stdout or "{}")
    except ValueError:
        info = {}
    video = next((s for s in info.get("streams", []) if s.get("codec_type") == "video"), None)
    audio = next((s for s in info.get("streams", []) if s.get("codec_type") == "audio"), None)
    if not video:
        print(f"No picture found in {args.file}. {probe.stderr.strip()[:200]}")
        return 2

    length = float(info["format"].get("duration", 0))
    w, h = shown_size(video)
    rate = fraction(video.get("avg_frame_rate"))
    notes = {}
    if args.ratio:
        a, b = (float(x) for x in args.ratio.split(":"))
        notes["Shape"] = "as asked" if abs(w / h - a / b) < 0.01 else f"asked for {args.ratio}"
    if args.length:
        gap = length - args.length
        notes["Length"] = "as asked" if abs(gap) <= 0.5 else f"{gap:+.1f} s against the {args.length:g} s asked for"
    if audio:
        sound_gap = float(audio.get("duration", length) or length) - float(video.get("duration", length) or length)
        if abs(sound_gap) > 0.2:
            notes["Sound"] = f"sound track is {abs(sound_gap):.2f} s {'longer' if sound_gap > 0 else 'shorter'} than the picture"

    log_cmd = [ffmpeg, "-hide_banner", "-nostats", "-i", args.file, "-map", "0:v:0", "-vf",
               f"blackdetect=d=0.03:pix_th=0.10,freezedetect=n=-60dB:d={args.freeze}"]
    if audio:
        log_cmd += ["-map", "0:a:0", "-af", f"silencedetect=n=-45dB:d={args.silence},ebur128=peak=true"]
    log = run(log_cmd + ["-f", "null", "-"]).stderr

    print("| Measure | Value | Against the brief |")
    print("|---|---|---|")
    rows = [
        ("Shape", f"{w}x{h}, ratio {w / h:.3f}"),
        ("Length", f"{length:.2f} s"),
        ("Frame rate", f"{rate:.2f} a second"),
        ("File size", f"{int(info['format'].get('size', 0)) / 1_000_000:.1f} MB"),
        ("Picture codec", f"{video.get('codec_name')} {video.get('pix_fmt', '')}".strip()),
        ("Sound", f"{audio.get('codec_name')}, {audio.get('channels')} channel(s), {audio.get('sample_rate')} Hz"
         if audio else "no sound track"),
    ]
    if audio:
        summary = log[log.rfind("Summary:"):]
        loud = re.search(r"I:\s+(-?[\d.]+|-inf) LUFS", summary)
        peak = re.search(r"Peak:\s+(-?[\d.]+|-inf) dBFS", summary)
        rows.append(("Loudness", f"{loud.group(1)} LUFS integrated" if loud else "not measured"))
        rows.append(("True peak", f"{peak.group(1)} dBTP" if peak else "not measured"))
    for name, value in rows:
        print(f"| {name} | {value} | {notes.get(name, '')} |")

    found = [(a, b, "black picture") for a, b in spans(log, "black", length)]
    found += [(a, b, "frozen picture") for a, b in spans(log, "freeze", length)]
    found += [(a, b, "silence") for a, b in spans(log, "silence", length)] if audio else []
    print()
    print("| From | To | Seconds | Look at |")
    print("|---|---|---|---|")
    for a, b, kind in sorted(found):
        print(f"| {stamp(a)} | {stamp(b)} | {b - a:.2f} | {kind} |")
    if not found:
        print("| none | none | none | no black picture, frozen picture or silence found |")

    if args.sheets:
        folder = Path(args.sheets)
        folder.mkdir(parents=True, exist_ok=True)
        step = max(1, math.ceil(length / 30))
        cells = max(1, math.ceil(length / step))
        print()
        if make_sheet(ffmpeg, args.file, folder / "opening.png", 0.25, 12, 4, seconds=3):
            print(f"Saved {(folder / 'opening.png').as_posix()}. The first 3 seconds, one frame every 0.25 s, left to right.")
        if make_sheet(ffmpeg, args.file, folder / "whole.png", step, cells, 5):
            print(f"Saved {(folder / 'whole.png').as_posix()}. The whole video, one frame every {step} s, left to right, 5 a row.")
        print("Open both sheets and look at them. A sheet that was not opened is not a check.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
