from __future__ import annotations

from .base import (
    Hyper3DLowPolyModel,
    Hunyuan3DV31ProModel,
    Hunyuan3DV31RapidModel,
    Hunyuan3DV36Model,
    MeshGenerationModel,
    MeshyV6PreviewModel,
    MeshyV75Model,
    RodinV25Model,
    TripoH31Model,
    TripoH35Model,
    TripoP1Model,
    TripoP2Model,
)

__all__ = [
    "TextTo3DModel",
    "MeshyV6PreviewTextTo3DModel",
    "MeshyV75TextTo3DModel",
    "Hunyuan3DV31ProTextTo3DModel",
    "Hunyuan3DV31RapidTextTo3DModel",
    "Hunyuan3DV36TextTo3DModel",
    "TripoP1TextTo3DModel",
    "TripoP2TextTo3DModel",
    "TripoH31TextTo3DModel",
    "TripoH35TextTo3DModel",
    "RodinV25TextTo3DModel",
    "Hyper3DLowPolyTextTo3DModel",
]


class TextTo3DModel(MeshGenerationModel):
    """Base model for text-to-3D mesh generation."""

    pass


class MeshyV6PreviewTextTo3DModel(TextTo3DModel, MeshyV6PreviewModel):
    """Meshy v6 preview text-to-3D model."""

    endpoint = "fal-ai/meshy/v6-preview/text-to-3d"


class Hunyuan3DV31ProTextTo3DModel(TextTo3DModel, Hunyuan3DV31ProModel):
    """Hunyuan 3D v3.1 Pro text-to-3D model."""

    endpoint = "fal-ai/hunyuan-3d/v3.1/pro/text-to-3d"


class Hunyuan3DV31RapidTextTo3DModel(TextTo3DModel, Hunyuan3DV31RapidModel):
    """Hunyuan 3D v3.1 Rapid text-to-3D model."""

    endpoint = "fal-ai/hunyuan-3d/v3.1/rapid/text-to-3d"


class TripoP1TextTo3DModel(TextTo3DModel, TripoP1Model):
    """Tripo P1 text-to-3D model."""

    endpoint = "tripo3d/p1/text-to-3d"


class TripoH31TextTo3DModel(TextTo3DModel, TripoH31Model):
    """Tripo H3.1 text-to-3D model."""

    endpoint = "tripo3d/h3.1/text-to-3d"
    ui_parameter_map = {
        **TripoH31Model.ui_parameter_map,
        "negative_prompt": "negative_prompt",
    }


class MeshyV75TextTo3DModel(TextTo3DModel, MeshyV75Model):
    """Meshy 7.5 text-to-3D model."""

    endpoint = "meshy/v7.5/text-to-3d"
    ui_parameter_map = {
        **MeshyV75Model.ui_parameter_map,
        "meshy_mode": "mode",
    }


class Hunyuan3DV36TextTo3DModel(TextTo3DModel, Hunyuan3DV36Model):
    """Hunyuan 3D v3.6 text-to-3D model."""

    endpoint = "hunyuan-3d/v3.6/text-to-3d"


class TripoP2TextTo3DModel(TextTo3DModel, TripoP2Model):
    """Tripo P2 text-to-3D model."""

    endpoint = "tripo3d/p2/text-to-3d"
    ui_parameter_map = {
        **TripoP2Model.ui_parameter_map,
        "negative_prompt": "negative_prompt",
    }


class TripoH35TextTo3DModel(TextTo3DModel, TripoH35Model):
    """Tripo H3.5 text-to-3D model."""

    endpoint = "tripo3d/h3.5/text-to-3d"
    ui_parameter_map = {
        **TripoH35Model.ui_parameter_map,
        "negative_prompt": "negative_prompt",
    }


class RodinV25TextTo3DModel(TextTo3DModel, RodinV25Model):
    """Hyper3D Rodin v2.5 text-to-3D model."""

    endpoint = "fal-ai/hyper3d/rodin/v2.5/text-to-3d"


class Hyper3DLowPolyTextTo3DModel(TextTo3DModel, Hyper3DLowPolyModel):
    """Hyper3D Low Poly text-to-3D model."""

    endpoint = "hyper3d/lowpoly/text-to-3d"
