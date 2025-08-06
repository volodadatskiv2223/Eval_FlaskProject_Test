# main.py - Hauptdatei (nur ~50 Zeilen)
from flask import Flask, render_template, request, jsonify
import os

# Module importieren
from data_handler import DataHandler
from file_generator import FileGenerator

# Konfiguration
ENABLE_NAVIGATION_SIDEBAR = True

app = Flask(__name__)
data_handler = DataHandler()
file_generator = FileGenerator(enable_navigation=ENABLE_NAVIGATION_SIDEBAR)

@app.route('/')
def index():
    """Hauptseite der Anamnese-App"""
    # CSV zu JSON konvertieren wenn nötig
    if not os.path.exists('Daten.json') or os.path.getmtime('A2App.csv') > os.path.getmtime('Daten.json'):
        data_handler.csv_to_json()
    
    return render_template('index.html')

@app.route('/api/anamnese-data')
def get_anamnese_data():
    """API-Endpunkt zum Abrufen der Anamnese-Daten"""
    return jsonify(data_handler.get_anamnese_data())

@app.route('/api/save-anamnese', methods=['POST'])
def save_anamnese():
    """API-Endpunkt zum Speichern der Anamnese-Daten"""
    result = data_handler.save_anamnese(request.json)
    return jsonify(result)

@app.route('/api/patients')
def get_patients():
    """Liste aller gespeicherten Patienten-Anamnesen"""
    return jsonify(data_handler.get_patients())

@app.route('/api/a1app-data')
def get_a1app_data():
    """API-Endpunkt zum Abrufen der A1App-Daten"""
    return jsonify(data_handler.get_a1app_data())

@app.route('/api/save-a2app', methods=['POST'])
def save_a2app():
    """API-Endpunkt zum Speichern der A2App-Daten"""
    result = data_handler.save_a2app(request.json)
    return jsonify(result)

if __name__ == '__main__':
    # App-Dateien erstellen
    file_generator.create_all_files()
    
    print("Flask-App wurde erfolgreich erstellt!")
    print("Starte Server auf http://localhost:5000")
    print("\nHINWEIS: Stellen Sie sicher, dass 'A2App.csv' im gleichen Verzeichnis liegt!")
    
    app.run(debug=True)