# ⚖️ Bias Auditor for Everyday AI Content Tools

**Bias Auditor** is a Micro SaaS prototype designed to audit AI-generated content (text and images) for ethical bias. It targets content creators, SMBs, and educators who need to ensure their AI-assisted content is inclusive, fair, and humane.

## 🌟 Key Features

- **Text Bias Scanner**: Detects gender, race, age, and cultural stereotypes using linguistic patterns.
- **Vision Auditor (Mock)**: Scans images for representation diversity and visual sentiment.
- **Quantum-Inspired Fairness**: Utilizes Qiskit-based entropy to generate diverse output variations, reducing deterministic bias.
- **Ethics Dashboard**: Interactive visualization of bias scores (0-100) and severity heatmaps.
- **Humane Fix Suggestions**: Actionable recommendations (e.g., "Change 'he' to 'they'") to improve inclusivity.
- **Exportable Reports**: Generate professional PDF and JSON reports for compliance or client records.
- **Educational Guide**: Includes a "Humane AI in Content Creation" ebook template.

## 🛠️ Tech Stack

- **UI**: Streamlit
- **Logic**: Python, Regex
- **Quantum**: Qiskit (with Aer simulator)
- **Data Viz**: Plotly, Pandas
- **Reporting**: fpdf2

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- [Optional] Qiskit (for quantum-inspired features)

### Installation

1. Clone the repository or download the files.
2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

### Running the App

Start the Streamlit dashboard:

```bash
streamlit run app.py
```

## 📄 Core Prompt ("Master Prompt")

A high-fidelity **Master Prompt** is included in the project artifacts ([MASTER_PROMPT.md](.gemini/antigravity/brain/85eaa400-4732-4420-9001-9f4de74a6e32/MASTER_PROMPT.md)). This prompt can be used to configure LLMs (like GPT-4 or Gemini) to act as the audit engine for this SaaS.

## 📂 Project Structure

- `app.py`: Main Streamlit application.
- `bias_engine.py`: Text scanning logic.
- `vision_engine.py`: Image assessment logic.
- `quantum_logic.py`: Quantum entropy generation.
- `report_generator.py`: PDF/JSON report creation.
- `humane_ai_guide.md`: Educational ebook content.

---
© 2026 Bias Auditor SaaS - Built for Inclusivity.
