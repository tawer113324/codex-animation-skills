"""Write the original stereo score for one example. Requires numpy and scipy."""
import argparse
from pathlib import Path
import numpy as np
from scipy import signal
from scipy.io.wavfile import write

RATE = 48000
DURATION = dict(airmail=6.4, beacon=6.4, bloom=6, whale=5.6)


def score(name):
    rng = np.random.default_rng(1081)
    out = np.zeros((round(DURATION[name]*RATE), 2))

    def add(t0, x, gain, pan=0.):
        i = round(t0*RATE)
        n = min(len(x), len(out)-i)
        if n <= 0:
            return
        pan = np.broadcast_to(pan, len(x))[:n]
        stereo = np.sqrt(np.column_stack([1-pan, 1+pan]))
        out[i:i+n] += gain*x[:n, None]*stereo

    def axis(d):
        return np.arange(round(d*RATE))/RATE

    def key(t0, pitch, length, volume=.12, pan=0., soft=False):
        t = axis(length)
        phase = 2*np.pi*t*440*2**((pitch-69)/12)
        attack = .087 if soft else .004
        env = (1-np.exp(-t/attack))*np.exp((-1.7 if soft else -5.3)*t/length)
        env *= np.clip((length-t)/.07, 0, 1)
        ring = np.sin(phase+.24*np.sin(phase*2)*np.exp(-22*t))
        ring += .26*np.sin(phase*2.004)*np.exp(-5*t)+.17*np.sin(phase*3.01)*np.exp(-17*t)
        add(t0, ring*env, volume, pan)

    def air(start, duration, level, low, high, pan=0., decay=False):
        t = axis(duration)
        sos = signal.butter(3, (low, high), btype='bandpass', fs=RATE, output='sos')
        x = signal.sosfilt(sos, rng.normal(size=len(t)))
        env = np.sin(np.pi*t/duration)**1.6
        if decay:
            env = np.minimum(1,t/.003)*np.exp(-7*t/duration)
        add(start, x/std(x)*env, level, pan)

    def std(x):
        return max(.0001, x.std())

    def chord(start, notes, length, volume):
        for i,p in enumerate(notes):
            key(start+.031*i,p,length,volume,(i-1)*.29,True)

    if name == 'airmail':
        for i,base in enumerate([50,55,59,57,50,54,55,57]):
            at=i*.774
            key(at,base,.43,.128,-.18)
            key(at+.388,base+12,.21,.069,.27)
            for off in (0,.195,.385,.583):
                air(at+off,.08,.019,5000,11000,.26,True)
            air(at+.38,.13,.047,800,4000,-.18,True)
        for i,n in enumerate([74,78,81,76,78,74,81,85,86,81,78,76]):
            key(.086+i*.194,n,.336,.093,.37*np.sin(i))
        air(.86,.64,.071,250,1950,np.linspace(-.8,.8,round(.64*RATE)))
        for j,n in enumerate([74,76,78,81,86,90,93]):
            key(2.07+j*.083,n,.62,.086,.56-j*.17)
        air(2.94,.76,.045,290,1370,.2)
        key(3.87,43,.48,.28)
        air(3.872,.23,.087,120,680,0,True)
        for j,n in enumerate([69,74,78,81,83,81,78,86]):
            key(3.906+j*.282,n,.69,.129,.15)
        air(3.76,2.64,.025,90,980,-.15)
    elif name == 'beacon':
        for j in range(5):
            air(j*1.14,1.96,.024,105,1430,(-1)**j*.48)
        for i,n in enumerate([43,50,55,59,62,69,67,62,60,55,52,48]):
            key(.18+.334*i,n,1.1,.139,-.44+i*.067)
        for j in range(32):
            at=.1+j*.122+rng.uniform(-.025,.025)
            key(at,int(rng.choice([55,62,67,69,74])),.125,.129,.3*np.cos(j*.625))
            air(at,.09,.04,380,2300,0,True)
        chord(3.98,[43,50,59,64],2.42,.099)
        key(4.21,86,1.38,.13,.22)
        key(4.236,91,1.78,.075,-.32)
        key(4.88,79,1.31,.079,.27)
    elif name == 'bloom':
        t=axis(.94)
        add(.01,np.sin(6.283185*(986*t-364*t*t))*np.sin(t/.94*np.pi)**2,.077,.32)
        air(.09,.86,.032,240,2900,-.14)
        key(.916,50,.48,.239)
        for j,n in enumerate([62,66,69,74,76,78,81,83,86,90,93]):
            key(1.05+j*.175,n,.5+j*.037,.148,(-1)**j*.43)
        chord(2.89,[50,57,66,69],2.89,.086)
        for j,n in enumerate([81,78,83,86,90,86]):
            key(3.17+.329*j,n,1.11,.107,.47*np.sin(j))
        t=axis(2.23)
        wing=2*np.pi*176*t+2*np.sin(t*21)+1.4*np.sin(t*13)
        add(3.69,(np.sin(wing)+.47*np.sin(wing*2))*np.sin(t*np.pi/2.23)**2,.027,.69*np.cos(t*3))
        key(4.78,93,.73,.081)
    else:
        chord(0,[38,57,64,69],3.08,.068)
        for j,n in enumerate([69,74,76,81,83,86,88,81,78,74]):
            key(.244+.249*j,n,1.01,.082,-.56+j*.115)
        chord(2.671,[43,59,62,69],2.79,.084)
        for j,n in enumerate([78,81,86,93]):
            key(2.95+.133*j,n,1.84,.109,-.5+j*.31)
        air(2.79,.984,.019,610,5200,.1)
        air(.1,5.4,.011,145,780,-.22)

    for offset, level in ((.119,.136),(.28,.071)):
        k=round(offset*RATE)
        out[k:] += out[:-k,::-1]*level
    out*=np.minimum(1,np.minimum(np.arange(len(out))/(RATE*.021),np.arange(len(out))[::-1]/(RATE*.23)))[:,None]
    return np.int16(30000*np.tanh(out*.133/std(out)))


if __name__ == '__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("scene", choices=DURATION)
    ap.add_argument("output", type=Path)
    args=ap.parse_args()
    write(args.output, RATE, score(args.scene))
