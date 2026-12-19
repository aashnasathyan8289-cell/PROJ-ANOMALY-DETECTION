# IoT Attack Detector

A deep learning-based IoT network anomaly and attack detection system built with TensorFlow/Keras and served through a Flask web application. It combines an Autoencoder for feature compression with a 1D CNN-LSTM classifier to detect and categorize IoT traffic into four classes: **Normal**, **DDoS**, **Data Exfiltration**, and **Port Scan**.

## Screenshots

### Input Form
![IoT Attack Detector Home](home.jpeg)

### Prediction Result
![Prediction Result](prediction.jpeg)

## Overview

The detection pipeline consists of three stages:

1. **Preprocessing (`StandardScaler`)**: Normalizes the 13 input network and device telemetry features.
2. **Feature Encoding (`Autoencoder`)**: Compresses the 13 scaled features into a 16-dimensional latent representation (`feature_encoder.keras`).
3. **Sequence Classification (`CNN + LSTM`)**: Reshapes the encoded representation and passes it through a 1D Convolutional layer, MaxPooling, Dropout, and an LSTM layer to classify traffic (`cnn_lstm_epoch2_train96.34_val99.61.keras`).

## Dataset & Features

The model is trained on `CONTENTS/Bot_IoT_dataset.csv` containing **100,000 samples** across 4 balanced classes (25,000 samples each), split 80/20 into training (80,000) and test (20,000) sets.

### Input Features (13)

| Feature | Description |
| :--- | :--- |
| `packet_rate` | Number of packets transmitted per second |
| `byte_rate` | Number of bytes transmitted per second |
| `avg_pkt_size` | Average packet size in bytes |
| `flow_duration` | Duration of the network flow |
| `inter_arrival_time` | Time between consecutive packets |
| `jitter` | Variation in packet arrival times |
| `burstiness` | Traffic burst intensity |
| `unique_dst_ips` | Count of unique destination IP addresses |
| `conn_attempts` | Total connection attempts |
| `failed_conn_rate` | Ratio of failed connection attempts |
| `cpu_usage` | Device CPU utilization (%) |
| `memory_usage` | Device memory utilization (%) |
| `power_draw` | Device power consumption |

### Target Classes

- `DDoS`
- `Data Exfiltration`
- `Normal`
- `Port Scan`

## Model Performance

Evaluated on the held-out test set (20,000 samples):

- **Training Accuracy:** 96.34%
- **Test Accuracy:** 99.61%

## Project Structure

```text
ANOMALY_NW/
├── app.py                                      # Flask web application
├── home.jpeg                                   # Web UI input form screenshot
├── prediction.jpeg                             # Prediction result screenshot
├── cnn_lstm_epoch2_train96.34_val99.61.keras   # Trained CNN-LSTM classifier
├── feature_encoder.keras                       # Trained Autoencoder encoder
├── scaler.pkl                                  # Fitted StandardScaler
├── label_encoder.pkl                           # Fitted LabelEncoder
├── CONTENTS/
│   ├── Bot_IoT_dataset.csv                     # Raw dataset
│   ├── Bot_IoT_dataset_encoded.csv             # Label-encoded dataset
│   ├── eda.ipynb                               # Exploratory data analysis & label encoding
│   └── training.ipynb                          # Autoencoder & CNN-LSTM training notebook
├── static/
│   └── images/
│       └── img5.jpg                            # UI background image
└── templates/
    └── index.html                              # Web interface template
```

## Getting Started

### Prerequisites

- Python 3.9+
- `pip`

### Installation

1. Clone the repository:

   ```bash
   git clone <your-repo-url>
   cd ANOMALY_NW
   ```

2. (Optional) Create and activate a virtual environment:

   ```bash
   python -m venv venv
   # Windows
   venv\Scripts\activate
   # Linux / macOS
   source venv/bin/activate
   ```

3. Install the required packages:

   ```bash
   pip install flask numpy pandas scikit-learn tensorflow joblib
   ```

### Running the Web App

Start the Flask server:

```bash
python app.py
```

Open your browser and go to `http://127.0.0.1:5000`, enter the 13 traffic and device metrics, and click **Predict Attack** to view the predicted class and confidence score.

## Training from Scratch

To reproduce the preprocessing and training steps:

1. Run [CONTENTS/eda.ipynb](CONTENTS/eda.ipynb) to inspect the dataset and generate `Bot_IoT_dataset_encoded.csv` and `label_encoder.pkl`.
2. Run [CONTENTS/training.ipynb](CONTENTS/training.ipynb) to fit `scaler.pkl`, train the Autoencoder (`feature_encoder.keras`), and train the CNN-LSTM model.
