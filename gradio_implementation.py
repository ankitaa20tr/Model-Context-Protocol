import gradio as gr
def letter_Counter(word: str, letter: str) -> str:
    """
    Count no.of occurences of a letter in word.
    Args:
        word (str) : Input text to search
        letter (str) : letter to search for
    Returns:
        int: The no.of times letter appears in the text
    """
    word = word.lower()
    letter = letter.lower()
    count = word.count(letter)
    return count

# standard gradio interface
demo = gr.Interface(
    fn=letter_Counter,
    inputs=["textbox", "textbox"],
    outputs="number",
    title="Letter Counter",
    description="Enter text and letter to count"
)

if __name__ == "__main__":
    demo.launch(mcp_server=True)

