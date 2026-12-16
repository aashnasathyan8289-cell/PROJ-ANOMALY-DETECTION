from flask import Flask, render_template, request
import numpy as np
import joblib
from tensorflow.keras.models import load_model

app = Flask(__name__)

# Load models once when server starts
model = load_model("cnn_lstm_epoch2_train96.34_val99.61.keras")
encoder = load_model("feature_encoder.keras")
scaler = joblib.load("scaler.pkl")
label_encoder = joblib.load("label_encoder.pkl")


@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    confidence = None

    if request.method == "POST":
        try:
            features = [
                float(request.form["packet_rate"]),
                float(request.form["byte_rate"]),
                float(request.form["avg_pkt_size"]),
                float(request.form["flow_duration"]),
                float(request.form["inter_arrival_time"]),
                float(request.form["jitter"]),
                float(request.form["burstiness"]),
                float(request.form["unique_dst_ips"]),
                float(request.form["conn_attempts"]),
                float(request.form["failed_conn_rate"]),
                float(request.form["cpu_usage"]),
                float(request.form["memory_usage"]),
                float(request.form["power_draw"])
            ]

            sample = np.array(features).reshape(1, -1)

            # Preprocess
            sample_scaled = scaler.transform(sample)
            sample_encoded = encoder.predict(sample_scaled, verbose=0)
            sample_seq = sample_encoded.reshape((1, sample_encoded.shape[1], 1))

            # Predict
            pred_probs = model.predict(sample_seq, verbose=0)
            pred_class = int(np.argmax(pred_probs, axis=1)[0])
            confidence = float(np.max(pred_probs) * 100)
            prediction = label_encoder.inverse_transform([pred_class])[0]

        except:
            prediction = "Invalid input. Please enter correct numeric values."

    return render_template("index.html", prediction=prediction, confidence=confidence)


if __name__ == "__main__":
    app.run(debug=True)
