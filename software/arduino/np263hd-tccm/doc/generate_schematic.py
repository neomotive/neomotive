"""
Generator for NP263HD TCCM Electrical Schematic Diagram
Outputs:
  - schematic.svg (Pure SVG with explicit XML presentation attributes, universally compatible)
  - schematic.pdf (Vector PDF via PyMuPDF)
  - schematic.png (High-resolution 144 DPI preview on pure white background)
"""

import sys
import os
import pymupdf

def build_schematic():
    W, H = 2400, 1650
    
    svg = []
    svg.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
    svg.append('<defs>')
    
    # Reusable Component Symbols with 100% EXPLICIT presentation attributes (NO CSS class dependence)
    svg.append('''
        <!-- Resistor Horizontal -->
        <g id="resistor-h">
            <line x1="-25" y1="0" x2="-16" y2="0" stroke="#0f172a" stroke-width="2" fill="none"/>
            <polyline points="-16,0 -12,-6 -6,6 0,-6 6,6 12,-6 16,0" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
            <line x1="16" y1="0" x2="25" y2="0" stroke="#0f172a" stroke-width="2" fill="none"/>
        </g>
        
        <!-- Resistor Vertical -->
        <g id="resistor-v">
            <line x1="0" y1="-25" x2="0" y2="-16" stroke="#0f172a" stroke-width="2" fill="none"/>
            <polyline points="0,-16 -6,-12 6,-6 -6,0 6,6 -6,12 0,16" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
            <line x1="0" y1="16" x2="0" y2="25" stroke="#0f172a" stroke-width="2" fill="none"/>
        </g>

        <!-- Capacitor Non-polarized Vertical -->
        <g id="cap-v">
            <line x1="0" y1="-20" x2="0" y2="-5" stroke="#0f172a" stroke-width="2" fill="none"/>
            <line x1="-12" y1="-5" x2="12" y2="-5" stroke="#0f172a" stroke-width="2" fill="none"/>
            <line x1="-12" y1="5" x2="12" y2="5" stroke="#0f172a" stroke-width="2" fill="none"/>
            <line x1="0" y1="5" x2="0" y2="20" stroke="#0f172a" stroke-width="2" fill="none"/>
        </g>

        <!-- Polarized Electrolytic Capacitor Vertical -->
        <g id="cap-pol-v">
            <line x1="0" y1="-22" x2="0" y2="-6" stroke="#0f172a" stroke-width="2" fill="none"/>
            <line x1="-13" y1="-6" x2="13" y2="-6" stroke="#0f172a" stroke-width="2.5" fill="none"/>
            <path d="M -13,6 Q 0,13 13,6" fill="none" stroke="#0f172a" stroke-width="2"/>
            <line x1="0" y1="9.5" x2="0" y2="22" stroke="#0f172a" stroke-width="2" fill="none"/>
            <text x="7" y="-8" font-family="'Segoe UI', Arial, sans-serif" font-size="11" font-weight="bold" fill="#b91c1c">+</text>
        </g>

        <!-- AGND (Analog Ground - triangle with label) -->
        <g id="agnd">
            <line x1="0" y1="0" x2="0" y2="8" stroke="#16a34a" stroke-width="2" fill="none"/>
            <polygon points="-9,8 9,8 0,19" fill="#16a34a" stroke="#16a34a" stroke-width="1"/>
            <text x="11" y="16" font-family="Consolas, monospace" font-size="11" font-weight="bold" fill="#15803d">AGND</text>
        </g>

        <!-- PGND (Power Ground - 3 horizontal bars) -->
        <g id="pgnd">
            <line x1="0" y1="0" x2="0" y2="8" stroke="#334155" stroke-width="2.2" fill="none"/>
            <line x1="-13" y1="8" x2="13" y2="8" stroke="#334155" stroke-width="2.5" fill="none"/>
            <line x1="-8" y1="13" x2="8" y2="13" stroke="#334155" stroke-width="2" fill="none"/>
            <line x1="-4" y1="18" x2="4" y2="18" stroke="#334155" stroke-width="1.8" fill="none"/>
            <text x="15" y="15" font-family="Consolas, monospace" font-size="11" font-weight="bold" fill="#1e293b">PGND</text>
        </g>

        <!-- Case/Chassis Ground -->
        <g id="case-gnd">
            <line x1="0" y1="0" x2="0" y2="8" stroke="#475569" stroke-width="2" fill="none"/>
            <line x1="-12" y1="8" x2="12" y2="8" stroke="#475569" stroke-width="2" fill="none"/>
            <line x1="-10" y1="12" x2="-6" y2="8" stroke="#475569" stroke-width="1.5" fill="none"/>
            <line x1="-5" y1="12" x2="-1" y2="8" stroke="#475569" stroke-width="1.5" fill="none"/>
            <line x1="0" y1="12" x2="4" y2="8" stroke="#475569" stroke-width="1.5" fill="none"/>
            <line x1="5" y1="12" x2="9" y2="8" stroke="#475569" stroke-width="1.5" fill="none"/>
            <text x="14" y="12" font-family="Consolas, monospace" font-size="9" fill="#475569">CASE</text>
        </g>

        <!-- Ferrite Bead Horizontal -->
        <g id="ferrite-h">
            <line x1="-20" y1="0" x2="-14" y2="0" stroke="#0f172a" stroke-width="2" fill="none"/>
            <rect x="-14" y="-7" width="28" height="14" rx="3" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.8"/>
            <line x1="-14" y1="0" x2="14" y2="0" stroke="#475569" stroke-width="1.5" stroke-dasharray="2 2" fill="none"/>
            <line x1="14" y1="0" x2="20" y2="0" stroke="#0f172a" stroke-width="2" fill="none"/>
        </g>

        <!-- Ferrite Bead Vertical -->
        <g id="ferrite-v">
            <line x1="0" y1="-20" x2="0" y2="-14" stroke="#0f172a" stroke-width="2" fill="none"/>
            <rect x="-7" y="-14" width="14" height="28" rx="3" fill="#cbd5e1" stroke="#0f172a" stroke-width="1.8"/>
            <line x1="0" y1="-14" x2="0" y2="14" stroke="#475569" stroke-width="1.5" stroke-dasharray="2 2" fill="none"/>
            <line x1="0" y1="14" x2="0" y2="20" stroke="#0f172a" stroke-width="2" fill="none"/>
        </g>

        <!-- Zener Diode Vertical (Cathode top with bent bar) -->
        <g id="zener-v-up">
            <line x1="0" y1="20" x2="0" y2="8" stroke="#0f172a" stroke-width="2" fill="none"/>
            <polygon points="-8,8 8,8 0,-8" fill="#0f172a" stroke="#0f172a" stroke-width="1"/>
            <polyline points="-11,-4 -8,-8 8,-8 11,-12" fill="none" stroke="#0f172a" stroke-width="2"/>
            <line x1="0" y1="-8" x2="0" y2="-20" stroke="#0f172a" stroke-width="2" fill="none"/>
        </g>

        <!-- Unidirectional TVS Vertical (Cathode top) -->
        <g id="tvs-uni-v">
            <line x1="0" y1="20" x2="0" y2="8" stroke="#0f172a" stroke-width="2" fill="none"/>
            <polygon points="-8,8 8,8 0,-8" fill="#0f172a" stroke="#0f172a" stroke-width="1"/>
            <polyline points="-11,-4 -8,-8 8,-8 11,-12" fill="none" stroke="#0f172a" stroke-width="2"/>
            <line x1="0" y1="-8" x2="0" y2="-20" stroke="#0f172a" stroke-width="2" fill="none"/>
        </g>

        <!-- Bidirectional TVS Vertical -->
        <g id="tvs-bi-v">
            <line x1="0" y1="-24" x2="0" y2="-10" stroke="#0f172a" stroke-width="2" fill="none"/>
            <polygon points="-8,-10 8,-10 0,0" fill="#0f172a" stroke="#0f172a" stroke-width="1"/>
            <polyline points="-11,-4 -8,0 8,0 11,4" fill="none" stroke="#0f172a" stroke-width="2"/>
            <polygon points="-8,10 8,10 0,0" fill="#0f172a" stroke="#0f172a" stroke-width="1"/>
            <line x1="0" y1="10" x2="0" y2="24" stroke="#0f172a" stroke-width="2" fill="none"/>
        </g>

        <!-- BAT54S Dual Schottky Clamp Package Symbol -->
        <g id="bat54s">
            <rect x="-24" y="-30" width="48" height="60" rx="4" fill="#ffffff" stroke="#64748b" stroke-width="1.5"/>
            <text x="0" y="-34" font-family="Consolas, monospace" font-size="9" font-weight="bold" fill="#334155" text-anchor="middle">BAT54S</text>
            <!-- Diode 1 (AGND to Signal) -->
            <line x1="0" y1="26" x2="0" y2="12" stroke="#0f172a" stroke-width="1.5" fill="none"/>
            <polygon points="-6,12 6,12 0,2" fill="#0f172a"/>
            <polyline points="-8,0 -6,2 6,2 8,4" fill="none" stroke="#0f172a" stroke-width="1.5"/>
            <line x1="0" y1="2" x2="0" y2="-2" stroke="#0f172a" stroke-width="1.5" fill="none"/>
            <!-- Diode 2 (Signal to +5V) -->
            <polygon points="-6,-2 6,-2 0,-12" fill="#0f172a"/>
            <polyline points="-8,-14 -6,-12 6,-12 8,-10" fill="none" stroke="#0f172a" stroke-width="1.5"/>
            <line x1="0" y1="-12" x2="0" y2="-26" stroke="#0f172a" stroke-width="1.5" fill="none"/>
            <!-- Center tap out to left -->
            <line x1="0" y1="0" x2="-24" y2="0" stroke="#0f172a" stroke-width="1.5" fill="none"/>
            <circle cx="0" cy="0" r="2.5" fill="#0f172a"/>
            <text x="6" y="24" font-family="Consolas, monospace" font-size="8" fill="#64748b">1(AGND)</text>
            <text x="6" y="-18" font-family="Consolas, monospace" font-size="8" fill="#64748b">2(+5V)</text>
            <text x="-16" y="-5" font-family="Consolas, monospace" font-size="8" fill="#64748b">3</text>
        </g>

        <!-- Clean Relay SPDT Symbol: Left Inputs (Coil, NC, NO), Right Output (COM) -->
        <g id="relay-spdt-clean">
            <rect x="-45" y="-50" width="90" height="100" rx="4" fill="#ffffff" stroke="#1e293b" stroke-width="1.8"/>
            <!-- Coil at top -->
            <path d="M -30,-30 C -30,-22 -22,-22 -22,-30 C -22,-22 -14,-22 -14,-30 C -14,-22 -6,-22 -6,-30" fill="none" stroke="#2563eb" stroke-width="2"/>
            <line x1="-45" y1="-30" x2="-30" y2="-30" stroke="#2563eb" stroke-width="2" fill="none"/>
            <line x1="-6" y1="-30" x2="0" y2="-30" stroke="#2563eb" stroke-width="2" fill="none"/>
            <text x="-20" y="-37" font-family="Consolas, monospace" font-size="8.5" fill="#2563eb" text-anchor="middle">COIL</text>
            
            <!-- NC Contact (Top Left) -->
            <line x1="-45" y1="-5" x2="-25" y2="-5" stroke="#0f172a" stroke-width="2" fill="none"/>
            <circle cx="-25" cy="-5" r="3" fill="#0f172a"/>
            <text x="-40" y="-10" font-family="Consolas, monospace" font-size="9" font-weight="bold" fill="#0f172a">NC</text>
            
            <!-- NO Contact (Bottom Left) -->
            <line x1="-45" y1="30" x2="-25" y2="30" stroke="#0f172a" stroke-width="2" fill="none"/>
            <circle cx="-25" cy="30" r="3" fill="#0f172a"/>
            <text x="-40" y="25" font-family="Consolas, monospace" font-size="9" font-weight="bold" fill="#0f172a">NO</text>
            
            <!-- COM Terminal (Right) -->
            <line x1="25" y1="12" x2="45" y2="12" stroke="#0f172a" stroke-width="2" fill="none"/>
            <circle cx="25" cy="12" r="3" fill="#0f172a"/>
            <text x="38" y="6" font-family="Consolas, monospace" font-size="9" font-weight="bold" fill="#0f172a" text-anchor="end">COM</text>
            
            <!-- Moving Armature: default connects to NC -->
            <line x1="25" y1="12" x2="-22" y2="-3" stroke="#0f172a" stroke-width="2.5" stroke-linecap="round" fill="none"/>
        </g>
    ''')
    svg.append('</defs>')

    # 1. Base White Canvas (Full Solid White Background)
    svg.append(f'<rect x="0" y="0" width="{W}" height="{H}" fill="#ffffff"/>')
    
    # 2. Outer Border & Engineering Frame (Explicit fill="none")
    m = 30
    svg.append(f'<rect x="{m}" y="{m}" width="{W - 2*m}" height="{H - 2*m}" fill="none" stroke="#0f172a" stroke-width="3.5"/>')
    svg.append(f'<rect x="{m+10}" y="{m+10}" width="{W - 2*m - 20}" height="{H - 2*m - 20}" fill="none" stroke="#334155" stroke-width="1.2"/>')
    
    # Grid coordinate markings
    cols = ['1', '2', '3', '4', '5', '6']
    rows = ['A', 'B', 'C', 'D']
    col_w = (W - 2*m - 20) / 6
    row_h = (H - 2*m - 20) / 4
    
    for i, c in enumerate(cols):
        cx = m + 10 + i * col_w + col_w/2
        svg.append(f'<text x="{cx}" y="{m+7}" font-family="Consolas, monospace" font-size="9" fill="#64748b" text-anchor="middle">{c}</text>')
        svg.append(f'<text x="{cx}" y="{H - m - 2}" font-family="Consolas, monospace" font-size="9" fill="#64748b" text-anchor="middle">{c}</text>')
    
    for i, r in enumerate(rows):
        ry = m + 10 + i * row_h + row_h/2
        svg.append(f'<text x="{m+5}" y="{ry+3}" font-family="Consolas, monospace" font-size="9" fill="#64748b" text-anchor="middle">{r}</text>')
        svg.append(f'<text x="{W - m - 5}" y="{ry+3}" font-family="Consolas, monospace" font-size="9" fill="#64748b" text-anchor="middle">{r}</text>')

    # Title Block (Bottom Right)
    tb_w, tb_h = 490, 140
    tb_x = W - m - 10 - tb_w
    tb_y = H - m - 10 - tb_h
    svg.append(f'''
    <g id="title-block">
        <rect x="{tb_x}" y="{tb_y}" width="{tb_w}" height="{tb_h}" fill="#f8fafc" stroke="#1e293b" stroke-width="1.8"/>
        <line x1="{tb_x}" y1="{tb_y+40}" x2="{tb_x+tb_w}" y2="{tb_y+40}" stroke="#1e293b" stroke-width="1" fill="none"/>
        <line x1="{tb_x}" y1="{tb_y+75}" x2="{tb_x+tb_w}" y2="{tb_y+75}" stroke="#1e293b" stroke-width="1" fill="none"/>
        <line x1="{tb_x}" y1="{tb_y+105}" x2="{tb_x+tb_w}" y2="{tb_y+105}" stroke="#1e293b" stroke-width="1" fill="none"/>
        <line x1="{tb_x+290}" y1="{tb_y+40}" x2="{tb_x+290}" y2="{tb_y+140}" stroke="#1e293b" stroke-width="1" fill="none"/>
        <line x1="{tb_x+390}" y1="{tb_y+75}" x2="{tb_x+390}" y2="{tb_y+140}" stroke="#1e293b" stroke-width="1" fill="none"/>
        
        <text x="{tb_x+15}" y="{tb_y+26}" font-family="'Segoe UI', Arial, sans-serif" font-size="16" font-weight="900" fill="#0f172a" letter-spacing="1.5">NEOMOTIVE CONTROLS</text>
        <text x="{tb_x+tb_w-15}" y="{tb_y+25}" font-family="Consolas, monospace" font-size="10.5" font-weight="bold" fill="#0284c7" text-anchor="end">OPEN-HARDWARE</text>
        
        <text x="{tb_x+15}" y="{tb_y+62}" font-family="'Segoe UI', Arial, sans-serif" font-size="15" font-weight="bold" fill="#1e3a8a">NP263HD TCCM CONTROLLER</text>
        
        <text x="{tb_x+15}" y="{tb_y+93}" font-family="'Segoe UI', Arial, sans-serif" font-size="13" fill="#475569">MCU: Arduino Nano (ATmega328, 5V)</text>
        <text x="{tb_x+15}" y="{tb_y+124}" font-family="'Segoe UI', Arial, sans-serif" font-size="13" fill="#475569">DOC REF: doc/schematic.md</text>
        
        <text x="{tb_x+300}" y="{tb_y+58}" font-family="Consolas, monospace" font-size="9.5" fill="#64748b">REVISION</text>
        <text x="{tb_x+300}" y="{tb_y+70}" font-family="Consolas, monospace" font-size="11.5" font-weight="bold" fill="#0f172a">REV 1.0</text>
        
        <text x="{tb_x+300}" y="{tb_y+92}" font-family="Consolas, monospace" font-size="9.5" fill="#64748b">DATE</text>
        <text x="{tb_x+300}" y="{tb_y+103}" font-family="Consolas, monospace" font-size="10.5" font-weight="bold" fill="#0f172a">2026-11-08</text>
        
        <text x="{tb_x+400}" y="{tb_y+92}" font-family="Consolas, monospace" font-size="9.5" fill="#64748b">SHEET</text>
        <text x="{tb_x+400}" y="{tb_y+103}" font-family="Consolas, monospace" font-size="10.5" font-weight="bold" fill="#0f172a">1 OF 1</text>
        
        <text x="{tb_x+300}" y="{tb_y+124}" font-family="Consolas, monospace" font-size="9.5" fill="#64748b">STATUS: <tspan font-weight="bold" fill="#15803d">RELEASED</tspan></text>
    </g>
    ''')

    # Subsystem Outline Boxes (All with explicit fill="#f8fafc" or fill="#ffffff")
    def sub_box(x, y, w, h, title):
        svg.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="#f8fafc" stroke="#94a3b8" stroke-width="1.5" stroke-dasharray="6 4"/>')
        svg.append(f'<text x="{x+15}" y="{y+25}" font-family="\'Segoe UI\', Arial, sans-serif" font-size="14.5" font-weight="bold" fill="#1e3a8a" letter-spacing="0.5">{title}</text>')

    sub_box(55, 55, 670, 430, "1. POWER INPUT, REVERSE-POLARITY &amp; 5V BUCK REGULATOR")
    sub_box(750, 55, 560, 740, "2. MCU — ARDUINO NANO (ATmega328, 5V)")
    sub_box(55, 505, 670, 290, "3. 4WD MODE SWITCH FRONT-END (→ A0)")
    sub_box(55, 815, 670, 300, "4. POSITION ENCODER FRONT-END (→ A1)")
    sub_box(55, 1135, 670, 210, "5. NEUTRAL SAFETY INPUT (GS3000 → D2)")
    sub_box(1340, 55, 995, 660, "6. MOTOR DRIVER (2-RELAY H-BRIDGE) &amp; SUPPRESSION")
    sub_box(1340, 735, 995, 290, "7. INDICATOR LAMP DRIVERS (ULN2003A, D5–D8) [PROVISIONAL]")
    sub_box(55, 1365, W - 140 - tb_w, 230, "8. GROUNDING ARCHITECTURE &amp; BILL OF MATERIALS (BOM)")

    # Common text / styling helpers
    wire_std = 'fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
    wire_vbat = 'fill="none" stroke="#dc2626" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'
    wire_5v = 'fill="none" stroke="#ea580c" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'
    wire_agnd = 'fill="none" stroke="#16a34a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
    wire_pgnd = 'fill="none" stroke="#334155" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'
    wire_mot = 'fill="none" stroke="#7c2d12" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"'

    def comp_label(x, y, ref, val, anchor="middle"):
        svg.append(f'<text x="{x}" y="{y}" font-family="\'Segoe UI\', Arial, sans-serif" font-size="13" font-weight="bold" fill="#1e293b" text-anchor="{anchor}">{ref}</text>')
        svg.append(f'<text x="{x}" y="{y+14}" font-family="\'Segoe UI\', Arial, sans-serif" font-size="11" fill="#475569" text-anchor="{anchor}">{val}</text>')

    # =========================================================================
    # SECTION 1: POWER SUPPLY & PROTECTION
    # =========================================================================
    j1_x, j1_y = 80, 130
    svg.append(f'''
    <g id="J1-connector">
        <rect x="{j1_x}" y="{j1_y}" width="100" height="85" rx="5" fill="#fffbeb" stroke="#b45309" stroke-width="1.8"/>
        <text x="{j1_x+50}" y="{j1_y+18}" font-family="Consolas, monospace" font-size="11" font-weight="bold" fill="#92400e" text-anchor="middle">J1 (HARNESS)</text>
        <circle cx="{j1_x+85}" cy="{j1_y+40}" r="4" fill="#b91c1c"/>
        <text x="{j1_x+10}" y="{j1_y+44}" font-family="Consolas, monospace" font-size="10.5" font-weight="bold" fill="#0f172a">1: +12V</text>
        <circle cx="{j1_x+85}" cy="{j1_y+68}" r="4" fill="#334155"/>
        <text x="{j1_x+10}" y="{j1_y+72}" font-family="Consolas, monospace" font-size="10.5" font-weight="bold" fill="#0f172a">2: PGND</text>
        <text x="{j1_x+50}" y="{j1_y+103}" font-family="Consolas, monospace" font-size="9.5" fill="#dc2626" text-anchor="middle">EXT FUSE ~5A</text>
    </g>
    ''')

    fb1_x, fb1_y = 230, 170
    svg.append(f'<line x1="{j1_x+85}" y1="{j1_y+40}" x2="{fb1_x-20}" y2="{fb1_y}" {wire_vbat}/>')
    svg.append(f'<use href="#ferrite-h" x="{fb1_x}" y="{fb1_y}"/>')
    comp_label(fb1_x, fb1_y - 12, "FB1", "Ferrite (EMI)")

    # Q1 P-FET Reverse-Polarity
    q1_cx, q1_cy = 340, 170
    svg.append(f'<line x1="{fb1_x+20}" y1="{fb1_y}" x2="{q1_cx-24}" y2="{q1_cy}" {wire_vbat}/>')
    svg.append(f'<circle cx="{q1_cx-15}" cy="{q1_cy}" r="3.5" fill="#dc2626"/>')
    
    svg.append(f'''
    <g id="Q1-pmos">
        <rect x="{q1_cx-25}" y="{q1_cy-25}" width="50" height="50" rx="4" fill="#ffffff" stroke="#1e293b" stroke-width="1.8"/>
        <text x="{q1_cx}" y="{q1_cy-29}" font-family="'Segoe UI', Arial, sans-serif" font-size="13" font-weight="bold" fill="#1e293b" text-anchor="middle">Q1</text>
        <text x="{q1_cx}" y="{q1_cy+38}" font-family="'Segoe UI', Arial, sans-serif" font-size="11" fill="#475569" text-anchor="middle">P-FET (≥40V, 5A)</text>
        <text x="{q1_cx-17}" y="{q1_cy-10}" font-family="Consolas, monospace" font-size="9" fill="#475569">S</text>
        <text x="{q1_cx+12}" y="{q1_cy-10}" font-family="Consolas, monospace" font-size="9" fill="#475569">D</text>
        <text x="{q1_cx-4}" y="{q1_cy+18}" font-family="Consolas, monospace" font-size="9" fill="#475569">G</text>
        <path d="M {q1_cx-15},{q1_cy} L {q1_cx-5},{q1_cy} M {q1_cx-5},{q1_cy-12} L {q1_cx-5},{q1_cy+12} M {q1_cx+5},{q1_cy-12} L {q1_cx+5},{q1_cy+12} M {q1_cx+5},{q1_cy} L {q1_cx+15},{q1_cy}" stroke="#0f172a" stroke-width="1.8" fill="none"/>
        <line x1="{q1_cx}" y1="{q1_cy+5}" x2="{q1_cx}" y2="{q1_cy+25}" stroke="#0f172a" stroke-width="1.8" fill="none"/>
    </g>
    ''')

    gate_y = 250
    svg.append(f'<line x1="{q1_cx}" y1="{q1_cy+25}" x2="{q1_cx}" y2="{gate_y}" {wire_std}/>')
    svg.append(f'<line x1="{q1_cx-15}" y1="{q1_cy}" x2="{q1_cx-15}" y2="{gate_y}" {wire_std}/>')
    svg.append(f'<circle cx="{q1_cx-15}" cy="{gate_y}" r="3.5" fill="#0f172a"/>')
    
    r1_x = q1_cx - 80
    svg.append(f'<line x1="{q1_cx-15}" y1="{gate_y-30}" x2="{r1_x+25}" y2="{gate_y-30}" {wire_std}/>')
    svg.append(f'<circle cx="{q1_cx-15}" cy="{gate_y-30}" r="3.5" fill="#0f172a"/>')
    svg.append(f'<use href="#resistor-h" x="{r1_x}" y="{gate_y-30}"/>')
    comp_label(r1_x, gate_y - 42, "R1", "100k")
    svg.append(f'<line x1="{r1_x-25}" y1="{gate_y-30}" x2="{r1_x-40}" y2="{gate_y-30}" {wire_std}/>')
    svg.append(f'<line x1="{r1_x-40}" y1="{gate_y-30}" x2="{r1_x-40}" y2="{gate_y+30}" {wire_std}/>')
    
    d1_x = q1_cx - 80
    svg.append(f'<use href="#zener-v-up" x="{d1_x}" y="{gate_y+15}"/>')
    comp_label(d1_x - 18, gate_y + 16, "D1", "15V Zener", "end")
    svg.append(f'<line x1="{d1_x}" y1="{gate_y-5}" x2="{q1_cx-15}" y2="{gate_y-5}" {wire_std}/>')
    svg.append(f'<circle cx="{q1_cx-15}" cy="{gate_y-5}" r="3.5" fill="#0f172a"/>')
    svg.append(f'<line x1="{d1_x}" y1="{gate_y+35}" x2="{r1_x-40}" y2="{gate_y+35}" {wire_std}/>')
    
    svg.append(f'<line x1="{q1_cx}" y1="{gate_y}" x2="{r1_x-40}" y2="{gate_y}" {wire_std}/>')
    svg.append(f'<circle cx="{q1_cx}" cy="{gate_y}" r="3.5" fill="#0f172a"/>')
    svg.append(f'<line x1="{r1_x-40}" y1="{gate_y+35}" x2="{r1_x-40}" y2="{gate_y+55}" {wire_pgnd}/>')
    svg.append(f'<use href="#pgnd" x="{r1_x-40}" y="{gate_y+55}"/>')

    # VBAT Bus
    vbat_bus_y = 170
    vbat_start_x = q1_cx + 25
    vbat_end_x = 700
    svg.append(f'<line x1="{vbat_start_x}" y1="{vbat_bus_y}" x2="{vbat_end_x}" {wire_vbat}/>')
    svg.append(f'<text x="{vbat_start_x+10}" y="{vbat_bus_y-10}" font-family="Consolas, monospace" font-size="12" font-weight="bold" fill="#b91c1c">VBAT (+12V PROT BUS)</text>')

    # TVS1
    tvs1_x = 450
    svg.append(f'<circle cx="{tvs1_x}" cy="{vbat_bus_y}" r="3.5" fill="#dc2626"/>')
    svg.append(f'<line x1="{tvs1_x}" y1="{vbat_bus_y}" x2="{tvs1_x}" y2="{vbat_bus_y+40}" {wire_std}/>')
    svg.append(f'<use href="#tvs-uni-v" x="{tvs1_x}" y="{vbat_bus_y+60}"/>')
    comp_label(tvs1_x + 15, vbat_bus_y + 56, "TVS1", "SMCJ26A (24V)", "start")
    svg.append(f'<line x1="{tvs1_x}" y1="{vbat_bus_y+80}" x2="{tvs1_x}" y2="{vbat_bus_y+105}" {wire_pgnd}/>')
    svg.append(f'<use href="#pgnd" x="{tvs1_x}" y="{vbat_bus_y+105}"/>')

    # C1 & C2
    c1_x = 525
    svg.append(f'<circle cx="{c1_x}" cy="{vbat_bus_y}" r="3.5" fill="#dc2626"/>')
    svg.append(f'<line x1="{c1_x}" y1="{vbat_bus_y}" x2="{c1_x}" y2="{vbat_bus_y+40}" {wire_std}/>')
    svg.append(f'<use href="#cap-pol-v" x="{c1_x}" y="{vbat_bus_y+62}"/>')
    comp_label(c1_x + 15, vbat_bus_y + 56, "C1", "100µF 50V", "start")
    svg.append(f'<line x1="{c1_x}" y1="{vbat_bus_y+84}" x2="{c1_x}" y2="{vbat_bus_y+105}" {wire_pgnd}/>')
    svg.append(f'<use href="#pgnd" x="{c1_x}" y="{vbat_bus_y+105}"/>')

    c2_x = 585
    svg.append(f'<circle cx="{c2_x}" cy="{vbat_bus_y}" r="3.5" fill="#dc2626"/>')
    svg.append(f'<line x1="{c2_x}" y1="{vbat_bus_y}" x2="{c2_x}" y2="{vbat_bus_y+40}" {wire_std}/>')
    svg.append(f'<use href="#cap-v" x="{c2_x}" y="{vbat_bus_y+60}"/>')
    comp_label(c2_x + 15, vbat_bus_y + 56, "C2", "100nF", "start")
    svg.append(f'<line x1="{c2_x}" y1="{vbat_bus_y+80}" x2="{c2_x}" y2="{vbat_bus_y+105}" {wire_pgnd}/>')
    svg.append(f'<use href="#pgnd" x="{c2_x}" y="{vbat_bus_y+105}"/>')

    # VBAT Feed to Section 6
    vbat_motor_tap_x = 660
    svg.append(f'<circle cx="{vbat_motor_tap_x}" cy="{vbat_bus_y}" r="3.5" fill="#dc2626"/>')
    svg.append(f'<line x1="{vbat_motor_tap_x}" y1="{vbat_bus_y}" x2="{vbat_motor_tap_x}" y2="40" {wire_vbat}/>')
    svg.append(f'<line x1="{vbat_motor_tap_x}" y1="40" x2="1400" y2="40" {wire_vbat}/>')
    svg.append(f'<text x="{vbat_motor_tap_x+10}" y="35" font-family="Consolas, monospace" font-size="12" font-weight="bold" fill="#b91c1c">VBAT → MOTOR RELAY FEED (SEC 6)</text>')

    # Buck Regulator Feed
    buck_feed_x = 240
    svg.append(f'<circle cx="{buck_feed_x}" cy="{vbat_bus_y}" r="3.5" fill="#dc2626"/>')
    svg.append(f'<line x1="{buck_feed_x}" y1="{vbat_bus_y}" x2="{buck_feed_x}" y2="330" {wire_vbat}/>')
    svg.append(f'<use href="#ferrite-v" x="{buck_feed_x}" y="350"/>')
    comp_label(buck_feed_x + 20, 346, "FB2", "Ferrite", "start")
    svg.append(f'<line x1="{buck_feed_x}" y1="370" x2="{buck_feed_x}" y2="390" {wire_vbat}/>')

    # C3 10uF
    c3_x = 180
    svg.append(f'<circle cx="{buck_feed_x}" cy="390" r="3.5" fill="#dc2626"/>')
    svg.append(f'<line x1="{buck_feed_x}" y1="390" x2="{c3_x}" y2="390" {wire_vbat}/>')
    svg.append(f'<use href="#cap-v" x="{c3_x}" y="415"/>')
    comp_label(c3_x - 15, 413, "C3", "10µF", "end")
    svg.append(f'<line x1="{c3_x}" y1="435" x2="{c3_x}" y2="455" {wire_pgnd}/>')
    svg.append(f'<use href="#pgnd" x="{c3_x}" y="455"/>')

    # LM2596 Module Block
    lm_x, lm_y = 270, 360
    svg.append(f'''
    <g id="U2-LM2596">
        <rect x="{lm_x}" y="{lm_y}" width="160" height="90" rx="6" fill="#f0f7ff" stroke="#2563eb" stroke-width="1.8"/>
        <text x="{lm_x+80}" y="{lm_y+24}" font-family="'Segoe UI', Arial, sans-serif" font-size="13" font-weight="bold" fill="#1e40af" text-anchor="middle">U2: LM2596 BUCK</text>
        <text x="{lm_x+80}" y="{lm_y+40}" font-family="Consolas, monospace" font-size="10" fill="#475569" text-anchor="middle">12V → 5V DC-DC</text>
        <text x="{lm_x+10}" y="{lm_y+65}" font-family="Consolas, monospace" font-size="11" font-weight="bold" fill="#b91c1c">IN+</text>
        <text x="{lm_x+80}" y="{lm_y+80}" font-family="Consolas, monospace" font-size="11" font-weight="bold" fill="#334155" text-anchor="middle">GND</text>
        <text x="{lm_x+150}" y="{lm_y+65}" font-family="Consolas, monospace" font-size="11" font-weight="bold" fill="#ea580c" text-anchor="end">OUT+</text>
    </g>
    ''')
    svg.append(f'<line x1="{buck_feed_x}" y1="390" x2="{lm_x}" y2="{lm_y+60}" {wire_vbat}/>')
    
    # Ground to Star Point
    star_x, star_y = 350, 465
    svg.append(f'<line x1="{lm_x+80}" y1="{lm_y+90}" x2="{star_x}" y2="{star_y}" {wire_pgnd}/>')
    
    # STAR GROUND CALLOUT
    svg.append(f'''
    <g id="star-ground-point">
        <circle cx="{star_x}" cy="{star_y}" r="6" fill="#0f172a"/>
        <rect x="{star_x-70}" y="{star_y+10}" width="140" height="35" rx="4" fill="#fef3c7" stroke="#b45309" stroke-width="1.5"/>
        <text x="{star_x}" y="{star_y+24}" font-family="Consolas, monospace" font-size="10" font-weight="bold" fill="#92400e" text-anchor="middle">★ STAR GROUND</text>
        <text x="{star_x}" y="{star_y+36}" font-family="Consolas, monospace" font-size="8.5" fill="#78350f" text-anchor="middle">SINGLE BOND: AGND ↔ PGND</text>
        <line x1="{star_x}" y1="{star_y}" x2="{star_x-90}" y2="{star_y}" {wire_agnd}/>
        <use href="#agnd" x="{star_x-90}" y="{star_y}"/>
        <line x1="{star_x}" y1="{star_y}" x2="{star_x+90}" y2="{star_y}" {wire_pgnd}/>
        <use href="#pgnd" x="{star_x+90}" y="{star_y}"/>
    </g>
    ''')

    # LM2596 OUT+
    lm_out_x = lm_x + 160
    lm_out_y = lm_y + 60
    fb3_x = 480
    svg.append(f'<line x1="{lm_out_x}" y1="{lm_out_y}" x2="{fb3_x-20}" y2="{lm_out_y}" {wire_5v}/>')
    svg.append(f'<use href="#ferrite-h" x="{fb3_x}" y="{lm_out_y}"/>')
    comp_label(fb3_x, lm_out_y - 12, "FB3", "Ferrite")

    # C4 & C5 on +5V
    c4_x = 550
    svg.append(f'<line x1="{fb3_x+20}" y1="{lm_out_y}" x2="680" y2="{lm_out_y}" {wire_5v}/>')
    svg.append(f'<circle cx="{c4_x}" cy="{lm_out_y}" r="3.5" fill="#ea580c"/>')
    svg.append(f'<use href="#cap-pol-v" x="{c4_x}" y="{lm_out_y+40}"/>')
    comp_label(c4_x + 15, lm_out_y + 36, "C4", "100µF", "start")
    svg.append(f'<line x1="{c4_x}" y1="{lm_out_y+62}" x2="{c4_x}" y2="{lm_out_y+75}" {wire_agnd}/>')
    svg.append(f'<use href="#agnd" x="{c4_x}" y="{lm_out_y+75}"/>')

    c5_x = 610
    svg.append(f'<circle cx="{c5_x}" cy="{lm_out_y}" r="3.5" fill="#ea580c"/>')
    svg.append(f'<use href="#cap-v" x="{c5_x}" y="{lm_out_y+40}"/>')
    comp_label(c5_x + 15, lm_out_y + 36, "C5", "100nF", "start")
    svg.append(f'<line x1="{c5_x}" y1="{lm_out_y+60}" x2="{c5_x}" y2="{lm_out_y+75}" {wire_agnd}/>')
    svg.append(f'<use href="#agnd" x="{c5_x}" y="{lm_out_y+75}"/>')

    svg.append(f'<circle cx="680" cy="{lm_out_y}" r="3.5" fill="#ea580c"/>')
    svg.append(f'<line x1="680" y1="{lm_out_y}" x2="770" y2="{lm_out_y}" {wire_5v}/>')
    svg.append(f'<text x="640" y="{lm_out_y-8}" font-family="Consolas, monospace" font-size="12" font-weight="bold" fill="#c2410c">+5V BUS</text>')


    # =========================================================================
    # SECTION 2: MCU (ARDUINO NANO)
    # =========================================================================
    nano_x, nano_y = 820, 110
    nano_w, nano_h = 420, 650
    svg.append(f'''
    <g id="U1-Nano">
        <rect x="{nano_x}" y="{nano_y}" width="{nano_w}" height="{nano_h}" rx="4" fill="#ffffff" stroke="#1e293b" stroke-width="1.8"/>
        <rect x="{nano_x+10}" y="{nano_y+10}" width="{nano_w-20}" height="45" rx="3" fill="#0284c7"/>
        <text x="{nano_x+nano_w/2}" y="{nano_y+34}" font-family="'Segoe UI', Arial, sans-serif" font-size="16" font-weight="bold" fill="#ffffff" text-anchor="middle">U1: ARDUINO NANO</text>
        <text x="{nano_x+nano_w/2}" y="{nano_y+48}" font-family="Consolas, monospace" font-size="11" fill="#e0f2fe" text-anchor="middle">ATmega328P (5V, 16MHz)</text>
    </g>
    ''')

    left_pins = [
        ("5V", "5V Power Rail Input", 190, True, "+5V"),
        ("GND", "AGND System Ground", 250, True, "AGND"),
        ("AREF", "Analog Ref (100nF to AGND)", 310, False, "AREF"),
        ("RESET", "Reset (10k pull-up, 100nF)", 370, False, "RST"),
        ("A0", "4WD Switch Analog In", 450, True, "A0"),
        ("A1", "Encoder Position In", 530, True, "A1"),
        ("A2", "Motor Current Sense In", 610, True, "A2"),
        ("A3", "Spare Analog In", 660, False, "SPARE"),
        ("A4", "Spare (SDA)", 700, False, "SPARE"),
        ("A5", "Spare (SCL)", 740, False, "SPARE"),
    ]

    for name, desc, py, used, tag in left_pins:
        svg.append(f'''
        <line x1="{nano_x}" y1="{py}" x2="{nano_x-25}" y2="{py}" stroke="#0f172a" stroke-width="2" fill="none"/>
        <circle cx="{nano_x-25}" cy="{py}" r="3" fill="#0f172a"/>
        <text x="{nano_x+8}" y="{py+4}" font-family="Consolas, monospace" font-size="11" fill="#1e293b">{name}</text>
        <text x="{nano_x+55}" y="{py+4}" font-family="Consolas, monospace" font-size="9.5" fill="#64748b">{desc}</text>
        ''')

    right_pins = [
        ("D2", "Neutral-Safety Input (GS3000)", 190, "D2_NS"),
        ("D3", "Relay 1 IN (Direction A)", 250, "RELAY_IN1"),
        ("D4", "Relay 2 IN (Direction B)", 300, "RELAY_IN2"),
        ("D5", "4LO Indicator Driver", 370, "IND_4LO"),
        ("D6", "Neutral Indicator Driver", 410, "IND_N"),
        ("D7", "2HI Indicator Driver", 450, "IND_2HI"),
        ("D8", "4HI Indicator Driver", 490, "IND_4HI"),
        ("D13", "Onboard Status LED", 560, "LED_STAT"),
        ("D9", "Spare Digital", 610, "NC"),
        ("D10", "Spare Digital", 640, "NC"),
        ("D11", "Spare Digital", 670, "NC"),
        ("D12", "Spare Digital", 700, "NC"),
        ("VIN", "Raw Vin (Not Used)", 740, "NC"),
    ]

    for name, desc, py, tag in right_pins:
        svg.append(f'''
        <line x1="{nano_x+nano_w}" y1="{py}" x2="{nano_x+nano_w+25}" y2="{py}" stroke="#0f172a" stroke-width="2" fill="none"/>
        <circle cx="{nano_x+nano_w+25}" cy="{py}" r="3" fill="#0f172a"/>
        <text x="{nano_x+nano_w-8}" y="{py+4}" font-family="Consolas, monospace" font-size="11" fill="#1e293b" text-anchor="end">{name}</text>
        <text x="{nano_x+nano_w-50}" y="{py+4}" font-family="Consolas, monospace" font-size="9.5" fill="#64748b" text-anchor="end">{desc}</text>
        ''')

    # Wiring to 5V pin & Decoupling
    svg.append(f'<line x1="770" y1="{lm_out_y}" x2="770" y2="190" {wire_5v}/>')
    svg.append(f'<line x1="770" y1="190" x2="{nano_x-25}" y2="190" {wire_5v}/>')
    
    c6_x = 740
    svg.append(f'<circle cx="{c6_x}" cy="190" r="3.5" fill="#ea580c"/>')
    svg.append(f'<use href="#cap-v" x="{c6_x}" y="225"/>')
    comp_label(c6_x - 15, 223, "C6", "10µF", "end")
    svg.append(f'<line x1="{c6_x}" y1="245" x2="{c6_x}" y2="260" {wire_agnd}/>')
    svg.append(f'<use href="#agnd" x="{c6_x}" y="260"/>')

    c7_x = 785
    svg.append(f'<circle cx="{c7_x}" cy="190" r="3.5" fill="#ea580c"/>')
    svg.append(f'<use href="#cap-v" x="{c7_x}" y="225"/>')
    comp_label(c7_x + 15, 223, "C7", "100nF", "start")
    svg.append(f'<line x1="{c7_x}" y1="245" x2="{c7_x}" y2="260" {wire_agnd}/>')
    svg.append(f'<use href="#agnd" x="{c7_x}" y="260"/>')

    # Nano GND to AGND
    svg.append(f'<line x1="{nano_x-25}" y1="250" x2="710" y2="250" {wire_agnd}/>')
    svg.append(f'<use href="#agnd" x="710" y="250"/>')

    # AREF C8 100nF
    svg.append(f'<line x1="{nano_x-25}" y1="310" x2="740" y2="310" {wire_std}/>')
    svg.append(f'<use href="#cap-v" x="740" y="335"/>')
    comp_label(725, 335, "C8", "100nF", "end")
    svg.append(f'<line x1="740" y1="355" x2="740" y2="370" {wire_agnd}/>')
    svg.append(f'<use href="#agnd" x="740" y="370"/>')

    # RESET circuit R2 10k & C9 100nF
    svg.append(f'<line x1="{nano_x-25}" y1="370" x2="780" y2="370" {wire_std}/>')
    svg.append(f'<circle cx="780" cy="370" r="3" fill="#0f172a"/>')
    svg.append(f'<use href="#resistor-v" x="780" y="405"/>')
    comp_label(795, 405, "R2", "10k", "start")
    svg.append(f'<line x1="780" y1="430" x2="780" y2="445" {wire_5v}/>')
    svg.append(f'<circle cx="780" cy="445" r="3" fill="#ea580c"/>')
    svg.append(f'<text x="765" y="450" font-family="Consolas, monospace" font-size="11" font-weight="bold" fill="#ea580c" text-anchor="end">+5V</text>')

    # Nano A2 Flag input
    svg.append(f'<line x1="{nano_x-25}" y1="610" x2="{nano_x-85}" y2="610" {wire_std}/>')
    svg.append(f'<polygon points="{nano_x-85},602 {nano_x-165},602 {nano_x-180},610 {nano_x-165},618 {nano_x-85},618" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.2"/>')
    svg.append(f'<text x="{nano_x-128}" y="614" font-family="Consolas, monospace" font-size="9.5" font-weight="bold" fill="#0369a1" text-anchor="middle">A2_ISENSE</text>')


    # =========================================================================
    # SECTION 3: 4WD MODE SWITCH FRONT-END (→ A0)
    # =========================================================================
    j2_x, j2_y = 80, 560
    svg.append(f'''
    <g id="J2-connector">
        <rect x="{j2_x}" y="{j2_y}" width="150" height="150" rx="5" fill="#fffbeb" stroke="#b45309" stroke-width="1.8"/>
        <text x="{j2_x+75}" y="{j2_y+20}" font-family="'Segoe UI', Arial, sans-serif" font-size="12" font-weight="bold" fill="#92400e" text-anchor="middle">J2: 4WD SWITCH</text>
        <text x="{j2_x+75}" y="{j2_y+34}" font-family="Consolas, monospace" font-size="9" fill="#78350f" text-anchor="middle">GM P/N 15284156</text>
        
        <circle cx="{j2_x+135}" cy="{j2_y+55}" r="4" fill="#94a3b8"/>
        <text x="{j2_x+10}" y="{j2_y+59}" font-family="Consolas, monospace" font-size="10" font-weight="bold" fill="#0f172a">Pin 11 (Gray)</text>
        <text x="{j2_x+10}" y="{j2_y+70}" font-family="'Segoe UI', Arial, sans-serif" font-size="10.5" font-weight="600" fill="#92400e">5V Ref In</text>

        <circle cx="{j2_x+135}" cy="{j2_y+95}" r="4" fill="#38bdf8"/>
        <text x="{j2_x+10}" y="{j2_y+99}" font-family="Consolas, monospace" font-size="10" font-weight="bold" fill="#0f172a">Pin 12 (Lt-Blu)</text>
        <text x="{j2_x+10}" y="{j2_y+110}" font-family="'Segoe UI', Arial, sans-serif" font-size="10.5" font-weight="600" fill="#92400e">Ladder Signal</text>

        <text x="{j2_x+10}" y="{j2_y+130}" font-family="Consolas, monospace" font-size="9" fill="#64748b">Pins 3,7,9,10 → Lamps</text>
        <text x="{j2_x+10}" y="{j2_y+142}" font-family="Consolas, monospace" font-size="8.5" fill="#64748b">(Driven by ULN2003A)</text>
    </g>
    ''')

    # Pin 11 to +5V
    svg.append(f'<line x1="{j2_x+135}" y1="{j2_y+55}" x2="{j2_x+170}" y2="{j2_y+55}" {wire_5v}/>')
    svg.append(f'<text x="{j2_x+175}" y="{j2_y+59}" font-family="Consolas, monospace" font-size="11" font-weight="bold" fill="#c2410c">+5V RAIL</text>')

    # Pin 12 (N_SW net)
    n_sw_y = j2_y + 95
    svg.append(f'<line x1="{j2_x+135}" y1="{n_sw_y}" x2="310" y2="{n_sw_y}" {wire_std}/>')
    svg.append(f'<text x="250" y="{n_sw_y-8}" font-family="Consolas, monospace" font-size="11.5" font-weight="bold" fill="#0f172a">N_SW</text>')

    # R3 1k (1%) pull-down
    r3_x = 310
    svg.append(f'<circle cx="{r3_x}" cy="{n_sw_y}" r="3.5" fill="#0f172a"/>')
    svg.append(f'<use href="#resistor-v" x="{r3_x}" y="{n_sw_y+40}"/>')
    comp_label(r3_x + 15, n_sw_y + 36, "R3", "1k (1%)", "start")
    svg.append(f'<text x="{r3_x+15}" y="{n_sw_y+62}" font-family="Consolas, monospace" font-size="9" fill="#64748b">Divider Bottom</text>')
    svg.append(f'<line x1="{r3_x}" y1="{n_sw_y+65}" x2="{r3_x}" y2="{n_sw_y+85}" {wire_agnd}/>')
    svg.append(f'<use href="#agnd" x="{r3_x}" y="{n_sw_y+85}"/>')

    # R4 1k series resistor
    r4_x = 410
    svg.append(f'<line x1="{r3_x}" y1="{n_sw_y}" x2="{r4_x-25}" y2="{n_sw_y}" {wire_std}/>')
    svg.append(f'<use href="#resistor-h" x="{r4_x}" y="{n_sw_y}"/>')
    comp_label(r4_x, n_sw_y - 14, "R4", "1k Series")

    # C10 100nF and D2 BAT54S Clamp
    a0_node_x = 520
    svg.append(f'<line x1="{r4_x+25}" y1="{n_sw_y}" x2="740" y2="{n_sw_y}" {wire_std}/>')
    svg.append(f'<circle cx="{a0_node_x}" cy="{n_sw_y}" r="3.5" fill="#0f172a"/>')

    c10_x = a0_node_x
    svg.append(f'<use href="#cap-v" x="{c10_x}" y="{n_sw_y+40}"/>')
    comp_label(c10_x + 15, n_sw_y + 36, "C10", "100nF (S&amp;H)", "start")
    svg.append(f'<line x1="{c10_x}" y1="{n_sw_y+60}" x2="{c10_x}" y2="{n_sw_y+85}" {wire_agnd}/>')
    svg.append(f'<use href="#agnd" x="{c10_x}" y="{n_sw_y+85}"/>')

    d2_x = 610
    svg.append(f'<circle cx="{d2_x}" cy="{n_sw_y}" r="3.5" fill="#0f172a"/>')
    svg.append(f'<use href="#bat54s" x="{d2_x+30}" y="{n_sw_y}"/>')
    svg.append(f'<line x1="{d2_x}" y1="{n_sw_y}" x2="{d2_x+6}" y2="{n_sw_y}" {wire_std}/>')
    comp_label(d2_x + 30, n_sw_y - 42, "D2: BAT54S", "")
    svg.append(f'<line x1="{d2_x+30}" y1="{n_sw_y-30}" x2="{d2_x+30}" y2="{n_sw_y-50}" {wire_5v}/>')
    svg.append(f'<text x="{d2_x+35}" y="{n_sw_y-45}" font-family="Consolas, monospace" font-size="11" font-weight="bold" fill="#ea580c">+5V</text>')
    svg.append(f'<line x1="{d2_x+30}" y1="{n_sw_y+30}" x2="{d2_x+30}" y2="{n_sw_y+65}" {wire_agnd}/>')
    svg.append(f'<use href="#agnd" x="{d2_x+30}" y="{n_sw_y+65}"/>')

    # Route into Nano A0
    svg.append(f'<line x1="740" y1="{n_sw_y}" x2="740" y2="450" {wire_std}/>')
    svg.append(f'<line x1="740" y1="450" x2="{nano_x-25}" y2="450" {wire_std}/>')
    svg.append(f'<text x="{nano_x-30}" y="442" font-family="Consolas, monospace" font-size="11.5" font-weight="bold" fill="#0f172a" text-anchor="end">A0 (SWITCH)</text>')


    # =========================================================================
    # SECTION 4: POSITION ENCODER FRONT-END (→ A1)
    # =========================================================================
    j3_x, j3_y = 80, 870
    svg.append(f'''
    <g id="J3-connector">
        <rect x="{j3_x}" y="{j3_y}" width="150" height="135" rx="5" fill="#fffbeb" stroke="#b45309" stroke-width="1.8"/>
        <text x="{j3_x+75}" y="{j3_y+20}" font-family="'Segoe UI', Arial, sans-serif" font-size="12" font-weight="bold" fill="#92400e" text-anchor="middle">J3: ENCODER</text>
        <text x="{j3_x+75}" y="{j3_y+34}" font-family="Consolas, monospace" font-size="9" fill="#78350f" text-anchor="middle">NP263HD Sensor</text>
        
        <circle cx="{j3_x+135}" cy="{j3_y+55}" r="4" fill="#22c55e"/>
        <text x="{j3_x+10}" y="{j3_y+59}" font-family="Consolas, monospace" font-size="10" font-weight="bold" fill="#0f172a">Pin A (Green)</text>
        <text x="{j3_x+10}" y="{j3_y+70}" font-family="'Segoe UI', Arial, sans-serif" font-size="10.5" font-weight="600" fill="#92400e">Pot Ref (+5V)</text>

        <circle cx="{j3_x+135}" cy="{j3_y+85}" r="4" fill="#eab308"/>
        <text x="{j3_x+10}" y="{j3_y+89}" font-family="Consolas, monospace" font-size="10" font-weight="bold" fill="#0f172a">Pin B (Yellow)</text>
        <text x="{j3_x+10}" y="{j3_y+100}" font-family="'Segoe UI', Arial, sans-serif" font-size="10.5" font-weight="600" fill="#92400e">Wiper Output</text>

        <circle cx="{j3_x+135}" cy="{j3_y+115}" r="4" fill="#f97316"/>
        <text x="{j3_x+10}" y="{j3_y+119}" font-family="Consolas, monospace" font-size="10" font-weight="bold" fill="#0f172a">Pin C (Orange)</text>
        <text x="{j3_x+10}" y="{j3_y+130}" font-family="'Segoe UI', Arial, sans-serif" font-size="10.5" font-weight="600" fill="#92400e">Sensor Ground</text>
    </g>
    ''')

    # R5 100 ohm series for Pin A
    r5_x = 270
    enc_5v_y = j3_y + 55
    svg.append(f'<line x1="220" y1="{enc_5v_y}" x2="{r5_x-25}" y2="{enc_5v_y}" {wire_5v}/>')
    svg.append(f'<text x="215" y="{enc_5v_y-6}" font-family="Consolas, monospace" font-size="11" font-weight="bold" fill="#ea580c" text-anchor="end">+5V</text>')
    svg.append(f'<use href="#resistor-h" x="{r5_x}" y="{enc_5v_y}"/>')
    comp_label(r5_x, enc_5v_y - 14, "R5", "100Ω")
    svg.append(f'<line x1="{r5_x+25}" y1="{enc_5v_y}" x2="{j3_x+135}" y2="{enc_5v_y}" {wire_5v}/>')

    # Pin C to AGND
    enc_gnd_y = j3_y + 115
    svg.append(f'<line x1="{j3_x+135}" y1="{enc_gnd_y}" x2="250" y2="{enc_gnd_y}" {wire_agnd}/>')
    svg.append(f'<use href="#agnd" x="250" y="{enc_gnd_y}"/>')

    # C11 across A & C
    c11_x = 200
    svg.append(f'<circle cx="{c11_x}" cy="{enc_5v_y}" r="3.5" fill="#ea580c"/>')
    svg.append(f'<use href="#cap-v" x="{c11_x}" y="{j3_y+85}"/>')
    comp_label(c11_x - 15, j3_y + 85, "C11", "100nF", "end")
    svg.append(f'<circle cx="{c11_x}" cy="{enc_gnd_y}" r="3.5" fill="#16a34a"/>')

    # Pin B: N_ENC net
    n_enc_y = j3_y + 85
    svg.append(f'<line x1="{j3_x+135}" y1="{n_enc_y}" x2="330" y2="{n_enc_y}" {wire_std}/>')
    svg.append(f'<text x="270" y="{n_enc_y-8}" font-family="Consolas, monospace" font-size="11.5" font-weight="bold" fill="#0f172a">N_ENC</text>')

    # R6 100k pull-down
    r6_x = 330
    svg.append(f'<circle cx="{r6_x}" cy="{n_enc_y}" r="3.5" fill="#0f172a"/>')
    svg.append(f'<use href="#resistor-v" x="{r6_x}" y="{n_enc_y+35}"/>')
    comp_label(r6_x + 15, n_enc_y + 32, "R6", "100k", "start")
    svg.append(f'<text x="{r6_x+15}" y="{n_enc_y+58}" font-family="Consolas, monospace" font-size="8.5" fill="#64748b">Open Detect</text>')
    svg.append(f'<line x1="{r6_x}" y1="{n_enc_y+60}" x2="{r6_x}" y2="{n_enc_y+80}" {wire_agnd}/>')
    svg.append(f'<use href="#agnd" x="{r6_x}" y="{n_enc_y+80}"/>')

    # R7 1k series protection resistor
    r7_x = 420
    svg.append(f'<line x1="{r6_x}" y1="{n_enc_y}" x2="{r7_x-25}" y2="{n_enc_y}" {wire_std}/>')
    svg.append(f'<use href="#resistor-h" x="{r7_x}" y="{n_enc_y}"/>')
    comp_label(r7_x, n_enc_y - 14, "R7", "1k")

    # C12 100nF & D3 Clamp
    a1_node_x = 520
    svg.append(f'<line x1="{r7_x+25}" y1="{n_enc_y}" x2="760" y2="{n_enc_y}" {wire_std}/>')
    svg.append(f'<circle cx="{a1_node_x}" cy="{n_enc_y}" r="3.5" fill="#0f172a"/>')

    c12_x = a1_node_x
    svg.append(f'<use href="#cap-v" x="{c12_x}" y="{n_enc_y+35}"/>')
    comp_label(c12_x + 15, n_enc_y + 32, "C12", "100nF", "start")
    svg.append(f'<line x1="{c12_x}" y1="{n_enc_y+55}" x2="{c12_x}" y2="{n_enc_y+80}" {wire_agnd}/>')
    svg.append(f'<use href="#agnd" x="{c12_x}" y="{n_enc_y+80}"/>')

    d3_x = 610
    svg.append(f'<circle cx="{d3_x}" cy="{n_enc_y}" r="3.5" fill="#0f172a"/>')
    svg.append(f'<use href="#bat54s" x="{d3_x+30}" y="{n_enc_y}"/>')
    svg.append(f'<line x1="{d3_x}" y1="{n_enc_y}" x2="{d3_x+6}" y2="{n_enc_y}" {wire_std}/>')
    comp_label(d3_x + 30, n_enc_y - 42, "D3: BAT54S", "")
    svg.append(f'<line x1="{d3_x+30}" y1="{n_enc_y-30}" x2="{d3_x+30}" y2="{n_enc_y-50}" {wire_5v}/>')
    svg.append(f'<text x="{d3_x+35}" y="{n_enc_y-45}" font-family="Consolas, monospace" font-size="11" font-weight="bold" fill="#ea580c">+5V</text>')
    svg.append(f'<line x1="{d3_x+30}" y1="{n_enc_y+30}" x2="{d3_x+30}" y2="{n_enc_y+65}" {wire_agnd}/>')
    svg.append(f'<use href="#agnd" x="{d3_x+30}" y="{n_enc_y+65}"/>')

    # Route into Nano A1
    svg.append(f'<line x1="760" y1="{n_enc_y}" x2="760" y2="530" {wire_std}/>')
    svg.append(f'<line x1="760" y1="530" x2="{nano_x-25}" y2="530" {wire_std}/>')
    svg.append(f'<text x="{nano_x-30}" y="522" font-family="Consolas, monospace" font-size="11.5" font-weight="bold" fill="#0f172a" text-anchor="end">A1 (ENC)</text>')


    # =========================================================================
    # SECTION 5: NEUTRAL-SAFETY INPUT (GS3000 → D2)
    # =========================================================================
    j4_x, j4_y = 80, 1200
    svg.append(f'''
    <g id="J4-connector">
        <rect x="{j4_x}" y="{j4_y}" width="150" height="90" rx="5" fill="#fffbeb" stroke="#b45309" stroke-width="1.8"/>
        <text x="{j4_x+75}" y="{j4_y+20}" font-family="'Segoe UI', Arial, sans-serif" font-size="12" font-weight="bold" fill="#92400e" text-anchor="middle">J4: NEUTRAL-SAFETY</text>
        <text x="{j4_x+75}" y="{j4_y+34}" font-family="Consolas, monospace" font-size="9" fill="#78350f" text-anchor="middle">GS3000 P/N Relay</text>
        
        <circle cx="{j4_x+40}" cy="{j4_y+60}" r="3" fill="#0f172a"/>
        <circle cx="{j4_x+110}" cy="{j4_y+60}" r="3" fill="#0f172a"/>
        <line x1="{j4_x+40}" y1="{j4_y+60}" x2="{j4_x+100}" y2="{j4_y+50}" stroke="#0f172a" stroke-width="2" fill="none"/>
        <text x="{j4_x+75}" y="{j4_y+80}" font-family="Consolas, monospace" font-size="9" fill="#64748b" text-anchor="middle">Closed in Park/Neutral</text>
    </g>
    ''')

    svg.append(f'<line x1="{j4_x+40}" y1="{j4_y+60}" x2="{j4_x+20}" y2="{j4_y+60}" {wire_agnd}/>')
    svg.append(f'<line x1="{j4_x+20}" y1="{j4_y+60}" x2="{j4_x+20}" y2="{j4_y+95}" {wire_agnd}/>')
    svg.append(f'<use href="#agnd" x="{j4_x+20}" y="{j4_y+95}"/>')

    n_ns_y = j4_y + 60
    svg.append(f'<line x1="{j4_x+110}" y1="{n_ns_y}" x2="310" y2="{n_ns_y}" {wire_std}/>')
    svg.append(f'<text x="255" y="{n_ns_y-8}" font-family="Consolas, monospace" font-size="11.5" font-weight="bold" fill="#0f172a">N_NS</text>')

    # R8 2.2k pull-up
    r8_x = 310
    svg.append(f'<circle cx="{r8_x}" cy="{n_ns_y}" r="3.5" fill="#0f172a"/>')
    svg.append(f'<use href="#resistor-v" x="{r8_x}" y="{n_ns_y-40}"/>')
    comp_label(r8_x + 15, n_ns_y - 44, "R8", "2.2k Wetting", "start")
    svg.append(f'<line x1="{r8_x}" y1="{n_ns_y-65}" x2="{r8_x}" y2="{n_ns_y-85}" {wire_5v}/>')
    svg.append(f'<text x="{r8_x}" y="{n_ns_y-92}" font-family="Consolas, monospace" font-size="11" font-weight="bold" fill="#ea580c" text-anchor="middle">+5V</text>')

    # C13 100nF
    c13_x = 380
    svg.append(f'<circle cx="{c13_x}" cy="{n_ns_y}" r="3.5" fill="#0f172a"/>')
    svg.append(f'<use href="#cap-v" x="{c13_x}" y="{n_ns_y+30}"/>')
    comp_label(c13_x + 15, n_ns_y + 26, "C13", "100nF", "start")
    svg.append(f'<line x1="{c13_x}" y1="{n_ns_y+50}" x2="{c13_x}" y2="{n_ns_y+70}" {wire_agnd}/>')
    svg.append(f'<use href="#agnd" x="{c13_x}" y="{n_ns_y+70}"/>')

    # R9 1k series resistor
    r9_x = 460
    svg.append(f'<line x1="{c13_x}" y1="{n_ns_y}" x2="{r9_x-25}" y2="{n_ns_y}" {wire_std}/>')
    svg.append(f'<use href="#resistor-h" x="{r9_x}" y="{n_ns_y}"/>')
    comp_label(r9_x, n_ns_y - 14, "R9", "1k")

    # D4 Clamp
    d4_x = 550
    svg.append(f'<line x1="{r9_x+25}" y1="{n_ns_y}" x2="650" y2="{n_ns_y}" {wire_std}/>')
    svg.append(f'<circle cx="{d4_x}" cy="{n_ns_y}" r="3.5" fill="#0f172a"/>')
    svg.append(f'<use href="#bat54s" x="{d4_x+30}" y="{n_ns_y}"/>')
    svg.append(f'<line x1="{d4_x}" y1="{n_ns_y}" x2="{d4_x+6}" y2="{n_ns_y}" {wire_std}/>')
    comp_label(d4_x + 30, n_ns_y - 42, "D4: BAT54S", "")
    svg.append(f'<line x1="{d4_x+30}" y1="{n_ns_y-30}" x2="{d4_x+30}" y2="{n_ns_y-50}" {wire_5v}/>')
    svg.append(f'<text x="{d4_x+35}" y="{n_ns_y-45}" font-family="Consolas, monospace" font-size="11" font-weight="bold" fill="#ea580c">+5V</text>')
    svg.append(f'<line x1="{d4_x+30}" y1="{n_ns_y+30}" x2="{d4_x+30}" y2="{n_ns_y+55}" {wire_agnd}/>')
    svg.append(f'<use href="#agnd" x="{d4_x+30}" y="{n_ns_y+55}"/>')

    # Flag Out to Nano D2
    svg.append(f'<polygon points="650,{n_ns_y-8} 720,{n_ns_y-8} 735,{n_ns_y} 720,{n_ns_y+8} 650,{n_ns_y+8}" fill="#fef3c7" stroke="#b45309" stroke-width="1.2"/>')
    svg.append(f'<text x="685" y="{n_ns_y+3.5}" font-family="Consolas, monospace" font-size="9" font-weight="bold" fill="#78350f" text-anchor="middle">D2_NS</text>')

    # Flag into Nano D2
    svg.append(f'<line x1="{nano_x+nano_w+25}" y1="190" x2="{nano_x+nano_w+60}" y2="190" {wire_std}/>')
    svg.append(f'<polygon points="{nano_x+nano_w+60},182 {nano_x+nano_w+130},182 {nano_x+nano_w+145},190 {nano_x+nano_w+130},198 {nano_x+nano_w+60},198" fill="#fef3c7" stroke="#b45309" stroke-width="1.2"/>')
    svg.append(f'<text x="{nano_x+nano_w+95}" y="193.5" font-family="Consolas, monospace" font-size="9" font-weight="bold" fill="#78350f" text-anchor="middle">D2_NS</text>')


    # =========================================================================
    # SECTION 6: MOTOR DRIVER (2-RELAY H-BRIDGE) & CURRENT SENSE
    # =========================================================================
    u5_x, u5_y = 1400, 95
    svg.append(f'''
    <g id="U5-ACS712">
        <rect x="{u5_x}" y="{u5_y}" width="200" height="110" rx="4" fill="#ffffff" stroke="#1e293b" stroke-width="1.8"/>
        <text x="{u5_x+100}" y="{u5_y+22}" font-family="'Segoe UI', Arial, sans-serif" font-size="12" font-weight="bold" fill="#0f172a" text-anchor="middle">U5: CURRENT SENSE</text>
        <text x="{u5_x+100}" y="{u5_y+36}" font-family="Consolas, monospace" font-size="10" fill="#64748b" text-anchor="middle">ACS712-05B / ACS723</text>
        <text x="{u5_x+100}" y="{u5_y+50}" font-family="Consolas, monospace" font-size="9" fill="#dc2626" text-anchor="middle">[PROVISIONAL]</text>
        <text x="{u5_x+10}" y="{u5_y+75}" font-family="Consolas, monospace" font-size="10" font-weight="bold" fill="#b91c1c">IP+ (VBAT)</text>
        <text x="{u5_x+10}" y="{u5_y+95}" font-family="Consolas, monospace" font-size="10" font-weight="bold" fill="#b91c1c">IP- (MOTOR)</text>
        <text x="{u5_x+190}" y="{u5_y+75}" font-family="Consolas, monospace" font-size="10" font-weight="bold" fill="#0284c7" text-anchor="end">VIOUT</text>
        <text x="{u5_x+190}" y="{u5_y+95}" font-family="Consolas, monospace" font-size="9" fill="#64748b" text-anchor="end">VCC/GND</text>
    </g>
    ''')

    # Feed from VBAT rail into IP+
    svg.append(f'<line x1="1400" y1="40" x2="{u5_x-20}" y2="40" {wire_vbat}/>')
    svg.append(f'<line x1="{u5_x-20}" y1="40" x2="{u5_x-20}" y2="{u5_y+70}" {wire_vbat}/>')
    svg.append(f'<line x1="{u5_x-20}" y1="{u5_y+70}" x2="{u5_x}" y2="{u5_y+70}" {wire_vbat}/>')

    # IP- feeds Relay NO contacts
    vbat_mot_y = u5_y + 90
    svg.append(f'<line x1="{u5_x}" y1="{vbat_mot_y}" x2="{u5_x-35}" y2="{vbat_mot_y}" {wire_vbat}/>')
    svg.append(f'<line x1="{u5_x-35}" y1="{vbat_mot_y}" x2="{u5_x-35}" y2="350" {wire_vbat}/>')
    svg.append(f'<text x="{u5_x-40}" y="240" font-family="Consolas, monospace" font-size="11.5" font-weight="bold" fill="#b91c1c" text-anchor="end">VBAT_MOTOR</text>')

    # VIOUT from U5 through R10 to Nano A2
    r10_x = 1660
    svg.append(f'<line x1="{u5_x+200}" y1="{u5_y+70}" x2="{r10_x-25}" y2="{u5_y+70}" {wire_std}/>')
    svg.append(f'<use href="#resistor-h" x="{r10_x}" y="{u5_y+70}"/>')
    comp_label(r10_x, u5_y + 56, "R10", "1k")
    
    c17_x = 1730
    svg.append(f'<line x1="{r10_x+25}" y1="{u5_y+70}" x2="1780" y2="{u5_y+70}" {wire_std}/>')
    svg.append(f'<circle cx="{c17_x}" cy="{u5_y+70}" r="3.5" fill="#0f172a"/>')
    svg.append(f'<use href="#cap-v" x="{c17_x}" y="{u5_y+105}"/>')
    comp_label(c17_x + 15, u5_y + 103, "C17", "100nF", "start")
    svg.append(f'<line x1="{c17_x}" y1="{u5_y+125}" x2="{c17_x}" y2="{u5_y+145}" {wire_agnd}/>')
    svg.append(f'<use href="#agnd" x="{c17_x}" y="{u5_y+145}"/>')

    # Flag Out to Nano A2
    svg.append(f'<polygon points="1780,{u5_y+62} 1860,{u5_y+62} 1875,{u5_y+70} 1860,{u5_y+78} 1780,{u5_y+78}" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.2"/>')
    svg.append(f'<text x="1820" y="{u5_y+73.5}" font-family="Consolas, monospace" font-size="9" font-weight="bold" fill="#0369a1" text-anchor="middle">A2_ISENSE</text>')

    # 2-RELAY MODULE (U3) CONTROL HEADER
    relay_in_x = 1380
    svg.append(f'''
    <rect x="{relay_in_x}" y="240" width="125" height="150" rx="6" fill="#f0f7ff" stroke="#2563eb" stroke-width="1.8"/>
    <text x="{relay_in_x+62}" y="260" font-family="'Segoe UI', Arial, sans-serif" font-size="11" font-weight="bold" fill="#1e40af" text-anchor="middle">U3 CONTROL</text>
    <text x="{relay_in_x+62}" y="273" font-family="Consolas, monospace" font-size="9" fill="#3b82f6" text-anchor="middle">Opto-Isolated</text>
    <text x="{relay_in_x+10}" y="295" font-family="Consolas, monospace" font-size="10" fill="#0f172a">VCC (+5V)</text>
    <text x="{relay_in_x+10}" y="315" font-family="Consolas, monospace" font-size="10" fill="#0f172a">GND (AGND)</text>
    <text x="{relay_in_x+10}" y="345" font-family="Consolas, monospace" font-size="10" font-weight="bold" fill="#b91c1c">IN1 (D3)</text>
    <text x="{relay_in_x+10}" y="370" font-family="Consolas, monospace" font-size="10" font-weight="bold" fill="#b91c1c">IN2 (D4)</text>
    ''')

    # Wire D3 & D4 from Nano
    svg.append(f'<line x1="{nano_x+nano_w+25}" y1="250" x2="1350" y2="250" {wire_std}/>')
    svg.append(f'<line x1="1350" y1="250" x2="1350" y2="340" {wire_std}/>')
    svg.append(f'<line x1="1350" y1="340" x2="{relay_in_x}" y2="340" {wire_std}/>')

    svg.append(f'<line x1="{nano_x+nano_w+25}" y1="300" x2="1330" y2="300" {wire_std}/>')
    svg.append(f'<line x1="1330" y1="300" x2="1330" y2="365" {wire_std}/>')
    svg.append(f'<line x1="1330" y1="365" x2="{relay_in_x}" y2="365" {wire_std}/>')

    # C_bulk near relay coils
    cbulk_x = 1390
    svg.append(f'<use href="#cap-pol-v" x="{cbulk_x}" y="210"/>')
    comp_label(cbulk_x + 15, 205, "C_bulk", "100µF", "start")
    svg.append(f'<line x1="{cbulk_x}" y1="188" x2="{cbulk_x}" y2="175" {wire_5v}/>')
    svg.append(f'<text x="{cbulk_x}" y="170" font-family="Consolas, monospace" font-size="11" font-weight="bold" fill="#ea580c" text-anchor="middle">+5V</text>')
    svg.append(f'<line x1="{cbulk_x}" y1="232" x2="{cbulk_x}" y2="238" {wire_agnd}/>')
    svg.append(f'<use href="#agnd" x="{cbulk_x}" y="238"/>')

    # Relays: SPDT Contacts
    k1_x, k1_y = 1600, 310
    svg.append(f'<use href="#relay-spdt-clean" x="{k1_x}" y="{k1_y}"/>')
    comp_label(k1_x, k1_y - 56, "RELAY 1 (DIR A)", "")
    svg.append(f'<text x="{k1_x}" y="{k1_y+62}" font-family="\'Segoe UI\', Arial, sans-serif" font-size="11" fill="#475569" text-anchor="middle">SPDT ≥5A</text>')

    k2_x, k2_y = 1600, 480
    svg.append(f'<use href="#relay-spdt-clean" x="{k2_x}" y="{k2_y}"/>')
    comp_label(k2_x, k2_y - 56, "RELAY 2 (DIR B)", "")
    svg.append(f'<text x="{k2_x}" y="{k2_y+62}" font-family="\'Segoe UI\', Arial, sans-serif" font-size="11" fill="#475569" text-anchor="middle">SPDT ≥5A</text>')

    # VBAT_MOTOR to NO contacts
    svg.append(f'<line x1="{u5_x-35}" y1="340" x2="{k1_x-45}" y2="340" {wire_vbat}/>')
    svg.append(f'<circle cx="{u5_x-35}" cy="340" r="3.5" fill="#dc2626"/>')
    svg.append(f'<line x1="{u5_x-35}" y1="340" x2="{u5_x-35}" y2="510" {wire_vbat}/>')
    svg.append(f'<line x1="{u5_x-35}" y1="510" x2="{k2_x-45}" y2="510" {wire_vbat}/>')

    # PGND to NC contacts
    pgnd_bus_x = 1530
    svg.append(f'<line x1="{k1_x-45}" y1="305" x2="{pgnd_bus_x}" y2="305" {wire_pgnd}/>')
    svg.append(f'<line x1="{k2_x-45}" y1="475" x2="{pgnd_bus_x}" y2="475" {wire_pgnd}/>')
    svg.append(f'<line x1="{pgnd_bus_x}" y1="305" x2="{pgnd_bus_x}" y2="545" {wire_pgnd}/>')
    svg.append(f'<circle cx="{pgnd_bus_x}" cy="305" r="3.5" fill="#334155"/>')
    svg.append(f'<circle cx="{pgnd_bus_x}" cy="475" r="3.5" fill="#334155"/>')
    svg.append(f'<use href="#pgnd" x="{pgnd_bus_x}" y="545"/>')
    svg.append(f'<text x="{pgnd_bus_x+10}" y="400" font-family="Consolas, monospace" font-size="11" font-weight="bold" fill="#1e293b">PGND (BRAKE RETURN)</text>')

    # COM Outputs
    mot_red_y = 322
    mot_blk_y = 492
    
    fb4_x = 1750
    svg.append(f'<line x1="{k1_x+45}" y1="{mot_red_y}" x2="{fb4_x-20}" y2="{mot_red_y}" {wire_mot}/>')
    svg.append(f'<use href="#ferrite-h" x="{fb4_x}" y="{mot_red_y}"/>')
    comp_label(fb4_x, mot_red_y - 14, "FB4", "")
    svg.append(f'<line x1="{fb4_x+20}" y1="{mot_red_y}" x2="2150" y2="{mot_red_y}" {wire_mot}/>')

    fb5_x = 1750
    svg.append(f'<line x1="{k2_x+45}" y1="{mot_blk_y}" x2="{fb5_x-20}" y2="{mot_blk_y}" {wire_mot}/>')
    svg.append(f'<use href="#ferrite-h" x="{fb5_x}" y="{mot_blk_y}"/>')
    comp_label(fb5_x, mot_blk_y - 14, "FB5", "")
    svg.append(f'<line x1="{fb5_x+20}" y1="{mot_blk_y}" x2="2150" y2="{mot_blk_y}" {wire_mot}/>')

    # C14 across Red & Black
    c14_x = 1860
    svg.append(f'<circle cx="{c14_x}" cy="{mot_red_y}" r="3.5" fill="#0f172a"/>')
    svg.append(f'<circle cx="{c14_x}" cy="{mot_blk_y}" r="3.5" fill="#0f172a"/>')
    svg.append(f'<line x1="{c14_x}" y1="{mot_red_y}" x2="{c14_x}" y2="{mot_red_y+65}" {wire_std}/>')
    svg.append(f'<use href="#cap-v" x="{c14_x}" y="{mot_red_y+85}"/>')
    comp_label(c14_x + 15, mot_red_y + 80, "C14", "100nF Film", "start")
    svg.append(f'<line x1="{c14_x}" y1="{mot_red_y+105}" x2="{c14_x}" y2="{mot_blk_y}" {wire_std}/>')

    # TVS2 across Red & Black
    tvs2_x = 1950
    svg.append(f'<circle cx="{tvs2_x}" cy="{mot_red_y}" r="3.5" fill="#0f172a"/>')
    svg.append(f'<circle cx="{tvs2_x}" cy="{mot_blk_y}" r="3.5" fill="#0f172a"/>')
    svg.append(f'<line x1="{tvs2_x}" y1="{mot_red_y}" x2="{tvs2_x}" y2="{mot_red_y+65}" {wire_std}/>')
    svg.append(f'<use href="#tvs-bi-v" x="{tvs2_x}" y="{mot_red_y+85}"/>')
    comp_label(tvs2_x + 15, mot_red_y + 80, "TVS2", "SMBJ18CA", "start")
    svg.append(f'<line x1="{tvs2_x}" y1="{mot_red_y+110}" x2="{tvs2_x}" y2="{mot_blk_y}" {wire_std}/>')

    # C15 & C16 to Case Ground
    c15_x = 2040
    svg.append(f'<circle cx="{c15_x}" cy="{mot_red_y}" r="3.5" fill="#0f172a"/>')
    svg.append(f'<use href="#cap-v" x="{c15_x}" y="{mot_red_y+40}"/>')
    comp_label(c15_x + 15, mot_red_y + 36, "C15", "100nF", "start")
    svg.append(f'<line x1="{c15_x}" y1="{mot_red_y+60}" x2="{c15_x}" y2="{mot_red_y+75}" {wire_std}/>')
    svg.append(f'<use href="#case-gnd" x="{c15_x}" y="{mot_red_y+75}"/>')

    c16_x = 2040
    svg.append(f'<circle cx="{c16_x}" cy="{mot_blk_y}" r="3.5" fill="#0f172a"/>')
    svg.append(f'<use href="#cap-v" x="{c16_x}" y="{mot_blk_y+40}"/>')
    comp_label(c16_x + 15, mot_blk_y + 36, "C16", "100nF", "start")
    svg.append(f'<line x1="{c16_x}" y1="{mot_blk_y+60}" x2="{c16_x}" y2="{mot_blk_y+75}" {wire_std}/>')
    svg.append(f'<use href="#case-gnd" x="{c16_x}" y="{mot_blk_y+75}"/>')

    # J5 Connector (NP263HD Motor Connector)
    j5_x, j5_y = 2150, 270
    svg.append(f'''
    <g id="J5-connector">
        <rect x="{j5_x}" y="{j5_y}" width="165" height="270" rx="5" fill="#fffbeb" stroke="#b45309" stroke-width="1.8"/>
        <text x="{j5_x+82}" y="{j5_y+24}" font-family="'Segoe UI', Arial, sans-serif" font-size="12" font-weight="bold" fill="#92400e" text-anchor="middle">J5: MOTOR HARNESS</text>
        <text x="{j5_x+82}" y="{j5_y+38}" font-family="Consolas, monospace" font-size="9" fill="#78350f" text-anchor="middle">NP263HD Shift Motor</text>
        
        <circle cx="{j5_x+15}" cy="{mot_red_y}" r="4" fill="#dc2626"/>
        <text x="{j5_x+28}" y="{mot_red_y+4}" font-family="Consolas, monospace" font-size="11" font-weight="bold" fill="#0f172a">Term D: Red</text>
        <text x="{j5_x+28}" y="{mot_red_y+16}" font-family="'Segoe UI', Arial, sans-serif" font-size="10.5" font-weight="600" fill="#92400e">Motor Lead A</text>

        <circle cx="{j5_x+15}" cy="{mot_blk_y}" r="4" fill="#1e293b"/>
        <text x="{j5_x+28}" y="{mot_blk_y+4}" font-family="Consolas, monospace" font-size="11" font-weight="bold" fill="#0f172a">Term E: Black</text>
        <text x="{j5_x+28}" y="{mot_blk_y+16}" font-family="'Segoe UI', Arial, sans-serif" font-size="10.5" font-weight="600" fill="#92400e">Motor Lead B</text>

        <line x1="{j5_x+30}" y1="{j5_y+250}" x2="{j5_x+135}" y2="{j5_y+250}" stroke="#475569" stroke-width="1.5" stroke-dasharray="3 3" fill="none"/>
        <text x="{j5_x+82}" y="{j5_y+242}" font-family="Consolas, monospace" font-size="9" fill="#475569" text-anchor="middle">Motor Frame / Case</text>
        
        <rect x="{j5_x+10}" y="{j5_y+80}" width="145" height="115" rx="3" fill="#ffffff" stroke="#cbd5e1" stroke-width="1"/>
        <text x="{j5_x+82}" y="{j5_y+96}" font-family="Consolas, monospace" font-size="9.5" font-weight="bold" fill="#0f172a" text-anchor="middle">TRUTH TABLE</text>
        <line x1="{j5_x+15}" y1="{j5_y+102}" x2="{j5_x+150}" y2="{j5_y+102}" stroke="#cbd5e1" stroke-width="1" fill="none"/>
        <text x="{j5_x+15}" y="{j5_y+118}" font-family="Consolas, monospace" font-size="8.5" fill="#334155">IN1=H, IN2=H : BRAKE</text>
        <text x="{j5_x+15}" y="{j5_y+135}" font-family="Consolas, monospace" font-size="8.5" fill="#334155">IN1=L, IN2=H : DIR A</text>
        <text x="{j5_x+15}" y="{j5_y+152}" font-family="Consolas, monospace" font-size="8.5" fill="#334155">IN1=H, IN2=L : DIR B</text>
        <text x="{j5_x+15}" y="{j5_y+169}" font-family="Consolas, monospace" font-size="8.5" fill="#334155">IN1=L, IN2=L : BRAKE</text>
        <text x="{j5_x+15}" y="{j5_y+186}" font-family="Consolas, monospace" font-size="7.5" fill="#64748b">*Active-Low Opto Inputs</text>
    </g>
    ''')


    # =========================================================================
    # SECTION 7: INDICATOR LAMP DRIVERS (ULN2003A, D5-D8) [PROVISIONAL]
    # =========================================================================
    uln_x, uln_y = 1560, 780
    uln_w, uln_h = 240, 220
    svg.append(f'''
    <g id="U4-ULN2003A">
        <rect x="{uln_x}" y="{uln_y}" width="{uln_w}" height="{uln_h}" rx="4" fill="#ffffff" stroke="#1e293b" stroke-width="1.8"/>
        <text x="{uln_x+uln_w/2}" y="{uln_y+24}" font-family="'Segoe UI', Arial, sans-serif" font-size="13" font-weight="bold" fill="#0f172a" text-anchor="middle">U4: ULN2003A</text>
        <text x="{uln_x+uln_w/2}" y="{uln_y+38}" font-family="Consolas, monospace" font-size="10" fill="#64748b" text-anchor="middle">7x Darlington Array (Low-Side)</text>
        <text x="{uln_x+uln_w/2}" y="{uln_y+52}" font-family="Consolas, monospace" font-size="9" fill="#dc2626" text-anchor="middle">[PROVISIONAL]</text>

        <text x="{uln_x+12}" y="{uln_y+84}" font-family="Consolas, monospace" font-size="11" fill="#1e293b">IN1 (Pin 1) ── 4LO</text>
        <text x="{uln_x+12}" y="{uln_y+114}" font-family="Consolas, monospace" font-size="11" fill="#1e293b">IN2 (Pin 2) ── N</text>
        <text x="{uln_x+12}" y="{uln_y+144}" font-family="Consolas, monospace" font-size="11" fill="#1e293b">IN3 (Pin 3) ── 2HI</text>
        <text x="{uln_x+12}" y="{uln_y+174}" font-family="Consolas, monospace" font-size="11" fill="#1e293b">IN4 (Pin 4) ── 4HI</text>
        <text x="{uln_x+12}" y="{uln_y+204}" font-family="Consolas, monospace" font-size="11" fill="#1e293b">GND (Pin 8)</text>

        <text x="{uln_x+uln_w-12}" y="{uln_y+84}" font-family="Consolas, monospace" font-size="11" fill="#1e293b" text-anchor="end">OUT1 (Pin 16)</text>
        <text x="{uln_x+uln_w-12}" y="{uln_y+114}" font-family="Consolas, monospace" font-size="11" fill="#1e293b" text-anchor="end">OUT2 (Pin 15)</text>
        <text x="{uln_x+uln_w-12}" y="{uln_y+144}" font-family="Consolas, monospace" font-size="11" fill="#1e293b" text-anchor="end">OUT3 (Pin 14)</text>
        <text x="{uln_x+uln_w-12}" y="{uln_y+174}" font-family="Consolas, monospace" font-size="11" fill="#1e293b" text-anchor="end">OUT4 (Pin 13)</text>
        <text x="{uln_x+uln_w-12}" y="{uln_y+204}" font-family="Consolas, monospace" font-size="11" fill="#1e293b" text-anchor="end">COM (Pin 9)</text>
    </g>
    ''')

    ind_lines = [
        ("D5", 370, uln_y+80, "IND_4LO"),
        ("D6", 410, uln_y+110, "IND_N"),
        ("D7", 450, uln_y+140, "IND_2HI"),
        ("D8", 490, uln_y+170, "IND_4HI")
    ]
    for pin_name, nano_py, uln_py, lbl in ind_lines:
        svg.append(f'<line x1="{nano_x+nano_w+25}" y1="{nano_py}" x2="{nano_x+nano_w+45}" y2="{nano_py}" {wire_std}/>')
        svg.append(f'<polygon points="{nano_x+nano_w+45},{nano_py-7} {nano_x+nano_w+115},{nano_py-7} {nano_x+nano_w+127},{nano_py} {nano_x+nano_w+115},{nano_py+7} {nano_x+nano_w+45},{nano_py+7}" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>')
        svg.append(f'<text x="{nano_x+nano_w+82}" y="{nano_py+3.5}" font-family="Consolas, monospace" font-size="8.5" font-weight="bold" fill="#1e293b" text-anchor="middle">{lbl}</text>')

        svg.append(f'<line x1="{uln_x-45}" y1="{uln_py}" x2="{uln_x}" y2="{uln_py}" {wire_std}/>')
        svg.append(f'<polygon points="{uln_x-127},{uln_py-7} {uln_x-57},{uln_py-7} {uln_x-45},{uln_py} {uln_x-57},{uln_py+7} {uln_x-127},{uln_py+7}" fill="#f1f5f9" stroke="#64748b" stroke-width="1.2"/>')
        svg.append(f'<text x="{uln_x-90}" y="{uln_py+3.5}" font-family="Consolas, monospace" font-size="8.5" font-weight="bold" fill="#1e293b" text-anchor="middle">{lbl}</text>')

    # ULN2003 GND to AGND
    svg.append(f'<line x1="{uln_x}" y1="{uln_y+200}" x2="{uln_x-25}" y2="{uln_y+200}" {wire_agnd}/>')
    svg.append(f'<use href="#agnd" x="{uln_x-25}" y="{uln_y+200}"/>')

    # ULN2003 COM to Lamp Supply
    svg.append(f'<line x1="{uln_x+uln_w}" y1="{uln_y+200}" x2="{uln_x+uln_w+35}" y2="{uln_y+200}" {wire_std}/>')
    svg.append(f'<text x="{uln_x+uln_w+40}" y="{uln_y+204}" font-family="Consolas, monospace" font-size="11.5" font-weight="bold" fill="#0f172a">LAMP SUPPLY (+12V or +5V)</text>')

    # Lamp outputs to J2 Switch Indicator Pins
    lamp_out_pins = [
        (uln_y+80, "Pin 7 (4LO Lamp)"),
        (uln_y+110, "Pin 3 (Neut Lamp)"),
        (uln_y+140, "Pin 10 (2HI Lamp)"),
        (uln_y+170, "Pin 9 (4HI Lamp)")
    ]
    for py, desc in lamp_out_pins:
        svg.append(f'<line x1="{uln_x+uln_w}" y1="{py}" x2="{uln_x+uln_w+45}" y2="{py}" {wire_std}/>')
        svg.append(f'<circle cx="{uln_x+uln_w+45}" cy="{py}" r="3" fill="#0f172a"/>')
        svg.append(f'<text x="{uln_x+uln_w+55}" y="{py+4}" font-family="\'Segoe UI\', Arial, sans-serif" font-size="10.5" font-weight="600" fill="#92400e">→ J2 Switch {desc}</text>')


    # =========================================================================
    # SECTION 8: BOM TABLE & CIRCUIT DESIGN NOTES
    # =========================================================================
    bom_x, bom_y = 70, 1405
    svg.append(f'''
    <g id="bom-table">
        <text x="{bom_x}" y="{bom_y}" font-family="'Segoe UI', Arial, sans-serif" font-size="11.5" font-weight="bold" fill="#0f172a">BILL OF MATERIALS (BOM) SUMMARY</text>
        <line x1="{bom_x}" y1="{bom_y+6}" x2="{bom_x+900}" y2="{bom_y+6}" stroke="#1e293b" stroke-width="1.2" fill="none"/>
        
        <!-- Column 1 -->
        <text x="{bom_x}" y="{bom_y+22}" font-family="Consolas, monospace" font-size="10.5" fill="#334155"><tspan font-weight="bold">U1:</tspan> Arduino Nano (ATmega328, 5V, 16MHz)</text>
        <text x="{bom_x}" y="{bom_y+38}" font-family="Consolas, monospace" font-size="10.5" fill="#334155"><tspan font-weight="bold">U2:</tspan> LM2596 Step-Down Buck Converter Module</text>
        <text x="{bom_x}" y="{bom_y+54}" font-family="Consolas, monospace" font-size="10.5" fill="#334155"><tspan font-weight="bold">U3:</tspan> 2-Relay Module (5V opto, SPDT ≥5A)</text>
        <text x="{bom_x}" y="{bom_y+70}" font-family="Consolas, monospace" font-size="10.5" fill="#334155"><tspan font-weight="bold">U4:</tspan> ULN2003A Darlington Driver (provisional)</text>
        <text x="{bom_x}" y="{bom_y+86}" font-family="Consolas, monospace" font-size="10.5" fill="#334155"><tspan font-weight="bold">U5:</tspan> ACS712-05B / ACS723 Hall Sensor (opt)</text>
        <text x="{bom_x}" y="{bom_y+102}" font-family="Consolas, monospace" font-size="10.5" fill="#334155"><tspan font-weight="bold">Q1:</tspan> P-FET (Vds ≥ 40V, Id ≥ 5A, low Rds_on)</text>
        <text x="{bom_x}" y="{bom_y+118}" font-family="Consolas, monospace" font-size="10.5" fill="#334155"><tspan font-weight="bold">TVS1:</tspan> SMCJ26A Unidirectional (~24V standoff)</text>
        <text x="{bom_x}" y="{bom_y+134}" font-family="Consolas, monospace" font-size="10.5" fill="#334155"><tspan font-weight="bold">TVS2:</tspan> SMBJ18CA Bidirectional TVS (Motor)</text>

        <!-- Column 2 -->
        <text x="{bom_x+320}" y="{bom_y+22}" font-family="Consolas, monospace" font-size="10.5" fill="#334155"><tspan font-weight="bold">D1:</tspan> 15V Zener Diode (Q1 Gate Clamp)</text>
        <text x="{bom_x+320}" y="{bom_y+38}" font-family="Consolas, monospace" font-size="10.5" fill="#334155"><tspan font-weight="bold">D2–D4:</tspan> BAT54S Dual Schottky Diode Pair (SOT-23)</text>
        <text x="{bom_x+320}" y="{bom_y+54}" font-family="Consolas, monospace" font-size="10.5" fill="#334155"><tspan font-weight="bold">FB1–FB5:</tspan> Ferrite Beads (EMI suppression)</text>
        <text x="{bom_x+320}" y="{bom_y+70}" font-family="Consolas, monospace" font-size="10.5" fill="#334155"><tspan font-weight="bold">C1, C4, C_bulk:</tspan> 100µF Electrolytic Caps</text>
        <text x="{bom_x+320}" y="{bom_y+86}" font-family="Consolas, monospace" font-size="10.5" fill="#334155"><tspan font-weight="bold">C3, C6:</tspan> 10µF Filter Capacitors</text>
        <text x="{bom_x+320}" y="{bom_y+102}" font-family="Consolas, monospace" font-size="10.5" fill="#334155"><tspan font-weight="bold">C14:</tspan> 100nF Film / X7R Motor Differential</text>
        <text x="{bom_x+320}" y="{bom_y+118}" font-family="Consolas, monospace" font-size="10.5" fill="#334155"><tspan font-weight="bold">C15, C16:</tspan> 100nF Case EMI Bypass</text>
        <text x="{bom_x+320}" y="{bom_y+134}" font-family="Consolas, monospace" font-size="10.5" fill="#334155"><tspan font-weight="bold">C2,5,7,8,10,11,12,13,17:</tspan> 100nF Ceramic Decoupling</text>

        <!-- Column 3 -->
        <text x="{bom_x+670}" y="{bom_y+22}" font-family="Consolas, monospace" font-size="10.5" fill="#334155"><tspan font-weight="bold">R1, R6:</tspan> 100kΩ 5% 1/4W (Bleed / Open-Detect)</text>
        <text x="{bom_x+670}" y="{bom_y+38}" font-family="Consolas, monospace" font-size="10.5" fill="#334155"><tspan font-weight="bold">R2:</tspan> 10kΩ 5% (Reset Pull-up)</text>
        <text x="{bom_x+670}" y="{bom_y+54}" font-family="Consolas, monospace" font-size="10.5" fill="#334155"><tspan font-weight="bold">R3:</tspan> 1kΩ 1% Precision (Switch Divider Bottom)</text>
        <text x="{bom_x+670}" y="{bom_y+70}" font-family="Consolas, monospace" font-size="10.5" fill="#334155"><tspan font-weight="bold">R4, R7, R9, R10:</tspan> 1kΩ 5% Series Protection</text>
        <text x="{bom_x+670}" y="{bom_y+86}" font-family="Consolas, monospace" font-size="10.5" fill="#334155"><tspan font-weight="bold">R5:</tspan> 100Ω 5% (Encoder 5V Reference)</text>
        <text x="{bom_x+670}" y="{bom_y+102}" font-family="Consolas, monospace" font-size="10.5" fill="#334155"><tspan font-weight="bold">R8:</tspan> 2.2kΩ 5% (Neutral-Safety Wetting ~2.3mA)</text>
        <text x="{bom_x+670}" y="{bom_y+118}" font-family="Consolas, monospace" font-size="10.5" fill="#334155"><tspan font-weight="bold">FUSE:</tspan> 5A In-Line Automotive Fuse at Harness</text>
        <text x="{bom_x+670}" y="{bom_y+134}" font-family="Consolas, monospace" font-size="10.5" fill="#334155"><tspan font-weight="bold">J1–J5:</tspan> Automotive / Weather-Pack Connectors</text>
    </g>
    ''')

    notes_x = bom_x + 980
    svg.append(f'''
    <g id="circuit-notes">
        <text x="{notes_x}" y="{bom_y}" font-family="'Segoe UI', Arial, sans-serif" font-size="11.5" font-weight="bold" fill="#0f172a">CRITICAL SYSTEM &amp; LAYOUT GUIDELINES</text>
        <line x1="{notes_x}" y1="{bom_y+6}" x2="{notes_x+740}" y2="{bom_y+6}" stroke="#1e293b" stroke-width="1.2" fill="none"/>
        
        <text x="{notes_x}" y="{bom_y+22}" font-family="'Segoe UI', Arial, sans-serif" font-size="11" fill="#334155"><tspan font-weight="bold" fill="#15803d">1. STAR GROUND:</tspan> AGND (analog/MCU/sensors) and PGND (motor/relays/TVS) meet at <tspan font-weight="bold">ONE</tspan> star point at U2 regulator ground.</text>
        <text x="{notes_x}" y="{bom_y+38}" font-family="'Segoe UI', Arial, sans-serif" font-size="11" fill="#334155"><tspan font-weight="bold" fill="#0284c7">2. RATIOMETRIC ADC:</tspan> Analog inputs (A0 switch, A1 encoder) use default AVcc = 5V reference. Sensor reference shares the 5V rail.</text>
        <text x="{notes_x}" y="{bom_y+54}" font-family="'Segoe UI', Arial, sans-serif" font-size="11" fill="#334155"><tspan font-weight="bold" fill="#ea580c">3. FAIL-SAFE IDLE:</tspan> D3 &amp; D4 default HIGH at MCU boot. Both relays de-energized connects motor leads D &amp; E to PGND for dynamic brake.</text>
        <text x="{notes_x}" y="{bom_y+70}" font-family="'Segoe UI', Arial, sans-serif" font-size="11" fill="#334155"><tspan font-weight="bold" fill="#b91c1c">4. HARNESS CLAMPING:</tspan> Dual Schottky BAT54S diodes clamp ADC/GPIO pins between AGND-0.3V and +5V+0.3V against harness shorts.</text>
        <text x="{notes_x}" y="{bom_y+86}" font-family="'Segoe UI', Arial, sans-serif" font-size="11" fill="#334155"><tspan font-weight="bold">5. SENSOR HARNESS:</tspan> Route encoder Pin C (Orange) directly back to AGND on PCB. Do not bond to chassis ground at the motor case.</text>
        <text x="{notes_x}" y="{bom_y+102}" font-family="'Segoe UI', Arial, sans-serif" font-size="11" fill="#334155"><tspan font-weight="bold">6. LOAD-DUMP PROTECTION:</tspan> TVS1 SMCJ26A provides automotive load-dump suppression above 14.4V charging voltage (24V standoff).</text>
        <text x="{notes_x}" y="{bom_y+118}" font-family="'Segoe UI', Arial, sans-serif" font-size="11" fill="#334155"><tspan font-weight="bold">7. MOTOR DYNAMIC DISSIPATION:</tspan> Relay NC contacts return inductive flyback into PGND during de-energization.</text>
    </g>
    ''')

    svg.append('</svg>')
    return '\n'.join(svg)

def main():
    doc_dir = r"F:\repos\neomotive\software\arduino\np263hd-tccm\doc"
    svg_path = os.path.join(doc_dir, "schematic.svg")
    pdf_path = os.path.join(doc_dir, "schematic.pdf")
    png_path = os.path.join(doc_dir, "schematic.png")
    
    print("Generating pure SVG schematic...")
    svg_data = build_schematic()
    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_data)
    print(f"Saved: {svg_path} ({len(svg_data)} bytes)")
    
    print("Rendering to PDF and PNG via PyMuPDF...")
    doc = pymupdf.open(stream=svg_data.encode('utf-8'), filetype='svg')
    pdf_bytes = doc.convert_to_pdf()
    with open(pdf_path, "wb") as f:
        f.write(pdf_bytes)
    print(f"Saved: {pdf_path} ({len(pdf_bytes)} bytes)")
    
    pdf_doc = pymupdf.open(stream=pdf_bytes, filetype='pdf')
    page = pdf_doc[0]
    pix = page.get_pixmap(dpi=144)
    pix.save(png_path)
    print(f"Saved: {png_path} ({pix.width}x{pix.height} px)")
    print("Done!")

if __name__ == "__main__":
    main()
