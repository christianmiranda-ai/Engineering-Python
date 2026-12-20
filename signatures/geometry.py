"""Parametric Geometry Engine for Differentiable Multi-Signature Optimization.

Maps a learnable design vector theta (unconstrained) via smooth sigmoid bounds
into physical parameters: inlet cowl angle, nozzle taper, leading-edge sweep,
and RAM coating thickness. Outputs differentiable surface points, normals,
and curvature proxies.
"""

import torch
import torch.nn as nn


class ParametricGeometry(nn.Module):
    def __init__(self, n_surface_pts: int = 128, device: str = "cpu"):
        super().__init__()
        self.n_surface_pts = n_surface_pts

        # Unconstrained learnable parameters (mapped to physical ranges via sigmoid)
        # [inlet_cowl_deg, nozzle_taper_ratio, le_sweep_deg, ram_thickness_mm]
        self.raw_theta = nn.Parameter(torch.zeros(4, dtype=torch.float32, device=device))

        # Physical box constraints
        self.register_buffer("low", torch.tensor([10.0, 0.2, 25.0, 0.5], dtype=torch.float32))
        self.register_buffer("high", torch.tensor([45.0, 0.9, 65.0, 8.0], dtype=torch.float32))

        # Fixed parametric base grid u, v in [0, 1]
        u = torch.linspace(0.0, 1.0, n_surface_pts, dtype=torch.float32)
        self.register_buffer("u", u)

    def get_physical_params(self) -> torch.Tensor:
        """Return bounded physical design parameters."""
        return self.low + (self.high - self.low) * torch.sigmoid(self.raw_theta)

    def forward(self):
        params = self.get_physical_params()
        cowl_deg, nozzle_taper, sweep_deg, ram_mm = params[0], params[1], params[2], params[3]

        sweep_rad = torch.deg2rad(sweep_deg)
        cowl_rad = torch.deg2rad(cowl_deg)

        # Differentiable 2D airfoil/planform-like surface curve proxy
        x = self.u * 10.0
        y = torch.tan(sweep_rad) * self.u * 0.4 + 0.15 * torch.sin(cowl_rad) * torch.sin(torch.pi * self.u)
        z = (1.0 - nozzle_taper * self.u) * 0.5 + 0.01 * ram_mm

        pts = torch.stack([x, y, z], dim=-1)  # (N, 3)

        # Approximate tangent and normal vectors via finite differences (differentiable)
        tangents = torch.gradient(pts, dim=0)[0]
        tangents = tangents / (torch.norm(tangents, dim=-1, keepdim=True) + 1e-8)

        up = torch.tensor([0.0, 0.0, 1.0], device=pts.device, dtype=pts.dtype).expand_as(tangents)
        normals = torch.cross(tangents, up, dim=-1)
        normals = normals / (torch.norm(normals, dim=-1, keepdim=True) + 1e-8)

        # Curvature proxy (magnitude of second derivative along surface)
        curv_vec = torch.gradient(tangents, dim=0)[0]
        curvature = torch.norm(curv_vec, dim=-1, keepdim=True)

        return {
            "params": params,
            "points": pts,
            "normals": normals,
            "curvature": curvature,
        }
