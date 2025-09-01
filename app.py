import streamlit as st
from src.story.generate_text import generate_story
from src.graph.character_graph import register_characters, get_traits
from src.images.generate_image import generate_panel_image
from src.images.utils import save_image
from src.layout.make_page import build_page
from src.layout.assemble_pdf import create_pdf

st.title("AI Comic Storybook Generator")

prompt = st.text_input("Story prompt:")
char_input = st.text_area(
    "Characters and traits (JSON):",
    value='{"Alice":"curious girl","Pippin":"small blue bird"}'
)

if st.button("Generate Storybook"):
    try:
        characters = eval(char_input)
        register_characters(characters)
    except Exception:
        st.error("Invalid character JSON.")
        st.stop()

    raw_story_msg = generate_story(prompt, ", ".join(characters.keys()))
    raw_story = raw_story_msg.content   # extract text
    pages = raw_story.split("Page ")[1:]


    total_panels = len(pages) * 3  # Adjust if your panels per page differ
    progress = st.progress(0)
    count = 0

    page_image_paths = []
    for page_idx, page_text in enumerate(pages, start=1):
        panels = page_text.strip().split("Panel ")[1:]
        img_paths, texts = [], []
        for panel_idx, panel in enumerate(panels, start=1):
            desc = panel.split(":", 1)[1].strip()

            char = list(characters.keys())[panel_idx % len(characters)]
            traits = get_traits(char)
            img = generate_panel_image(desc, traits)
            img_path = save_image(img, page_idx, panel_idx)
            img_paths.append(img_path)
            texts.append(desc)

            # Update progress bar after each panel
            count += 1
            progress.progress(count / total_panels)

        page_img_path = build_page(img_paths, texts, page_idx)
        page_image_paths.append(page_img_path)
        st.image(page_img_path, caption=f"Page {page_idx}", use_column_width=True)

    # Create PDF and show download button after all pages processed
    pdf_path = create_pdf(page_image_paths)  # creates and saves PDF file

    with open(pdf_path, "rb") as f:
        pdf_bytes = f.read()  # read entire file into memory

    st.download_button(
        label="Download PDF",
        data=pdf_bytes,          # pass bytes, not file handle
        file_name="storybook.pdf",
        mime="application/pdf"
    )