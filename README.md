# Federated Learning Across Hospitals with Non-IID Data

## Project Overview

This research investigates the performance of federated learning algorithms across hospitals with non-IID healthcare data. The study evaluates predictive performance, hospital-level performance disparities, convergence, and communication costs.

## Datasets

| Dataset | Hospitals | Samples |
|---|---:|---:|
| Fed-Heart-Disease | 4 | 740 |
| Fed-ISIC2019 | 6 | 23,247 |

Both datasets are obtained through the FLamby benchmark, with ISIC2019 images retrieved from the ISIC Archive.

## Evaluated Methods

- Local-only Training
- Centralized Training
- FedAvg
- FedProx
- SCAFFOLD

## Experimental Configuration

- Random seeds: 42, 123, 2026
- Communication rounds: 30
- Local epochs per round: 1
- Baseline training epochs: 30
- Optimizer: SGD
- Learning rate: 0.01
- FedProx coefficient: 0.01
- Client participation: 100%

## Models

- **Fed-Heart-Disease:** Logistic regression model.
- **Fed-ISIC2019:** Frozen pretrained MobileNetV2 feature extractor with a trainable linear classifier.

## Main Results

| Method | Heart Mean Accuracy (%) | Heart Worst-Client Accuracy (%) | ISIC Mean Balanced Accuracy (%) |
|---|---:|---:|---:|
| Local-only | 71.75 | 65.00 | 39.42 |
| Centralized | 72.45 | 62.96 | 36.38 |
| FedAvg | 71.93 | 62.31 | 31.31 |
| FedProx | 71.93 | 62.31 | 31.33 |
| SCAFFOLD | 71.98 | 66.92 | 33.09 |

## Key Findings

- SCAFFOLD improves worst-client accuracy on Fed-Heart-Disease.
- SCAFFOLD achieves the highest mean balanced accuracy among the federated methods on Fed-ISIC2019.
- FedAvg and FedProx demonstrate similar performance under the selected experimental configuration.
- Federated learning does not consistently outperform Local-only or Centralized training.
- SCAFFOLD requires approximately twice the communication cost of FedAvg and FedProx.

## Running the Experiments

1. Clone or download this repository.
2. Open the Jupyter notebooks in Google Colab.
3. Install the required dependencies.
4. Prepare the datasets according to the notebook instructions.
5. Update the dataset and Google Drive paths where necessary.
6. Execute the notebook cells sequentially.

GPU acceleration is recommended for ISIC2019 feature extraction.

## Repository Files

- `Federated_Learning_Healthcare.ipynb`: Heart disease experiments.
- `Federated_Learning_ISIC2019.ipynb`: Skin lesion classification experiments.

## Data Availability

The datasets are available through:

- FLamby: https://github.com/owkin/FLamby
- ISIC Archive: https://www.isic-archive.com/

Raw datasets are not redistributed through this repository.

## Limitations

The experiments use a limited number of datasets, random seeds, and communication rounds. The implementation provides a controlled FLamby-based comparison rather than an exact replication of the original benchmark.

## Author

Kainat Ishaq

Advanced Machine Learning — Research Project, 2026.
