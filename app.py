from flask import Flask, request, render_template, redirect, url_for
import pandas as pd
import os
import joblib
import plotly.express as px

app = Flask(__name__)
UPLOAD_FOLDER = 'uploads'
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

# Load models
model = joblib.load("model/rrf_model.pkl")
pca = joblib.load("model/pca_model.pkl")
pca_input_cols = joblib.load("model/pca_input_columns.pkl")

# Ensure uploads directory exists
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

def preprocess_log(file_path):
    df = pd.read_csv(file_path)
    original_df = df.copy()

    if df.shape[1] == len(pca_input_cols):
        df = df.reindex(columns=pca_input_cols, fill_value=0)
        transformed = pca.transform(df)
        return transformed, original_df

    for col in ['protocol_type', 'service', 'flag']:
        if col not in df.columns:
            df[col] = 'dummy'

    numerical_cols = ['duration', 'src_bytes', 'dst_bytes', 'land', 'wrong_fragment', 'urgent', 'hot',
                      'num_failed_logins', 'logged_in', 'num_compromised', 'root_shell', 'su_attempted',
                      'num_root', 'num_file_creations', 'num_shells', 'num_access_files', 'num_outbound_cmds',
                      'is_host_login', 'is_guest_login', 'count', 'srv_count', 'serror_rate', 'srv_serror_rate',
                      'rerror_rate', 'srv_rerror_rate', 'same_srv_rate', 'diff_srv_rate', 'srv_diff_host_rate',
                      'dst_host_count', 'dst_host_srv_count', 'dst_host_same_srv_rate', 'dst_host_diff_srv_rate',
                      'dst_host_same_src_port_rate', 'dst_host_srv_diff_host_rate', 'dst_host_serror_rate',
                      'dst_host_srv_serror_rate', 'dst_host_rerror_rate', 'dst_host_srv_rerror_rate']

    df[numerical_cols] = (df[numerical_cols] - df[numerical_cols].mean()) / df[numerical_cols].std()
    df[numerical_cols] = df[numerical_cols].fillna(0)
    df = pd.get_dummies(df, columns=['protocol_type', 'service', 'flag'])
    df = df.reindex(columns=pca_input_cols, fill_value=0)
    transformed = pca.transform(df)

    return transformed, original_df

@app.route('/', methods=['GET', 'POST'])
def dashboard():
    prediction_data = None
    pie_chart = None
    bar_chart = None
    protocol_chart = None
    service_chart = None
    summary = {}

    if request.method == 'POST':
        file = request.files['logfile']
        if file:
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(file_path)

            X, original_df = preprocess_log(file_path)
            preds = model.predict(X)

            original_df['prediction'] = preds
            prediction_data = original_df.to_dict(orient='records')

            summary['total'] = len(preds)
            summary['attacks'] = int((preds == 1).sum())
            summary['normal'] = int((preds == 0).sum())

            pie_data = pd.DataFrame({"label": ["Attack", "Normal"], "value": [summary['attacks'], summary['normal']]})
            pie_chart = px.pie(pie_data, names='label', values='value', title='Traffic Distribution')
            pie_chart = pie_chart.to_html(full_html=False)

            bar_chart = px.histogram(original_df, x='prediction', title='Prediction Count')
            bar_chart = bar_chart.to_html(full_html=False)

            if 'protocol_type' in original_df.columns:
                protocol_chart_obj = px.histogram(original_df, x='protocol_type', title='Protocol Distribution')
                protocol_chart = protocol_chart_obj.to_html(full_html=False)

            if 'service' in original_df.columns:
                service_chart_obj = px.histogram(original_df, x='service', title='Service Distribution')
                service_chart = service_chart_obj.to_html(full_html=False)

    return render_template('dashboard.html', prediction_data=prediction_data,
                           pie_chart=pie_chart, bar_chart=bar_chart,
                           protocol_chart=protocol_chart, service_chart=service_chart,
                           summary=summary)

if __name__ == '__main__':
    app.run(debug=True)
