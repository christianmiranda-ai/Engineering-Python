"""Differentiable Physics Proxy Surrogates (RCS, IR, Acoustic).

In a full research/production pipeline, these MLPs/PINNs are pre-trained on
high-fidelity CFD/CEM/acoustic datasets. Here they act as clean, differentiable
Fourier-feature proxies so you can verify gradients end-to-end immediately.
"""

import torch
import torch.nn as nn


class FourierFeatureMLP(nn.Module):
    def __init__(self, in_dim: int, out_dim: int, hidden_dim: int = 64, n_freqs: int = 8):
        super().__init__()
        self.B = nn.Parameter(torch.randn(in_dim, n_freqs) * 0.5, requires_grad=False)
        enc_dim = n_freqs * 2
        self.net = nn.Sequential(
            nn.Linear(enc_dim, hidden_dim),
            nn.SiLU(),
            nn.Linear(hidden_dim, hidden_dim),
            nn.SiLU(),
            nn.Linear(hidden_dim, out_dim),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        proj = 2.0 * torch.pi * x @ self.B
        enc = torch.cat([torch.sin(proj), torch.cos(proj)], dim=-1)
        return self.net(enc)


class RCSSurrogate(nn.Module):
    """Predicts Radar Cross Section proxy (dBsm) across threat azimuth angles."""
    def __init__(self, n_angles: int = 36):
        super().__init__()
        self.n_angles = n_angles
        # Inputs: 4 design params + 1 mean curvature feature
        self.mlp = FourierFeatureMLP(in_dim=5, out_dim=n_angles)

    def forward(self, params: torch.Tensor, curvature: torch.Tensor) -> torch.Tensor:
        mean_curv = curvature.mean().unsqueeze(0)
        x = torch.cat([params, mean_curv], dim=-1).unsqueeze(0)
        return self.mlp(x).squeeze(0)  # (n_angles,)


class IRSurrogate(nn.Module):
    """Predicts Infrared Radiance proxy (W/sr/m^2)."""
    def __init__(self, n_angles: int = 36):
        super().__init__()
        self.mlp = FourierFeatureMLP(in_dim=4, out_dim=n_angles)

    def forward(self, params: torch.Tensor) -> torch.Tensor:
        x = params.unsqueeze(0)
        # Softplus ensures positive radiance
        return torch.nn.functional.softplus(self.mlp(x).squeeze(0))


class AcousticSurrogate(nn.Module):
    """Predicts Acoustic Sound Pressure Level proxy (dB)."""
    def __init__(self, n_angles: int = 36):
        super().__init__()
        self.mlp = FourierFeatureMLP(in_dim=4, out_dim=n_angles)

    def forward(self, params: torch.Tensor) -> torch.Tensor:
        x = params.unsqueeze(0)
        return torch.nn.functional.softplus(self.mlp(x).squeeze(0))
