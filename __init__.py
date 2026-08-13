from .video_nodes import VideoMerger

NODE_CLASS_MAPPINGS = {
    "VideoMerger": VideoMerger,
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "VideoMerger": "Merge Videos",
}

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']
