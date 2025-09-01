import os

def save_image(img, page: int, panel: int) -> str:
    path = f"data/images/page_{page}/panel_{panel}.png"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path)
    return path
