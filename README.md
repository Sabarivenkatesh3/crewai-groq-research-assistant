# 🚀 CrewAI Groq Research Assistant

[![Python](https://img.shields.io/badge/Python-3.11-blue)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)

A Python-based research assistant using **CrewAI** and **Groq LLM** to automatically research topics and generate blog-style summaries. This project is ideal for demonstrating practical AI, multi-agent workflows, and automated content generation.

---

## ✨ Features

- Accepts a research topic as input.
- Generates a concise, well-structured blog post (~300–500 words).
- Demonstrates a **CrewAI multi-agent workflow** for automated tasks.
- Integrates the **Groq LLM** for fast and efficient topic research.
- Ready for further automation and GitHub showcase.

---

## 📂 Project Structure

crewai-groq-research-assistant/
│
├─ .venv/                 # Python virtual environment (ignored in GitHub)
├─ main.py                # Main script to run the research assistant
├─ requirements.txt       # Python dependencies
├─ .gitignore             # File to exclude sensitive files like .env
├─ README.md              # Project documentation
└─ .env                   # Your Groq API key (DO NOT push!)

---

## ⚡ Installation

1.  **Clone the repository:**

    ```bash
    git clone [https://github.com/YOUR_USERNAME/crewai-groq-research-assistant.git](https://github.com/YOUR_USERNAME/crewai-groq-research-assistant.git)
    cd crewai-groq-research-assistant
    ```

2.  **Create a virtual environment:**

    ```bash
    python -m venv .venv
    ```

3.  **Activate the environment:**

    * **Windows (PowerShell):**
        ```powershell
        .\.venv\Scripts\Activate.ps1
        ```
    * **macOS / Linux:**
        ```bash
        source .venv/bin/activate
        ```

4.  **Install dependencies:**

    ```bash
    pip install -r requirements.txt
    ```

5.  **Add your Groq API key in the `.env` file:**

    ```bash
    GROQ_API_KEY=your_api_key_here
    ```

---

## 🏃 Usage

1.  **Run the assistant from your terminal:**

    ```bash
    python main.py
    ```

2.  **Enter a research topic when prompted.**

3.  **Wait for the output:** The assistant will generate a concise, researched blog post directly in your terminal.

### Example:

**Prompt:**
Enter the research topic: AI trends in 2025

**Output:**

A well-structured summary with recent AI developments, concise insights, and key trends will be displayed.

The AI landscape is undergoing significant transformations in 2025, driven by technological advancements, societal needs, and economic investments. Several key trends are expected to shape the industry, including the increased adoption of edge AI, which enables data processing and analysis at the edge of the network, reducing latency and improving real-time decision-making. This technology is particularly useful in applications such as smart homes, cities, and industrial automation, where swift and accurate data analysis is crucial.

Another notable trend is the rise of Explainable AI (XAI), which provides insights into how AI models arrive at their predictions, making them more trustworthy and accountable. As AI becomes more integrated into daily life, the need for transparency in AI decision-making processes is becoming increasingly important, especially in high-stakes applications like healthcare, finance, and law.

The field of Natural Language Processing (NLP) is also experiencing significant advancements, with the development of more sophisticated language models like transformer architectures. This is enabling AI to become increasingly proficient in understanding and generating human-like language, which is expected to improve chatbots, virtual assistants, and content generation tools.

Furthermore, the growing importance of AI ethics is a key concern in 2025, with a greater emphasis on developing guidelines and regulations to ensure that AI systems are fair, transparent, and do not exacerbate existing biases. Additionally, AI is transforming the healthcare sector by improving diagnosis accuracy, streamlining clinical workflows, and enabling personalized medicine.

Other notable trends include the expansion of AI in healthcare, increased use of computer vision, the emergence of quantum AI, and the use of AI for cybersecurity. Autonomous systems, such as drones, robots, and self-driving cars, are also expected to improve in 2025, with advancements in AI enabling greater autonomy and decision-making capabilities.

Finally, investment in AI research is expected to continue growing in 2025, driven by governments, corporations, and venture capitalists. This investment will fuel further innovations and breakthroughs in AI, leading to new applications and use cases that can transform industries and society. Overall, the AI landscape in 2025 is characterized by a mix of technological advancements, societal needs, and economic investments, and is expected to have a significant impact on various industries and aspects of our lives.

---

## 📝 Notes

- Ensure your Groq account supports the models used in the script. You can check the available models in your [Groq Models](https://console.groq.com/docs/models) dashboard.
- The `.venv` and `.env` files are automatically ignored by GitHub for security, thanks to the `.gitignore` file.
- This project can be expanded to include web scraping, automated posting, or multi-topic research workflows.
