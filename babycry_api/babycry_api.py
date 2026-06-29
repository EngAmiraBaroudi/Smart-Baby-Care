from fastapi import FastAPI, UploadFile, File
import numpy as np
import joblib
import librosa
import os
import tempfile
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# تحميل الموديل والمعالجات
model_path = "voting_clf_noHungry.pkl"
scaler_path = "scaler_rf_noHungry.pkl"
encoder_path = "label_encoder_rf_noHungry.pkl"

model = joblib.load(model_path)
scaler = joblib.load(scaler_path)
label_encoder = joblib.load(encoder_path)

# دالة استخراج الميزات
def extract_features_enhanced(file_path, sr=22050, duration=2.5, n_mfcc=40):
    try:
        y, sr = librosa.load(file_path, sr=sr, duration=duration)
        if len(y) == 0 or np.abs(y).mean() < 0.001:
            return None

        mfcc = librosa.feature.mfcc(y=y, sr=sr, n_mfcc=n_mfcc)
        if mfcc.shape[1] < 9:
            return None

        spectral_bandwidth = librosa.feature.spectral_bandwidth(y=y, sr=sr)
        rmse = librosa.feature.rms(y=y)
        tonnetz = librosa.feature.tonnetz(y=y, sr=sr)

        feature_vector = np.hstack([
            mfcc.mean(axis=1), mfcc.std(axis=1),
            librosa.feature.delta(mfcc).mean(axis=1),
            librosa.feature.delta(mfcc, order=2).mean(axis=1),
            librosa.feature.chroma_stft(y=y, sr=sr).mean(axis=1),
            librosa.feature.spectral_centroid(y=y, sr=sr).mean(),
            librosa.feature.spectral_rolloff(y=y, sr=sr).mean(),
            librosa.feature.zero_crossing_rate(y=y).mean(),
            spectral_bandwidth.mean(),
            rmse.mean(),
            tonnetz.mean(axis=1)
        ])
        return feature_vector
    except Exception as e:
        print(f" خطأ في استخراج الميزات: {e}")
        return None

@app.get("/")
def read_root():
    return {"message": "Baby Cry API is working!"}

@app.post("/analyze-cry/")
async def analyze_cry(file: UploadFile = File(...)):
    # احفظ الملف مؤقتا
    with tempfile.NamedTemporaryFile(delete=False, suffix=".wav") as tmp:
        tmp.write(await file.read())
        tmp_path = tmp.name

    # استخرج الميزات
    features = extract_features_enhanced(tmp_path)

    # احذف الملف المؤقت
    os.remove(tmp_path)

    if features is None:
        return {"error": "لم يتمكن النظام من استخراج الميزات من الملف."}

    # تجهيز الميزات للنموذج
    features_scaled = scaler.transform([features])
    predicted_index = model.predict(features_scaled)[0]
    predicted_label = label_encoder.inverse_transform([predicted_index])[0]

    return {
        "predicted_label": predicted_label
    }
