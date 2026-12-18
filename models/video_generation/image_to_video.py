from __future__ import annotations

from typing import Any, ClassVar

from .base import (
    Flux3MaxVideoModel,
    Flux31FastVideoModel,
    Flux31VideoModel,
    GeminiOmniFlash12VideoModel,
    KlingV3ProVideoModel,
    KlingV3StandardVideoModel,
    KlingV4FlashVideoModel,
    KlingV4VideoModel,
    KlingV45PreviewVideoModel,
    LTX2DistilledVideoModel,
    LTX2VideoModel,
    LTX23DistilledVideoModel,
    LTX23VideoModel,
    LTX25FastVideoModel,
    LTX25ProVideoModel,
    MiniMaxH3MaxTurboVideoModel,
    MiniMaxH3MaxVideoModel,
    MiniMaxH3VideoModel,
    Seedance20FastVideoModel,
    Seedance20VideoModel,
    Seedance25FlashVideoModel,
    Seedance25VideoModel,
    Veo31FastVideoModel,
    Veo31VideoModel,
    VideoFalModel,
    Wan22TurboVideoModel,
    Wan22VideoModel,
    Wan27VideoModel,
    Wan30PrimeVideoModel,
    Wan30VideoModel,
)

__all__ = [
    "ImageToVideoModel",
    "Wan22ImageToVideoModel",
    "Wan22TurboImageToVideoModel",
    "LTX2ImageToVideoModel",
    "LTX2DistilledImageToVideoModel",
    "Seedance20ImageToVideoModel",
    "Seedance20FastImageToVideoModel",
    "KlingV3StandardImageToVideoModel",
    "KlingV3ProImageToVideoModel",
    "Veo31ImageToVideoModel",
    "Veo31FastImageToVideoModel",
    "LTX23ImageToVideoModel",
    "LTX23DistilledImageToVideoModel",
    "Wan27ImageToVideoModel",
    "Seedance25ImageToVideoModel",
    "Seedance25FlashImageToVideoModel",
    "KlingV4ImageToVideoModel",
    "KlingV4FlashImageToVideoModel",
    "KlingV45PreviewImageToVideoModel",
    "Wan30ImageToVideoModel",
    "Wan30PrimeImageToVideoModel",
    "LTX25ProImageToVideoModel",
    "LTX25FastImageToVideoModel",
    "MiniMaxH3ImageToVideoModel",
    "MiniMaxH3MaxImageToVideoModel",
    "MiniMaxH3MaxTurboImageToVideoModel",
    "GeminiOmniFlash12ImageToVideoModel",
    "Flux31ImageToVideoModel",
    "Flux31FastImageToVideoModel",
    "Flux3MaxImageToVideoModel",
]


class ImageToVideoModel(VideoFalModel):
    """Base model for image-to-video generation."""

    image_url_parameter: ClassVar[str | None] = "image_url"
    prompt_expansion_parameter: ClassVar[str | None] = "enable_prompt_expansion"

    @classmethod
    def parameters(cls, **kwargs: Any) -> dict[str, Any]:
        """Build API parameters for image-to-video generation."""
        params: dict[str, Any] = super().parameters(**kwargs)
        enable = kwargs.get("enable_prompt_expansion", True)
        params["enable_prompt_expansion"] = enable
        params["expand_prompt"] = enable
        return params


class Wan22ImageToVideoModel(ImageToVideoModel, Wan22VideoModel):
    """Wan 2.2 image-to-video model."""

    endpoint = "fal-ai/wan/v2.2-a14b/image-to-video"


class Wan22TurboImageToVideoModel(ImageToVideoModel, Wan22TurboVideoModel):
    """Wan 2.2 turbo image-to-video model."""

    endpoint = "fal-ai/wan/v2.2-a14b/image-to-video/turbo"


class LTX2ImageToVideoModel(ImageToVideoModel, LTX2VideoModel):
    """LTX-2 19B image-to-video model."""

    endpoint = "fal-ai/ltx-2-19b/image-to-video"


class LTX2DistilledImageToVideoModel(ImageToVideoModel, LTX2DistilledVideoModel):
    """LTX-2 19B distilled image-to-video model."""

    endpoint = "fal-ai/ltx-2-19b/distilled/image-to-video"


class LTX23ImageToVideoModel(ImageToVideoModel, LTX23VideoModel):
    """LTX 2.3 22B image-to-video model."""

    endpoint = "fal-ai/ltx-2.3-22b/image-to-video"


class LTX23DistilledImageToVideoModel(ImageToVideoModel, LTX23DistilledVideoModel):
    """LTX 2.3 22B Distilled image-to-video model."""

    endpoint = "fal-ai/ltx-2.3-22b/distilled/image-to-video"


class Seedance20ImageToVideoModel(ImageToVideoModel, Seedance20VideoModel):
    """Seedance 2.0 image-to-video model."""

    endpoint = "bytedance/seedance-2.0/image-to-video"


class Seedance20FastImageToVideoModel(ImageToVideoModel, Seedance20FastVideoModel):
    """Seedance 2.0 Fast image-to-video model."""

    endpoint = "bytedance/seedance-2.0/fast/image-to-video"


class KlingV3StandardImageToVideoModel(ImageToVideoModel, KlingV3StandardVideoModel):
    """Kling v3 Standard image-to-video model."""

    endpoint = "fal-ai/kling-video/v3/standard/image-to-video"
    # Kling i2v: size is inferred from the input image, don't emit aspect/resolution.
    emit_aspect_ratio = False
    emit_resolution = False


class KlingV3ProImageToVideoModel(ImageToVideoModel, KlingV3ProVideoModel):
    """Kling v3 Pro image-to-video model."""

    endpoint = "fal-ai/kling-video/v3/pro/image-to-video"
    emit_aspect_ratio = False
    emit_resolution = False


class Veo31ImageToVideoModel(ImageToVideoModel, Veo31VideoModel):
    """Veo 3.1 image-to-video model."""

    endpoint = "fal-ai/veo3.1/image-to-video"


class Veo31FastImageToVideoModel(ImageToVideoModel, Veo31FastVideoModel):
    """Veo 3.1 Fast image-to-video model."""

    endpoint = "fal-ai/veo3.1/fast/image-to-video"


class Wan27ImageToVideoModel(ImageToVideoModel, Wan27VideoModel):
    """Wan 2.7 image-to-video model."""

    endpoint = "fal-ai/wan/v2.7/image-to-video"
    # Wan 2.7 i2v infers aspect_ratio from the image but still accepts resolution.
    emit_aspect_ratio = False


class Seedance25ImageToVideoModel(ImageToVideoModel, Seedance25VideoModel):
    """Seedance 2.5 image-to-video model.

    The endpoint only accepts aspect_ratio ``auto`` (it follows the still).
    """

    endpoint = "bytedance/seedance-2.5/image-to-video"
    emit_aspect_ratio = False


class Seedance25FlashImageToVideoModel(ImageToVideoModel, Seedance25FlashVideoModel):
    """Seedance 2.5 Flash image-to-video model."""

    endpoint = "bytedance/seedance-2.5/flash/image-to-video"
    emit_aspect_ratio = False


class KlingV4ImageToVideoModel(ImageToVideoModel, KlingV4VideoModel):
    """Kling 4.0 image-to-video model."""

    endpoint = "kling/v4/image-to-video"
    image_url_parameter = "start_image_url"
    emit_aspect_ratio = False


class KlingV4FlashImageToVideoModel(ImageToVideoModel, KlingV4FlashVideoModel):
    """Kling 4.0 Flash image-to-video model."""

    endpoint = "kling/v4/flash/image-to-video"
    image_url_parameter = "start_image_url"
    emit_aspect_ratio = False


class KlingV45PreviewImageToVideoModel(ImageToVideoModel, KlingV45PreviewVideoModel):
    """Kling 4.5 Preview image-to-video model."""

    endpoint = "kling/v4.5-preview/image-to-video"
    image_url_parameter = "start_image_url"
    emit_aspect_ratio = False


class Wan30ImageToVideoModel(ImageToVideoModel, Wan30VideoModel):
    """Wan 3.0 image-to-video model."""

    endpoint = "alibaba/wan-3.0/image-to-video"
    image_url_parameter = "start_image_url"


class Wan30PrimeImageToVideoModel(ImageToVideoModel, Wan30PrimeVideoModel):
    """Wan 3.0 Prime image-to-video model."""

    endpoint = "alibaba/wan-3.0-prime/image-to-video"
    image_url_parameter = "start_image_url"


class LTX25ProImageToVideoModel(ImageToVideoModel, LTX25ProVideoModel):
    """LTX 2.5 Pro image-to-video model."""

    endpoint = "lightricks/ltx-2.5/image-to-video/pro"


class LTX25FastImageToVideoModel(ImageToVideoModel, LTX25FastVideoModel):
    """LTX 2.5 Fast image-to-video model."""

    endpoint = "lightricks/ltx-2.5/image-to-video/fast"


class MiniMaxH3ImageToVideoModel(ImageToVideoModel, MiniMaxH3VideoModel):
    """MiniMax H3 image-to-video model."""

    endpoint = "minimax/h3/image-to-video"
    emit_aspect_ratio = False


class MiniMaxH3MaxImageToVideoModel(ImageToVideoModel, MiniMaxH3MaxVideoModel):
    """MiniMax H3 Max image-to-video model."""

    endpoint = "minimax/h3-max/image-to-video"
    emit_aspect_ratio = False


class MiniMaxH3MaxTurboImageToVideoModel(
    ImageToVideoModel, MiniMaxH3MaxTurboVideoModel
):
    """MiniMax H3 Max Turbo image-to-video model."""

    endpoint = "minimax/h3-max-turbo/image-to-video"
    emit_aspect_ratio = False


class GeminiOmniFlash12ImageToVideoModel(
    ImageToVideoModel, GeminiOmniFlash12VideoModel
):
    """Gemini Omni Flash 1.2 image-to-video model."""

    endpoint = "google/gemini-omni-flash/v1.2/image-to-video"


class Flux31ImageToVideoModel(ImageToVideoModel, Flux31VideoModel):
    """FLUX 3.1 image-to-video model."""

    endpoint = "blackforestlabs/flux-3.1/image-to-video"


class Flux31FastImageToVideoModel(ImageToVideoModel, Flux31FastVideoModel):
    """FLUX 3.1 Fast image-to-video model."""

    endpoint = "blackforestlabs/flux-3.1/fast/image-to-video"


class Flux3MaxImageToVideoModel(ImageToVideoModel, Flux3MaxVideoModel):
    """FLUX 3 Max image-to-video model."""

    endpoint = "blackforestlabs/flux-3-max/image-to-video"
