import shutil
import subprocess
from pathlib import Path

from infer_rvc_python import BaseLoader

ROOT = Path(__file__).resolve().parent
SAMPLES = ROOT / "samples"
SAMPLES.mkdir(parents=True, exist_ok=True)

input_wav = ROOT / "input_clip.wav"
vocals_wav = ROOT / "separated/htdemucs/input_clip/vocals.wav"
no_vocals_wav = ROOT / "separated/htdemucs/input_clip/no_vocals.wav"
model_pth = ROOT / "model/KasaneTeto.pth"
model_index = ROOT / "model/KasaneTeto.index"
rmvpe_pt = ROOT / "model/rmvpe.pt"

shutil.copy2(input_wav, SAMPLES / "01_input.wav")
shutil.copy2(vocals_wav, SAMPLES / "02_vocals_pre_rvc.wav")
shutil.copy2(no_vocals_wav, SAMPLES / "03_no_vocals.wav")

work_in = ROOT / "work_vocals.wav"
shutil.copy2(vocals_wav, work_in)

converter = BaseLoader(only_cpu=True, rmvpe_path=str(rmvpe_pt))
converter.apply_conf(
    tag="teto",
    file_model=str(model_pth),
    pitch_algo="rmvpe",
    pitch_lvl=0,
    file_index=str(model_index),
    index_influence=0.95,
    respiration_median_filtering=3,
    envelope_ratio=0.25,
    consonant_breath_protection=0.18,
    resample_sr=44100,
)

result = converter(
    audio_files=[str(work_in)],
    tag_list=["teto"],
    overwrite=True,
    type_output="wav",
)
post_rvc = SAMPLES / "04_teto_vocals_post_rvc.wav"
shutil.copy2(result[0], post_rvc)
work_in.unlink(missing_ok=True)

final_mix = SAMPLES / "05_final_mix.wav"
subprocess.run(
    [
        "ffmpeg", "-y", "-loglevel", "error",
        "-i", str(post_rvc),
        "-i", str(SAMPLES / "03_no_vocals.wav"),
        "-filter_complex", "[0:a]pan=stereo|c0=c0|c1=c0,volume=1.25[v];[1:a]volume=0.95[i];[v][i]amix=inputs=2:duration=longest:normalize=0",
        "-acodec", "pcm_s16le",
        "-ar", "44100",
        str(final_mix),
    ],
    check=True,
)
print("Done:", post_rvc, final_mix)
