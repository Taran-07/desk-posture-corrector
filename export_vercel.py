"""Run after every retrain:  python export_vercel.py   (copy new model.json here first) -> rewrites api/predict.py"""
t = open("predict_template.py").read().replace("__MODEL__", open("model.json").read())
open("api/predict.py", "w").write(t); print("api/predict.py written")
