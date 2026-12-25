import gradio as gr
from transformers import pipeline

pipe = pipeline(
    "automatic-speech-recognition",
    model="openai/whisper-small"
)


def transcribe(audio):
    result = pipe(
        audio,
        generate_kwargs={"language": "persian"}
    )
    return result["text"]


demo = gr.Interface(
    fn=transcribe,
    inputs=gr.Audio(sources="microphone", type="filepath"),
    outputs="text",
    title="Persian Speech Recognition"
)

demo.launch()
