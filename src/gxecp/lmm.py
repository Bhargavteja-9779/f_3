"""Multi-block linear mixed model fitted by REML in feature space (model-based baseline).

y = F b + sum_k Z_k u_k + e,  u_k ~ N(0, s2_k I),  e ~ N(0, s2_e I)
Blocks: genotype PCs (G), genotype-PC x EC interactions (GE; reaction-norm), environment indicators (ENV).
Fixed effects F: intercept + a few whitened EC principal components. Ridge on PCs with block variances == multi-kernel GBLUP with
kernels Z_k Z_k'. Variance components by REML (Woodbury identities, q x q algebra).
Prediction for an untested environment: BLUP with the new environment's random effect set to its mean (0); the
prediction error variance (PEV) comes from the inverse of Henderson's mixed-model equations, and the predictive
variance for a new plot is PEV + s2_ENV + s2_e (the SEP of a new-environment prediction).
"""
import numpy as np
from scipy.optimize import minimize
from scipy.linalg import cho_factor, cho_solve


class LMMREML:
    def __init__(self, max_iter=200):
        self.max_iter = max_iter

    def fit(self, F, Z, block_of_col, y):
        self.F, self.Z = F, Z
        self.nb = int(block_of_col.max()) + 1; self.boc = block_of_col
        n, p = F.shape
        ZtZ, ZtF, FtF = Z.T @ Z, Z.T @ F, F.T @ F
        Zty, Fty, yty = Z.T @ y, F.T @ y, float(y @ y)
        q = Z.shape[1]
        def parts(theta):
            s2e = np.exp(theta[0]); d = np.exp(theta[1:])[block_of_col]
            # C = D^{-1} + Z'Z/s2e
            C = ZtZ / s2e + np.diag(1 / d)
            cf = cho_factor(C, lower=True)
            logdetC = 2 * np.log(np.diag(cf[0])).sum()
            logdetV = n * np.log(s2e) + np.log(d).sum() + logdetC
            # V^{-1} a = a/s2e - Z C^{-1} Z' a / s2e^2
            def vinv_quad(Za, Zb, ab):   # a' V^{-1} b given Z'a, Z'b, a'b
                return ab / s2e - Za.T @ cho_solve(cf, Zb) / s2e ** 2
            FVF = vinv_quad(ZtF, ZtF, FtF); FVy = vinv_quad(ZtF, Zty, Fty); yVy = vinv_quad(Zty, Zty, yty)
            fcf = cho_factor(FVF + 1e-10 * np.eye(p), lower=True)
            b = cho_solve(fcf, FVy)
            yPy = yVy - FVy @ b
            logdetF = 2 * np.log(np.diag(fcf[0])).sum()
            return logdetV + logdetF + yPy, b, cf, s2e, d
        def obj(theta):
            try:
                return parts(theta)[0]
            except np.linalg.LinAlgError:
                return 1e20
        v0 = np.log(np.var(y) / (self.nb + 1))
        th0 = np.full(self.nb + 1, v0)
        res = minimize(obj, th0, method="L-BFGS-B", bounds=[(v0 - 15, v0 + 8)] * (self.nb + 1),
                       options={"maxiter": self.max_iter})
        self.theta_ = res.x; self.reml_converged_ = bool(res.success)
        _, b, cf, s2e, d = parts(res.x)
        self.s2e_, self.s2b_ = s2e, np.exp(res.x[1:])
        self.b_ = b
        # BLUP of u: u = C^{-1} Z'(y - F b) / s2e
        self.u_ = cho_solve(cf, Zty - ZtF @ b) / s2e
        # Henderson MME inverse for PEV of [b, u]
        M = np.block([[FtF / s2e, ZtF.T / s2e], [ZtF / s2e, ZtZ / s2e + np.diag(1 / d)]])
        self.Minv_ = np.linalg.inv(M)
        return self

    def predict(self, F_new, Z_new, return_var=False, new_env_block=None):
        mu = F_new @ self.b_ + Z_new @ self.u_
        if not return_var:
            return mu
        W = np.hstack([F_new, Z_new])
        pev = np.einsum("ij,jk,ik->i", W, self.Minv_, W)
        s2env = self.s2b_[new_env_block] if new_env_block is not None else 0.0
        return mu, pev + s2env + self.s2e_
