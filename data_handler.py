# data_handler.py - Handles all data operations (~150 lines)
import pandas as pd
import json
import os
import csv
import time
from collections import OrderedDict
import glob

class DataHandler:
    def __init__(self):
        self.json_file = 'Daten.json'
        self.csv_file = 'A2App.csv'
    
    def csv_to_json(self):
        """Конvertiert die CSV-Datei in eine strukturierte JSON-Datei"""
        # CSV einlesen mit korrekten Parametern für A2App.csv
        df = pd.read_csv(self.csv_file, 
                         sep=',',  # Komma als Trennzeichen für A2App.csv
                         encoding='utf-8',
                         quotechar='"',
                         engine='python',
                         on_bad_lines='warn')
        
        # Liste für die Reihenfolge der Bereiche
        bereich_order = []
        structured_data = {}
        
        for _, row in df.iterrows():
            bereich = row['Bereich']
            if pd.isna(bereich) or bereich.strip() == '':
                continue
                
            # Bereich zur Reihenfolge hinzufügen
            if bereich not in bereich_order:
                bereich_order.append(bereich)
                
            if bereich not in structured_data:
                structured_data[bereich] = []
            
            # Item erstellen für A2App.csv Format
            item = self._create_item_from_a2app_row(row)
            
            # Nur aktive Items hinzufügen
            if item['aktiv']:
                structured_data[bereich].append(item)
        
        # JSON speichern mit expliziter Reihenfolge
        self._save_json(bereich_order, structured_data)
        
        return structured_data
    
    def _create_item_from_a2app_row(self, row):
        """Erstellt ein Item-Dictionary aus einer A2App.csv-Zeile"""
        # ID generieren - alle Sonderzeichen entfernen
        item_id = (str(row['Merkmal']).lower()
                   .replace(' ', '_')
                   .replace('?', '')
                   .replace('[', '')
                   .replace(']', '')
                   .replace(':', '')
                   .replace(',', '')
                   .replace('(', '')
                   .replace(')', '')
                   .replace('/', '_')
                   .replace('"', '')
                   .replace("'", '')
                   .replace('.', '')
                   .replace('ä', 'ae')
                   .replace('ö', 'oe')
                   .replace('ü', 'ue')
                   .replace('ß', 'ss'))
        
        # Antwortmöglichkeiten parsen
        antwortmoeglichkeiten = []
        if pd.notna(row['Antwortmöglichkeiten']):
            antwortmoeglichkeiten = [opt.strip() for opt in str(row['Antwortmöglichkeiten']).split(';')]
        
        return {
            'id': item_id,
            'merkmal': str(row['Merkmal']),
            'merkmalbeschreibung': str(row['Merkmalbeschreibung']) if pd.notna(row['Merkmalbeschreibung']) else '',
            'antworttyp': str(row['FieldType']) if pd.notna(row['FieldType']) else 'Text',
            'antwortmoeglichkeiten': antwortmoeglichkeiten,
            'antwort': str(row['Antwort']) if pd.notna(row['Antwort']) and str(row['Antwort']) != '0' else '',
            'showAlter': str(row['AgeTag']) != 'nein' if pd.notna(row['AgeTag']) else False,
            'showSkala': False,  # A2App hat keine Skala-Spalte
            'alter': str(row['Age']) if pd.notna(row['Age']) else '',
            'skala': '',  # Leer für A2App
            'aktiv': str(row['aktiv']) == 'aktiv' if pd.notna(row['aktiv']) else True,
            'infotextPatient': str(row['Infotext Patient']) if pd.notna(row['Infotext Patient']) and str(row['Infotext Patient']) != '0' else '',
            'infoTherapeut': str(row['Info Therapeut']) if pd.notna(row['Info Therapeut']) and str(row['Info Therapeut']) != '0' else ''
        }

    def _create_item_from_row(self, row):
        """Erstellt ein Item-Dictionary aus einer CSV-Zeile"""
        # ID generieren - alle Sonderzeichen entfernen
        item_id = (row['Merkmal'].lower()
                   .replace(' ', '_')
                   .replace('?', '')
                   .replace('[', '')
                   .replace(']', '')
                   .replace(':', '')
                   .replace(',', '')
                   .replace('(', '')
                   .replace(')', '')
                   .replace('/', '_')
                   .replace('"', '')
                   .replace("'", '')
                   .replace('.', '')
                   .replace('ä', 'ae')
                   .replace('ö', 'oe')
                   .replace('ü', 'ue')
                   .replace('ß', 'ss'))
        
        # Antwortmöglichkeiten parsen
        antwortmoeglichkeiten = []
        if pd.notna(row['Antwortmöglichkeiten']):
            antwortmoeglichkeiten = [opt.strip() for opt in row['Antwortmöglichkeiten'].split(';')]
        
        return {
            'id': item_id,
            'merkmal': row['Merkmal'],
            'merkmalbeschreibung': row['Merkmalbeschreibung'] if pd.notna(row['Merkmalbeschreibung']) else '',
            'antworttyp': row['Antworttyp'] if pd.notna(row['Antworttyp']) else 'Text',
            'antwortmoeglichkeiten': antwortmoeglichkeiten,
            'antwort': str(row['Antwort']) if pd.notna(row['Antwort']) and row['Antwort'] != 0 else '',
            'showAlter': row['AlterTag'] != 'nein' if pd.notna(row['AlterTag']) else False,
            'showSkala': row['SkalaTag'] != 'nein' if pd.notna(row['SkalaTag']) else False,
            'alter': str(row['Alter']) if pd.notna(row['Alter']) else '',
            'skala': str(row['Skala']) if pd.notna(row['Skala']) else '',
            'aktiv': row['aktiv'] == 'aktiv' if pd.notna(row['aktiv']) else True,
            'infotextPatient': str(row['Infotext Patient']) if pd.notna(row['Infotext Patient']) and row['Infotext Patient'] != 0 else '',
            'infoTherapeut': str(row['Info Therapeut']) if pd.notna(row['Info Therapeut']) and row['Info Therapeut'] != 0 else ''
        }
    
    def _save_json(self, bereich_order, structured_data):
        """Speichert die Daten als JSON mit korrekter Reihenfolge"""
        with open(self.json_file, 'w', encoding='utf-8') as f:
            # Liste statt Dict für garantierte Reihenfolge
            ordered_data = []
            for bereich in bereich_order:
                if bereich in structured_data and structured_data[bereich]:
                    ordered_data.append({
                        "name": bereich,
                        "items": structured_data[bereich]
                    })
            
            json.dump(ordered_data, f, ensure_ascii=False, indent=2)
    
    def get_anamnese_data(self):
        """Lädt und gibt die Anamnese-Daten zurück"""
        if not os.path.exists(self.json_file):
            self.csv_to_json()
            
        with open(self.json_file, 'r', encoding='utf-8') as f:
            return json.load(f)
    
    def save_anamnese(self, data):
        """Speichert die Anamnese-Daten"""
        patient_id = data.get('patientId', 'default')
        filename = f'anamnese_{patient_id}.json'
        
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(data['anamneseData'], f, ensure_ascii=False, indent=2)
        
        # Optional: CSV aktualisieren
        self.update_csv_from_json(data['anamneseData'])
        
        return {
            'status': 'success',
            'message': 'Anamnese erfolgreich gespeichert',
            'filename': filename
        }
    
    def update_csv_from_json(self, json_data):
        """Aktualisiert die CSV-Datei mit den Daten aus JSON"""
        df = pd.read_csv(self.csv_file, sep=';', encoding='utf-8')
        
        for bereich, items in json_data.items():
            for item in items:
                mask = (df['Bereich'] == bereich) & (df['Merkmal'] == item['merkmal'])
                if mask.any():
                    df.loc[mask, 'Antwort'] = item.get('antwort', '')
                    df.loc[mask, 'Alter'] = item.get('alter', '')
                    df.loc[mask, 'Skala'] = item.get('skala', '')
        
        df.to_csv('Daten_updated.csv', sep=';', index=False, encoding='utf-8')
    
    def get_patients(self):
        """Gibt Liste aller gespeicherten Patienten zurück"""
        files = glob.glob('anamnese_*.json')
        patients = []
        for file in files:
            patient_id = file.replace('anamnese_', '').replace('.json', '')
            patients.append({
                'id': patient_id,
                'filename': file,
                'modified': os.path.getmtime(file)
            })
        return patients
    def get_a1app_data(self):
        """Lädt und gibt die A1App-Daten zurück"""
        try:
            df = pd.read_csv('A1App.csv', encoding='utf-8')
            
            # Konvertierung zu strukturierten Daten ähnlich wie bei A2App
            bereich_order = []
            structured_data = {}
            
            for _, row in df.iterrows():
                bereich = row['Bereich']
                if pd.isna(bereich) or bereich.strip() == '':
                    continue
                    
                if bereich not in bereich_order:
                    bereich_order.append(bereich)
                    
                if bereich not in structured_data:
                    structured_data[bereich] = []
                
                # Item erstellen für A1App.csv Format
                item = self._create_item_from_a1app_row(row)
                
                # Nur aktive Items hinzufügen
                if item['aktiv']:
                    structured_data[bereich].append(item)
            
            # Gleiche Struktur wie andere APIs zurückgeben
            ordered_data = []
            for bereich in bereich_order:
                if bereich in structured_data and structured_data[bereich]:
                    ordered_data.append({
                        "name": bereich,
                        "items": structured_data[bereich]
                    })
            
            return ordered_data
        except Exception as e:
            print(f"Fehler beim Laden von A1App.csv: {e}")
            return []
    
    def _create_item_from_a1app_row(self, row):
        """Erstellt ein Item-Dictionary aus einer A1App.csv-Zeile"""
        # ID generieren
        item_id = (str(row['Merkmal']).lower()
                   .replace(' ', '_')
                   .replace('?', '')
                   .replace('[', '')
                   .replace(']', '')
                   .replace(':', '')
                   .replace(',', '')
                   .replace('(', '')
                   .replace(')', '')
                   .replace('/', '_')
                   .replace('"', '')
                   .replace("'", '')
                   .replace('.', '')
                   .replace('ä', 'ae')
                   .replace('ö', 'oe')
                   .replace('ü', 'ue')
                   .replace('ß', 'ss'))
        
        # Antwortmöglichkeiten parsen
        antwortmoeglichkeiten = []
        if pd.notna(row['Antwortmöglichkeiten']):
            antwortmoeglichkeiten = [opt.strip() for opt in str(row['Antwortmöglichkeiten']).split(';')]
        
        return {
            'id': item_id,
            'merkmal': str(row['Merkmal']),
            'merkmalbeschreibung': str(row['Merkmalbeschreibung']) if pd.notna(row['Merkmalbeschreibung']) else '',
            'antworttyp': str(row['FieldType']) if pd.notna(row['FieldType']) else 'Text',
            'antwortmoeglichkeiten': antwortmoeglichkeiten,
            'antwort': str(row['Antwort']) if pd.notna(row['Antwort']) and str(row['Antwort']) != '0' else '',
            'showAlter': str(row['AlterTag']) != 'nein' if pd.notna(row['AlterTag']) else False,
            'showSkala': False,  # A1App hat keine Skala-Spalte
            'alter': str(row['Alter']) if pd.notna(row['Alter']) else '',
            'skala': '',  # Leer für A1App
            'aktiv': str(row['aktiv']) == 'aktiv' if pd.notna(row['aktiv']) else True,
            'infotextPatient': str(row['Infotext Patient']) if pd.notna(row['Infotext Patient']) and str(row['Infotext Patient']) != '0' else '',
            'infoTherapeut': str(row['Info Therapeut']) if pd.notna(row['Info Therapeut']) and str(row['Info Therapeut']) != '0' else ''
        }
    def save_a2app(self, data):
        """Speichert die A2App-Daten als CSV"""
        if not data:
            return {'status': 'error', 'message': 'Keine Daten zum Speichern'}
        
        try:
            # Backup der ursprünglichen Datei erstellen
            if os.path.exists('A2App.csv'):
                backup_name = f'A2App_backup_{int(os.time.time())}.csv'
                os.rename('A2App.csv', backup_name)
            
            # Konvertierung der strukturierten Daten zurück zu CSV-Format
            rows = []
            for section in data:
                section_name = section['name']
                for item in section['items']:
                    row = {
                        'Bereich': section_name,
                        'Merkmal': item['merkmal'],
                        'Merkmalbeschreibung': item.get('merkmalbeschreibung', ''),
                        'FieldType': item.get('antworttyp', 'Text'),
                        'ContentType': '',  # Falls nicht vorhanden
                        'Age': item.get('alter', ''),
                        'AgeTag': 'ja' if item.get('showAlter', False) else 'nein',
                        'Antwort': item.get('antwort', ''),
                        'Antwortmöglichkeiten': ';'.join(item.get('antwortmoeglichkeiten', [])),
                        'aktiv': 'aktiv' if item.get('aktiv', True) else 'inaktiv',
                        'Infotext Patient': item.get('infotextPatient', ''),
                        'Info Therapeut': item.get('infoTherapeut', ''),
                        '04_A2_Referenz': ''  # Falls nicht vorhanden
                    }
                    rows.append(row)
            
            # CSV schreiben
            with open('A2App_updated.csv', 'w', encoding='utf-8', newline='') as f:
                fieldnames = ['Bereich', 'Merkmal', 'Merkmalbeschreibung', 'FieldType', 'ContentType', 
                             'Age', 'AgeTag', 'Antwort', 'Antwortmöglichkeiten', 'aktiv', 
                             'Infotext Patient', 'Info Therapeut', '04_A2_Referenz']
                writer = csv.DictWriter(f, fieldnames=fieldnames)
                writer.writeheader()
                writer.writerows(rows)
            
            return {'status': 'success', 'message': 'Daten erfolgreich in A2App_updated.csv gespeichert'}
        except Exception as e:
            return {'status': 'error', 'message': f'Fehler beim Speichern: {str(e)}'}