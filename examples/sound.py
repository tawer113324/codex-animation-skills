"""Synthesize a stereo music and sound-effects track for a gallery clip.

Usage: python sound.py ps2 duck.wav 4.4
Requires NumPy and SciPy. All timing cues are in seconds.
"""

import argparse
from pathlib import Path

import numpy as np
from scipy import signal
from scipy.io.wavfile import write

RATE = 48_000
TAU = np.pi * 2
STYLES = (
    "ps2", "sims", "low-poly", "map-route", "stick-figure", "zach-d-films",
    "graph", "dan-koe", "vox", "anthropic", "breakdown",
)


def seconds(duration):
    return np.arange(round(RATE * duration)) / RATE


def phase(hz):
    """Integrate instantaneous frequency, keeping pitch sweeps continuous."""
    return np.cumsum(hz) * (TAU / RATE)


def score(style, duration):
    rng = np.random.default_rng(451 + STYLES.index(style))
    mix = np.zeros((round(RATE * duration), 2))
    room = .115

    def sound(start, wave, gain, pan=0, attack=.005, release=.033):
        offset = round(start * RATE)
        n = min(len(wave), len(mix) - offset)
        if n <= 0:
            return
        env = np.minimum(1, np.arange(n) / (attack * RATE))
        env *= np.minimum(1, np.arange(n)[::-1] / (release * RATE))
        x = wave[:n] * env * gain
        p = np.broadcast_to(pan, len(wave))[:n]
        mix[offset:offset + n, 0] += x * np.sqrt(1 - p)
        mix[offset:offset + n, 1] += x * np.sqrt(1 + p)

    def air(start, length, low, high, gain, pan=0, decay=0, pulse=1):
        t = seconds(length)
        band = signal.butter(3, [low, high], btype="bandpass", fs=RATE, output="sos")
        x = signal.sosfilt(band, rng.normal(size=t.size))
        x /= max(.0001, x.std())
        env = np.exp(-decay * t / length) if decay else np.sin(np.pi * t / length)**1.6
        sound(start, x * env * pulse, gain, pan, .002 if decay else .025, .02)

    def ping(start, midi, length, gain=.1, pan=0, voice="keys"):
        t = seconds(length)
        angle = TAU * 440 * 2**((midi - 69) / 12) * t
        attack, decay = .006, 4.5
        if voice == "haze":
            attack, decay = .155, 1.4
            x = np.sin(angle + .08 * np.sin(27 * t))
            x += .44 * np.sin(1.004 * angle) + .13 * np.sin(2.003 * angle)
        elif voice == "bass":
            attack, decay = .009, 2.7
            x = np.sin(angle + .64 * np.sin(angle) * np.exp(-8 * t))
            x += .24 * np.sin(angle * 2) + .15 * np.sin(3 * angle)
        elif voice == "bell":
            attack, decay = .009, 3.35
            x = np.sin(angle) + .23 * np.sin(2.754 * angle) * np.exp(-14 * t)
            x += .29 * np.sin(2.005 * angle) * np.exp(-8 * t)
        elif voice == "reed":
            attack, decay = .023, 1.75
            a = angle + .16 * np.sin(29 * t)
            x = np.sin(a) + .29 * np.sin(a * 3) + .12 * np.sin(a * 5)
        else:
            x = np.sin(angle + .32 * np.sin(2 * angle) * np.exp(-9 * t))
            x += .32 * np.sin(2.002 * angle) * np.exp(-6 * t)
        sound(start, x * np.exp(-decay * t / length), gain, pan, attack, min(.12, length / 4))

    def melody(start, notes, step, length, gain, voice="keys", spread=.25):
        for i, midi in enumerate(notes):
            if midi is not None:
                ping(start + i * step, midi, length, gain, spread * np.sin(i * 1.7), voice)

    def pad(start, pitches, length, gain=.053):
        melody(start, pitches, .034, length, gain, "haze", .52)

    def drum(start, gain=.21, pitch=51, length=.34):
        t = seconds(length)
        a = phase(pitch + 98 * np.exp(-t * 35))
        sound(start, np.sin(a) * np.exp(-6 * t / length), gain, 0, .002)
        air(start, .079, 310, 950, gain * .19, decay=6)

    def snap(start, gain, pan=0):
        air(start, .16, 850, 4300, gain, pan, 6)
        air(start + .014, .12, 340, 1650, gain * .7, pan, 6)

    def hat(start, gain, pan=0):
        air(start, .105, 3850, 7700, gain, pan, 6)

    if style == "ps2":
        # Racing game: a wobbly engine, kick ramp and squeak on touchdown.
        t = seconds(duration)
        rpm = np.interp(t, [0, 1.09, 1.35, 2.43, 2.54, 4.4], [66, 112, 80, 68, 109, 132])
        a = phase(rpm + 2.3 * np.sin(38 * t))
        sound(0, np.sin(a) + .43 * np.sin(2 * a) + .23 * np.sin(4 * a), .044)
        for i in range(8):
            drum(.02 + i * .55)
            hat(.295 + i * .55, .045, .34)
            if i % 2:
                snap(.021 + i * .55, .073, -.17)
        melody(.09, [38, 38, 50, 45, 41, 41, 53, 48, 36, 36, 48, 43, 33, 40, 45, 49],
               .275, .25, .143, "bass")
        melody(.03, [62, 65, 69, 74, None, 69, 65, 69], .275, .27, .075, "reed")
        air(.86, .61, 190, 1850, .072, np.linspace(-.7, .7, len(seconds(.61))))
        air(1.38, 1.2, 340, 1650, .049, np.cos(seconds(1.2) * 5.2) * .8)
        drum(2.46, .32, 63, .49)
        air(2.46, .34, 123, 710, .085, decay=5)
        for at, pitch in [(2.52, 440), (3.47, 530), (3.77, 470)]:
            t = seconds(.25)
            a = phase(pitch * (.8 + .34 * np.sin(16 * t)))
            sound(at, np.sin(a + .51 * np.sin(2 * a)) * np.sin(t * np.pi / .25), .083)
        melody(3.49, [69, 74, 77, 81], .086, .56, .075, "bell")

    elif style == "sims":
        # Disco at 120 BPM. Turn the record off as the energy meter empties.
        for i in range(7):
            beat = i * .5 + .01
            drum(beat, .23)
            hat(beat + .25, .046, .4)
            if i % 2:
                snap(beat, .095, -.18)
            if i > 0:
                melody(beat + .225, [60, 64, 67, 71] if i < 4 else [62, 65, 69, 72],
                       .009, .23, .066, "keys", .46)
        melody(.016, [36, 48, 43, 46, 36, 40, 43, 48, 38, 50, 45, 53, 41, 45],
               .25, .28, .166, "bass")
        melody(.49, [76, 79, None, 84, 83, 79, 76, None, 77, 81, 84, 81],
               .25, .36, .085, "bell")
        t = seconds(.55)
        a = phase(92 + 280 * np.exp(-t * 5.2))
        sound(3.34, np.sin(a) + .14 * np.sin(a * 3), .098, .08, .015, .18)
        melody(3.72, [72, 67, 60], .136, .54, .073, "bell")
        air(3.63, .78, 260, 810, .031)

    elif style == "low-poly":
        # A propeller engine shifts down in pitch as it passes the stone arch.
        t = seconds(duration)
        a = phase(66 + 20 * np.tanh((2.61 - t) * 5) + 2.5 * np.sin(6 * t))
        pan = .53 * np.tanh((t - 2.61) * 3)
        engine = np.sin(a) + .31 * np.sin(3 * a) + .23 * np.sin(4 * a)
        sound(0, engine * (.83 + .17 * np.cos(46 * t)), .066, pan)
        air(0, duration, 150, 1280, .037, pan, pulse=.78 + .22 * np.sin(39 * t))
        air(2.06, 1.08, 170, 1920, .087, np.linspace(-.8, .8, len(seconds(1.08))))
        pad(0, [43, 50, 59, 62], 2.24)
        pad(1.42, [45, 52, 60], 1.34)
        pad(2.63, [38, 50, 57, 66], 2.24, .061)
        melody(.19, [67, 71, 74, 71, 69, 72, 76, 81], .31, .49, .089, "reed")
        melody(2.68, [78, 74, 69, 66, 69, 74, 81], .26, .76, .12, "keys")
        drum(2.61, .21, 54, .58)

    elif style == "map-route":
        # Sonar blips, a sequenced bass pattern and a two-tone arrival signal.
        pad(0, [42, 49, 57, 64], 2.36)
        pad(1.7, [38, 45, 54, 61], 1.84)
        melody(.07, [54, 61, 64, 69, 61, 57, 61, 68, 50, 57, 61, 66, 57, 61, 64, 69],
               .205, .35, .102, "keys", .45)
        for i in range(8):
            drum(.048 + i * .41, .128)
            hat(.253 + i * .41, .031, -.35)
            ping(.065 + i * .41, 30 if i < 4 else 38, .41, .091, .04, "bass")
        air(2.96, .81, 310, 1600, .037, .28)
        pad(3.29, [42, 49, 57, 61], 1.46, .071)
        melody(3.36, [73, 81], .165, 1.18, .109, "bell")

    elif style == "stick-figure":
        # Staccato kitchen music, sizzling pan and a pitch arc for the pancake.
        air(0, 1.38, 2100, 5400, .023, -.38)
        for i in range(29):
            air(rng.uniform(.09, 1.22), .04, 1300, 4500, .021, rng.uniform(-.6, -.2), 5)
        melody(.018, [48, 55, 60, 64, 67, 72], .215, .315, .135, "keys")
        melody(.02, [60, None, 64, 67, None, 76], .215, .22, .081, "reed")
        air(1.08, .47, 180, 2180, .071, -.18)
        ping(1.31, 84, .39, .061, -.14, "bell")
        t = seconds(1.8)
        a = phase(348 + 663 * np.sin(np.pi * t / 1.8) + 7 * np.sin(37 * t))
        sound(1.3, np.sin(a) * (.58 + .36 * np.cos(t * 3.49)), .072,
              np.linspace(-.43, .37, len(t)), .037, .062)
        pad(1.41, [41, 53, 60, 69], 1.73)
        drum(3.1, .32, 83, .31)
        air(3.1, .29, 180, 1260, .16, .1, 6)
        melody(3.155, [60, 55, 51, 48], .097, .32, .102, "reed")
        melody(3.81, [43, 55, 60, None, 48], .199, .44, .145, "bass")
        melody(3.81, [67, 71, 72, None, 60], .199, .42, .105, "bell")

    elif style == "zach-d-films":
        # Glove impacts and brittle glass ringing in the tail.
        room = .074
        for i in range(8):
            at = i * .4 + .045
            drum(at, .162, 46)
            ping(at + .17, [38, 38, 41, 36][i % 4], .305, .139, -.11, "bass")
            hat(at + .211, .031, .3)
        pad(0, [38, 45, 53], 1.72)
        pad(1.62, [36, 43, 51, 62], 1.65)
        for at, strength, side in [(.85, .86, -.34), (3.25, 1, .15)]:
            air(at - .35, .42, 195, 2200, .091 * strength, side)
            drum(at, .38 * strength, 47, .61)
            air(at, .33, 92, 580, .21 * strength, decay=7)
            snap(at, .11 * strength)
        air(2.29, 1.25, 150, 1270, .034)
        air(3.25, .64, 1100, 5400, .093, decay=6)
        for i in range(31):
            at = 3.25 + 1.38 * rng.random()**2
            p = rng.uniform(-.75, .75)
            ping(at, rng.uniform(79, 99), rng.uniform(.14, .48), .023, p, "bell")
            air(at, .09, 1800, 5800, .017, p, 6)
        pad(3.27, [38, 45, 50, 65], 1.98, .055)

    elif style == "graph":
        # One note for each elevation sample, including the three descents.
        pad(0, [43, 50, 59], 2.2)
        pad(1.73, [48, 55, 64], 1.7)
        air(0, duration, 145, 1100, .016, -.24)
        notes = [55, 59, 57, 62, 67, 64, 69, 72, 71, 74, 76, 79]
        for i, note in enumerate(notes):
            at = .154 + i * (3.36 - .154) / 11
            ping(at, note, .65, .124, -.45 + i * .081, "keys")
            air(at, .083, 710, 2130, .04, .1, 6)
        drum(3.36, .16, 73)
        melody(3.36, [55, 62, 71, 79, 86], .047, .75, .088, "bell")

    elif style == "dan-koe":
        # A branching figure opens out from the centre into the stereo field.
        room = .195
        ping(.04, 55, 1.16, .1, 0, "bell")
        pad(.22, [43, 50, 58, 65], 2.71, .049)
        for i, pitch in enumerate([62, 65, 67, 70, 72, 74, 77, 79, 82, 86]):
            at = .35 + i * .224
            for sign in (-1, 1):
                ping(at + .03 * sign, pitch + .052 * sign, .69, .046, .074 * i * sign, "bell")
        pad(2.43, [48, 55, 62, 67], 1.9, .06)
        for i in range(4):
            at = 2.49 + i * .34
            air(at, .37, 380, 2100, .042, (-1)**i * .53)
            air(at + .055, .21, 1350, 3450, .014)
        ping(2.73, 79, 1.45, .061, -.07, "bell")

    elif style == "vox":
        # Folding paper, the eruption and a sporadic shower of small stones.
        for i in range(13):
            air(.51 + i * .066, .115, 770, 3600, .045, .42 * np.cos(i), 4)
        melody(.03, [38, 45, 48, 53, 57, 60, 65], .21, .53, .125, "bass")
        air(.46, 1.8, 63, 247, .046)
        drum(1.45, .36, 49, .85)
        air(1.45, 2.9, 53, 162, .178, decay=3.6)
        air(1.45, 1.31, 146, 815, .121, decay=5)
        air(1.41, 1.09, 840, 2830, .031, -.15)
        pad(1.49, [38, 50, 53, 57, 64], 3.31, .062)
        for i in range(54):
            at = rng.uniform(1.59, 4.32)
            p = rng.uniform(-.73, .73)
            air(at, rng.uniform(.04, .18), 310, 1920, .039, p, 5)
            if i % 3 == 0:
                ping(at, rng.choice([45, 50, 53, 57, 62]), .15, .057, p)
        melody(2.18, [53, 57, 60, 57, 53, 50], .339, .8, .082, "keys")

    elif style == "anthropic":
        # Passing seasons: bicycle freewheel, soft wind, changing harmony.
        room = .18
        for i, chord in enumerate([[41, 53, 60, 69], [43, 55, 62, 71],
                                   [45, 52, 60, 72], [48, 55, 64, 74]]):
            pad(i * 1.015, chord, 1.93, .052)
            air(.94 * i, 1.64, 90 + i * 36, 960, .017, (-1)**i * .52)
        for at in np.arange(.04, duration, .097):
            air(at, .052, 1030, 3120, .02 * (1 + .31 * np.sin(8 * at)), -.28, 5)
        melody(.21, [72, 79, 77, 74, 71, 74, 72, 76, 79, 84, 79, 76],
               .329, .93, .055, "keys", .55)
        for at in [.37, .49, 3.31, 3.44]:
            ping(at, 88, .7, .04, .27, "bell")
            ping(at, 95, .53, .021, .32, "bell")

    elif style == "breakdown":
        # Lens motors, machined clicks for each layer and a two-part shutter.
        pad(0, [40, 47, 59, 66], 2.37, .045)
        pad(2.11, [45, 52, 61, 68], 2.31, .043)
        melody(.018, [52, 59, 64, 66, 59, 64, 71, 76], .399, .54, .081, "keys")
        for at in [.32, 3.57]:
            air(at, .071, 510, 2330, .115, -.18, 5)
            air(at + .085, .15, 320, 1870, .097, .13, 6)
            ping(at + .08, 61, .091, .082, .19)
        air(.93, 1.84, 350, 1310, .019)
        for i, n in enumerate([64, 68, 71, 76, 78, 80, 83]):
            at = 1.09 + .24 * i
            pan = -.51 + i * .17
            t = seconds(.21)
            a = phase(162 + 57 * np.sin(t * np.pi / .21))
            sound(at, np.sin(a), .026, pan, .065, .082)
            ping(at + .16, n, .34, .064, pan, "bell")
            air(at + .16, .091, 960, 3480, .057, pan, 6)
        melody(3.03, [73, 80], .137, .83, .075, "bell")

    # Short stereo reflections, gentle limiting and a sample-exact final fade.
    for delay, proportion in ((.092, room), (.18, room * .59), (.267, room * .36)):
        k = round(delay * RATE)
        if k < len(mix):
            mix[k:] += mix[:-k, ::-1] * proportion
    ramp = np.arange(len(mix)) / RATE
    fade = np.minimum(1, np.minimum(ramp / .018, ramp[::-1] / .19))
    mix *= fade[:, None]
    scale = .129 / max(.0001, mix.std())
    return np.int16(30_000 * np.tanh(mix * scale))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("style", choices=STYLES)
    parser.add_argument("output", type=Path)
    parser.add_argument("duration", type=float, help="Clip duration in seconds")
    args = parser.parse_args()
    if not np.isfinite(args.duration) or args.duration <= 0 or args.duration > 60:
        parser.error("Provide a duration greater than 0 and up to 60 seconds.")
    args.output.parent.mkdir(exist_ok=True, parents=True)
    write(args.output, RATE, score(args.style, args.duration))
