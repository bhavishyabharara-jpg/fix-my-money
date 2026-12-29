# Sketch preview
A rough video of a reel, made before any HeyGen credits are spent. Stick figures act out every phrase, with a free offline voice and big captions. One phrase = one beat = one drawing, timed to the real length of the words.

    pip install sherpa-onnx pycairo soundfile
    # model: github.com/k2-fsa/sherpa-onnx, release "tts-models", kokoro-multi-lang-v1_0.tar.bz2
    python render.py beats_ulip.py /path/to/kokoro-multi-lang-v1_0 out.mp4

A new reel needs only a new `beats_*.py`. Each beat is (spoken, caption, drawing function, pause after). `*word*` in a caption is highlighted.
The voice is a stand-in: judge the story, order and pace, not the sound.
