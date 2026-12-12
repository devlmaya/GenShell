from Bio.SeqUtils import gc_fraction
import matplotlib.pyplot as plt

def procesar_gc(record):
    return f"{gc_fraction(record.seq):.2f}"

def procesar_complemento(record):
    return record.seq.complement()

def procesar_transcripcion(record):
    return record.seq.transcribe()

def procesar_traduccion(record):
    return record.seq.translate()

def procesar_inversa(record):
    return record.seq.reverse_complement()

def grafica_gc(record):
    gc_val = gc_fraction(record.seq) * 100
    fig, ax = plt.subplots(layout="constrained")
    barras = ax.bar(["Secuencia Actual"], [gc_val], color = "skyblue", width = "0.4")
    ax.set_title(f"Porcentaje de GC - {record.id}")
    ax.set_ylabel("Porcentaje (%)")
    ax.set_ylim(0, 100)
    ax.bar_label(barras, fmt="%.2f%%", padding=3)
    plt.show()
