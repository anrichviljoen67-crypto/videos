#!/bin/bash
# Gets a fresh machine ready: voice tools, voice models, drawing library. Safe to run again.
# HUSH_HOME = where the big files live (outside the project).
set -e
H=${HUSH_HOME:-$HOME/hush-tools}; P=$(cd "$(dirname "$0")/.." && pwd); mkdir -p $H/models/asr
command -v ffmpeg >/dev/null || (apt-get update -qq && apt-get install -y -qq ffmpeg)
R=https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0; A=sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8
get(){ [ -s "$2" ] || { for i in 1 2 3 4 5 6; do curl -fsSL -C - -o "$2.part" "$1" && mv "$2.part" "$2" && return 0; sleep 2; done; return 1; }; }   # carries on where a cut download stopped
( [ -x $H/venv/bin/python ] || python3 -m venv $H/venv; $H/venv/bin/pip install -q kokoro-onnx==0.7.0 sherpa-onnx==2.0.4 soundfile scipy numpy pyloudnorm ) & a=$!
get $R/kokoro-v1.0.onnx $H/models/kokoro-v1.0.onnx & b=$!
get $R/voices-v1.0.bin $H/models/voices-v1.0.bin & c=$!
( [ -s $H/models/asr/$A/tokens.txt ] || { get https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/$A.tar.bz2 $H/asr.tar.bz2 && tar xjf $H/asr.tar.bz2 -C $H/models/asr && rm $H/asr.tar.bz2; } ) & d=$!
( cd $P && [ -d node_modules/@napi-rs/canvas ] || npm ci --silent ) & e=$!
for x in $a $b $c $d $e; do wait $x; done
echo "READY  export HUSH_MODELS=$H/models ; python: $H/venv/bin/python"
