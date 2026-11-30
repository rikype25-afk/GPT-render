#!/usr/bin/env python3
"""Post-render audio mixer for RIKYPEE: voiceover, ducked BGM and timed SFX."""
import argparse, json, shutil, subprocess, tempfile
from pathlib import Path

def run(cmd):
    p = subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode:
        raise RuntimeError(p.stderr[-5000:] or f"Command failed: {cmd}")
    return p.stdout.strip()

def duration_of(path):
    return float(run(["ffprobe","-v","error","-show_entries","format=duration","-of","default=noprint_wrappers=1:nokey=1",str(path)]))

def make_graph(video,cfg,root):
    duration=duration_of(video); inputs=["-i",str(video)]; filters=[]; tracks=[]; idx=1
    vc=cfg.get("voiceover",{}); vf=vc.get("file")
    if vc.get("required",True) and not vf: raise ValueError("Required voiceover.file is not configured.")
    mc=cfg.get("background_music",{}); mf=mc.get("file")
    music_enabled=bool(mc.get("enabled",bool(mf)) and mf)
    ducking=bool(vf and music_enabled and mc.get("ducking",True))
    if vf:
        p=(root/vf).resolve()
        if not p.is_file(): raise FileNotFoundError(f"Voiceover missing: {p}")
        inputs += ["-i",str(p)]
        voice_filter=f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,volume={float(vc.get('volume',1.0))},apad,atrim=duration={duration:.3f}"
        filters.append(voice_filter+(",asplit=2[voice][voice_sc]" if ducking else "[voice]"))
        tracks.append("[voice]"); idx+=1
    if music_enabled:
        p=(root/mf).resolve()
        if not p.is_file(): raise FileNotFoundError(f"Music missing: {p}")
        if mc.get("loop",True): inputs += ["-stream_loop","-1","-i",str(p)]
        else: inputs += ["-i",str(p)]
        fi=max(0.0,float(mc.get("fade_in_seconds",1))); fo=max(0.0,float(mc.get("fade_out_seconds",2))); fs=max(0.0,duration-fo)
        filters.append(f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,volume={float(mc.get('volume',0.22))},atrim=duration={duration:.3f},asetpts=PTS-STARTPTS,afade=t=in:st=0:d={fi},afade=t=out:st={fs:.3f}:d={fo}[music_raw]")
        if ducking: filters.append("[music_raw][voice_sc]sidechaincompress=threshold=0.035:ratio=8:attack=20:release=380[music]")
        else: filters.append("[music_raw]anull[music]")
        tracks.append("[music]"); idx+=1
    for n,item in enumerate(cfg.get("sound_effects",[])):
        if not item.get("enabled",True): continue
        filename=item.get("file")
        if not filename: raise ValueError(f"Sound effect {n} has no file.")
        p=(root/filename).resolve()
        if not p.is_file(): raise FileNotFoundError(f"Sound effect missing: {p}")
        delay=max(0,round(float(item.get("start_seconds",0))*1000))
        inputs += ["-i",str(p)]
        filters.append(f"[{idx}:a]aresample=48000,aformat=channel_layouts=stereo,volume={float(item.get('volume',0.7))},adelay={delay}|{delay},apad,atrim=duration={duration:.3f}[sfx{n}]")
        tracks.append(f"[sfx{n}]"); idx+=1
    if not tracks: raise ValueError("No audio tracks configured.")
    filters.append(f"{''.join(tracks)}amix=inputs={len(tracks)}:duration=longest:dropout_transition=2,alimiter=limit=0.95,loudnorm=I=-16:TP=-1.5:LRA=11[mix]")
    return inputs,";".join(filters),duration

def mix(video,config,output):
    root=Path.cwd(); cp=Path(config)
    if not cp.is_absolute(): cp=root/cp
    cfg=json.loads(cp.read_text(encoding="utf-8"))
    inputs,graph,dur=make_graph(Path(video).resolve(),cfg,root)
    out=Path(output).resolve(); out.parent.mkdir(parents=True,exist_ok=True)
    run(["ffmpeg","-y",*inputs,"-filter_complex",graph,"-map","0:v:0","-map","[mix]","-c:v","copy","-c:a","aac","-b:a","192k","-ar","48000","-t",f"{dur:.3f}","-movflags","+faststart",str(out)])
    print(f"Mixed MP4: {out} ({dur:.2f}s, AAC 48 kHz)")

def self_test(duration_seconds=4, width=180, height=320, fps=30):
    if not shutil.which("ffmpeg") or not shutil.which("ffprobe"): raise RuntimeError("ffmpeg and ffprobe are required.")
    duration_seconds=float(duration_seconds); width=int(width); height=int(height); fps=int(fps)
    if duration_seconds <= 0 or width <= 0 or height <= 0 or fps <= 0: raise ValueError("Duration, dimensions and FPS must be positive.")
    with tempfile.TemporaryDirectory() as td:
        d=Path(td); video,voice,music,sfx,out=[d/x for x in ("picture.mp4","voice.wav","music.wav","sfx.wav","mixed.mp4")]
        run(["ffmpeg","-y","-f","lavfi","-i",f"color=c=black:s={width}x{height}:r={fps}:d={duration_seconds}","-an","-c:v","libx264","-preset","ultrafast","-crf","35","-pix_fmt","yuv420p",str(video)])
        for target,freq,secs in ((voice,440,duration_seconds),(music,110,duration_seconds),(sfx,880,0.3)):
            run(["ffmpeg","-y","-f","lavfi","-i",f"sine=frequency={freq}:duration={secs}","-ar","48000",str(target)])
        cfg={"voiceover":{"file":str(voice),"required":True},"background_music":{"file":str(music),"enabled":True,"ducking":True},"sound_effects":[{"file":str(sfx),"start_seconds":min(1.2,max(0,duration_seconds-0.3))}]}
        ins,graph,dur=make_graph(video,cfg,d)
        run(["ffmpeg","-y",*ins,"-filter_complex",graph,"-map","0:v:0","-map","[mix]","-c:v","copy","-c:a","aac","-ar","48000","-t",f"{dur:.3f}",str(out)])
        probe=json.loads(run(["ffprobe","-v","error","-show_entries","format=duration:stream=codec_type,codec_name,sample_rate,width,height,r_frame_rate","-of","json",str(out)]))
        streams=probe.get("streams",[]); v=next((x for x in streams if x.get("codec_type")=="video"),{}); a=next((x for x in streams if x.get("codec_type")=="audio"),{})
        actual=float(probe.get("format",{}).get("duration",0))
        if abs(actual-duration_seconds)>0.5: raise RuntimeError(f"Unexpected output duration: {actual}s (expected {duration_seconds}s)")
        if v.get("width")!=width or v.get("height")!=height or v.get("r_frame_rate")!=f"{fps}/1": raise RuntimeError(f"Unexpected video properties: {v}")
        if a.get("codec_name")!="aac" or a.get("sample_rate")!="48000": raise RuntimeError(f"Unexpected audio properties: {a}")
    print(f"PASS: {duration_seconds:.2f}s {width}x{height}@{fps}fps + voiceover + ducked BGM + timed SFX -> AAC 48 kHz MP4")

if __name__=="__main__":
    ap=argparse.ArgumentParser(); ap.add_argument("--video"); ap.add_argument("--config"); ap.add_argument("--output"); ap.add_argument("--self-test",action="store_true"); ap.add_argument("--duration-seconds",type=float,default=4); ap.add_argument("--width",type=int,default=180); ap.add_argument("--height",type=int,default=320); ap.add_argument("--fps",type=int,default=30); a=ap.parse_args()
    if a.self_test: self_test(a.duration_seconds,a.width,a.height,a.fps)
    elif a.video and a.config and a.output: mix(a.video,a.config,a.output)
    else: ap.error("Use --self-test or provide --video, --config and --output.")
