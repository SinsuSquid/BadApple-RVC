# Bad Apple!! RVC (12s PoC)

A proof-of-concept converting a 12-second clip of **Bad Apple!!** (`00:00:28`–`00:00:40`) into **Kasane Teto (重音テト)** vocals using:

1. **Demucs (`htdemucs`)** for vocal / instrumental stem separation
2. **[`SinsuSquid/Kasane-Teto-UTAU-RVC-v2`](https://huggingface.co/SinsuSquid/Kasane-Teto-UTAU-RVC-v2)** (`KasaneTeto.pth` + `KasaneTeto.index`) via `infer-rvc-python` and **RMVPE** pitch extraction
3. **FFmpeg** for stereo remixing

---

## Samples

| MP4 (Waveform) | WAV (Lossless) | Description |
| :--- | :--- | :--- |
| [`01_input.mp4`](samples/01_input.mp4) | [`01_input.wav`](samples/01_input.wav) | Original 12s *Bad Apple!!* clip (`00:00:28`–`00:00:40`, 44.1 kHz stereo) |
| [`02_vocals_pre_rvc.mp4`](samples/02_vocals_pre_rvc.mp4) | [`02_vocals_pre_rvc.wav`](samples/02_vocals_pre_rvc.wav) | Isolated vocals from Demucs (`htdemucs`, pre-RVC) |
| [`03_no_vocals.mp4`](samples/03_no_vocals.mp4) | [`03_no_vocals.wav`](samples/03_no_vocals.wav) | Isolated instrumental backing track (`no_vocals`) |
| [`04_teto_vocals_post_rvc.mp4`](samples/04_teto_vocals_post_rvc.mp4) | [`04_teto_vocals_post_rvc.wav`](samples/04_teto_vocals_post_rvc.wav) | Converted Kasane Teto vocals (post-RVC v2, mono) |
| [`05_final_mix.mp4`](samples/05_final_mix.mp4) | [`05_final_mix.wav`](samples/05_final_mix.wav) | Final stereo remix (`Teto 1.25×` + `Instrumental 0.95×`) |

---

## Final RVC & Mix Settings

- **Model**: `KasaneTeto.pth` + `KasaneTeto.index`
- **Pitch algorithm**: `rmvpe` (`pitch_lvl = 0`)
- **Index influence**: `0.95`
- **Consonant breath protection**: `0.18`
- **Envelope ratio**: `0.25`
- **Respiration median filtering**: `3`
- **Output sample rate**: `44100 Hz`
- **Remix gain**: Teto `1.25×` (duplicated mono → stereo), Instrumental `0.95×`

---

## Reproduce

```bash
# 1. Environment (Python 3.12 via uv; pin torch 2.6.0 CPU for torch.jit.script compatibility)
uv venv --python 3.12 .venv
uv pip install --python .venv/bin/python "torch==2.6.0" "torchaudio==2.6.0" --index-url https://download.pytorch.org/whl/cpu
uv pip install --python .venv/bin/python demucs infer-rvc-python soundfile scipy numpy
uv pip uninstall --python .venv/bin/python torchvision  # avoids CUDA/CPU op mismatch with torch+cpu

# 2. Download Kasane Teto RVC v2 weights
hf download SinsuSquid/Kasane-Teto-UTAU-RVC-v2 KasaneTeto.pth KasaneTeto.index --local-dir model

# 3. Extract 12s clip from BadApple.mp4
ffmpeg -y -ss 28 -t 12 -i /path/to/BadApple.mp4 -vn -acodec pcm_s16le -ar 44100 -ac 2 input_clip.wav

# 4. Separate vocals & instrumental
.venv/bin/python -m demucs --two-stems=vocals -d cpu -o separated input_clip.wav

# 5. Run RVC conversion and remix
.venv/bin/python run_poc.py
```

---

## Credits

- **Kasane Teto** character & voice bank: Twindrill (ツインドリル) / Oyamano Mayo (小山乃舞世) — [kasaneteto.jp](https://kasaneteto.jp/)
- **RVC v2 Model**: [`SinsuSquid/Kasane-Teto-UTAU-RVC-v2`](https://huggingface.co/SinsuSquid/Kasane-Teto-UTAU-RVC-v2)
- **Bad Apple!!**: Alstroemeria Records / nomico / Touhou Project — [Original PV (YouTube)](https://www.youtube.com/watch?v=FtutLA63Cp8)
