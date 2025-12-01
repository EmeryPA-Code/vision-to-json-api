# 🤖 SmartDoc API: Multimodal Extraction Engine (Vision-to-JSON)

## 🌟 Value Proposition
This project implements a **Multimodal AI Integration** system designed to automate the conversion of **unstructured documents** (invoices, receipts, handwritten forms) into clean, validated, structured **JSON** data, ready for immediate database storage or analytics.

This engine addresses a critical business need—reducing manual data entry and leveraging cutting-edge LLMs to perform reliable **Document Intelligence**.

## 🎯 Key Differentiators for AI Engineering
This project demonstrates proficiency in the modern AI/ML application stack:

* **Robust Data Quality:** Utilizes **Pydantic** schema validation to enforce a strict JSON output, minimizing AI hallucinations and ensuring data integrity—a critical requirement for production systems.
* **High-Performance Backend:** Built with **FastAPI** for fast, asynchronous API handling and automatic documentation (Swagger UI).
* **Multimodal Capability:** Leverages **GPT-4o Vision** to process visual data (images/scans), going beyond text-only models and classical OCR.

## 🛠️ Tech Stack
| Component | Tool | Rationale |
| :--- | :--- | :--- |
| **Backend API** | **FastAPI** | Chosen for its speed, automatic data serialization, and built-in interactive documentation. |
| **Data Validation** | **Pydantic** | Essential for defining data contracts and ensuring the AI output strictly adheres to the desired schema. |
| **AI Model** | **GPT-4o (Vision)** | The core intelligence for visual understanding and data extraction from complex documents. |
| **Utilities** | Python, `python-dotenv`, `python-multipart` | Core development and environment management. |

## 📐 System Architecture (Core Pipeline)
The system exposes a single, robust endpoint: `POST /extract`.

1.  **Input:** An image file (e.g., JPEG, PNG, or PDF) is received by the FastAPI endpoint.
2.  **Encoding:** The file is converted to Base64 format.
3.  **AI Invocation:** The Base64 image and a strict **System Prompt** (including the desired JSON structure) are sent to the GPT-4o API.
4.  **Validation Layer:** The raw JSON response from the LLM is immediately passed to the **Pydantic** `InvoiceData` schema for structural validation.
5.  **Output:** A clean, ready-to-use JSON object is returned (`HTTP 200 OK`) or a detailed validation error is raised (`HTTP 422 Unprocessable Entity`).

## ⚙️ How to Run Locally

### 1. Prerequisites
* Python 3.8+
* An OpenAI API Key

### 2. Setup
1.  Clone the repository: `git clone [YOUR_REPO_URL]`
2.  Install dependencies: `pip install -r requirements.txt`
3.  Create a `.env` file in the root directory and add your key:
    ```
    OPENAI_API_KEY=sk-your-key-here
    ```

### 3. Execution
Start the Uvicorn server:
```bash
python main.py