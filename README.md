# 🌡️ Smart Weather Prediction System (99.7% Accuracy)

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![Gradio](https://img.shields.io/badge/UI-Gradio-orange.svg)](https://gradio.app/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

نظام متطور للتنبؤ بدرجات الحرارة يعتمد على تعلم الآلة وهندسة الميزات المتقدمة لتحقيق دقة استثنائية.

## 🌟 أبرز المميزات (Highlights)

- **دقة عالية جداً:** تقليل الخطأ المطلق (MAE) إلى **0.34** درجة مئوية فقط.
- **هندسة ميزات فيزيائية:** دمج ميزات الـ Lags مع مؤشر الحرارة (Heat Index).
- **واجهة مستخدم ذكية:** واجهة تفاعلية تدعم جلب الموقع الجغرافي (Geolocation) تلقائياً.
- **تحليل دوري:** معالجة البيانات الزمنية باستخدام الترميز الموسمي والدوري (Cyclical Encoding).

## 🛠️ البناء التقني (Tech Stack)

- **الموديل:** Random Forest Regressor.
- **المكتبات:** `scikit-learn`, `pandas`, `numpy`, `joblib`.
- **الواجهة:** `Gradio` مع دعم `JavaScript` لجلب الإحداثيات.

## 📊 النتائج النهائية (Model Performance)

| المقياس (Metric)              | القيمة (Value) |
| :---------------------------- | :------------- |
| **MAE** (Mean Absolute Error) | **0.34 °C**    |
| **R² Score**                  | **0.997**      |
| **Inference Time**            | **< 10ms**     |

## 🚀 كيفية التشغيل (Usage)

1. قم بتحميل المستودع (Clone):
   ```bash
   git clone [https://github.com/aymanalbaidhi/Smart-Weather-Prediction.git](https://github.com/aymanalbaidhi/Smart-Weather-Prediction)
   ```
