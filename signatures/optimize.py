"""End-to-End Differentiable Stealth Optimization Loop.

Run directly from VS Code terminal:
    python optimize.py
"""

import matplotlib.pyplot as plt
import torch

from geometry import ParametricGeometry
from objectives import StealthLoss
from surrogates import AcousticSurrogate, IRSurrogate, RCSSurrogate


def main():
    torch.manual_seed(42)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    print(f"Running on device: {device}")

    # 1. Initialize modules
    geom = ParametricGeometry(n_surface_pts=128, device=device).to(device)
    rcs_net = RCSSurrogate(n_angles=36).to(device)
    ir_net = IRSurrogate(n_angles=36).to(device)
    ac_net = AcousticSurrogate(n_angles=36).to(device)
    criterion = StealthLoss(w_rcs=1.0, w_ir=0.5, w_ac=0.3, w_curv=0.05)

    # Freeze surrogate weights; we are optimizing the GEOMETRY parameters
    for net in (rcs_net, ir_net, ac_net):
        for p in net.parameters():
            p.requires_grad_(False)

    optimizer = torch.optim.AdamW(geom.parameters(), lr=0.05)
    scheduler = torch.optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=150)

    history = {"total": [], "rcs": [], "ir": [], "acoustic": []}

    # 2. Optimization loop
    steps = 150
    for step in range(1, steps + 1):
        optimizer.zero_grad()

        g_out = geom()
        params = g_out["params"]
        curv = g_out["curvature"]

        rcs_pred = rcs_net(params, curv)
        ir_pred = ir_net(params)
        ac_pred = ac_net(params)

        losses = criterion(rcs_pred, ir_pred, ac_pred, curv)
        losses["total"].backward()

        torch.nn.utils.clip_grad_norm_(geom.parameters(), max_norm=1.0)
        optimizer.step()
        scheduler.step()

        for k in history:
            history[k].append(losses[k].item())

        if step % 25 == 0 or step == 1:
            p = params.detach().cpu().numpy()
            print(
                f"Step {step:3d}/{steps} | Loss: {losses['total'].item():.4f} "
                f"| Cowl: {p[0]:.1f} deg | Taper: {p[1]:.2f} "
                f"| Sweep: {p[2]:.1f} deg | RAM: {p[3]:.2f} mm"
            )

    # 3. Plot convergence
    plt.figure(figsize=(8, 4.5))
    plt.plot(history["total"], label="Total Loss", linewidth=2)
    plt.plot(history["rcs"], label="RCS Proxy", linestyle="--")
    plt.plot(history["ir"], label="IR Proxy", linestyle="--")
    plt.plot(history["acoustic"], label="Acoustic Proxy", linestyle="--")
    plt.xlabel("Optimization Step")
    plt.ylabel("Loss Value")
    plt.title("Differentiable Multi-Signature Optimization Convergence")
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig("convergence.png", dpi=150)
    print("Saved convergence plot to convergence.png")


if __name__ == "__main__":
    main()
