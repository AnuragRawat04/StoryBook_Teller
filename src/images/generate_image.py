from diffusers import StableDiffusionPipeline
import torch

# Load from local cache (no remote calls)
pipe = StableDiffusionPipeline.from_pretrained(
    "models/sd-v1-5",  # or your model path
    # torch_dtype=torch.float16  # REMOVE this line
).to("cpu")
pipe.enable_attention_slicing()


pipe.enable_attention_slicing()

def generate_panel_image(description: str, traits: str):
    prompt = f"{description}, featuring {traits}, simple comic line art"
    return pipe(prompt, height=512, width=512).images[0]
