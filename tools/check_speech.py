"""Print the words spoken in audio/video files, to check a finished video.

Usage: python check_speech.py MODEL_DIR FILE[@start@seconds] ...
MODEL_DIR is the unpacked sherpa-onnx-whisper-tiny.en folder from
https://github.com/k2-fsa/sherpa-onnx/releases/tag/asr-models
Needs: pip install sherpa-onnx numpy, and ffmpeg.
"""
import subprocess
import sys

import numpy as np
import sherpa_onnx

model = sys.argv[1].rstrip("/") + "/tiny.en-"
rec = sherpa_onnx.OfflineRecognizer.from_whisper(
    encoder=model + "encoder.onnx", decoder=model + "decoder.onnx", tokens=model + "tokens.txt")
for arg in sys.argv[2:]:
    name, *cut = arg.split("@")
    trim = ["-ss", cut[0], "-t", cut[1]] if cut else []
    pcm = subprocess.run(["ffmpeg", "-v", "error", *trim, "-i", name, "-ar", "16000", "-ac", "1",
                          "-f", "f32le", "-"], capture_output=True, check=True).stdout
    stream = rec.create_stream()
    stream.accept_waveform(16000, np.frombuffer(pcm, np.float32))
    rec.decode_stream(stream)
    print(name, cut, stream.result.text)
