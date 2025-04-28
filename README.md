# Intrusion-Detection-System
The project is based on Intrusion detection System.

Intrusion Detection Dashboard is a Flask-based web application that empowers security analysts and enthusiasts to quickly visualize and detect network intrusions from packet‐level log data. Users simply upload a CSV of network features (38 numeric fields + protocol/service/flag), and behind the scenes


1. Preprocessing & Feature Engineering
   - Numeric fields are standardized, categorical fields one-hot encoded (expanding to 122 features)  
   - Data aligned to saved feature schema  

2. Dimensionality Reduction (PCA) 
   - Principal Component Analysis reduces 122 features down to 20 key components  

3. Classification (Random Forest)  
   - A pre-trained Random Forest model classifies each record as Normal or Attack  

4. Interactive Dashboard  
   - Summary cards: total packets, counts & rate of attacks  
   - Plotly charts: attack vs. normal pie, prediction counts, protocol & service distributions  
   - DataTables table: searchable, sortable, paginated results  
   - Polished UI with Google Fonts, Font Awesome icons, gradient backgrounds, animations, and toast notifications  

Overall, this project demonstrates a full ML‐powered pipeline—from data ingestion through PCA and classification to an end-user visualization—packaged in a sleek, responsive web interface ready for local use or cloud deployment.


Repository Structure 

ids-dashboard/
├── app.py
├── model/
│   ├── rrf_model.pkl
│   ├── pca_model.pkl
│   └── pca_input_columns.pkl
├── templates/
│   └── dashboard.html
├── static/
│   └── style.css
├── uploads/              # stores user‐uploaded CSVs
├── test_data/            # sample CSVs (raw + PCA‐ready)
├── requirements.txt
└── README.md





