from typing import Any

from ..base import VisualFalModel
from .base import (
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
)

__all__ = [
    "GPTImage15Model",
    "GPTImage2Model",
    "NanoBanana2SketchGuidedImageGenerationModel",
    "NanoBananaProSketchGuidedImageGenerationModel",
    "NanoBananaSketchGuidedImageGenerationModel",
    "Seedream45Model",
    "Seedream5LiteModel",
    "SketchGuidedImageGenerationModel",
    "NanoBanana3SketchGuidedImageGenerationModel",
    "FLUX3SketchGuidedImageGenerationModel",
    "FLUX31SketchGuidedImageGenerationModel",
    "FLUX3KleinSketchGuidedImageGenerationModel",
    "MuseImage2SketchGuidedImageGenerationModel",
    "MAIImage27SketchGuidedImageGenerationModel",
    "FLUX31FastSketchGuidedImageGenerationModel",
    "Seedream55Model",
    "Seedream5ProModel",
    "GPTImage26FlareModel",
    "GPTImage26SunburstModel",
    "MiniMaxH3ImageSketchGuidedImageGenerationModel",
]


class SketchGuidedImageGenerationModel(VisualFalModel):
    """Base class for sketch-guided image generation models that transform sketches into images."""

    @classmethod
    def parameters(cls, **kwargs: Any) -> dict[str, Any]:
        """
        Returns the parameters for the model.
        """
        params = super().parameters(**kwargs)
        prompt = params.pop("prompt", "")
        # system_prompt comes from kwargs, not params (parent doesn't pass it through)
        system_prompt = kwargs.get("system_prompt", "")
        if system_prompt and prompt:
            prompt = f"{system_prompt}\n\nFollow the user's prompt: {prompt}"
        elif system_prompt and not prompt:
            prompt = system_prompt
        params["prompt"] = prompt
        return params


class NanoBananaSketchGuidedImageGenerationModel(
    SketchGuidedImageGenerationModel, NanoBanana
):
    """Sketch-guided image generation using the Nano Banana model."""

    endpoint = "fal-ai/nano-banana/edit"


class NanoBananaProSketchGuidedImageGenerationModel(
    SketchGuidedImageGenerationModel, NanoBananaPro
):
    """Sketch-guided image generation using the Nano Banana Pro model."""

    endpoint = "fal-ai/nano-banana-pro/edit"


class NanoBanana2SketchGuidedImageGenerationModel(
    SketchGuidedImageGenerationModel, NanoBanana2
):
    """Sketch-guided image generation using the Nano Banana 2 model."""

    endpoint = "fal-ai/nano-banana-2/edit"


class GPTImage15Model(SketchGuidedImageGenerationModel, GPTImage15):
    """GPT Image 1.5 model."""

    endpoint = "fal-ai/gpt-image-1.5/edit"


class Seedream45Model(SketchGuidedImageGenerationModel, Seedream45):
    """Seedream 4.5 model."""

    endpoint = "fal-ai/bytedance/seedream/v4.5/edit"


class Seedream5LiteModel(SketchGuidedImageGenerationModel, Seedream5Lite):
    """Seedream 5 Lite model."""

    endpoint = "fal-ai/bytedance/seedream/v5/lite/edit"


class GPTImage2Model(SketchGuidedImageGenerationModel, GPTImage2):
    """GPT Image 2 model."""

    endpoint = "openai/gpt-image-2/edit"


class NanoBanana3SketchGuidedImageGenerationModel(
    SketchGuidedImageGenerationModel, NanoBanana3
):
    """Sketch-guided image generation using Nano Banana 3."""

    endpoint = "google/nano-banana-3/edit"


class FLUX3SketchGuidedImageGenerationModel(SketchGuidedImageGenerationModel, FLUX3):
    """Sketch-guided image generation using FLUX 3."""

    endpoint = "blackforestlabs/flux-3/edit-image"


class FLUX31SketchGuidedImageGenerationModel(SketchGuidedImageGenerationModel, FLUX31):
    """Sketch-guided image generation using FLUX 3.1."""

    endpoint = "blackforestlabs/flux-3.1/edit-image"


class FLUX3KleinSketchGuidedImageGenerationModel(
    SketchGuidedImageGenerationModel, FLUX3Klein
):
    """Sketch-guided image generation using FLUX.3 Klein."""

    endpoint = "blackforestlabs/flux-3/klein/edit-image"


class MuseImage2SketchGuidedImageGenerationModel(
    SketchGuidedImageGenerationModel, MuseImage2
):
    """Sketch-guided image generation using Muse Image 2."""

    endpoint = "meta/muse-image-2/edit"


class MAIImage27SketchGuidedImageGenerationModel(
    SketchGuidedImageGenerationModel, MAIImage27
):
    """Sketch-guided image generation using MAI Image 2.7."""

    endpoint = "microsoft/mai-image-2.7/edit"


class FLUX31FastSketchGuidedImageGenerationModel(
    SketchGuidedImageGenerationModel, FLUX31Fast
):
    """Sketch-guided image generation using FLUX 3.1 Fast."""

    endpoint = "blackforestlabs/flux-3.1/fast/edit-image"


class Seedream55Model(SketchGuidedImageGenerationModel, Seedream45):
    """Seedream 5.5 edit model."""

    endpoint = "bytedance/seedream/v5.5/edit"
    display_name = "Seedream 5.5"


class Seedream5ProModel(SketchGuidedImageGenerationModel, Seedream45):
    """Seedream 5.0 Pro edit model."""

    endpoint = "bytedance/seedream/v5/pro/edit"
    display_name = "Seedream 5.0 Pro"


class GPTImage26FlareModel(SketchGuidedImageGenerationModel, GPTImage2):
    """GPT Image 2.6 Flare edit model."""

    endpoint = "openai/gpt-image-2.6/flare/edit"
    display_name = "GPT Image 2.6 Flare"


class GPTImage26SunburstModel(SketchGuidedImageGenerationModel, GPTImage2):
    """GPT Image 2.6 Sunburst edit model."""

    endpoint = "openai/gpt-image-2.6/sunburst/edit"
    display_name = "GPT Image 2.6 Sunburst"


class MiniMaxH3ImageSketchGuidedImageGenerationModel(
    SketchGuidedImageGenerationModel, MiniMaxH3Image
):
    """Sketch-guided image generation using MiniMax H3 Image."""

    endpoint = "minimax/h3-image/edit"
