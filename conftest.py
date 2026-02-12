import pytest
from pathlib import Path


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    """Configurar grabación de video para todos los tests"""
    # Crear directorio para videos
    videos_dir = Path(__file__).parent / "videos"
    videos_dir.mkdir(exist_ok=True)
    
    return {
        **browser_context_args,
        "record_video_dir": str(videos_dir),
    }
