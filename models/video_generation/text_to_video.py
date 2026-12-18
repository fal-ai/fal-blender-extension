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
    Sora2VideoModel,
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
    "TextToVideoModel",
    "Wan22TextToVideoModel",
    "Wan22TurboTextToVideoModel",
    "LTX2TextToVideoModel",
    "LTX2DistilledTextToVideoModel",
    "Seedance20TextToVideoModel",
    "Seedance20FastTextToVideoModel",
    "KlingV3StandardTextToVideoModel",
    "KlingV3ProTextToVideoModel",
    "Veo31TextToVideoModel",
    "Veo31FastTextToVideoModel",
    "LTX23TextToVideoModel",
    "LTX23DistilledTextToVideoModel",
    "Wan27TextToVideoModel",
    "Sora2TextToVideoModel",
    "Seedance25TextToVideoModel",
    "Seedance25FlashTextToVideoModel",
    "KlingV4TextToVideoModel",
    "KlingV4FlashTextToVideoModel",
    "KlingV45PreviewTextToVideoModel",
    "Wan30TextToVideoModel",
    "Wan30PrimeTextToVideoModel",
    "LTX25ProTextToVideoModel",
    "LTX25FastTextToVideoModel",
    "MiniMaxH3TextToVideoModel",
    "MiniMaxH3MaxTextToVideoModel",
    "MiniMaxH3MaxTurboTextToVideoModel",
    "GeminiOmniFlash12TextToVideoModel",
    "Flux31TextToVideoModel",
    "Flux31FastTextToVideoModel",
    "Flux3MaxTextToVideoModel",
]


class TextToVideoModel(VideoFalModel):
    """Base model for text-to-video generation."""

    prompt_expansion_parameter: ClassVar[str | None] = "enable_prompt_expansion"

    @classmethod
    def parameters(cls, **kwargs: Any) -> dict[str, Any]:
        """Build API parameters for text-to-video generation."""
        params: dict[str, Any] = super().parameters(**kwargs)
        # Some endpoints use `expand_prompt`, others `enable_prompt_expansion`.
        # Emit both — each endpoint ignores the key it doesn't recognize.
        enable = kwargs.get("enable_prompt_expansion", True)
        params["enable_prompt_expansion"] = enable
        params["expand_prompt"] = enable
        return params


class Wan22TextToVideoModel(TextToVideoModel, Wan22VideoModel):
    """Wan 2.2 text-to-video model."""

    endpoint = "fal-ai/wan/v2.2-a14b/text-to-video"


class Wan22TurboTextToVideoModel(TextToVideoModel, Wan22TurboVideoModel):
    """Wan 2.2 turbo text-to-video model."""

    endpoint = "fal-ai/wan/v2.2-a14b/text-to-video/turbo"


class LTX2TextToVideoModel(TextToVideoModel, LTX2VideoModel):
    """LTX-2 19B text-to-video model."""

    endpoint = "fal-ai/ltx-2-19b/text-to-video"


class LTX2DistilledTextToVideoModel(TextToVideoModel, LTX2DistilledVideoModel):
    """LTX-2 19B distilled text-to-video model."""

    endpoint = "fal-ai/ltx-2-19b/distilled/text-to-video"


class LTX23TextToVideoModel(TextToVideoModel, LTX23VideoModel):
    """LTX 2.3 22B text-to-video model."""

    endpoint = "fal-ai/ltx-2.3-22b/text-to-video"


class LTX23DistilledTextToVideoModel(TextToVideoModel, LTX23DistilledVideoModel):
    """LTX 2.3 22B Distilled text-to-video model."""

    endpoint = "fal-ai/ltx-2.3-22b/distilled/text-to-video"


class Seedance20TextToVideoModel(TextToVideoModel, Seedance20VideoModel):
    """Seedance 2.0 text-to-video model."""

    endpoint = "bytedance/seedance-2.0/text-to-video"


class Seedance20FastTextToVideoModel(TextToVideoModel, Seedance20FastVideoModel):
    """Seedance 2.0 Fast text-to-video model."""

    endpoint = "bytedance/seedance-2.0/fast/text-to-video"


class KlingV3StandardTextToVideoModel(TextToVideoModel, KlingV3StandardVideoModel):
    """Kling v3 Standard text-to-video model."""

    endpoint = "fal-ai/kling-video/v3/standard/text-to-video"


class KlingV3ProTextToVideoModel(TextToVideoModel, KlingV3ProVideoModel):
    """Kling v3 Pro text-to-video model."""

    endpoint = "fal-ai/kling-video/v3/pro/text-to-video"


class Veo31TextToVideoModel(TextToVideoModel, Veo31VideoModel):
    """Veo 3.1 text-to-video model."""

    endpoint = "fal-ai/veo3.1"


class Veo31FastTextToVideoModel(TextToVideoModel, Veo31FastVideoModel):
    """Veo 3.1 Fast text-to-video model."""

    endpoint = "fal-ai/veo3.1/fast"


class Wan27TextToVideoModel(TextToVideoModel, Wan27VideoModel):
    """Wan 2.7 text-to-video model."""

    endpoint = "fal-ai/wan/v2.7/text-to-video"


class Sora2TextToVideoModel(TextToVideoModel, Sora2VideoModel):
    """Sora 2 text-to-video model."""

    endpoint = "fal-ai/sora-2/text-to-video"


class Seedance25TextToVideoModel(TextToVideoModel, Seedance25VideoModel):
    """Seedance 2.5 text-to-video model."""

    endpoint = "bytedance/seedance-2.5/text-to-video"


class Seedance25FlashTextToVideoModel(TextToVideoModel, Seedance25FlashVideoModel):
    """Seedance 2.5 Flash text-to-video model."""

    endpoint = "bytedance/seedance-2.5/flash/text-to-video"


class KlingV4TextToVideoModel(TextToVideoModel, KlingV4VideoModel):
    """Kling 4.0 text-to-video model."""

    endpoint = "kling/v4/text-to-video"


class KlingV4FlashTextToVideoModel(TextToVideoModel, KlingV4FlashVideoModel):
    """Kling 4.0 Flash text-to-video model."""

    endpoint = "kling/v4/flash/text-to-video"


class KlingV45PreviewTextToVideoModel(TextToVideoModel, KlingV45PreviewVideoModel):
    """Kling 4.5 Preview text-to-video model."""

    endpoint = "kling/v4.5-preview/text-to-video"


class Wan30TextToVideoModel(TextToVideoModel, Wan30VideoModel):
    """Wan 3.0 text-to-video model."""

    endpoint = "alibaba/wan-3.0/text-to-video"


class Wan30PrimeTextToVideoModel(TextToVideoModel, Wan30PrimeVideoModel):
    """Wan 3.0 Prime text-to-video model."""

    endpoint = "alibaba/wan-3.0-prime/text-to-video"


class LTX25ProTextToVideoModel(TextToVideoModel, LTX25ProVideoModel):
    """LTX 2.5 Pro text-to-video model."""

    endpoint = "lightricks/ltx-2.5/text-to-video/pro"


class LTX25FastTextToVideoModel(TextToVideoModel, LTX25FastVideoModel):
    """LTX 2.5 Fast text-to-video model."""

    endpoint = "lightricks/ltx-2.5/text-to-video/fast"


class MiniMaxH3TextToVideoModel(TextToVideoModel, MiniMaxH3VideoModel):
    """MiniMax H3 text-to-video model."""

    endpoint = "minimax/h3/text-to-video"


class MiniMaxH3MaxTextToVideoModel(TextToVideoModel, MiniMaxH3MaxVideoModel):
    """MiniMax H3 Max text-to-video model."""

    endpoint = "minimax/h3-max/text-to-video"


class MiniMaxH3MaxTurboTextToVideoModel(
    TextToVideoModel, MiniMaxH3MaxTurboVideoModel
):
    """MiniMax H3 Max Turbo text-to-video model."""

    endpoint = "minimax/h3-max-turbo/text-to-video"


class GeminiOmniFlash12TextToVideoModel(
    TextToVideoModel, GeminiOmniFlash12VideoModel
):
    """Gemini Omni Flash 1.2 text-to-video model."""

    endpoint = "google/gemini-omni-flash/v1.2/text-to-video"


class Flux31TextToVideoModel(TextToVideoModel, Flux31VideoModel):
    """FLUX 3.1 text-to-video model."""

    endpoint = "blackforestlabs/flux-3.1/text-to-video"


class Flux31FastTextToVideoModel(TextToVideoModel, Flux31FastVideoModel):
    """FLUX 3.1 Fast text-to-video model."""

    endpoint = "blackforestlabs/flux-3.1/fast/text-to-video"


class Flux3MaxTextToVideoModel(TextToVideoModel, Flux3MaxVideoModel):
    """FLUX 3 Max text-to-video model."""

    endpoint = "blackforestlabs/flux-3-max/text-to-video"
