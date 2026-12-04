# LangChain Question Answering Chains

A Python project containing four document question-answering chain strategies:
**Stuff**, **Map-Reduce**, **Refine**, and **Map-Rerank**. The chain-building
implementation and prompt templates are based on the six Python files supplied
for this project, arranged as an importable Python package.

> **Note:** This is a reusable module plus a small demonstration script, not a
> standalone chatbot or web application. The demo calls the OpenAI API and
> requires an API key.

## Features

- **Stuff:** sends all supplied document content together to the language model.
- **Map-Reduce:** extracts information from document chunks and combines the
  intermediate results into a final answer.
- **Refine:** creates an initial answer and updates it as additional document
  context is processed.
- **Map-Rerank:** generates an answer for each document and selects based on
  the score returned by the prompt.

## Project structure

```text
langchain-qa/
├── question_answering_chains/
│   ├── __init__.py
│   ├── chain.py
│   ├── stuff_prompt.py
│   ├── refine_prompts.py
│   ├── map_rerank_prompt.py
│   └── map_reduce_prompt.py
├── main.py
├── requirements.txt
├── .env.example
├── .gitignore
├── LICENSE
└── README.md
```

## Requirements

- Python 3.9 or newer
- An OpenAI API key to run the included example
- Internet access for installing packages and calling the model API

## Setup (Windows PowerShell)

Open the project folder in VS Code, then run:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and add your API key:

```text
OPENAI_API_KEY=your_api_key_here
```

The example reads the key from the environment. To set it in the current
PowerShell terminal without an additional package:

```powershell
$env:OPENAI_API_KEY = "your_api_key_here"
```

Never commit your real API key or `.env` file to GitHub.

## Run the example

```powershell
python main.py
```

The example uses `gpt-4o-mini` with a short sample context and the `stuff`
chain. API usage may incur charges according to your OpenAI account.

## Use the chain loader

```python
from langchain_core.documents import Document
from langchain_openai import ChatOpenAI
from question_answering_chains.chain import load_qa_chain

documents = [
    Document(page_content="Your source text goes here.")
]

llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)
qa_chain = load_qa_chain(llm, chain_type="stuff")

result = qa_chain.invoke({
    "input_documents": documents,
    "question": "Ask a question about the source text"
})

print(result["output_text"])
```

Supported `chain_type` values are `stuff`, `map_reduce`, `refine`, and
`map_rerank`.

## Important implementation note

The prompt modules included in `question_answering_chains/` are used by this
project's `chain.py`. The project pins a compatible LangChain 0.2 dependency
set because this implementation uses the classic chain classes such as
`LLMChain` and `StuffDocumentsChain`. These classic APIs are deprecated in
newer LangChain releases; this repository is intended as a learning/example
project and may need migration for newer major versions.

## Troubleshooting

- **`requirements.txt` not found:** make sure the VS Code terminal is opened
  in the outer project folder (the folder containing `main.py`).
- **`OPENAI_API_KEY` missing:** set the environment variable in the same
  terminal before running `python main.py`.
- **Package/import errors:** activate `.venv` and run `pip install -r requirements.txt`.
- **PowerShell activation blocked:** run
  `Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`, then activate
  the environment again.

## License

MIT. See [LICENSE](LICENSE).
