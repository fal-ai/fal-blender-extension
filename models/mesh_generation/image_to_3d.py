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
    "ImageTo3DModel",
    "MeshyV6PreviewImageTo3DModel",
    "MeshyV75ImageTo3DModel",
    "Hunyuan3DV31ProImageTo3DModel",
    "Hunyuan3DV31RapidImageTo3DModel",
    "Hunyuan3DV36ImageTo3DModel",
    "TripoP1ImageTo3DModel",
    "TripoP2ImageTo3DModel",
    "TripoH31ImageTo3DModel",
    "TripoH35ImageTo3DModel",
    "RodinV25ImageTo3DModel",
    "Hyper3DLowPolyImageTo3DModel",
]


class ImageTo3DModel(MeshGenerationModel):
    """Base model for image-to-3D mesh generation."""

    pass


class MeshyV6PreviewImageTo3DModel(ImageTo3DModel, MeshyV6PreviewModel):
    """Meshy v6 preview image-to-3D model."""

    endpoint = "fal-ai/meshy/v6-preview/image-to-3d"


class Hunyuan3DV31ProImageTo3DModel(ImageTo3DModel, Hunyuan3DV31ProModel):
    """Hunyuan 3D v3.1 Pro image-to-3D model."""

    endpoint = "fal-ai/hunyuan-3d/v3.1/pro/image-to-3d"


class Hunyuan3DV31RapidImageTo3DModel(ImageTo3DModel, Hunyuan3DV31RapidModel):
    """Hunyuan 3D v3.1 Rapid image-to-3D model."""

    endpoint = "fal-ai/hunyuan-3d/v3.1/rapid/image-to-3d"


class TripoP1ImageTo3DModel(ImageTo3DModel, TripoP1Model):
    """Tripo P1 image-to-3D model."""

    endpoint = "tripo3d/p1/image-to-3d"


class TripoH31ImageTo3DModel(ImageTo3DModel, TripoH31Model):
    """Tripo H3.1 image-to-3D model."""

    endpoint = "tripo3d/h3.1/image-to-3d"
    ui_parameter_map = {
        **TripoH31Model.ui_parameter_map,
        "orientation": "orientation",
        "texture_alignment": "texture_alignment",
    }


class MeshyV75ImageTo3DModel(ImageTo3DModel, MeshyV75Model):
    """Meshy 7.5 image-to-3D model."""

    endpoint = "meshy/v7.5/image-to-3d"
    ui_parameter_map = {
        **MeshyV75Model.ui_parameter_map,
        "symmetry_mode": "symmetry_mode",
    }


class Hunyuan3DV36ImageTo3DModel(ImageTo3DModel, Hunyuan3DV36Model):
    """Hunyuan 3D v3.6 image-to-3D model."""

    endpoint = "hunyuan-3d/v3.6/image-to-3d"


class TripoP2ImageTo3DModel(ImageTo3DModel, TripoP2Model):
    """Tripo P2 image-to-3D model."""

    endpoint = "tripo3d/p2/image-to-3d"


class TripoH35ImageTo3DModel(ImageTo3DModel, TripoH35Model):
    """Tripo H3.5 image-to-3D model."""

    endpoint = "tripo3d/h3.5/image-to-3d"
    ui_parameter_map = {
        **TripoH35Model.ui_parameter_map,
        "orientation": "orientation",
        "texture_alignment": "texture_alignment",
    }


class RodinV25ImageTo3DModel(ImageTo3DModel, RodinV25Model):
    """Hyper3D Rodin v2.5 image-to-3D model.

    The image-to-3D endpoint lives at the Rodin v2.5 root and adds two
    image-only controls on top of the shared Rodin parameters.
    """

    endpoint = "fal-ai/hyper3d/rodin/v2.5"
    ui_parameter_map = {
        **RodinV25Model.ui_parameter_map,
        "rodin_use_original_alpha": "use_original_alpha",
        "rodin_preview_render": "preview_render",
    }


class Hyper3DLowPolyImageTo3DModel(ImageTo3DModel, Hyper3DLowPolyModel):
    """Hyper3D Low Poly image-to-3D model."""

    endpoint = "hyper3d/lowpoly/image-to-3d"
