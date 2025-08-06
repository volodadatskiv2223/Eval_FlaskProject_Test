// Anamnese App JavaScript

let anamneseData = [];

// Daten vom Server laden
async function loadData() {
    try {
        const response = await fetch('/api/anamnese-data');
        if (!response.ok) {
            throw new Error('Server responded with: ' + response.status);
        }
        anamneseData = await response.json();
        document.getElementById('loading').style.display = 'none';
        document.getElementById('sections-container').style.display = 'block';
        generateSections();
    } catch (error) {
        console.error('Fehler beim Laden der Daten:', error);
        document.getElementById('loading').innerHTML = 'Fehler beim Laden der Daten: ' + error.message;
    }
}

// Generiere HTML aus Daten
function generateSections() {
    const container = document.getElementById('sections-container');
    container.innerHTML = '';
    
    // Über Array iterieren
    anamneseData.forEach(section => {
        const sectionName = section.name;
        const items = section.items;
        
        const sectionGroup = document.createElement('div');
        sectionGroup.className = 'section-group';
        
        // Section Header
        const sectionHeader = document.createElement('div');
        sectionHeader.className = 'section-header';
        sectionHeader.onclick = function() { toggleSection(this); };
        sectionHeader.innerHTML = '<span>' + sectionName + '</span><span class="toggle-icon">\u25BC</span>';
        
        // Section Content
        const sectionContent = document.createElement('div');
        sectionContent.className = 'section-content';
        
        // Generate items
        items.forEach(item => {
            const examBlock = createExamBlock(item, sectionName);
            sectionContent.appendChild(examBlock);
        });
        
        sectionGroup.appendChild(sectionHeader);
        sectionGroup.appendChild(sectionContent);
        container.appendChild(sectionGroup);
    });
    
    // Open ALL sections by default
    const allSections = document.querySelectorAll('.section-header');
    allSections.forEach(section => {
        toggleSection(section);
    });
    
    // Don't run initial completion check - wait for user interaction
}

// Erstelle einzelnen Untersuchungsblock
function createExamBlock(item, sectionName) {
    const block = document.createElement('div');
    block.className = 'exam-block';
    block.dataset.id = item.id;
    block.dataset.section = sectionName;
    
    // Header
    const header = document.createElement('div');
    header.className = 'exam-header';
    
    const title = document.createElement('div');
    title.className = 'exam-title';
    title.textContent = item.merkmal;
    header.appendChild(title);
    
    // Info Buttons
    const infoButtons = document.createElement('div');
    infoButtons.className = 'info-buttons';
    
    if (item.infotextPatient && item.infotextPatient !== '0') {
        const patientBtn = document.createElement('button');
        patientBtn.className = 'info-btn patient';
        patientBtn.textContent = 'Info P';
        patientBtn.onclick = () => showPopup('patient', item.merkmal, item.infotextPatient);
        infoButtons.appendChild(patientBtn);
    }
    
    if (item.infoTherapeut && item.infoTherapeut !== '0') {
        const therapeutBtn = document.createElement('button');
        therapeutBtn.className = 'info-btn';
        therapeutBtn.textContent = 'Info T';
        therapeutBtn.onclick = () => showPopup('therapeut', item.merkmal, item.infoTherapeut);
        infoButtons.appendChild(therapeutBtn);
    }
    
    header.appendChild(infoButtons);
    block.appendChild(header);
    
    // Input/Selection based on type
    if (item.antworttyp === 'Num') {
        const inputGroup = document.createElement('div');
        inputGroup.className = 'input-group';
        const input = document.createElement('input');
        input.type = 'number';
        input.className = 'number-input';
        input.value = item.antwort || '';
        input.placeholder = 'Wert eingeben';
        input.dataset.field = 'antwort';
        inputGroup.appendChild(input);
        block.appendChild(inputGroup);
    } else if (item.antworttyp === 'Text') {
        const inputGroup = document.createElement('div');
        inputGroup.className = 'input-group';
        const input = document.createElement('input');
        input.type = 'text';
        input.className = 'text-input';
        input.value = item.antwort || '';
        input.placeholder = 'Text eingeben';
        input.dataset.field = 'antwort';
        inputGroup.appendChild(input);
        block.appendChild(inputGroup);
    } else if (item.antworttyp === 'Select' && item.antwortmoeglichkeiten && item.antwortmoeglichkeiten.length > 0) {
        const selectionButtons = document.createElement('div');
        selectionButtons.className = 'selection-buttons';
        
        item.antwortmoeglichkeiten.forEach(option => {
            const btn = document.createElement('button');
            btn.className = 'select-btn';
            if (item.antwort === option) {
                btn.classList.add('selected');
            }
            btn.textContent = option;
            btn.onclick = function() { selectOption(this, item.id, sectionName); };
            selectionButtons.appendChild(btn);
        });
        
        block.appendChild(selectionButtons);
    }
    
    // Additional fields (Alter & Skala)
    if (item.showAlter || item.showSkala) {
        const additionalFields = document.createElement('div');
        additionalFields.className = 'additional-fields';
        
        if (item.showAlter) {
            const alterGroup = document.createElement('div');
            alterGroup.className = 'field-group';
            const label = document.createElement('div');
            label.className = 'field-label';
            label.textContent = 'Alter';
            const input = document.createElement('input');
            input.type = 'number';
            input.className = 'number-input';
            input.placeholder = 'Alter';
            input.dataset.field = 'alter';
            input.value = item.alter || '';
            alterGroup.appendChild(label);
            alterGroup.appendChild(input);
            additionalFields.appendChild(alterGroup);
        }
        
        if (item.showSkala) {
            const skalaGroup = document.createElement('div');
            skalaGroup.className = 'field-group';
            const label = document.createElement('div');
            label.className = 'field-label';
            label.textContent = 'Beschwerdeskala';
            const scaleContainer = document.createElement('div');
            scaleContainer.className = 'scale-container';
            
            for (let n = 1; n <= 10; n++) {
                const scaleItem = document.createElement('div');
                scaleItem.className = 'scale-item';
                if (item.skala == n) {
                    scaleItem.classList.add('selected');
                }
                scaleItem.textContent = n;
                scaleItem.onclick = function() { selectScale(this, n, item.id, sectionName); };
                scaleContainer.appendChild(scaleItem);
            }
            
            skalaGroup.appendChild(label);
            skalaGroup.appendChild(scaleContainer);
            additionalFields.appendChild(skalaGroup);
        }
        
        block.appendChild(additionalFields);
    }
    
    return block;
}

// Toggle Section
function toggleSection(header) {
    const content = header.nextElementSibling;
    header.classList.toggle('active');
    content.classList.toggle('active');
}

// Select Option
function selectOption(button, itemId, sectionName) {
    const parent = button.parentElement;
    const buttons = parent.querySelectorAll('.select-btn');
    
    buttons.forEach(btn => btn.classList.remove('selected'));
    button.classList.add('selected');
    
    updateData(itemId, sectionName, 'antwort', button.textContent);
}

// Select Scale
function selectScale(item, value, itemId, sectionName) {
    const container = item.parentElement;
    const items = container.querySelectorAll('.scale-item');
    
    items.forEach(i => i.classList.remove('selected'));
    item.classList.add('selected');
    
    updateData(itemId, sectionName, 'skala', value);
}

// Update data
function updateData(itemId, sectionName, field, value) {
    const section = anamneseData.find(s => s.name === sectionName);
    if (section) {
        const item = section.items.find(i => i.id === itemId);
        if (item) {
            item[field] = value;
            // Mark as user modified
            item.userModified = true;
            // Check completion status
            checkCompletion();
        }
    }
}

// Check completion status for all items and sections
function checkCompletion() {
    // Check each section
    anamneseData.forEach(section => {
        let sectionComplete = true;
        
        section.items.forEach(item => {
            try {
                // Escape special characters in ID for querySelector
                const escapedId = CSS.escape(item.id);
                const block = document.querySelector(`[data-id="${escapedId}"]`);
                if (!block) return;
                
                let isComplete = false;
                
                // Only mark as complete if user has interacted
                if (item.userModified) {
                    // Check based on answer type
                    if (item.antworttyp === 'Select') {
                        isComplete = item.antwort && item.antwort.trim() !== '';
                    } else if (item.antworttyp === 'Num' || item.antworttyp === 'Text') {
                        isComplete = item.antwort && item.antwort.toString().trim() !== '';
                    }
                    
                    // Check additional fields if shown
                    if (isComplete && item.showAlter) {
                        isComplete = item.alter && item.alter.toString().trim() !== '';
                    }
                    if (isComplete && item.showSkala) {
                        isComplete = item.skala && item.skala.toString().trim() !== '';
                    }
                }
                
                // Update block visual state
                if (isComplete) {
                    block.classList.add('completed');
                } else {
                    block.classList.remove('completed');
                    sectionComplete = false;
                }
            } catch (error) {
                console.error('Error checking completion for item:', item.id, error);
            }
        });
        
        // Update navigation sidebar
        updateNavigation(section.name, sectionComplete);
    });
}

// Update navigation visual state
function updateNavigation(sectionName, isComplete) {
    const navItems = document.querySelectorAll('.nav-item');
    navItems.forEach(item => {
        if (item.dataset.section === sectionName) {
            if (isComplete) {
                item.classList.add('section-complete');
            } else {
                item.classList.remove('section-complete');
            }
        }
    });
}

// Show Popup
function showPopup(type, title, content) {
    const popup = document.querySelector('.popup');
    const overlay = document.querySelector('.overlay');
    const popupTitle = document.getElementById('popup-title');
    const popupContent = document.getElementById('popup-content');
    
    popupTitle.textContent = title + ' - ' + (type === 'patient' ? 'Patient Info' : 'Therapeut Info');
    popupContent.innerHTML = content.replace(/\\n/g, '<br>');
    
    popup.classList.add('active');
    overlay.classList.add('active');
}

// Close Popup
function closePopup() {
    const popup = document.querySelector('.popup');
    const overlay = document.querySelector('.overlay');
    
    popup.classList.remove('active');
    overlay.classList.remove('active');
}

// Save Data
async function saveData() {
    // Collect all input values
    document.querySelectorAll('input').forEach(input => {
        const block = input.closest('.exam-block');
        if (block) {
            const itemId = block.dataset.id;
            const sectionName = block.dataset.section;
            const field = input.dataset.field;
            if (itemId && field && sectionName) {
                updateData(itemId, sectionName, field, input.value);
            }
        }
    });
    
    const patientId = document.getElementById('patient-id').value || 'default';
    
    // Konvertiere Array zurück zu Object für Speicherung
    const dataObject = {};
    anamneseData.forEach(section => {
        dataObject[section.name] = section.items;
    });
    
    try {
        // Zuerst normale Speicherung
        const response = await fetch('/api/save-anamnese', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                patientId: patientId,
                anamneseData: dataObject
            })
        });
        
        const data = await response.json();
        
        if (data.status === 'success') {
            // Dann CSV-Export anbieten
            const exportChoice = confirm('Daten erfolgreich gespeichert! Möchten Sie die modifizierten Daten auch als CSV-Datei exportieren?');
            if (exportChoice) {
                await saveToCSV();
            }
        } else {
            alert('Fehler beim Speichern: ' + data.message);
        }
    } catch (error) {
        console.error('Error:', error);
        alert('Fehler beim Speichern!');
    }
}

async function saveToCSV() {
    try {
        const response = await fetch('/api/save-a2app', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(anamneseData)
        });
        
        const result = await response.json();
        
        if (result.status === 'success') {
            alert('CSV-Export erfolgreich: ' + result.message);
        } else {
            alert('Fehler beim CSV-Export: ' + result.message);
        }
    } catch (error) {
        console.error('CSV Export Error:', error);
        alert('Fehler beim CSV-Export!');
    }
}

// Initialize on load
document.addEventListener('DOMContentLoaded', function() {
    loadData();
    
    // Add event listeners for all inputs
    document.addEventListener('input', function(e) {
        if (e.target.matches('input')) {
            const block = e.target.closest('.exam-block');
            if (block) {
                const itemId = block.dataset.id;
                const sectionName = block.dataset.section;
                const field = e.target.dataset.field;
                if (itemId && field && sectionName) {
                    updateData(itemId, sectionName, field, e.target.value);
                }
            }
        }
    });
    
    // Add click event listener for selections
    document.addEventListener('click', function(e) {
        if (e.target.matches('.select-btn') || e.target.matches('.scale-item')) {
            setTimeout(() => {
                checkCompletion();
            }, 50);
        }
    });
});


    // Navigation Sidebar Funktionen
    function toggleNavSidebar() {
        const sidebar = document.getElementById('nav-sidebar');
        sidebar.classList.toggle('collapsed');
        
        // Speichere Zustand in localStorage
        const isCollapsed = sidebar.classList.contains('collapsed');
        localStorage.setItem('navSidebarCollapsed', isCollapsed);
    }

    // Initialisiere Sidebar Zustand
    document.addEventListener('DOMContentLoaded', function() {
        const sidebar = document.getElementById('nav-sidebar');
        const savedState = localStorage.getItem('navSidebarCollapsed');
        
        // Auf Desktop standardmäßig ausgeklappt, auf Mobile eingeklappt
        if (savedState === null) {
            if (window.innerWidth > 1200) {
                sidebar.classList.remove('collapsed');
            }
        } else if (savedState === 'false') {
            sidebar.classList.remove('collapsed');
        }
        
        // Smooth Scroll und Active State
        document.querySelectorAll('.nav-item').forEach(item => {
            item.addEventListener('click', function(e) {
                e.preventDefault();
                const targetId = this.getAttribute('href').substring(1);
                const targetElement = document.getElementById(targetId);
                
                if (targetElement) {
                    const headerHeight = document.querySelector('.header-section').offsetHeight;
                    const targetPosition = targetElement.offsetTop - headerHeight - 20;
                    
                    window.scrollTo({
                        top: targetPosition,
                        behavior: 'smooth'
                    });
                    
                    // Update active state
                    document.querySelectorAll('.nav-item').forEach(navItem => {
                        navItem.classList.remove('active');
                    });
                    this.classList.add('active');
                }
            });
        });
        
        // Scroll Spy - Markiere aktiven Bereich beim Scrollen
        function updateActiveNavItem() {
            const sections = document.querySelectorAll('.section-group');
            const navItems = document.querySelectorAll('.nav-item');
            const headerHeight = document.querySelector('.header-section').offsetHeight;
            
            let currentSection = null;
            
            sections.forEach(section => {
                const rect = section.getBoundingClientRect();
                if (rect.top <= headerHeight + 100 && rect.bottom > headerHeight + 100) {
                    currentSection = section;
                }
            });
            
            if (currentSection) {
                const sectionId = currentSection.id;
                navItems.forEach(item => {
                    if (item.getAttribute('href') === '#' + sectionId) {
                        item.classList.add('active');
                    } else {
                        item.classList.remove('active');
                    }
                });
            }
        }
        
        // Throttle scroll events
        let scrollTimeout;
        window.addEventListener('scroll', function() {
            if (scrollTimeout) {
                window.cancelAnimationFrame(scrollTimeout);
            }
            scrollTimeout = window.requestAnimationFrame(function() {
                updateActiveNavItem();
            });
        });
        
        // Initial check
        updateActiveNavItem();
    });

    // Modifiziere die generateSections Funktion um IDs hinzuzufügen
    const originalGenerateSections = window.generateSections;
    window.generateSections = function() {
        originalGenerateSections();
        
        // Füge IDs zu den section-groups hinzu
        document.querySelectorAll('.section-group').forEach((section, index) => {
            const sectionName = section.querySelector('.section-header span').textContent;
            const sectionId = 'section-' + sectionName.toLowerCase()
                .replace(/ä/g, 'ä')
                .replace(/ö/g, 'ö')
                .replace(/ü/g, 'ü')
                .replace(/\s+/g, '_');
            section.id = sectionId;
        });
    };

// =============== TAB MANAGEMENT FUNCTIONS ===============
let a1appData = [];

function showTab(tabName) {
    console.log('Switching to tab:', tabName);
    
    // Hide all tab contents
    document.querySelectorAll('.tab-content').forEach(tab => {
        tab.classList.remove('active');
    });
    
    // Remove active class from all tab buttons
    document.querySelectorAll('.tab-button').forEach(button => {
        button.classList.remove('active');
    });
    
    // Show selected tab content
    const targetTab = document.getElementById(tabName + '-tab');
    if (targetTab) {
        targetTab.classList.add('active');
        console.log('Activated tab:', tabName + '-tab');
    } else {
        console.error('Tab not found:', tabName + '-tab');
    }
    
    // Add active class to the correct button
    document.querySelectorAll('.tab-button').forEach(button => {
        if (button.textContent.includes('A2') && tabName === 'a2app') {
            button.classList.add('active');
        } else if (button.textContent.includes('A1') && tabName === 'a1app') {
            button.classList.add('active');
        }
    });
    
    // Show/hide save button based on tab
    const saveButton = document.getElementById('save-button');
    if (saveButton) {
        if (tabName === 'a2app') {
            saveButton.style.display = 'block';
        } else {
            saveButton.style.display = 'none';
        }
    }
    
    // Load A1App data if switching to A1App tab
    if (tabName === 'a1app' && a1appData.length === 0) {
        loadA1AppData();
    }
}

async function loadA1AppData() {
    try {
        console.log('Loading A1App data...');
        const response = await fetch('/api/a1app-data');
        if (!response.ok) {
            throw new Error('Server responded with: ' + response.status);
        }
        a1appData = await response.json();
        console.log('A1App data loaded:', a1appData);
        
        const loadingElement = document.getElementById('a1app-loading');
        const containerElement = document.getElementById('a1app-container');
        
        if (loadingElement) loadingElement.style.display = 'none';
        if (containerElement) containerElement.style.display = 'block';
        
        generateA1AppSections();
    } catch (error) {
        console.error('Fehler beim Laden der A1App-Daten:', error);
        const loadingElement = document.getElementById('a1app-loading');
        if (loadingElement) {
            loadingElement.innerHTML = 'Fehler beim Laden der A1App-Daten: ' + error.message;
        }
    }
}

function generateA1AppSections() {
    const container = document.getElementById('a1app-container');
    if (!container) {
        console.error('A1App container not found');
        return;
    }
    
    container.innerHTML = '<h2>A1App Daten (Nur zur Ansicht)</h2>';
    
    if (!a1appData || a1appData.length === 0) {
        container.innerHTML += '<p>Keine A1App-Daten verfügbar.</p>';
        return;
    }
    
    a1appData.forEach(section => {
        const sectionDiv = document.createElement('div');
        sectionDiv.className = 'a1app-section';
        
        const headerDiv = document.createElement('div');
        headerDiv.className = 'a1app-section-header';
        headerDiv.textContent = section.name;
        
        const itemsDiv = document.createElement('div');
        itemsDiv.className = 'a1app-items';
        
        if (section.items && section.items.length > 0) {
            section.items.forEach(item => {
                const itemDiv = document.createElement('div');
                itemDiv.className = 'a1app-item';
                
                itemDiv.innerHTML = `
                    <div class="a1app-merkmal">${item.merkmal || 'Nicht verfügbar'}</div>
                    <div class="a1app-antwort">${item.antwort || 'Keine Antwort'}</div>
                    <div class="a1app-info">${item.antworttyp || 'Text'}</div>
                `;
                
                itemsDiv.appendChild(itemDiv);
            });
        } else {
            itemsDiv.innerHTML = '<p style="padding: 20px; color: #666;">Keine Einträge in diesem Bereich.</p>';
        }
        
        sectionDiv.appendChild(headerDiv);
        sectionDiv.appendChild(itemsDiv);
        container.appendChild(sectionDiv);
    });
    
    console.log('A1App sections generated');
}

// Initialize tabs when DOM is ready
document.addEventListener('DOMContentLoaded', function() {
    console.log('DOM loaded, initializing tabs...');
    
    // Wait a bit for other scripts to load
    setTimeout(() => {
        showTab('a2app');
    }, 100);
});

// Make functions globally available
window.showTab = showTab;
window.loadA1AppData = loadA1AppData;
    