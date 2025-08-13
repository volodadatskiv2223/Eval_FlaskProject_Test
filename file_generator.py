# file_generator.py - Generates all static files (~200 lines)
import os

class FileGenerator:
    def __init__(self, enable_navigation=True):
        self.enable_navigation = enable_navigation
    
    def create_all_files(self):
        """Erstellt alle notwendigen App-Dateien"""
        # Ordner erstellen
        os.makedirs('templates', exist_ok=True)
        os.makedirs('static/css', exist_ok=True)
        os.makedirs('static/js', exist_ok=True)
        
        # Dateien erstellen
        self._create_html()
        self._create_css()
        self._create_js()
    
    def _create_html(self):
        """Erstellt die HTML-Vorlage"""
        # Bestehende Datei NIEMALS überschreiben
        target_path = 'templates/index.html'
        if os.path.exists(target_path):
            # Zur Transparenz eine kurze Nachricht ausgeben
            print(f"Überspringe Erstellung von {target_path} (bereits vorhanden)")
            return
        html_content = '''<!DOCTYPE html>
<html lang="de">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Anamnese App</title>
    <link rel="stylesheet" href="{{ url_for('static', filename='css/styles.css') }}">
</head>
<body>
    <div class="container">
        <div class="header-section">
            <h1>Anamnese Erfassung</h1>
            <div class="patient-info">
                <div class="patient-field">
                    <label for="patient-id">Patienten-ID</label>
                    <input type="text" id="patient-id" placeholder="z.B. P12345" value="P12345">
                </div>
                <div class="patient-field">
                    <label for="patient-name">Name</label>
                    <input type="text" id="patient-name" placeholder="Vor- und Nachname">
                </div>
                <div class="patient-field">
                    <label for="patient-birthdate">Geburtsdatum</label>
                    <input type="date" id="patient-birthdate" onchange="calculateAge()">
                </div>
                <div class="patient-field">
                    <label for="patient-age">Alter</label>
                    <div class="age-display" id="patient-age">-</div>
                </div>
                <div class="patient-field">
                    <label for="patient-plz">PLZ</label>
                    <input type="text" id="patient-plz" placeholder="PLZ" maxlength="5">
                </div>
                <div class="patient-field">
                    <label for="patient-city">Stadt</label>
                    <input type="text" id="patient-city" placeholder="Stadt">
                </div>
                <div class="patient-field">
                    <label for="patient-insurance">Versicherung</label>
                    <select id="patient-insurance">
                        <option value="">Bitte wählen</option>
                        <option value="GKV">GKV (Gesetzlich)</option>
                        <option value="PKV">PKV (Privat)</option>
                        <option value="Selbstzahler">Selbstzahler</option>
                    </select>
                </div>
            </div>
        </div>
        <div id="loading" class="loading">Lade Anamnese-Daten...</div>
        <div id="sections-container" style="display: none;"></div>
    </div>

    <!-- Save Button -->
    <button class="save-button" onclick="saveData()">Speichern</button>

    <!-- Popup -->
    <div class="overlay" onclick="closePopup()"></div>
    <div class="popup">
        <div class="popup-header">
            <div class="popup-title" id="popup-title"></div>
            <button class="popup-close" onclick="closePopup()">×</button>
        </div>
        <div class="popup-content" id="popup-content"></div>
    </div>

    <script>
        // Alter berechnen
        function calculateAge() {
            const birthdate = document.getElementById('patient-birthdate').value;
            const ageDisplay = document.getElementById('patient-age');
            
            if (birthdate) {
                const today = new Date();
                const birth = new Date(birthdate);
                let age = today.getFullYear() - birth.getFullYear();
                const monthDiff = today.getMonth() - birth.getMonth();
                
                if (monthDiff < 0 || (monthDiff === 0 && today.getDate() < birth.getDate())) {
                    age--;
                }
                
                ageDisplay.textContent = age + ' Jahre';
            } else {
                ageDisplay.textContent = '-';
            }
        }
    </script>
    <script src="{{ url_for('static', filename='js/app.js') }}"></script>
</body>
</html>'''
        
        # Navigation hinzufügen wenn aktiviert
        if self.enable_navigation:
            try:
                from navigation_sidebar import get_navigation_html
                nav_html = get_navigation_html()
                html_content = html_content.replace('</body>', nav_html + '\n</body>')
            except ImportError:
                print("WARNUNG: navigation_sidebar.py nicht gefunden.")
        with open(target_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
    
    def _create_css(self):
        """Erstellt oder kopiert CSS"""
        target_path = 'static/css/styles.css'
        # Bestehende Datei NIEMALS überschreiben
        if os.path.exists(target_path):
            print(f"Überspringe Erstellung von {target_path} (bereits vorhanden)")
            return

        # Wenn eine Root-styles.css existiert, diese als Quelle verwenden, sonst Minimal CSS
        if os.path.exists('styles.css'):
            with open('styles.css', 'r', encoding='utf-8') as source:
                css_content = source.read()
        else:
            css_content = self._get_minimal_css()

        # Navigation CSS hinzufügen wenn aktiviert
        if self.enable_navigation:
            try:
                from navigation_sidebar import get_navigation_css
                css_content += "\n\n" + get_navigation_css()
            except ImportError:
                pass

        with open(target_path, 'w', encoding='utf-8') as f:
            f.write(css_content)
    
    def _create_js(self):
        """Erstellt JavaScript Datei"""
        target_path = 'static/js/app.js'
        # Bestehende Datei NIEMALS überschreiben
        if os.path.exists(target_path):
            print(f"Überspringe Erstellung von {target_path} (bereits vorhanden)")
            return

        # JS aus separater Datei laden
        from app_javascript import get_app_js
        js_content = get_app_js()

        # Navigation JS hinzufügen wenn aktiviert
        if self.enable_navigation:
            try:
                from navigation_sidebar import get_navigation_js
                js_content += "\n\n" + get_navigation_js()
            except ImportError:
                pass

        with open(target_path, 'w', encoding='utf-8') as f:
            f.write(js_content)
    
    def _get_minimal_css(self):
        """Minimal CSS falls keine styles.css vorhanden"""
        return '''/* Minimal CSS */
body { 
    font-family: Arial, sans-serif; 
    margin: 0; 
    padding: 20px; 
    background: #f5f5f5; 
}

.container { 
    max-width: 1200px; 
    margin: 0 auto; 
    background: white;
    border-radius: 10px;
    overflow: hidden;
    box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

/* Weitere Basis-Styles... */
'''