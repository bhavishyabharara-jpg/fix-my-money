"""Soft 'haptic' sounds for the finance reels. Each one belongs to something seen on screen.
number() a felt thump under a key number   tap() a finger tap on a phone row   tick() a check mark
slide() a card or panel arriving           page() paper for a document          close() the last line
mix(voice, [(seconds, name, gain)]) keeps every sound well under the voice; none in the first second."""
import numpy as np
SR=48000;_r=np.random.default_rng(4)
def _t(d):return np.arange(int(d*SR))/SR
def _lp(x,k):return np.convolve(x,np.ones(k)/k,'same')
def _n(x):return x/np.abs(x).max()
def number():
    t=_t(.32);b=np.sin(2*np.pi*(62*t-3.2*np.exp(-t*34)))*np.exp(-t*13)*np.minimum(1,t*260);k=_lp(_r.normal(0,1,len(t)),14)*np.exp(-t*120);h=np.sin(2*np.pi*124*t)*np.exp(-t*20)*.35
    return _n(b+h+k*.5)
def tap():t=_t(.07);return _n(np.sin(2*np.pi*(210*t-1.2*np.exp(-t*90)))*np.exp(-t*70)+_lp(_r.normal(0,1,len(t)),5)*np.exp(-t*260)*.5)
def tick():t=_t(.22);return _n((np.sin(2*np.pi*587*t)+.6*np.sin(2*np.pi*880*np.maximum(0,t-.05))*(t>.05))*np.exp(-t*20)*np.minimum(1,t*300))
def slide():t=_t(.26);x=_r.normal(0,1,len(t));x=_lp(x,16)-_lp(x,120);return _n(x)*np.sin(np.linspace(0,np.pi,len(t)))**2.4
def page():t=_t(.2);x=_r.normal(0,1,len(t));x=x-_lp(x,10);return _n(x)*(np.exp(-t*22)+.5*np.exp(-((t-.09)/.018)**2))*np.minimum(1,t*200)
def close():t=_t(.9);return _n((np.sin(2*np.pi*98*t)+.5*np.sin(2*np.pi*196*t)+.2*np.sin(2*np.pi*294*t))*np.exp(-t*5)*np.minimum(1,t*120))
G=dict(number=.34,tap=.16,tick=.11,slide=.10,page=.10,close=.24)
def mix(v,ev):
    v=v/np.abs(v).max()*.8;o=np.zeros(len(v))
    for t,n,*g in ev:
        assert t>=1,'nothing in the first second'
        s=globals()[n]()*G[n]*(g[0] if g else 1);i=int(t*SR);s=s[:max(0,len(o)-i)];o[i:i+len(s)]+=s
    x=np.tanh((v+o)*1.03);return x/np.abs(x).max()*.89
