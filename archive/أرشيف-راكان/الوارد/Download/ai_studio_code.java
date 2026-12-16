                String name = s.optString("sound");
                short[] src = soundSamples.containsKey(name) ? soundSamples.get(name) : fallbackAudio;
                short sample = ("silence".equals(name) || src == null || src.length == 0)
                  ? 0
                  : src[Math.max(0, (int) (local * rate)) % src.length];