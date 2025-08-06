# navigation_sidebar.py
"""
Navigations-Sidebar Modul für die Anamnese App
Kann über ENABLE_NAVIGATION_SIDEBAR in main.py aktiviert/deaktiviert werden
"""

def get_navigation_css():
    """Gibt das CSS für die Navigation Sidebar zurück"""
    return """
    /* Navigation Sidebar */
    .nav-sidebar {
        position: fixed;
        right: 20px;
        top: 50%;
        transform: translateY(-50%);
        background: white;
        border-radius: 15px;
        padding: 20px 15px;
        box-shadow: 0 10px 40px rgba(0, 0, 0, 0.15);
        z-index: 90;
        max-height: 80vh;
        overflow-y: auto;
        transition: all 0.3s;
    }

    .nav-sidebar.collapsed {
        padding: 10px;
    }

    .nav-toggle {
        display: none;
        position: absolute;
        top: 10px;
        left: -40px;
        background: white;
        border: none;
        width: 35px;
        height: 35px;
        border-radius: 50%;
        box-shadow: 0 3px 10px rgba(0, 0, 0, 0.15);
        cursor: pointer;
        font-size: 18px;
        color: #4a5e45;
        transition: all 0.3s;
    }

    .nav-toggle:hover {
        transform: scale(1.1);
    }

    .nav-title {
        font-size: 14px;
        font-weight: 600;
        color: #2d3e29;
        text-align: center;
        margin-bottom: 20px;
        text-transform: uppercase;
        letter-spacing: 0.5px;
    }

    .nav-sidebar.collapsed .nav-title {
        display: none;
    }

    .nav-items {
        display: flex;
        flex-direction: column;
        gap: 10px;
    }

    .nav-item {
        display: flex;
        align-items: center;
        gap: 10px;
        padding: 10px;
        background: #f8faf6;
        border: 2px solid transparent;
        border-radius: 10px;
        cursor: pointer;
        transition: all 0.3s;
        text-decoration: none;
        color: #4a5e45;
        position: relative;
    }

    .nav-item.section-complete {
        border-color: #27ae60;
        background: #f0faf4;
    }

    .nav-item.section-complete .nav-icon {
        border: 2px solid #27ae60;
        box-shadow: 0 2px 8px rgba(39, 174, 96, 0.2);
    }

    .nav-item:hover {
        background: #f0f3ed;
        border-color: #adbc9b;
        transform: translateX(-5px);
    }

    .nav-item.active {
        background: linear-gradient(135deg, #adbc9b 0%, #97a888 100%);
        color: white;
        border-color: transparent;
    }

    .nav-icon {
        width: 35px;
        height: 35px;
        min-width: 35px;
        background: white;
        border-radius: 8px;
        display: flex;
        align-items: center;
        justify-content: center;
        font-size: 20px;
        box-shadow: 0 2px 5px rgba(0, 0, 0, 0.1);
    }

    .nav-item.active .nav-icon {
        background: rgba(255, 255, 255, 0.2);
        box-shadow: none;
    }

    .nav-text {
        font-size: 13px;
        font-weight: 500;
        white-space: nowrap;
    }

    .nav-sidebar.collapsed .nav-text {
        display: none;
    }

    .nav-sidebar.collapsed .nav-item {
        padding: 5px;
        justify-content: center;
    }

    .nav-sidebar.collapsed {
        padding: 10px 5px;
    }

    /* Scroll Indicator */
    .nav-item::after {
        content: '';
        position: absolute;
        right: 5px;
        width: 4px;
        height: 4px;
        background: #adbc9b;
        border-radius: 50%;
        opacity: 0;
        transition: opacity 0.3s;
    }

    .nav-item.in-view::after {
        opacity: 1;
    }

    /* Mobile Anpassungen */
    @media (max-width: 1200px) {
        .nav-sidebar {
            right: 10px;
        }
        
        .nav-toggle {
            display: block;
        }
        
        .nav-sidebar.collapsed .nav-toggle {
            left: -30px;
        }
    }

    @media (max-width: 768px) {
        .nav-sidebar {
            display: none;
        }
    }

    /* Smooth Scroll */
    html {
        scroll-behavior: smooth;
    }
    """

def get_navigation_html():
    """Gibt das HTML für die Navigation Sidebar zurück"""
    return """
    <div class="nav-sidebar collapsed" id="nav-sidebar">
        <button class="nav-toggle" onclick="toggleNavSidebar()">☰</button>
        <div class="nav-title">Schnellzugriff</div>
        <div class="nav-items">
            <a href="#section-körperliche_untersuchung" class="nav-item" data-section="Körperliche Untersuchung">
                <div class="nav-icon">🏥</div>
                <span class="nav-text">Körperliche Untersuchung</span>
            </a>
            <a href="#section-haare" class="nav-item" data-section="Haare">
                <div class="nav-icon">💇</div>
                <span class="nav-text">Haare</span>
            </a>
            <a href="#section-iris" class="nav-item" data-section="Iris">
                <div class="nav-icon">👁️</div>
                <span class="nav-text">Iris</span>
            </a>
            <a href="#section-zunge" class="nav-item" data-section="Zunge">
                <div class="nav-icon">👅</div>
                <span class="nav-text">Zunge</span>
            </a>
            <a href="#section-frz" class="nav-item" data-section="FRZ">
                <div class="nav-icon">📊</div>
                <span class="nav-text">FRZ</span>
            </a>
            <a href="#section-ernährung" class="nav-item" data-section="Ernährung">
                <div class="nav-icon">🍎</div>
                <span class="nav-text">Ernährung</span>
            </a>
            <a href="#section-repertorisation" class="nav-item" data-section="Repertorisation">
                <div class="nav-icon">📋</div>
                <span class="nav-text">Repertorisation</span>
            </a>
        </div>
    </div>
    """

def get_navigation_js():
    """Gibt das JavaScript für die Navigation Sidebar zurück"""
    return """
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
    """

def integrate_navigation(html_content, css_content, js_content, enabled=True):
    """
    Integriert die Navigation in die bestehenden Inhalte
    
    Args:
        html_content: Der bestehende HTML-Inhalt
        css_content: Der bestehende CSS-Inhalt
        js_content: Der bestehende JS-Inhalt
        enabled: Ob die Navigation aktiviert werden soll
        
    Returns:
        Tuple mit (html_content, css_content, js_content)
    """
    if not enabled:
        return html_content, css_content, js_content
    
    # CSS hinzufügen
    nav_css = get_navigation_css()
    css_content = css_content + "\n\n" + nav_css
    
    # HTML hinzufügen (vor dem schließenden body tag)
    nav_html = get_navigation_html()
    html_content = html_content.replace('</body>', nav_html + '\n</body>')
    
    # JavaScript hinzufügen
    nav_js = get_navigation_js()
    js_content = js_content + "\n\n" + nav_js
    
    return html_content, css_content, js_content