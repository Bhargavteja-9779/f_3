"""Feature construction. Everything fitted on data (EC scaler, EC PCA) uses training environments only."""
import numpy as np


class GenotypePCs:
    """Principal components of the centred marker matrix (label-free; all genotypes, as in GBLUP)."""

    def __init__(self, k=100):
        self.k = k

    def fit(self, H):
        Z = H - H.mean(0)
        U, S, _ = np.linalg.svd(Z, full_matrices=False)
        k = min(self.k, len(S) - 1)
        self.scores_ = (U[:, :k] * S[:k]).astype(np.float64)
        # one common scale factor so that the mean PC variance is 1; relative (eigenvalue) variances are kept
        self.scores_ /= np.sqrt(self.scores_.var(0).mean()) + 1e-12
        self.var_ratio_ = (S[:k] ** 2) / (S ** 2).sum()
        return self


class ECScaler:
    """Standardise environmental covariates using training environments only; optional PCA for distances."""

    def fit(self, EC, train_env_idx, n_pc=5):
        E = EC[train_env_idx]
        self.mu_, self.sd_ = E.mean(0), E.std(0) + 1e-9
        Z = (E - self.mu_) / self.sd_
        _, S, Vt = np.linalg.svd(Z - Z.mean(0), full_matrices=False)
        self.zmean_ = Z.mean(0)
        self.V_ = Vt[: min(n_pc, len(S))].T
        self.pc_sd_ = (S[: self.V_.shape[1]] / np.sqrt(max(len(E) - 1, 1))) + 1e-9
        return self

    def transform(self, EC):
        return (EC - self.mu_) / self.sd_

    def pcs(self, EC):
        """Whitened EC principal components (used for environment similarity)."""
        return ((self.transform(EC) - self.zmean_) @ self.V_) / self.pc_sd_


def design(gpc, ecz, g_idx, e_idx, kind, n_inter=20):
    """Row-level design matrix.
    kind: 'main'  -> [G PCs, EC]
          'rn'    -> [G PCs, EC, G PCs[:n_inter] x EC]   (reaction-norm / G x E kernel analogue)
          'tree'  -> [G PCs[:50], EC]
    """
    G = gpc[g_idx]; E = ecz[e_idx]
    if kind == "main":
        return np.hstack([G, E])
    if kind == "tree":
        return np.hstack([G[:, :50], E])
    if kind == "rn":
        gi = G[:, :n_inter]
        inter = (gi[:, :, None] * E[:, None, :]).reshape(len(G), -1) / np.sqrt(E.shape[1])
        return np.hstack([G, E, inter])
    raise ValueError(kind)
