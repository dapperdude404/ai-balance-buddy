import io
import pandas as pd
from matplotlib.figure import Figure
from matplotlib.backends.backend_pdf import FigureCanvasPdf
from train import generate

def assessment_pdf(score, probabilities):
    fig=Figure(figsize=(8.27,11.69))
    fig.text(.1,.92,"AI Balance Buddy 3.0",fontsize=23,weight="bold")
    fig.text(.1,.86,f"Illustrative balance score: {score}/100",fontsize=16)
    fig.text(.1,.80,"Synthetic research demonstration. Not a diagnosis.",fontsize=11)
    ax=fig.add_axes([.18,.38,.72,.34])
    ax.barh(["Low reliance","Moderate reliance","High reliance"],probabilities)
    ax.set_xlim(0,1)
    ax.set_xlabel("Model probability")
    fig.text(.1,.23,"Model trained on synthetic cluster-derived labels.\nNo external student validation. No causal conclusions.\nUse for exploratory self-reflection only.",fontsize=11)
    out=io.BytesIO()
    FigureCanvasPdf(fig).print_pdf(out)
    return out.getvalue()

def synthetic_csv(n=400,seed=42):
    if not 1<=n<=10000: raise ValueError("Invalid sample count")
    frame=generate(n=n,seed=seed).copy()
    frame.insert(0,"data_origin","synthetic")
    return frame.to_csv(index=False).encode("utf-8")
