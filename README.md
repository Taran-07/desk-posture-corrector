# Desk Posture Corrector - Vercel version
public/index.html = frontend (webcam + MediaPipe pose in browser). api/predict.py = Python serverless backend (MLP inference).
Retrain locally (posture_corrector/train.py) -> copy model.json here -> python export_vercel.py -> git push (Vercel redeploys).
