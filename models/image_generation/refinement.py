from typing import Any, ClassVar

from ..base import VisualFalModel
from .base import (
    FLUX1Dev,
    FLUX2Klein9B,
    FLUX3,
    FLUX3Klein,
    FLUX31,
    FLUX31Fast,
    GPTImage2,
    GPTImage15,
    MAIImage27,
    MiniMaxH3Image,
    MuseImage2,
    NanoBanana,
    NanoBanana2,
    NanoBanana3,
    NanoBananaPro,
    Seedream5Lite,
    Seedream45,
    ZImageTurbo,
)

__all__ = [
    "FLUX1DevImageRefinementModel",
    "FLUX2Klein9BImageRefinementModel",
    "GPTImage15ImageRefinementModel",
    "GPTImage2ImageRefinementModel",
    "ImageRefinementModel",
    "NanoBanana2ImageRefinementModel",
    "NanoBananaImageRefinementModel",
    "NanoBananaProImageRefinementModel",
    "Seedream45ImageRefinementModel",
    "Seedream5LiteImageRefinementModel",
    "ZImageTurboImageRefinementModel",
    "NanoBanana3ImageRefinementModel",
    "FLUX3ImageRefinementModel",
    "FLUX31ImageRefinementModel",
    "FLUX3KleinImageRefinementModel",
    "MuseImage2ImageRefinementModel",
    "MAIImage27ImageRefinementModel",
    "FLUX31FastImageRefinementModel",
    "Seedream55ImageRefinementModel",
    "Seedream5ProImageRefinementModel",
    "GPTImage26FlareImageRefinementModel",
    "GPTImage26SunburstImageRefinementModel",
    "MiniMaxH3ImageImageRefinementModel",
]


class ImageRefinementModel(VisualFalModel):
    """Base class for image refinement models that edit images using prompts."""

    # Whether the model supports system prompts (edit models do, img2img models don't)
    supports_system_prompt: ClassVar[bool] = True

    @classmethod
    def parameters(cls, **kwargs: Any) -> dict[str, Any]:
        """
        Returns the parameters for the model.
        """
        params = super().parameters(**kwargs)
        prompt = params.pop("prompt", "")

        # Only apply system_prompt for models that support it (edit models)
        if cls.supports_system_prompt:
            system_prompt = kwargs.get("system_prompt", "")
            if system_prompt and prompt and not prompt.startswith(system_prompt):
                prompt = f"{system_prompt}\n\nFollow the user's prompt: {prompt}"
            elif system_prompt and not prompt:
                prompt = system_prompt

        params["prompt"] = prompt
        return params


class NanoBananaImageRefinementModel(ImageRefinementModel, NanoBanana):
    """Image refinement using the Nano Banana model."""

    endpoint = "fal-ai/nano-banana/edit"


class NanoBananaProImageRefinementModel(ImageRefinementModel, NanoBananaPro):
    """Image refinement using the Nano Banana Pro model."""

    endpoint = "fal-ai/nano-banana-pro/edit"


class NanoBanana2ImageRefinementModel(ImageRefinementModel, NanoBanana2):
    """Image refinement using the Nano Banana 2 model."""

    endpoint = "fal-ai/nano-banana-2/edit"


class ZImageTurboImageRefinementModel(ImageRefinementModel, ZImageTurbo):
    """Image refinement using the Z-Image Turbo model (img2img, no system prompt)."""

    endpoint = "fal-ai/z-image/turbo/image-to-image"
    supports_system_prompt = False  # img2img model, not an edit model


class GPTImage15ImageRefinementModel(ImageRefinementModel, GPTImage15):
    """Image refinement using the GPT Image 1.5 model."""

    endpoint = "fal-ai/gpt-image-1.5/edit"


class GPTImage2ImageRefinementModel(ImageRefinementModel, GPTImage2):
    """Image refinement using the GPT Image 2 model."""

    endpoint = "openai/gpt-image-2/edit"


class Seedream45ImageRefinementModel(ImageRefinementModel, Seedream45):
    """Image refinement using the Seedream 4.5 model."""

    endpoint = "fal-ai/bytedance/seedream/v4.5/edit"


class Seedream5LiteImageRefinementModel(ImageRefinementModel, Seedream5Lite):
    """Image refinement using the Seedream 5 Lite model."""

    endpoint = "fal-ai/bytedance/seedream/v5/lite/edit"


class FLUX1DevImageRefinementModel(ImageRefinementModel, FLUX1Dev):
    """Image refinement using the FLUX.1 [dev] model (img2img, no system prompt)."""

    endpoint = "fal-ai/flux/dev/image-to-image"
    supports_system_prompt = False  # img2img model, not an edit model

    @classmethod
    def parameters(cls, **kwargs: Any) -> dict[str, Any]:
        """Return parameters with strength for img2img blending."""
        params = super().parameters(**kwargs)
        params["strength"] = kwargs.get("strength", 0.5)
        return params


class NanoBanana3ImageRefinementModel(ImageRefinementModel, NanoBanana3):
    """Image refinement using Nano Banana 3."""

    endpoint = "google/nano-banana-3/edit"


class FLUX3ImageRefinementModel(ImageRefinementModel, FLUX3):
    """Image refinement using FLUX 3."""

    endpoint = "blackforestlabs/flux-3/edit-image"


class FLUX31ImageRefinementModel(ImageRefinementModel, FLUX31):
    """Image refinement using FLUX 3.1."""

    endpoint = "blackforestlabs/flux-3.1/edit-image"


class FLUX3KleinImageRefinementModel(ImageRefinementModel, FLUX3Klein):
    """Image refinement using FLUX.3 Klein."""

    endpoint = "blackforestlabs/flux-3/klein/edit-image"


class MuseImage2ImageRefinementModel(ImageRefinementModel, MuseImage2):
    """Image refinement using Muse Image 2."""

    endpoint = "meta/muse-image-2/edit"


class MAIImage27ImageRefinementModel(ImageRefinementModel, MAIImage27):
    """Image refinement using MAI Image 2.7."""

    endpoint = "microsoft/mai-image-2.7/edit"


class FLUX31FastImageRefinementModel(ImageRefinementModel, FLUX31Fast):
    """Image refinement using FLUX 3.1 Fast."""

    endpoint = "blackforestlabs/flux-3.1/fast/edit-image"


class Seedream55ImageRefinementModel(ImageRefinementModel, Seedream45):
    """Image refinement using Seedream 5.5."""

    endpoint = "bytedance/seedream/v5.5/edit"
    display_name = "Seedream 5.5"


class Seedream5ProImageRefinementModel(ImageRefinementModel, Seedream45):
    """Image refinement using Seedream 5.0 Pro."""

    endpoint = "bytedance/seedream/v5/pro/edit"
    display_name = "Seedream 5.0 Pro"


class GPTImage26FlareImageRefinementModel(ImageRefinementModel, GPTImage2):
    """Image refinement using GPT Image 2.6 Flare."""

    endpoint = "openai/gpt-image-2.6/flare/edit"
    display_name = "GPT Image 2.6 Flare"


class GPTImage26SunburstImageRefinementModel(ImageRefinementModel, GPTImage2):
    """Image refinement using GPT Image 2.6 Sunburst."""

    endpoint = "openai/gpt-image-2.6/sunburst/edit"
    display_name = "GPT Image 2.6 Sunburst"


class MiniMaxH3ImageImageRefinementModel(ImageRefinementModel, MiniMaxH3Image):
    """Image refinement using MiniMax H3 Image."""

    endpoint = "minimax/h3-image/edit"


class FLUX2Klein9BImageRefinementModel(ImageRefinementModel, FLUX2Klein9B):
    """Image refinement using the FLUX.2 Klein 9B edit model."""

    endpoint = "fal-ai/flux-2/klein/9b/edit"

    @classmethod
    def parameters(cls, **kwargs: Any) -> dict[str, Any]:
        """Return parameters with strength for edit blending."""
        params = super().parameters(**kwargs)
        params["strength"] = kwargs.get("strength", 0.5)
        return params
