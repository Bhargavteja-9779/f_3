# Reviewer check: environment-level tolerance interval (E-TOL-CV-like, LOEO residuals) around a
# NULL predictor = grand mean of training yields (no genotype, no EC). alpha = delta = 0.10.
import numpy as np, math, sys
alpha = delta = 0.1
def isc(yv, lo, hi): return np.mean((hi-lo) + 2/alpha*(lo-yv)*(yv<lo) + 2/alpha*(yv-hi)*(yv>hi))
def run(name, train_mask_fn, test_envs, y, e):
    covs, ws, iss = [], [], []
    for t in test_envs:
        trm = train_mask_fn(t); Ts = []
        for j in np.unique(e[trm]):
            m = y[trm & (e != j)].mean(); s = np.sort(np.abs(y[e == j] - m)); Ts.append(s[math.ceil(0.9*len(s)) - 1])
        Ts = np.sort(Ts); k = math.ceil((1-delta)*(len(Ts)+1)); thr = Ts[k-1] if k <= len(Ts) else np.inf
        mu = y[trm].mean(); yt = y[e == t]
        covs.append(np.mean(np.abs(yt-mu) <= thr)); ws.append(2*thr); iss.append(isc(yt, mu-thr, mu+thr))
    covs = np.array(covs)
    print(name, len(covs), 'width %.1f cov %.3f rate %.3f IS %.1f' % (np.mean(ws), covs.mean(), np.mean(covs >= 0.9-1e-12), np.mean(iss)))
root = sys.argv[1]
d = np.load(root + '/data/processed/g2f.npz', allow_pickle=True); y = d['y'].astype(float); e = d['e_idx']
yr = np.array(d['env_year']).astype(int)[e]
run('G2F 2017 null', lambda t: yr < 2017, np.unique(e[yr == 2017]), y, e)
s = np.load(root + '/data/processed/soynam.npz', allow_pickle=True); y = s['y'].astype(float); e = s['e_idx']
run('SoyNAM LOEO null', lambda t: e != t, np.unique(e), y, e)
