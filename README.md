# Speech Recognition using Hugging Face

A local speech recognition project built with **Python**, **Hugging Face Transformers**, and **OpenAI Whisper**. The project uses Whisper Small to convert speech into text and aims to support Persian speech transcription.


## Features

- Speech-to-text transcription using Whisper Small.
- Local model inference without relying on an external speech recognition API.
- Persian language selection during transcription.
- Audio preprocessing, including stereo-to-mono conversion and resampling to 16 kHz.
- Beam search decoding to explore alternative transcription candidates.
- Command-line testing of audio recordings.
- Gradio interface for interacting with the speech recognition system.


## Technologies Used

- **Python 3.12.10**
- **PyTorch**
- **Hugging Face Transformers**
- **OpenAI Whisper Small**
- **Gradio**
- **Librosa**
- **SoundFile**
- **FFmpeg**


## Project Structure

```text
Persian-Speech-Recognition/
│
├── .venv/
│
├── test_whisper.py
├── sample.wav
├── requirements.txt
└── README.md
```


## Installation

### 1. Clone the repository

```bash
git clone https://github.com/Matin-python/Persian-Speech-Recognition.git
cd Persian-Speech-Recognition
```

### 2. Create a virtual environment

```bash
py -3.12 -m venv .venv
```

Activate it on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install PyTorch

The project initially uses CPU inference.

```bash
pip install torch --index-url https://download.pytorch.org/whl/cpu
```

### 4. Install the remaining dependencies

```bash
pip install transformers gradio accelerate soundfile librosa
```

### 5. Install FFmpeg

FFmpeg is required for certain audio-loading operations.

On Windows, you can install it using:

```powershell
winget install --id Gyan.FFmpeg -e
```

Restart your terminal after installation and verify it:

```bash
ffmpeg -version
```


## Usage

### 1. Prepare an audio file

Place your audio recording in the project directory and name it `sample.wav`.

The initial tests use WAV recordings containing Persian speech.

### 2. Run the transcription script

```bash
python test_whisper.py
```

The first execution downloads the Whisper Small model from Hugging Face. Subsequent executions can use the locally cached model.

### 3. Transcription example

Reference sentence:

```text
سلام یک دو سه تست میکنیم ببینیم فارسی متوجه میشه یا نه
```

The script returns the recognized text.


## Model Information

This project uses:

**[OpenAI Whisper Small](https://huggingface.co/openai/whisper-small)**

Whisper is a multilingual automatic speech recognition model capable of transcribing speech in multiple languages.

| Property | Description |
|---|---|
| Model | Whisper Small |
| Parameters | Approximately 244 million |
| Task | Automatic Speech Recognition |
| Framework | PyTorch |
| Model Library | Hugging Face Transformers |
| Initial Execution | CPU |

The model is downloaded from Hugging Face and runs locally on the computer.





## Requirements


## Future improvements


## contribution

text me if you have any question 


## License

This project is licensed under the MIT License.

## Author

**Mohammad Reza Bakhshandeh**

Interested in Python, Machine Learning, Deep Learning, Computer Vision, Artificial Intelligence, and Game Development.
