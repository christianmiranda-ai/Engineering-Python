"""Multi-Objective Weighted Stealth Loss & Physical Penalties."""

import torch
import torch.nn as nn


class StealthLoss(nn.Module):
    def __init__(self, w_rcs: float = 1.0, w_ir: float = 0.5, w_ac: float = 0.3, w_curv: float = 0.05):
        super().__init__()
        self.w_rcs = w_rcs
        self.w_ir = w_ir
        self.w_ac = w_ac
        self.w_curv = w_curv

    def forward(
        self,
        rcs_pred: torch.Tensor,
        ir_pred: torch.Tensor,
        ac_pred: torch.Tensor,
        curvature: torch.Tensor,
    ) -> dict:
        # Mean signature scores across threat angles
        loss_rcs = rcs_pred.mean()
        loss_ir = ir_pred.mean()
        loss_ac = ac_pred.mean()

        # Simple geometric smoothness penalty (discourage extreme kinks)
        loss_curv = (curvature ** 2).mean()

        total = (
            self.w_rcs * loss_rcs
            + self.w_ir * loss_ir
            + self.w_ac * loss_ac
            + self.w_curv * loss_curv
        )

        return {
            "total": total,
            "rcs": loss_rcs,
            "ir": loss_ir,
            "acoustic": loss_ac,
            "curvature": loss_curv,
        }
