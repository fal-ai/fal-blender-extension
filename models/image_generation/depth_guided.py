from typing import Any

from ..base import VisualFalModel
from .base import FLUX1Dev, ZImageTurbo

__all__ = [
    "DepthGuidedImageGenerationModel",
    "ZImageTurboDepthGuidedImageGenerationModel",
    "FLUX1DevDepthGuidedImageGenerationModel",
    "IrisZDepthGuidedImageGenerationModel",
]


class DepthGuidedImageGenerationModel(VisualFalModel):
    """Base class for depth-guided image generation models."""

    pass


class ZImageTurboDepthGuidedImageGenerationModel(
    DepthGuidedImageGenerationModel, ZImageTurbo
):
    """Depth-guided image generation using the Z-Image Turbo model."""

    endpoint = "fal-ai/z-image/turbo/controlnet"


class FLUX1DevDepthGuidedImageGenerationModel(
    DepthGuidedImageGenerationModel, FLUX1Dev
):
    """Depth-guided image generation using the FLUX.1 [dev] model with ControlNet unions."""

    endpoint = "fal-ai/flux-general"

    @classmethod
    def parameters(cls, **kwargs: Any) -> dict[str, Any]:
        """
        Returns the parameters for the model.
        """
        params = super().parameters(**kwargs)
        params["controlnet_unions"] = [
            {
                "path": "Shakker-Labs/FLUX.1-dev-ControlNet-Union-Pro",
                "controls": [
                    {
                        "control_image_url": params.pop("image_url", None),
                        "control_mode": "depth",
                    }
                ],
            },
        ]
        return params


class IrisZDepthGuidedImageGenerationModel(DepthGuidedImageGenerationModel):
    """Depth-guided image generation using Iris-Z.

    The depth map is sent as ``depth_image_url``. Output size is a 512 or
    1024 tier; the endpoint has no aspect-ratio field.
    """

    endpoint = "speridlabs/iris-z/depth-to-image"
    display_name = "Iris-Z"
    image_url_parameter = "depth_image_url"
    use_resolution_aspect_ratio = True
    emit_aspect_ratio = False
    resolutions = {"512": 512, "1024": 1024}
