from diffusers import StableDiffusionPipeline

# Specify where to cache the model
CACHE_DIR = "models/sd-1-2"

# Download and cache the entire pipeline locally
pipe = StableDiffusionPipeline.from_pretrained(
    "stabilityai/stable-diffusion-1-2-base",
    cache_dir=CACHE_DIR
)

print(f"Model cached to {CACHE_DIR}")
