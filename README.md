# 🎓 AI Academic Assistant Chatbot

An AI-powered academic assistant that helps students find answers to their questions using their own course materials (PDFs), through text or voice interaction.

Instead of relying on general knowledge, the chatbot retrieves relevant passages from course documents and uses Google Gemini to generate context-based answers. Each response includes references to the original sources (module, file, and page number).

## ✨ Features

- 📚 **Document Management:** Automatically processes and indexes PDF course materials.
- 🔎 **Semantic Search:** Finds relevant content based on meaning rather than exact keywords.
- 🧠 **RAG-Based Responses:** Generates answers grounded in retrieved course content.
- 🗂️ **Module Filtering:** Restricts searches to a specific academic module.
- 📎 **Source References:** Displays the module, file name, and page number for each answer.
- 🎤 **Voice Interaction:** Ask questions using a microphone in French, English, or Arabic.
- 💬 **Conversation Memory:** Maintains recent conversation history for follow-up questions.
- 🌍 **Multilingual Support:** Uses multilingual embeddings to understand French, English, and Arabic.

## 🏗️ Architecture

```text
       Student (Text or Voice)
                |
                v
        Streamlit Interface
                |
                v
       Speech-to-Text (Optional)
                |
                v
        Text Embeddings
                |
                v
     Semantic Search (ChromaDB)
                |
                v
       Retrieve Top 4 Passages
                |
                v
    Gemini LLM + Context + History
                |
                v
       Answer + Source References
```

## 🛠️ Technologies Used

| Component | Technology |
|---|---|
| User Interface | Streamlit |
| Programming Language | Python |
| PDF Processing | pypdf |
| Embeddings | Sentence Transformers |
| Vector Database | ChromaDB |
| Language Model | Google Gemini |
| Voice Recognition | SpeechRecognition, PyAudio |
| Environment Configuration | python-dotenv |

## 📁 Project Structure

```text
academic-assistant-chatbot/
│
├── cours/                  # PDF course materials
│   └── Exemple_Module/
│
├── app.py                  # Streamlit interface
├── ingestion.py            # Document processing and indexing
├── rag.py                  # Retrieval and answer generation
├── voice.py                # Voice recognition
├── requirements.txt        # Project dependencies
├── .env                    # API key configuration
├── .gitignore
└── README.md
```

## 🚀 Installation & Setup

### 1. Prerequisites

- Python 3.10 or 3.11
- A microphone (for voice interaction)
- A Google Gemini API key.

Get your API key from [Google AI Studio](https://aistudio.google.com/apikey).

### 2. Clone the Repository

```bash
git clone https://github.com/athinaa2/academic-assistant-chatbot.git

cd academic-assistant-chatbot
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

On Windows, if PyAudio installation fails:

```bash
pip install pipwin
pipwin install pyaudio
```

### 4. Configure the API Key

Create a `.env` file in the project root directory:

```env
GEMINI_API_KEY=your_api_key_here
```

**Important:** Never share or commit your API key.

### 5. Add Your Course Materials

Place your PDF files inside the `cours/` directory, organized by module:

```text
cours/
├── Python/
│   └── course1.pdf
└── UML/
    └── chapter1.pdf
```

The folder name is used as the module name in the application.

### 6. Build the Document Database

```bash
python ingestion.py
```

Run this command again whenever you add new course materials.

### 7. Launch the Application

```bash
streamlit run app.py
```

## ⚙️ Configuration

Some parameters can be adjusted to customize the application:

| Parameter | File | Description |
|---|---|---|
| `TAILLE_MORCEAU` / `CHEVAUCHEMENT` | `ingestion.py` | Text chunk size and overlap |
| `SEUIL_DISTANCE` | `rag.py` | Relevance threshold for retrieved passages |
| `FOURNISSEUR` | `rag.py` | AI provider selection |
| `MODELE_GEMINI` | `rag.py` | Gemini model configuration |

## ⚠️ Current Limitations

- Scanned PDFs containing images are not currently supported (OCR is not implemented).
- Voice recognition and Gemini require an Internet connection.
- Gemini's free tier has usage limits.
- AI-generated answers may contain errors, so users should verify important information against their original course materials.

## 🔮 Future Improvements

- OCR support for scanned PDF documents.
- Offline speech recognition using Whisper.
- Text-to-speech for voice responses.
- Direct PDF uploads through the interface.
- Answer quality evaluation using a test dataset.

## 👩‍💻 Author

**Alae Haqiq**

Data Engineering Student — FST Tangier

[GitHub Profile](https://github.com/athinaa2)
