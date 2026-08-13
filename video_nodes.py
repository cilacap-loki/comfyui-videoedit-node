import torch

class VideoMerger:
    @classmethod
    def INPUT_TYPES(s):
        return {
            "required": {
                "video1": ("IMAGE",),
                "video2": ("IMAGE",),
            },
            "optional": {
                "video3": ("IMAGE",),
                "video4": ("IMAGE",),
                "video5": ("IMAGE",),
            }
        }
    
    RETURN_TYPES = ("IMAGE",)
    RETURN_NAMES = ("merged_video",)
    FUNCTION = "merge"
    CATEGORY = "Video Edit"

    def merge(self, video1, video2, video3=None, video4=None, video5=None):
        # Kumpulkan semua video yang tidak None ke dalam list
        videos = [v for v in [video1, video2, video3, video4, video5] if v is not None]
        
        # Validasi resolusi: semua video harus memiliki resolusi spasial yang sama (H, W, C)
        # Tensor image/video di ComfyUI berbentuk [Batch/Frame, H, W, Channels]
        base_shape = videos[0].shape[1:]
        for i, v in enumerate(videos[1:], start=2):
            if v.shape[1:] != base_shape:
                raise ValueError(f"Resolusi atau format video ke-{i} tidak sama dengan video pertama: {base_shape} vs {v.shape[1:]}")
        
        # Gabungkan semua video pada dimensi ke-0 (Batch/Frame dimension)
        merged = torch.cat(videos, dim=0)
        return (merged,)
