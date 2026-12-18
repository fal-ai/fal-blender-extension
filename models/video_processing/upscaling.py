from typing import Any

from ..base import VisualFalModel

__all__ = [
    "VideoUpscalingModel",
    "SeedVR29BVideoUpscalingModel",
    "TopazVideoUpscalingModel",
    "TopazVideoPrecisionUpscalingModel",
    "LTX25VideoUpscalingModel",
]


class VideoUpscalingModel(VisualFalModel):
    """Base model for video upscaling."""

    pass


class SeedVR29BVideoUpscalingModel(VideoUpscalingModel):
    """SeedVR2 9B video upscaling model."""

    endpoint = "fal-ai/seedvr/upscale/video"
    display_name = "SeedVR2 9B"
    video_url_parameter = "video_url"


class TopazVideoUpscalingModel(VideoUpscalingModel):
    """Topaz Video upscaling model."""

    endpoint = "fal-ai/topaz/upscale/video"
    display_name = "Topaz Video"
    video_url_parameter = "video_url"


class TopazVideoPrecisionUpscalingModel(VideoUpscalingModel):
    """Topaz Video Precision upscaler."""

    endpoint = "topaz/upscale/video/precision"
    display_name = "Topaz Video Precision"
    video_url_parameter = "video_url"


class LTX25VideoUpscalingModel(VideoUpscalingModel):
    """LTX 2.5 video upscaler.

    ``resolution`` is required. 1080p is sent unless Advanced Parameters
    overrides it with ``4k`` or ``8k``.
    """

    endpoint = "lightricks/ltx-2.5/upscale"
    display_name = "LTX 2.5"
    video_url_parameter = "video_url"

    @classmethod
    def parameters(cls, **kwargs: Any) -> dict[str, Any]:
        params = {"resolution": "1080p"}
        video_url = kwargs.get("video_url")
        if video_url:
            params["video_url"] = video_url
        return params
