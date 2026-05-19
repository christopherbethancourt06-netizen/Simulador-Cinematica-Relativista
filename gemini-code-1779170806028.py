# Generación del Simulador de Cinemática Relativista V3
# Enfoque: Suma de velocidades con círculos diferenciados por color y procedimiento FIME.

html_content = """
<!DOCTYPE html>
<html lang="es">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Cinemática Relativista Pro — FIME</title>
    <link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@300;400;600;700&family=JetBrains+Mono:wght@400;500&display=swap" rel="stylesheet">
    <style>
        :root {
            --fime-green: #113f28;
            --fime-accent: #1c5d3f;
            --color-v1: #00d2ff; /* Celeste Brillante */
            --color-v2: #ff9f43; /* Naranja Vibrante */
            --color-v: #ee5253;  /* Rojo Coral */
            --bg: #0f1115;
            --card-bg: rgba(255, 255, 255, 0.04);
            --border: rgba(255, 255, 255, 0.1);
            --text-main: #f5f5f7;
            --glass: blur(25px) saturate(200%);
        }

        * { margin: 0; padding: 0; box-sizing: border-box; }
        body {
            font-family: 'Plus Jakarta Sans', sans-serif;
            background-color: var(--bg);
            color: var(--text-main);
            min-height: 100vh;
            background-image: radial-gradient(circle at 50% 0%, #1a2a22 0%, transparent 60%);
        }

        .header {
            padding: 1.5rem;
            text-align: center;
            border-bottom: 1px solid var(--border);
            backdrop-filter: var(--glass);
        }

        .header h1 { font-size: 1.3rem; letter-spacing: -0.5px; }
        .header b { color: #2ecc71; }

        .layout {
            display: grid;
            grid-template-columns: 350px 1fr 350px;
            gap: 20px;
            padding: 20px;
            max-width: 1500px;
            margin: 0 auto;
        }

        .card {
            background: var(--card-bg);
            border: 1px solid var(--border);
            border-radius: 20px;
            padding: 24px;
            display: flex;
            flex-direction: column;
            gap: 15px;
            backdrop-filter: var(--glass);
        }

        .card-label { font-size: 0.7rem; font-weight: 700; text-transform: uppercase; color: #2ecc71; opacity: 0.8; }
        
        /* Inputs */
        .group { display: flex; flex-direction: column; gap: 8px; }
        label { font-size: 0.75rem; color: #a1a1a6; font-weight: 600; }
        select, input {
            background: rgba(0,0,0,0.3);
            border: 1px solid var(--border);
            padding: 12px;
            border-radius: 12px;
            color: white;
            font-family: inherit;
            outline: none;
        }
        select:focus, input:focus { border-color: #2ecc71; }

        .btn-calc {
            background: #2ecc71;
            color: #000;
            padding: 14px;
            border: none;
            border-radius: 12px;
            font-weight: 700;
            cursor: pointer;
            transition: 0.3s;
        }
        .btn-calc:hover { transform: translateY(-2px); box-shadow: 0 5px 15px rgba(46, 204, 113, 0.3); }

        /* Simulación */
        .viewport {
            background: rgba(0,0,0,0.5);
            border-radius: 24px;
            border: 1px solid var(--border);
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            position: relative;
            overflow: hidden;
            min-height: 500px;
        }

        .track {
            width: 85%;
            height: 2px;
            background: rgba(255,255,255,0.1);
            position: relative;
            margin: 50px 0;
        }

        .particle {
            width: 24px; height: 24px;
            border-radius: 50%;
            position: absolute;
            top: -12px;
            left: 0;
            transition: left 0.8s cubic-bezier(0.34, 1.56, 0.64, 1);
            box-shadow: 0 0 20px currentColor;
            display: flex; align-items: center; justify-content: center;
        }

        .particle::after {
            content: attr(data-label);
            position: absolute; bottom: 30px;
            font-size: 0.8rem; font-family: 'JetBrains Mono'; font-weight: bold;
        }

        .particle-v1 { background: var(--color-v1); color: var(--color-v1); }
        .particle-v2 { background: var(--color-v2); color: var(--color-v2); }
        .particle-v { background: var(--color-v); color: var(--color-v); }

        .scale {
            display: flex; justify-content: space-between; width: 85%;
            font-family: 'JetBrains Mono'; font-size: 0.7rem; color: #555;
            margin-top: -30px;
        }

        /* Procedimiento */
        .proc-box {
            font-family: 'JetBrains Mono', monospace;
            background: rgba(0,0,0,0.2);
            padding: 15px;
            border-radius: 12px;
            font-size: 0.85rem;
            line-height: 1.6;
            color: #d1d1d1;
        }
        .step-title { font-family: 'Plus Jakarta Sans'; font-size: 0.65rem; color: #2ecc71; margin-bottom: 10px; text-transform: uppercase; }

        .result-footer {
            margin-top: auto;
            background: #2ecc71;
            color: #000;
            padding: 15px;
            border-radius: 12px;
            text-align: center;
            font-weight: 800;
            font-size: 1.1rem;
        }

        @media (max-width: 1100px) { .layout { grid-template-columns: 1fr; } }
    </style>
</head>
<body>

    <header class="header">
        <h1>Cinemática <b>Relativista</b></h1>
    </header>

    <main class="layout">
        <section class="card">
            <span class="card-label">Parámetros</span>
            <div class="group">
                <label>Objetivo del Cálculo</label>
                <select id="target" onchange="updateInputs()">
                    <option value="V">Calcular Velocidad Resultante (V)</option>
                    <option value="v1">Calcular Velocidad v1</option>
                    <option value="v2">Calcular Velocidad v2</option>
                </select>
            </div>
            <div id="input-fields" class="group"></div>
            <button class="btn-calc" onclick="calculate()">Procesar Datos</button>
        </section>

        <section class="viewport">
            <div class="track">
                <div id="p1" class="particle particle-v1" style="left: 20%;" data-label="v1"></div>
                <div id="p2" class="particle particle-v2" style="left: 60%;" data-label="v2"></div>
            </div>
            <div class="scale">
                <span>0c</span><span>0.5c</span><span>1.0c</span>
            </div>
            <div style="position:absolute; bottom:24px; left:24px; color:#555; font-size:0.7rem;">
                Diferenciación: <span style="color:var(--color-v1)">● v1</span> 
                <span style="color:var(--color-v2)">● v2</span> 
                <span style="color:var(--color-v)">● V</span>
            </div>
        </section>

        <section class="card">
            <span class="card-label">Procedimiento FIME</span>
            <div id="proc-content">
                <div style="text-align:center; padding-top:40px; color:#444;">Esperando ejecución...</div>
            </div>
            <div id="res-box"></div>
        </section>
    </main>

    <script>
        function updateInputs() {
            const target = document.getElementById('target').value;
            const fields = document.getElementById('input-fields');
            const p1 = document.getElementById('p1');
            const p2 = document.getElementById('p2');

            let html = "";
            if (target === 'V') {
                html = `
                    <div class="group"><label>Velocidad v1 (c)</label><input type="number" id="in1" value="0.6" step="0.01"></div>
                    <div class="group"><label>Velocidad v2 (c)</label><input type="number" id="in2" value="0.7" step="0.01"></div>
                `;
                p1.className = "particle particle-v1"; p1.setAttribute('data-label', 'v1');
                p2.className = "particle particle-v2"; p2.setAttribute('data-label', 'v2');
            } else if (target === 'v1') {
                html = `
                    <div class="group"><label>Velocidad Resultante V (c)</label><input type="number" id="in1" value="0.9" step="0.01"></div>
                    <div class="group"><label>Velocidad v2 (c)</label><input type="number" id="in2" value="0.5" step="0.01"></div>
                `;
                p1.className = "particle particle-v"; p1.setAttribute('data-label', 'V');
                p2.className = "particle particle-v2"; p2.setAttribute('data-label', 'v2');
            } else {
                html = `
                    <div class="group"><label>Velocidad Resultante V (c)</label><input type="number" id="in1" value="0.95" step="0.01"></div>
                    <div class="group"><label>Velocidad v1 (c)</label><input type="number" id="in2" value="0.8" step="0.01"></div>
                `;
                p1.className = "particle particle-v"; p1.setAttribute('data-label', 'V');
                p2.className = "particle particle-v1"; p2.setAttribute('data-label', 'v1');
            }
            fields.innerHTML = html;
        }

        function calculate() {
            const target = document.getElementById('target').value;
            const val1 = parseFloat(document.getElementById('in1').value);
            const val2 = parseFloat(document.getElementById('in2').value);
            const proc = document.getElementById('proc-content');
            const resBox = document.getElementById('res-box');
            
            const p1 = document.getElementById('p1');
            const p2 = document.getElementById('p2');

            let result, formula, steps;

            if (target === 'V') {
                // V = (v1 + v2) / (1 + v1*v2)
                result = (val1 + val2) / (1 + (val1 * val2));
                formula = "V = (v₁ + v₂) / (1 + v₁v₂/c²)";
                steps = `V = (${val1} + ${val2}) / (1 + ${val1}·${val2})\\nV = ${val1+val2} / ${1+(val1*val2)}`;
                
                p1.style.left = (val1 * 85) + "%";
                p2.style.left = (val2 * 85) + "%";
                // El resultado se muestra como una actualización de color o simplemente el dato
            } else if (target === 'v1') {
                // v1 = (V - v2) / (1 - V*v2)
                result = (val1 - val2) / (1 - (val1 * val2));
                formula = "v₁ = (V - v₂) / (1 - Vv₂/c²)";
                steps = `v₁ = (${val1} - ${val2}) / (1 - ${val1}·${val2})\\nv₁ = ${(val1-val2).toFixed(4)} / ${(1-val1*val2).toFixed(4)}`;
                
                p1.style.left = (val1 * 85) + "%";
                p2.style.left = (val2 * 85) + "%";
            } else {
                // v2 = (V - v1) / (1 - V*v1)
                result = (val1 - val2) / (1 - (val1 * val2));
                formula = "v₂ = (V - v₁) / (1 - Vv₁/c²)";
                steps = `v₂ = (${val1} - ${val2}) / (1 - ${val1}·${val2})\\nv₂ = ${(val1-val2).toFixed(4)} / ${(1-val1*val2).toFixed(4)}`;
                
                p1.style.left = (val1 * 85) + "%";
                p2.style.left = (val2 * 85) + "%";
            }

            proc.innerHTML = `
                <div style="margin-bottom:20px;">
                    <div class="step-title">Fórmula Seleccionada</div>
                    <div class="proc-box">${formula}</div>
                </div>
                <div>
                    <div class="step-title">Desarrollo Matemático</div>
                    <div class="proc-box">${steps.replace(/\\n/g, '<br>')}</div>
                </div>
            `;

            resBox.innerHTML = `<div class="result-footer">Resultado: ${result.toFixed(4)} c</div>`;
        }

        updateInputs();
    </script>
</body>
</html>
"""

with open("simulador_cinematica_v3.html", "w", encoding="utf-8") as f:
    f.write(html_content)