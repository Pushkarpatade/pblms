# PlantGuard AI - plant-disease guidance demo

A Gradio interface prototype that accepts an image and presents curated plant-disease guidance. The current script includes a static advice catalogue and a demo flow; it does not train or validate a diagnostic model.

## Architecture

```text
Gradio Blocks UI
        |
Demo image-analysis handler
        |
Curated disease/advice catalogue
```

`finaldone33.py` is the application entry point. It also attempts to retrieve a public dataset path for demonstration; that download is not evidence that a classifier was trained.

## Run context

The script contains notebook-style install commands. Use it in a disposable notebook environment with the required packages installed rather than treating it as a production service.

## Limitations

Outputs are educational examples, not reliable diagnosis or pesticide recommendations. Confirm plant-health decisions with a qualified local agricultural advisor.
