from __future__ import annotations

from typing import Any, ClassVar

from .base import VideoFalModel, _prompt_expansion_mode

__all__ = ["H3MaxCameraControlVideoModel"]


class H3MaxCameraControlVideoModel(VideoFalModel):
    """MiniMax H3 Max image-to-video that follows the scene camera's path.

    ``camera_poses`` are Blender ``matrix_world`` rows. The endpoint accepts
    2–2048 of them; a longer frame range is sampled down to that maximum.
    ``camera_poses_scale`` converts Blender units into the model's unit.
    Prompt expansion uses the same ``balanced`` / ``disabled`` mapping as the
    other H3 models, and the field is required on every request.
    """

    endpoint = "minimax/h3-max/camera-controls"
    display_name = "MiniMax H3 Max Camera Controls"
    image_url_parameter: ClassVar[str | None] = "image_url"
    # The model renders as if the camera had this horizontal field of view.
    horizontal_fov_degrees: ClassVar[float] = 64.0
    # The canvas follows the input image; the caller picks the tier.
    use_resolution_aspect_ratio = True
    emit_aspect_ratio = False
    emit_resolution = False
    resolutions = {"480P": 480, "768P": 768, "1080P": 1080}
    duration_min = 1
    duration_max = 15
    pose_count_min: ClassVar[int] = 2
    pose_count_max: ClassVar[int] = 2048
    camera_poses_scale_max: ClassVar[float] = 10_000.0

    @classmethod
    def select_pose_frames(cls, frame_start: int, frame_end: int) -> list[int]:
        """Frame numbers to sample so the pose list stays inside the API range.

        Includes the first and last frame. Ranges shorter than
        ``pose_count_min`` raise ``ValueError``.
        """
        count = frame_end - frame_start + 1
        if count < cls.pose_count_min:
            raise ValueError(
                f"Camera path needs at least {cls.pose_count_min} frames (got {count})"
            )
        if count <= cls.pose_count_max:
            return list(range(frame_start, frame_end + 1))
        span = count - 1
        steps = cls.pose_count_max - 1
        frames: list[int] = []
        seen: set[int] = set()
        for index in range(cls.pose_count_max):
            frame = frame_start + round(index * span / steps)
            if frame in seen:
                continue
            seen.add(frame)
            frames.append(frame)
        return frames

    @classmethod
    def parameters(cls, **kwargs: Any) -> dict[str, Any]:
        params: dict[str, Any] = super().parameters(**kwargs)
        params["duration"] = round(float(kwargs["duration"]), 3)
        params["resolution"] = kwargs["resolution"]
        params["camera_poses"] = {
            "convention": "blender",
            "c2w": kwargs["camera_poses"],
        }
        params["camera_poses_scale"] = float(f"{kwargs['camera_poses_scale']:.5g}")
        params["prompt_expansion_mode"] = _prompt_expansion_mode(
            kwargs.get("enable_prompt_expansion", True)
        )
        return params
