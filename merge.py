import json
import re

# Read code.html
with open('code.html', 'r', encoding='utf-8') as f:
    code_content = f.read()

# Extract tailwind config
m = re.search(r'tailwind\.config\s*=\s*(\{.*?\})\s*</script>', code_content, re.DOTALL)
tailwind_config = m.group(1) if m else '{}'

html_out = f"""<!DOCTYPE html>
<html class="light" lang="es">
<head>
    <meta charset="utf-8"/>
    <meta content="width=device-width, initial-scale=1.0" name="viewport"/>
    <title>Prosegur Alarmas - Cotizador</title>
    <script src="https://cdnjs.cloudflare.com/ajax/libs/html2pdf.js/0.10.1/html2pdf.bundle.min.js"></script>
    <script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
    <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;700;800&family=Inter:wght@400;500;600&display=swap" rel="stylesheet"/>
    <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&display=swap" rel="stylesheet"/>
    <script id="tailwind-config">
        tailwind.config = {tailwind_config};
    </script>
    <style>
        .material-symbols-outlined {{ font-variation-settings: 'FILL' 0, 'wght' 400, 'GRAD' 0, 'opsz' 24; }}
        
        #pdf-wrapper {{ display: none; }}
        .pdf-mode-active #pdf-wrapper {{ display: block; position: absolute; top: 0; left: 0; width: 100%; z-index: -100; opacity: 0; }}
        
        #pdf-content {{
            background: #FFFFFF; padding: 40px 50px; border-radius: 12px;
            font-family: 'Inter', sans-serif; color: #1A1A1A; width: 800px;
        }}
        #pdf-content .header {{ display: flex; justify-content: space-between; align-items: flex-start; border-bottom: 4px solid #FFC600; padding-bottom: 20px; margin-bottom: 25px; }}
        #pdf-content .logo {{ font-size: 32px; font-weight: 800; color: #1A1A1A; display: flex; align-items: center; letter-spacing: -1px; margin:0;}}
        #pdf-content .logo-icon {{ display: inline-block; background-color: #FFC600; width: 35px; height: 35px; border-radius: 5px; margin-right: 12px; position: relative; }}
        #pdf-content .logo-icon::before {{ content: ''; position: absolute; top: -10px; left: 7px; width: 15px; height: 15px; border: 3px solid #FFC600; border-bottom: none; border-radius: 15px 15px 0 0; }}
        #pdf-content .meta-info {{ text-align: right; font-size: 14px; }}
        #pdf-content .quote-number {{ font-size: 20px; font-weight: 800; color: #FFC600; margin-bottom: 4px; }}
        #pdf-content .quote-date {{ color: #64748B; font-weight: 500; }}
        #pdf-content .section-title {{ background: #1A1A1A; color: white; padding: 8px 12px; font-size: 14px; text-transform: uppercase; margin-bottom: 15px; border-radius: 4px; font-weight: 700; letter-spacing: 0.5px; }}
        #pdf-content .form-grid {{ display: grid; grid-template-columns: 1fr 1fr; gap: 15px; margin-bottom: 25px; }}
        #pdf-content .info-text {{ font-size: 14px; padding: 5px 0; border-bottom: 1px dashed #ccc; }}
        #pdf-content .info-label {{ font-weight: 700; font-size: 12px; color: #475569; text-transform: uppercase; }}
        
        #pdf-content .kit-table, #pdf-content .pay-table, #pdf-content .resume-table {{ width: 100%; border-collapse: collapse; margin-bottom: 20px; font-size: 13px; }}
        #pdf-content .kit-table th, #pdf-content .kit-table td, #pdf-content .pay-table th, #pdf-content .pay-table td, #pdf-content .resume-table th, #pdf-content .resume-table td {{ border: 1px solid #1A1A1A; padding: 8px 10px; text-align: left; }}
        #pdf-content .kit-table th, #pdf-content .pay-table th, #pdf-content .resume-table th {{ background-color: #FFC600; font-weight: 700; padding:10px;}}
        #pdf-content .kit-table td.qty {{ text-align: center; font-weight: 800; width: 60px; background-color: rgba(255,198,0,0.15); }}
        #pdf-content .pay-tables-container {{ display: flex; gap: 20px; }}
        #pdf-content .pay-table-wrapper {{ width: 50%; }}
        #pdf-content .discount-row {{ background-color: #FFFACD; }}
        #pdf-content .green-amount {{ color: #059669; font-weight: 800; text-align:right;}}
        #pdf-content .resume-table th {{ background-color: #E2E8F0; text-align: center; border-color: #1A1A1A;}}
        #pdf-content .resume-table td {{ text-align: center; font-size:14px; font-weight:bold;}}
        #pdf-content .footer {{ margin-top: 30px; text-align: center; padding-top: 15px; border-top: 1px solid #E2E8F0; color: #64748B; font-size: 11px; line-height:1.4;}}
        #pdf-content .footer strong {{ color: #1A1A1A; }}
    </style>
</head>
<body class="bg-background font-body text-on-background antialiased flex min-h-screen">

    <!-- Sidebar Navigation -->
    <aside class="w-64 border-r border-surface-container-highest bg-[#fcf9f8] flex flex-col pt-8 pb-8 z-40 hidden md:flex transition-colors duration-300 shadow-sm min-h-screen">
        <div class="px-6 mb-8 mt-2">
            <h2 class="text-3xl font-black text-[#1b1b1b] tracking-tighter uppercase mb-1">PROSEGUR</h2>
            <p class="text-xs font-label text-secondary opacity-70 font-bold tracking-widest">DIGITAL QUOTE GENERATOR</p>
        </div>
        <nav class="flex-grow space-y-2 mt-4">
            <a class="flex items-center gap-3 text-[#1b1b1b] opacity-70 px-6 py-3 hover:pl-8 transition-all font-manrope font-semibold text-sm hover:bg-yellow-100" href="#">
                <span class="material-symbols-outlined" data-icon="dashboard">dashboard</span> Panel
            </a>
            <a class="flex items-center gap-3 bg-yellow-400 text-[#1b1b1b] rounded-r-full font-bold px-6 py-3 ml-0 font-manrope text-sm border-r-4 border-yellow-600 shadow-sm" href="#">
                <span class="material-symbols-outlined" data-icon="description">request_quote</span> Nueva Cotización
            </a>
            <a class="flex items-center gap-3 text-[#1b1b1b] opacity-70 px-6 py-3 hover:pl-8 transition-all font-manrope font-semibold text-sm hover:bg-yellow-100" href="#">
                <span class="material-symbols-outlined" data-icon="group">group</span> Clientes
            </a>
        </nav>
    </aside>

    <!-- Main Content Area -->
    <main class="flex-grow p-4 md:p-8 lg:p-12 mb-20 md:mb-0 w-full overflow-x-hidden">
        <div class="max-w-6xl mx-auto">
            
            <div class="mb-10">
                <h1 class="text-4xl md:text-5xl font-extrabold font-headline tracking-tighter mb-2 text-on-background">Crear Cotización</h1>
                <p class="text-secondary text-sm md:text-lg">Redactando propuesta comercial de sistemas de seguridad interactivos.</p>
            </div>

            <div class="grid grid-cols-1 lg:grid-cols-3 gap-8 md:gap-12">
                <!-- Left: Form Sections -->
                <div class="lg:col-span-2 space-y-6 md:space-y-8">
                    
                    <!-- Section 1: Client Info -->
                    <div class="bg-surface-container-lowest p-6 md:p-8 rounded-2xl shadow-[0_15px_30px_rgba(27,27,27,0.04)] ring-1 ring-surface-container-highest">
                        <div class="flex items-center gap-3 mb-6">
                            <div class="w-1.5 h-6 bg-yellow-400 rounded-full"></div>
                            <h2 class="text-xl font-bold font-headline uppercase tracking-tight">Información del Cliente</h2>
                        </div>
                        <div class="grid grid-cols-1 md:grid-cols-2 gap-5">
                            <div class="space-y-2">
                                <label class="text-xs font-label text-secondary uppercase tracking-widest font-bold">Empresa / Titular</label>
                                <input id="client-name" onkeyup="updateUI()" class="w-full bg-surface-container-low border border-transparent focus:border-yellow-400 focus:ring-4 focus:ring-yellow-400/20 transition-all p-3 rounded-xl font-medium outline-none" placeholder="Ej. Juan Pérez" type="text"/>
                            </div>
                            <div class="space-y-2">
                                <label class="text-xs font-label text-secondary uppercase tracking-widest font-bold">RUC / DNI</label>
                                <input id="client-doc" onkeyup="updateUI()" class="w-full bg-surface-container-low border border-transparent focus:border-yellow-400 focus:ring-4 focus:ring-yellow-400/20 transition-all p-3 rounded-xl font-medium outline-none" placeholder="Ej. 20123456789" type="text"/>
                            </div>
                            <div class="space-y-2">
                                <label class="text-xs font-label text-secondary uppercase tracking-widest font-bold">Teléfono Contacto</label>
                                <input id="client-phone" onkeyup="updateUI()" class="w-full bg-surface-container-low border border-transparent focus:border-yellow-400 focus:ring-4 focus:ring-yellow-400/20 transition-all p-3 rounded-xl font-medium outline-none" placeholder="+51 999 999 999" type="tel"/>
                            </div>
                            <div class="space-y-2">
                                <label class="text-xs font-label text-secondary uppercase tracking-widest font-bold">Distrito / Dirección</label>
                                <input id="client-address" onkeyup="updateUI()" class="w-full bg-surface-container-low border border-transparent focus:border-yellow-400 focus:ring-4 focus:ring-yellow-400/20 transition-all p-3 rounded-xl font-medium outline-none" placeholder="Ej. Miraflores, Lima" type="text"/>
                            </div>
                        </div>
                    </div>

                    <!-- Section 2: Service Selection (Kit y Costos) -->
                    <div class="bg-surface-container-lowest p-6 md:p-8 rounded-2xl shadow-[0_15px_30px_rgba(27,27,27,0.04)] ring-1 ring-surface-container-highest">
                        <div class="flex items-center gap-3 mb-6">
                            <div class="w-1.5 h-6 bg-yellow-400 rounded-full"></div>
                            <h2 class="text-xl font-bold font-headline uppercase tracking-tight">Sistema Base y Extras</h2>
                        </div>
                        
                        <div class="grid grid-cols-1 md:grid-cols-2 gap-5 mb-8">
                            <div class="space-y-2">
                                <label class="text-[11px] font-label text-secondary uppercase tracking-widest font-bold">Tipo de Kit Base</label>
                                <div class="relative">
                                    <select id="kit-type" onchange="updateKitTable()" class="appearance-none w-full bg-surface-container-low border border-transparent focus:border-yellow-400 focus:ring-4 focus:ring-yellow-400/20 transition-all p-4 rounded-xl cursor-pointer font-bold text-[#1b1b1b] outline-none pr-10">
                                        <option value="hogar" selected>ALARMA PLUS HOGAR (S/ 179/mes)</option>
                                        <option value="negocio">ALARMA PLUS NEGOCIO (S/ 199/mes)</option>
                                    </select>
                                    <span class="material-symbols-outlined absolute right-3 top-4 pointer-events-none opacity-50">expand_more</span>
                                </div>
                            </div>
                            <div class="space-y-2">
                                <label class="text-[11px] font-label text-secondary uppercase tracking-widest font-bold">Costo de Instalación (S/)</label>
                                <input type="number" id="inst-base" value="0" min="0" oninput="calculateTotals()" class="w-full bg-surface-container-low border border-transparent focus:border-yellow-400 focus:ring-4 focus:ring-yellow-400/20 transition-all p-4 rounded-xl font-black font-mono text-xl outline-none"/>
                            </div>
                        </div>
                        
                        <!-- Adicionales -->
                        <div class="mt-4 bg-surface-container-low/50 p-4 rounded-xl border border-dashed border-outline-variant/60">
                            <h3 class="text-xs font-bold uppercase tracking-widest mb-4 flex items-center gap-2 text-secondary"><span class="material-symbols-outlined text-[16px]">add_task</span> Equipos Adicionales (Add-ons)</h3>
                            <div id="add-ons-wrapper" class="space-y-2 mb-4 empty:hidden"></div>
                            <button type="button" onclick="addAddOnRow()" class="w-full py-4 bg-surface-container-highest text-[#1b1b1b] font-bold rounded-xl hover:bg-yellow-400 hover:shadow-md transition-all flex items-center justify-center gap-2 text-sm uppercase tracking-wide">
                                <span class="material-symbols-outlined">add_circle</span> Añadir Extra del Catálogo
                            </button>
                        </div>
                    </div>
                </div>

                <!-- Right: Summary & Actions -->
                <div class="lg:col-span-1">
                    <div class="sticky top-8 space-y-6">
                        <!-- Quote Summary Card -->
                        <div class="bg-[#1a1a1a] text-white p-6 md:p-8 rounded-3xl overflow-hidden relative shadow-[0_25px_50px_rgba(26,26,26,0.3)] border border-[#333]">
                            <div class="absolute inset-0 opacity-20 pointer-events-none bg-[radial-gradient(circle_at_top_right,_var(--tw-gradient-stops))] from-yellow-400 via-transparent to-transparent"></div>
                            <div class="relative z-10">
                                <div class="flex justify-between items-center mb-8">
                                    <h2 class="text-xl font-bold font-headline uppercase tracking-widest">Resumen</h2>
                                    <span class="bg-yellow-400 text-[#1a1a1a] text-[10px] px-3 py-1 rounded-full font-black uppercase tracking-widest shadow-sm">Borrador</span>
                                </div>
                                
                                <div class="space-y-3 mb-6">
                                    <div class="flex justify-between items-center text-sm">
                                        <span class="opacity-70 font-medium">Kit Base (Renta)</span>
                                        <span class="font-mono font-bold" id="ui-base-rec">S/ 179.00</span>
                                    </div>
                                    <div class="flex justify-between items-center text-sm">
                                        <span class="opacity-70 font-medium">Renta Adicionales</span>
                                        <span class="font-mono font-bold text-yellow-400" id="ui-ext-rec">S/ 0.00</span>
                                    </div>
                                    <div class="flex justify-between items-center text-sm border-t border-white/20 pt-3 mt-1">
                                        <span class="opacity-90 font-bold">Mensualidad Total</span>
                                        <span class="font-mono font-black text-xl text-yellow-400" id="ui-total-rec">S/ 179.00</span>
                                    </div>
                                </div>

                                <div class="space-y-3 mb-8 border-t border-white/10 pt-6">
                                    <div class="flex justify-between items-center text-sm">
                                        <span class="opacity-70 font-medium">Instalación Base</span>
                                        <span class="font-mono font-bold" id="ui-base-inst">S/ 0.00</span>
                                    </div>
                                    <div class="flex justify-between items-center text-sm">
                                        <span class="opacity-70 font-medium">Instal. Adicionales</span>
                                        <span class="font-mono font-bold text-yellow-400" id="ui-ext-inst">S/ 0.00</span>
                                    </div>
                                </div>

                                <div class="bg-white/5 p-5 rounded-2xl mb-6 border border-white/10 backdrop-blur-sm">
                                    <p class="text-[10px] opacity-70 uppercase tracking-widest mb-1 font-bold text-yellow-400">Total Pago de Instalación</p>
                                    <p class="text-4xl font-black font-headline tracking-tighter" id="ui-total-inst">S/ 0.00</p>
                                </div>
                                
                                <div class="space-y-4 bg-gradient-to-br from-yellow-400/10 to-transparent p-5 rounded-2xl border border-yellow-400/20">
                                    <div>
                                        <p class="text-[10px] opacity-80 uppercase tracking-widest flex items-center gap-1"><span class="material-symbols-outlined text-[12px]">credit_card</span> Promo. Tarjeta Crédito <span class="opacity-50 lowercase ml-1">(mes 1-4)</span></p>
                                        <p class="text-2xl font-black text-white font-mono mt-1" id="ui-promo-tc">S/ 123.20</p>
                                    </div>
                                    <div class="h-px bg-white/10"></div>
                                    <div>
                                        <p class="text-[10px] opacity-80 uppercase tracking-widest flex items-center gap-1"><span class="material-symbols-outlined text-[12px]">credit_card</span> Promo. Tarjeta Débito <span class="opacity-50 lowercase ml-1">(mes 1-4)</span></p>
                                        <p class="text-2xl font-black text-white font-mono mt-1" id="ui-promo-td">S/ 143.20</p>
                                    </div>
                                </div>

                            </div>
                        </div>
                        
                        <!-- Actions -->
                        <div class="space-y-3 pt-2">
                            <button onclick="generatePDF()" class="w-full py-4 bg-yellow-400 text-[#1a1a1a] font-black uppercase tracking-widest rounded-xl hover:bg-yellow-300 hover:shadow-lg hover:-translate-y-1 active:scale-95 transition-all duration-300 flex items-center justify-center gap-3">
                                <span class="material-symbols-outlined text-xl">picture_as_pdf</span>
                                Generar PDF Cotización
                            </button>
                        </div>
                        
                    </div>
                </div>
            </div>
        </div>
    </main>

    <!-- Hidden PDF Template -->
    <div id="pdf-wrapper">
        <div id="pdf-content">
            <div class="header">
                <div class="logo">
                    <div class="logo-icon"></div> PROSEGUR
                </div>
                <div class="meta-info">
                    <div class="quote-number" id="pdf-quote-number">COT-000000</div>
                    <div class="quote-date" id="pdf-quote-date">Fecha: 00/00/0000</div>
                </div>
            </div>

            <!-- 1. CLiente y Tipo de Kit -->
            <div class="section-title">Datos del Cliente y Sistema Base</div>
            <div class="form-grid">
                <div>
                    <div class="info-label">Empresa / Titular</div>
                    <div class="info-text" id="pdf-client-name">-</div>
                </div>
                <div>
                    <div class="info-label">Documento (RUC/DNI)</div>
                    <div class="info-text" id="pdf-client-doc">-</div>
                </div>
                <div>
                    <div class="info-label">Teléfono / Contacto</div>
                    <div class="info-text" id="pdf-client-phone">-</div>
                </div>
                <div>
                    <div class="info-label">Distrito / Dirección</div>
                    <div class="info-text" id="pdf-client-address">-</div>
                </div>
                <div style="grid-column: 1 / -1; margin-top:5px; background: #FFFACD; padding: 10px; border-radius: 6px; border: 1px solid #FFC600;">
                    <div class="info-label" style="display:inline;">SISTEMA BASE SELECCIONADO: </div>
                    <div class="info-text" id="pdf-kit-name" style="font-weight:900; display:inline; border:none; color:#1A1A1A; font-size:15px;">ALARMA PLUS HOGAR</div>
                </div>
            </div>

            <!-- 2. Equipos Incluidos en el Kit Base -->
            <table class="kit-table" id="kit-table">
                <thead>
                    <tr><th class="qty">CANT.</th><th id="kit-title-lbl">DESCRIPCIÓN DEL KIT BASE HOGAR</th></tr>
                </thead>
                <tbody id="kit-body"></tbody>
            </table>

            <!-- Tabla final de la lista de addons que ÚNICAMENTE se ve en el PDF si hay items seleccionados -->
            <table class="kit-table" id="table-addons-render" style="display:none; margin-top:20px;">
                <thead>
                    <tr><th class="qty">CANT.</th><th>DISPOSITIVOS AÑADIDOS (ADD-ONS)</th></tr>
                </thead>
                <tbody id="tbody-addons-render"></tbody>
            </table>

            <!-- 4. Resumen de Inversión y Planes de Pago -->
            <div class="section-title" style="margin-top:25px;">Propuesta Económica y Planes de Pago</div>
            
            <div class="pay-tables-container">
                <!-- TC -->
                <div class="pay-table-wrapper">
                    <table class="pay-table">
                        <tr><th colspan="2">Pago con Tarjeta de Crédito (TC)</th></tr>
                        <tr class="discount-row">
                            <td>Meses 1-4 (Fórmula Promocional)</td>
                            <td class="green-amount" id="tc-promo">S/ 0.00</td>
                        </tr>
                        <tr>
                            <td>Desde mes 5 (Mensualidad Total)</td>
                            <td class="green-amount" id="tc-regular" style="color:#1A1A1A;">S/ 0.00</td>
                        </tr>
                    </table>
                </div>
                <!-- TD -->
                <div class="pay-table-wrapper">
                    <table class="pay-table">
                        <tr><th colspan="2">Pago con Tarjeta de Débito (TD)</th></tr>
                        <tr class="discount-row">
                            <td>Meses 1-4 (Fórmula Promocional)</td>
                            <td class="green-amount" id="td-promo">S/ 0.00</td>
                        </tr>
                        <tr>
                            <td>Desde mes 5 (Mensualidad Total)</td>
                            <td class="green-amount" id="td-regular" style="color:#1A1A1A;">S/ 0.00</td>
                        </tr>
                    </table>
                </div>
            </div>

            <!-- Resumen tabla -->
            <table class="resume-table">
                <thead>
                    <tr>
                        <th>Método de Pago</th>
                        <th>INVERSIÓN INSTAL. (Base + Extras)</th>
                        <th>Mensualidad Permanente (Mes 5+)</th>
                        <th>Plazo de Permanencia</th>
                    </tr>
                </thead>
                <tbody>
                    <tr>
                        <td><b>Débito Automático (TC o TD)</b></td>
                        <td id="res-tc-inst" class="green-amount" style="text-align:center; font-size:16px;">S/ 0.00</td>
                        <td id="res-tc-reg" style="font-size:16px;">S/ 0.00</td>
                        <td style="font-size:14px; font-weight:normal;">12 meses</td>
                    </tr>
                </tbody>
            </table>

            <div class="footer">
                Toda la información descrita está sujeta a revisión financiera y factibilidad técnica de instalación en el recinto.<br>
                <strong>Oferta de adicionales válida a nivel nacional. Vigencia general 7 días.</strong>
            </div>
        </div>
    </div>

    <!-- Mobile Navigation -->
    <div class="md:hidden fixed bottom-0 left-0 w-full bg-white border-t border-surface-container-highest flex justify-around items-center py-3 z-50">
        <a class="flex flex-col items-center gap-1 opacity-50" href="#">
            <span class="material-symbols-outlined text-xl">dashboard</span><span class="text-[10px] uppercase font-bold tracking-widest">Panel</span>
        </a>
        <a class="flex flex-col items-center gap-1 text-yellow-500" href="#">
            <span class="material-symbols-outlined text-xl" style="font-variation-settings: 'FILL' 1;">request_quote</span><span class="text-[10px] uppercase font-bold tracking-widest">Cotiz</span>
        </a>
        <a class="flex flex-col items-center gap-1 opacity-50" href="#">
            <span class="material-symbols-outlined text-xl">group</span><span class="text-[10px] uppercase font-bold tracking-widest">Clientes</span>
        </a>
    </div>

    <script>
        // Init Fields
        document.getElementById('pdf-quote-date').innerText = 'Fecha: ' + new Date().toLocaleDateString('es-PE', {{day:'2-digit',month:'2-digit',year:'numeric'}});
        document.getElementById('pdf-quote-number').innerText = 'COT-' + Math.floor(100000 + Math.random() * 900000);

        const kitHogar = [
            {{ qty: "02", desc: "PLACAS disuasorias" }}, {{ qty: "01", desc: "PANEL CENTRAL" }},
            {{ qty: "01", desc: "TECLADO" }}, {{ qty: "02", desc: "LLAVES INTELIGENTE" }},
            {{ qty: "01", desc: "BOTÓN DE PÁNICO (04 BOTONES)" }}, {{ qty: "02", desc: "PIR interior (sensores)" }},
            {{ qty: "01", desc: "MG interior (puerta / ventana)" }}
        ];

        const kitNegocio = [
            {{ qty: "02", desc: "PLACAS disuasorias" }}, {{ qty: "01", desc: "PANEL CENTRAL" }},
            {{ qty: "01", desc: "TECLADO" }}, {{ qty: "02", desc: "LLAVES INTELIGENTE" }},
            {{ qty: "01", desc: "BOTÓN DE PÁNICO (04 BOTONES)" }}, {{ qty: "02", desc: "PIR interior (sensores)" }}
        ];

        const addonsDB = [
            {{ id: '1', name: 'Detector PIR INT con cámara', inst: 189, rec_hogar: 8, rec_negocio: 10 }},
            {{ id: '2', name: 'Detector PIR INT sin cámara', inst: 0, rec_hogar: 6, rec_negocio: 8 }},
            {{ id: '3', name: 'Magnéticos', inst: 79, rec_hogar: 5, rec_negocio: 8 }},
            {{ id: '4', name: 'Pulsadores', inst: 49, rec_hogar: 1, rec_negocio: 3 }},
            {{ id: '5', name: 'Teclados / Sirenas', inst: 139, rec_hogar: 0, rec_negocio: 0 }},
            {{ id: '6', name: 'Cámara Exterior CCTV', inst: 299, rec_hogar: 20, rec_negocio: 20 }},
            {{ id: '7', name: 'Cámara Interior CCTV', inst: 129, rec_hogar: 15, rec_negocio: 20 }},
            {{ id: '8', name: 'CCTV DVR (DVR8 + DD1Tb)', inst: 399, rec_hogar: 0, rec_negocio: 0 }},
            {{ id: '9', name: 'CCTV Adaptador / Fuente', inst: 29, rec_hogar: 0, rec_negocio: 0 }},
            {{ id: '10', name: 'Repetidor', inst: 129, rec_hogar: 0, rec_negocio: 0 }},
            {{ id: '11', name: 'Otros Adicionales', inst: 99, rec_hogar: 0, rec_negocio: 0 }}
        ];

        function updateUI() {{
            document.getElementById('pdf-client-name').innerText = document.getElementById('client-name').value || '-';
            document.getElementById('pdf-client-doc').innerText = document.getElementById('client-doc').value || '-';
            document.getElementById('pdf-client-phone').innerText = document.getElementById('client-phone').value || '-';
            document.getElementById('pdf-client-address').innerText = document.getElementById('client-address').value || '-';
        }}

        function updateKitTable() {{
            const isHogar = document.getElementById('kit-type').value === 'hogar';
            document.getElementById('kit-title-lbl').innerText = `DESCRIPCIÓN DEL KIT BASE ${{isHogar ? 'HOGAR' : 'NEGOCIO'}}`;
            
            // UI text
            const selectEl = document.getElementById('kit-type');
            let comboText = selectEl.options[selectEl.selectedIndex].text;
            document.getElementById('pdf-kit-name').innerText = comboText.split(' (')[0];
            
            const tbody = document.getElementById('kit-body');
            tbody.innerHTML = '';
            (isHogar ? kitHogar : kitNegocio).forEach(item => {{
                tbody.innerHTML += `<tr><td class="qty">${{item.qty}}</td><td>${{item.desc}}</td></tr>`;
            }});
            calculateTotals();
        }}

        let addonCounter = 0;
        function addAddOnRow() {{
            const wrapper = document.getElementById('add-ons-wrapper');
            const rowId = `addon-row-${{addonCounter++}}`;
            
            let options = `<option value="">-- Seleccionar Nuevo Adicional --</option>`;
            addonsDB.forEach(a => options += `<option value="${{a.id}}">${{a.name}} (Inst. S/${{a.inst}})</option>`);

            const rowHTML = `
                <div class="flex gap-2 items-center bg-white p-2 rounded-xl shadow-sm border border-surface-container-highest" id="${{rowId}}">
                    <input type="number" min="1" value="1" class="addon-qty w-16 bg-surface-container-lowest border-none focus:ring-2 focus:ring-yellow-400 rounded-lg p-3 text-center font-bold text-[#1b1b1b]" oninput="calculateTotals()">
                    <select class="addon-select flex-grow bg-surface-container-lowest border-none focus:ring-2 focus:ring-yellow-400 rounded-lg p-3 text-sm font-semibold text-[#1b1b1b]" onchange="calculateTotals()">
                        ${{options}}
                    </select>
                    <button type="button" class="text-red-500 hover:bg-red-50 p-3 rounded-lg transition-colors flex items-center justify-center" onclick="document.getElementById('${{rowId}}').remove(); calculateTotals();">
                        <span class="material-symbols-outlined">delete</span>
                    </button>
                </div>
            `;
            wrapper.insertAdjacentHTML('beforeend', rowHTML);
        }}

        function calculateTotals() {{
            updateUI();
            const kitType = document.getElementById('kit-type').value; 
            const isHogar = kitType === 'hogar';
            
            let baseRec = isHogar ? 179 : 199;
            let sumExtRec = 0;
            let baseInst = parseFloat(document.getElementById('inst-base').value || 0);
            let sumExtInst = 0;
            
            let htmlAddonsRender = "";

            const rows = document.querySelectorAll('#add-ons-wrapper > div');
            rows.forEach(row => {{
                const qtyInput = row.querySelector('.addon-qty');
                const selInput = row.querySelector('.addon-select');
                if(!qtyInput || !selInput) return;
                
                const qty = parseInt(qtyInput.value || 0);
                const sel = selInput.value;
                
                if(sel && qty > 0) {{
                    const dbItem = addonsDB.find(x => x.id === sel);
                    sumExtInst += (dbItem.inst * qty);
                    const recAdd = isHogar ? dbItem.rec_hogar : dbItem.rec_negocio;
                    sumExtRec += (recAdd * qty);
                    htmlAddonsRender += `<tr><td class="qty">${{('0'+qty).slice(-2)}}</td><td><b>${{dbItem.name}}</b><br><span style="font-size:11px; color:#666;">(Rent. extra: S/${{recAdd}} mes/und | Inst: S/${{dbItem.inst}}/und)</span></td></tr>`;
                }}
            }});

            // Update PDF list
            const tableAddonsRender = document.getElementById('table-addons-render');
            const tbodyAddonsRender = document.getElementById('tbody-addons-render');
            if(htmlAddonsRender !== "") {{
                tbodyAddonsRender.innerHTML = htmlAddonsRender;
                tableAddonsRender.style.display = "table";
            }} else {{
                tableAddonsRender.style.display = "none";
            }}

            // Math
            let totalRec = baseRec + sumExtRec;
            let totalInst = baseInst + sumExtInst;

            let tcPromo = (totalRec * 0.80) - 20; 
            if(tcPromo < 0) tcPromo = 0;
            let tdPromo = (totalRec * 0.80);

            const fmt = val => "S/ " + val.toFixed(2);
            
            // UPDATE ON-SCREEN UI
            document.getElementById('ui-base-inst').innerText = fmt(baseInst);
            document.getElementById('ui-ext-inst').innerText = fmt(sumExtInst);
            document.getElementById('ui-total-inst').innerText = fmt(totalInst);
            
            document.getElementById('ui-base-rec').innerText = fmt(baseRec);
            document.getElementById('ui-ext-rec').innerText = fmt(sumExtRec);
            document.getElementById('ui-total-rec').innerText = fmt(totalRec);
            
            document.getElementById('ui-promo-tc').innerText = fmt(tcPromo);
            document.getElementById('ui-promo-td').innerText = fmt(tdPromo);

            // UPDATE PDF TEMPLATE
            document.getElementById('tc-promo').innerText = fmt(tcPromo);
            document.getElementById('tc-regular').innerText = fmt(totalRec);
            document.getElementById('td-promo').innerText = fmt(tdPromo);
            document.getElementById('td-regular').innerText = fmt(totalRec);
            
            document.getElementById('res-tc-inst').innerText = fmt(totalInst);
            document.getElementById('res-tc-reg').innerText = fmt(totalRec);
        }}

        // Initialize display
        updateKitTable();

        function generatePDF() {{
            document.body.classList.add('pdf-mode-active');
            let clientName = (document.getElementById('client-name').value || 'Cliente').replace(/[^a-zA-Z0-9]/g, '_');
            
            const element = document.getElementById('pdf-content');
            
            const opt = {{
                margin:       12,
                filename:     `Cotizacion_Prosegur_${{clientName}}.pdf`,
                image:        {{ type: 'jpeg', quality: 1 }},
                html2canvas:  {{ scale: 2, useCORS: true, logging: false }},
                jsPDF:        {{ unit: 'mm', format: 'a4', orientation: 'portrait' }}
            }};

            setTimeout(() => {{
                html2pdf().set(opt).from(element).save().then(() => {{
                    document.body.classList.remove('pdf-mode-active');
                }}).catch(e => {{
                    console.error('Error', e);
                    document.body.classList.remove('pdf-mode-active');
                }});
            }}, 100); 
        }}
    </script>
</body>
</html>"""

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_out)

print("Merge done!")

