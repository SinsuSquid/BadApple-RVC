# Bad Apple!! RVC (12s PoC)

A proof-of-concept converting a 12-second clip of **Bad Apple!!** (`00:00:28`–`00:00:40`) into **Kasane Teto (重音テト)** vocals using:

1. **Demucs (`htdemucs`)** for vocal / instrumental stem separation
2. **[`SinsuSquid/Kasane-Teto-UTAU-RVC-v2`](https://huggingface.co/SinsuSquid/Kasane-Teto-UTAU-RVC-v2)** (`KasaneTeto.pth` + `KasaneTeto.index`) via `infer-rvc-python` and **RMVPE** pitch extraction
3. **FFmpeg** for stereo remixing

---

## Samples

| MP4 (Audio) | WAV (Lossless) | Description |
| :--- | :--- | :--- |
| https://github.com/user-attachments/assets/30317ffc-ed5d-4cfd-be56-27bb896691e8 | [`01_input.wav`](samples/01_input.wav) | Original 12s *Bad Apple!!* clip (`00:00:28`–`00:00:40`, 44.1 kHz stereo) |
| https://github.com/user-attachments/assets/98415904-3de9-48eb-81f0-44b92f5dac07 | [`02_vocals_pre_rvc.wav`](samples/02_vocals_pre_rvc.wav) | Isolated vocals from Demucs (`htdemucs`, pre-RVC) |
| https://github.com/user-attachments/assets/e9010861-cadf-4db8-a45c-9705857ddc6e | [`03_no_vocals.wav`](samples/03_no_vocals.wav) | Isolated instrumental backing track (`no_vocals`) |
| https://github.com/user-attachments/assets/5727b598-ad7d-4056-8285-ff6baf355cef | [`04_teto_vocals_post_rvc.wav`](samples/04_teto_vocals_post_rvc.wav) | Converted Kasane Teto vocals (post-RVC v2, mono) |
| https://github.com/user-attachments/assets/6701c7a8-fddc-4ea2-9ad2-65651d691fa6 | [`05_final_mix.wav`](samples/05_final_mix.wav) | Final stereo remix (`Teto 1.25×` + `Instrumental 0.95×`) |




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
