import gradio as gr
import joblib
import pandas as pd
from geopy.geocoders import Nominatim

# 1. تحميل الموديل والقائمة
model_package = joblib.load('weather_final_package.pkl')
model = model_package['model']
features_list = model_package['features']

# 2. دالة تحويل الإحداثيات إلى اسم مدينة (Geocoding العكسي)
def get_city_name(lat, lon):
    try:
        # استخدام Nominatim لجلب بيانات العنوان
        geolocator = Nominatim(user_agent="weather_app_project")
        location = geolocator.reverse(f"{lat}, {lon}", language='ar')
        address = location.raw['address']
        # محاولة جلب المدينة أو البلدة أو الولاية بالترتيب
        city = address.get('city', address.get('town', address.get('state', 'مكان غير معروف')))
        country = address.get('country', '')
        return f"📍 {city}، {country}"
    except:
        return "⚠️ لم يتم تحديد الموقع"

# 3. دالة التنبؤ المحدثة
def predict_weather(humidity, pressure, wind_speed, temp_lag_1, season, lat, lon):
    # إعداد البيانات للموديل
    season_map = {'Winter': 1, 'Spring': 2, 'Summer': 3, 'Autumn': 4}
    season_encoded = season_map[season]
    heat_index = temp_lag_1 * (1 + (humidity / 100))
    
    data = {
        'Humidity': [humidity], 'Pressure': [pressure], 'Wind_Speed': [wind_speed],
        'Latitude': [lat], 'Longitude': [lon], 'heat_index': [heat_index],
        'season_encoded': [season_encoded], 'temp_lag_1': [temp_lag_1]
    }
    
    df = pd.DataFrame(data)
    for col in features_list:
        if col not in df.columns:
            df[col] = temp_lag_1
            
    prediction = model.predict(df[features_list])[0]
    
    # تحديد الحالة
    status = "🌡️ جو معتدل"
    if prediction > 35: status = "🔥 جو حار جداً"
    elif prediction < 10: status = "❄️ جو بارد"

    # جلب اسم المدينة لعرضه مع النتيجة أيضاً
    city_info = get_city_name(lat, lon)
    
    return f"{prediction:.2f} °C", status, city_info

# 4. كود JavaScript لجلب الموقع من المتصفح
get_location_js = """
function() {
    return new Promise((resolve, reject) => {
        navigator.geolocation.getCurrentPosition(
            (position) => {
                resolve([position.coords.latitude, position.coords.longitude]);
            },
            (error) => {
                resolve([25.76, -80.19]); 
            }
        );
    });
}
"""

# 5. بناء الواجهة باستخدام Gradio
with gr.Blocks(theme=gr.themes.Soft()) as demo:
    gr.Markdown("# 🌍 نظام التنبؤ الذكي بموقعك الحالي")
    gr.Markdown("قم بتحديد موقعك للحصول على توقعات دقيقة لدرجة الحرارة خلال الساعة القادمة.")
    
    with gr.Row():
        lat_input = gr.Number(label="خط العرض (Lat)", value=25.76)
        lon_input = gr.Number(label="خط الطول (Lon)", value=-80.19)
        btn_loc = gr.Button("📍 حدد موقعي تلقائياً")

    # خانة لعرض اسم المدينة المكتشفة
    city_display = gr.Textbox(label="المدينة والمنطقة المكتشفة", interactive=False, placeholder="سيظهر اسم المدينة هنا...")

    with gr.Row():
        with gr.Column():
            h_input = gr.Slider(0, 100, label="الرطوبة (%)", value=50)
            p_input = gr.Number(label="الضغط الجوي", value=1013.0)
            w_input = gr.Number(label="سرعة الرياح", value=5.0)
            t_lag_input = gr.Number(label="حرارة الساعة السابقة", value=25.0)
        
        with gr.Column():
            s_input = gr.Dropdown(["Winter", "Spring", "Summer", "Autumn"], label="الفصل", value="Summer")
            
    btn_predict = gr.Button("توقع درجة الحرارة الآن", variant="primary")
    
    with gr.Row():
        output_temp = gr.Textbox(label="درجة الحرارة المتوقعة للساعة القادمة")
        output_status = gr.Textbox(label="حالة الطقس المتوقعة")

    # --- التفاعلات (Events) ---
    
    # 1. عند الضغط على زر الموقع: جلب الإحداثيات ثم تحديث اسم المدينة
    btn_loc.click(None, None, [lat_input, lon_input], js=get_location_js).then(
        fn=get_city_name, inputs=[lat_input, lon_input], outputs=city_display
    )

    # 2. تحديث اسم المدينة تلقائياً إذا قام المستخدم بتعديل الأرقام يدوياً
    lat_input.change(fn=get_city_name, inputs=[lat_input, lon_input], outputs=city_display)
    lon_input.change(fn=get_city_name, inputs=[lat_input, lon_input], outputs=city_display)

    # 3. زر التنبؤ النهائي
    btn_predict.click(fn=predict_weather, 
                      inputs=[h_input, p_input, w_input, t_lag_input, s_input, lat_input, lon_input], 
                      outputs=[output_temp, output_status, city_display])

if __name__ == "__main__":
    demo.launch()