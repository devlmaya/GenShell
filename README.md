# 🧬 GenShell

A lightweight command-line interface (CLI) tool built in **Python** for fast genetic sequence analysis and visualization.

## ✨ Features

* **Flexible Input:** Analyze manually entered DNA sequences or load standard **FASTA** files (`.fasta`, `.fna`).
* **Core Molecular Analysis:**
  1. **GC Content:** Calculates the Guanine-Cytosine percentage.
  2. **Complement:** Generates the complementary DNA strand.
  3. **Transcription:** Converts DNA sequences directly into RNA.
  4. **Translation:** Translates nucleotide sequences into amino acid chains (proteins).
  5. **Reverse:** Generates the reversed sequence.
  6. **Data Visualization:** Renders a statistical chart of the GC content using **Matplotlib**.

## 🛠️ Requirements

* Python 3.10 or higher
* [Biopython](https://biopython.org/)
* [Matplotlib](https://matplotlib.org/)

## 🚀 Installation & Usage

1. **Clone the repository:**
   ```bash
   git clone https://github.com/your-username/GenShell.git
   cd GenShell
   ```

2. **Install dependencies:**
   ```bash
   pip install biopython matplotlib
   ```

3. **Run the application:**
   ```bash
   python main.py
   ```

## 💻 Workflow Example

1. Upon launch, choose whether to load a FASTA file (`s`) or paste a DNA sequence manually (`n`).
2. Select one of the numbered options from the menu to print the analysis in the console or open the chart window.

## 📄 License

This project is open for educational purposes and bioinformatics exploration.
