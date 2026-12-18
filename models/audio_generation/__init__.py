from .music import (
    CassetteAIMusicGenerationModel,
    ElevenLabsMusicGenerationModel,
    Lyria35MusicGenerationModel,
    MiniMaxMusic3GenerationModel,
    MiniMaxMusicGenerationModel,
    MusicGenerationModel,
    StableAudio25MusicGenerationModel,
    StableAudio3MusicGenerationModel,
)
from .sfx import (
    CassetteAISoundEffectsGenerationModel,
    ElevenLabsSoundEffectsGenerationModel,
    SoundEffectsGenerationModel,
    StableAudio3SoundEffectsGenerationModel,
)
from .speech import (
    ElevenLabsSpeechGenerationModel,
    ElevenLabsV3SpeechGenerationModel,
    GeminiFlashTTSModel,
    InworldTTSModel,
    KokoroSpeechGenerationModel,
    MiniMaxHDSpeechGenerationModel,
    MiniMaxSpeechGenerationModel,
    SpeechGenerationModel,
    XAISpeechGenerationModel,
)

__all__ = [
    # Speech
    "SpeechGenerationModel",
    "ElevenLabsSpeechGenerationModel",
    "MiniMaxSpeechGenerationModel",
    "KokoroSpeechGenerationModel",
    "ElevenLabsV3SpeechGenerationModel",
    "XAISpeechGenerationModel",
    "GeminiFlashTTSModel",
    "InworldTTSModel",
    "MiniMaxHDSpeechGenerationModel",
    # Music
    "MusicGenerationModel",
    "ElevenLabsMusicGenerationModel",
    "MiniMaxMusicGenerationModel",
    "StableAudio25MusicGenerationModel",
    "CassetteAIMusicGenerationModel",
    "MiniMaxMusic3GenerationModel",
    "StableAudio3MusicGenerationModel",
    "Lyria35MusicGenerationModel",
    # SFX
    "SoundEffectsGenerationModel",
    "ElevenLabsSoundEffectsGenerationModel",
    "CassetteAISoundEffectsGenerationModel",
    "StableAudio3SoundEffectsGenerationModel",
]
