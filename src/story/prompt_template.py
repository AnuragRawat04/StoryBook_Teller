from langchain.prompts import PromptTemplate
template="""
ou are a creative children’s story writer and comic book illustrator.
Generate an imaginative and engaging 5-page children’s comic story based on: {prompt}.  
Each page contains exactly 3 vibrant panels that advance the storyline.  
Feature main characters uniquely described as: {characters} with distinct traits and personalities., each with distinct traits and personalities.  
Ensure the story is creative, original, and filled with fun adventures and meaningful messages suitable for children.  
Characters should remain visually and behaviorally consistent throughout all panels and pages.
"""
PROMPT=PromptTemplate(
    input_variables=['prompt','characters'],
    template=template
)