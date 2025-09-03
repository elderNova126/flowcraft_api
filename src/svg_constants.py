Geographic_1_SVG = '''
<svg width="100%" height="100%" viewBox="0 0 900 700" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
  <defs>
    <!-- Ocean Depth Gradient -->
    <radialGradient id="oceanDepth" cx="50%" cy="50%" r="70%">
      <stop offset="0%" stop-color="#0c3c52"/>
      <stop offset="100%" stop-color="#01111e"/>
    </radialGradient>

    <!-- Glow around data points -->
    <filter id="dataGlow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur stdDeviation="5" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

    <!-- Subtle globe grid pattern -->
    <pattern id="latLongGrid" patternUnits="userSpaceOnUse" width="50" height="50">
      <path d="M0 0 H50 M0 25 H50 M0 50 H50 M0 0 V50 M25 0 V50" stroke="rgba(150,220,255,0.2)" stroke-width="0.6"/>
    </pattern>

    <!-- Clipping globe to circle -->
    <clipPath id="globeClip">
      <circle cx="450" cy="350" r="260"/>
    </clipPath>
  </defs>

  <!-- Soft background -->
  <rect width="100%" height="100%" fill="#0a1921"/>
  
  <!-- Globe with grid -->
  <g clip-path="url(#globeClip)">
    <circle cx="450" cy="350" r="260" fill="url(#oceanDepth)"/>
    <circle cx="450" cy="350" r="260" fill="url(#latLongGrid)" opacity="0.4"/>

    <!-- Continent -->
    <path d="M300,250 C400,150 500,200 600,250 C550,400 400,450 300,350 Z"
          fill="#1f6f5b" stroke="#74c69d" stroke-width="1.5"/>
    <!-- Contour lines -->
    <path d="M320,270 C420,170 480,220 580,270 C540,380 420,420 320,330 Z"
          fill="none" stroke="#d8f3dc" stroke-width="1" stroke-dasharray="4,3" opacity="0.5"/>
  </g>

  <!-- Data Point -->
  <g transform="translate(400,300)">
    <circle r="10" fill="#ff8c00" filter="url(#dataGlow)">
      <animate attributeName="r" values="10;14;10" dur="3s" repeatCount="indefinite"/>
    </circle>
    <text y="-18" text-anchor="middle" fill="#ffffff" font-size="13" font-family="Segoe UI, sans-serif">
      <tspan>Node 42</tspan>
      <tspan x="0" dy="16" font-size="11" fill="#d1ecf1">87.5%</tspan>
    </text>
  </g>

  <!-- Animated Connection -->
  <path d="M400,300 C460,250 540,220 610,200" fill="none" stroke="#4cc9f0" stroke-width="2" stroke-dasharray="6,4">
    <animate attributeName="stroke-dashoffset" from="0" to="20" dur="2.5s" repeatCount="indefinite"/>
  </path>

  <!-- Glass Panel: Metrics -->
  <g>
    <rect x="620" y="80" width="240" height="190" rx="16" ry="16"
          fill="rgba(17,35,48,0.75)" stroke="#1e6091" stroke-width="1.5"/>

    <text x="640" y="110" font-size="17" fill="#ffffff" font-family="Segoe UI, sans-serif" font-weight="600">
      Global Metrics
    </text>

    <!-- Mini radial chart -->
    <circle cx="660" cy="170" r="30" fill="none" stroke="#4cc9f0" stroke-width="12"
            stroke-dasharray="100 88" transform="rotate(-90 660 170)" />
    <text x="660" y="175" text-anchor="middle" fill="#ffffff" font-size="12" font-family="Segoe UI, sans-serif">
      54%
    </text>

    <!-- Metrics data -->
    <text x="640" y="220" fill="#a8dadc" font-size="13" font-family="Segoe UI, sans-serif">
      <tspan>Active Nodes:</tspan>
      <tspan x="760" fill="#ffffff" font-weight="600">142</tspan>
      <tspan x="640" dy="20">Coverage:</tspan>
      <tspan x="760" fill="#ffffff" font-weight="600">92.4%</tspan>
    </text>
  </g>

  <!-- Header -->
  <text x="450" y="40" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="22" fill="#ffffff" font-weight="500">
    🌐 Oceanic Data Sphere — 2025
  </text>
</svg>
'''

Geographic_2_SVG = '''
<svg width="900" height="700" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <!-- Arrowhead marker -->
    <marker id="arrowhead" markerWidth="10" markerHeight="7" refX="9" refY="3.5" orient="auto">
      <polygon points="0 0, 10 3.5, 0 7" fill="#ff0054"/>
    </marker>

    <!-- Glowing path effect -->
    <filter id="pathGlow" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur in="SourceAlpha" stdDeviation="4" result="blur"/>
      <feMerge>
        <feMergeNode in="blur"/>
        <feMergeNode in="SourceGraphic"/>
      </feMerge>
    </filter>

    <!-- Gradient for background -->
    <linearGradient id="bgGradient" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#edf2f4"/>
      <stop offset="100%" stop-color="#dee2e6"/>
    </linearGradient>

    <!-- Gradient for flow intensity -->
    <linearGradient id="flowIntensity" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#7209b7"/>
      <stop offset="100%" stop-color="#f72585"/>
    </linearGradient>
  </defs>

  <!-- Background -->
  <rect width="100%" height="100%" fill="url(#bgGradient)" rx="16" ry="16"/>

  <!-- Abstract Landmass -->
  <path d="M100,500 Q200,400 300,450 Q400,420 500,500 Q600,550 700,480 L700,600 L100,600 Z" 
        fill="#f1f3f5" stroke="#ced4da" stroke-width="1.5"/>

  <!-- Animated Flow Paths -->
  <g stroke-linecap="round">
    <!-- Primary Flow -->
    <path d="M200,450 C300,350 400,400 500,350" 
          stroke="url(#flowIntensity)" stroke-width="8" stroke-opacity="0.8" 
          fill="none" marker-end="url(#arrowhead)" filter="url(#pathGlow)">
      <animate attributeName="stroke-dasharray" values="0,500;500,0" dur="8s" repeatCount="indefinite"/>
    </path>

    <!-- Secondary Flow -->
    <path d="M300,500 C400,450 500,500 600,450" 
          stroke="#4895ef" stroke-width="5" stroke-opacity="0.5" 
          fill="none" marker-end="url(#arrowhead)">
      <animate attributeName="stroke-dasharray" values="0,400;400,0" dur="6s" begin="1s" repeatCount="indefinite"/>
    </path>
  </g>

  <!-- Node Clusters -->
  <g class="nodes">
    <!-- Origin Node -->
    <g transform="translate(200,450)">
      <circle r="16" fill="#7209b7" stroke="#fff" stroke-width="3"/>
      <text x="0" y="-25" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="14" fill="#343a40">Source</text>
    </g>

    <!-- Destination Node -->
    <g transform="translate(500,350)">
      <circle r="20" fill="#f72585" stroke="#fff" stroke-width="3">
        <animate attributeName="r" values="20;24;20" dur="3s" repeatCount="indefinite"/>
      </circle>
      <text x="0" y="-30" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="14" fill="#343a40">Destination</text>
    </g>
  </g>

  <!-- Flow Metrics Panel -->
  <g>
    <rect x="650" y="100" width="200" height="160" rx="14" ry="14" fill="#ffffff" stroke="#dee2e6" filter="url(#pathGlow)"/>
    <text x="660" y="125" font-family="'Segoe UI', sans-serif" font-size="16" fill="#212529" font-weight="600">Flow Intensity</text>

    <!-- Flow Meter -->
    <rect x="660" y="145" width="120" height="20" rx="10" ry="10" fill="#e9ecef"/>
    <rect x="660" y="145" width="80" height="20" rx="10" ry="10" fill="url(#flowIntensity)">
      <animate attributeName="width" values="80;120;80" dur="4s" repeatCount="indefinite"/>
    </rect>

    <!-- Data Legend -->
    <g transform="translate(660,185)">
      <circle cx="10" cy="10" r="8" fill="#7209b7"/>
      <text x="25" y="14" font-family="'Segoe UI', sans-serif" font-size="12" fill="#495057">Primary Flow</text>
      <circle cx="10" cy="35" r="6" fill="#4895ef"/>
      <text x="25" y="39" font-family="'Segoe UI', sans-serif" font-size="12" fill="#495057">Secondary Flow</text>
    </g>
  </g>
</svg>
'''

Geographic_3_SVG = '''
<svg width="800" height="600" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <!-- Gradient for Globe -->
    <linearGradient id="elevationGradient" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#00c6ff" />
      <stop offset="50%" stop-color="#0072ff" />
      <stop offset="100%" stop-color="#e0eafc" />
    </linearGradient>
    
    <!-- Light Effect -->
    <radialGradient id="globeLight" cx="30%" cy="30%" r="70%">
      <stop offset="0%" stop-color="#ffffff" stop-opacity="0.6"/>
      <stop offset="100%" stop-color="#ffffff" stop-opacity="0"/>
    </radialGradient>

    <!-- Shadow -->
    <filter id="softShadow" x="-50%" y="-50%" width="200%" height="200%">
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#000" flood-opacity="0.3"/>
    </filter>
  </defs>

  <!-- Background -->
  <rect width="100%" height="100%" fill="#0d1117" rx="16" ry="16"/>

  <!-- Globe -->
  <circle cx="400" cy="300" r="220" fill="url(#elevationGradient)" filter="url(#softShadow)" />
  <circle cx="400" cy="300" r="220" fill="url(#globeLight)"/>

  <!-- Topographic Lines -->
  <path d="M400,80 Q450,150 400,220 Q350,290 400,360 Q450,430 400,500" 
        fill="none" stroke="#ffffff" stroke-width="1.2" stroke-opacity="0.2" stroke-dasharray="4,3"/>
  <path d="M180,300 Q250,250 320,300 Q390,350 460,300 Q530,250 600,300" 
        fill="none" stroke="#ffffff" stroke-width="1.2" stroke-opacity="0.2" stroke-dasharray="4,3"/>

  <!-- Data Points -->
  <g class="data-markers">
    <circle cx="350" cy="250" r="6" fill="#ff6b81">
      <animate attributeName="r" values="6;10;6" dur="2.5s" repeatCount="indefinite"/>
    </circle>
    <circle cx="450" cy="350" r="6" fill="#feca57">
      <animate attributeName="r" values="6;10;6" dur="2.5s" begin="1s" repeatCount="indefinite"/>
    </circle>
  </g>

  <!-- Floating Info Panel -->
  <g filter="url(#softShadow)">
    <rect x="50" y="50" width="260" height="130" rx="12" ry="12" fill="#1c1f26" stroke="#2c313c" stroke-width="1.5"/>
    <text x="70" y="85" font-family="'Segoe UI', sans-serif" font-size="17" fill="#ffffff" font-weight="600">
      🌐 Global Data Coverage
    </text>
    <text x="70" y="115" font-family="'Segoe UI', sans-serif" font-size="13" fill="#d1d5db">• Active data nodes: <tspan fill="#38ef7d">42</tspan></text>
    <text x="70" y="135" font-family="'Segoe UI', sans-serif" font-size="13" fill="#d1d5db">• Coverage completeness: <tspan fill="#38ef7d">87%</tspan></text>
  </g>

  <!-- Animated Pulse Ring -->
  <circle cx="400" cy="300" r="240" fill="none" stroke="#38ef7d" stroke-width="1.5" stroke-dasharray="6,4" opacity="0.4">
    <animate attributeName="r" values="240;265;240" dur="6s" repeatCount="indefinite"/>
    <animate attributeName="opacity" values="0.4;0.2;0.4" dur="6s" repeatCount="indefinite"/>
  </circle>
</svg>
'''

Hierarchical_1_SVG = '''
<svg width="700" height="700" viewBox="0 0 700 700" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="timelineGradient" cx="50%" cy="50%" r="50%" fx="50%" fy="50%">
      <stop offset="0%" stop-color="#0984e3" />
      <stop offset="100%" stop-color="#6c5ce7" />
    </radialGradient>
    <filter id="timelineGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="5" result="blur" />
      <feComposite in="SourceGraphic" in2="blur" operator="over" />
    </filter>
    <path id="timelinePath" d="M350,100 A250,250 0 1,1 350,600 A250,250 0 1,1 350,100" fill="none" />
  </defs>

  <!-- Background Circle -->
  <circle cx="350" cy="350" r="270" fill="#2d3436" opacity="0.8" />

  <!-- Main Timeline Path -->
  <circle cx="350" cy="350" r="250" fill="none" stroke="#636e72" stroke-width="2" stroke-dasharray="5,3" opacity="0.5" />

  <!-- Timeline Nodes -->
  <g font-family="'Segoe UI', sans-serif" text-anchor="middle">
    <!-- Node 1 -->
    <g transform="rotate(0 350 350)">
      <circle cx="350" cy="100" r="20" fill="url(#timelineGradient)" filter="url(#timelineGlow)" />
      <text x="350" y="105" fill="white" font-size="12" font-weight="600">Q1</text>
      <text x="350" y="135" fill="#fdcb6e" font-size="14">Project Start</text>
      <path d="M350,120 L350,140 L300,140" stroke="#636e72" stroke-width="1" fill="none" />
      <text x="270" y="145" fill="white" font-size="11" text-anchor="end">Jan 2023</text>
    </g>

    <!-- Node 2 -->
    <g transform="rotate(90 350 350)">
      <circle cx="350" cy="100" r="20" fill="url(#timelineGradient)" filter="url(#timelineGlow)" />
      <text x="350" y="105" fill="white" font-size="12" font-weight="600">Q2</text>
      <text x="350" y="135" fill="#fdcb6e" font-size="14">Phase 1 Complete</text>
      <path d="M350,120 L350,140 L300,140" stroke="#636e72" stroke-width="1" fill="none" />
      <text x="270" y="145" fill="white" font-size="11" text-anchor="end">Apr 2023</text>
    </g>

    <!-- Node 3 -->
    <g transform="rotate(180 350 350)">
      <circle cx="350" cy="100" r="20" fill="url(#timelineGradient)" filter="url(#timelineGlow)" />
      <text x="350" y="105" fill="white" font-size="12" font-weight="600">Q3</text>
      <text x="350" y="135" fill="#fdcb6e" font-size="14">Milestone Reached</text>
      <path d="M350,120 L350,140 L300,140" stroke="#636e72" stroke-width="1" fill="none" />
      <text x="270" y="145" fill="white" font-size="11" text-anchor="end">Jul 2023</text>
    </g>

    <!-- Node 4 -->
    <g transform="rotate(270 350 350)">
      <circle cx="350" cy="100" r="20" fill="url(#timelineGradient)" filter="url(#timelineGlow)" />
      <text x="350" y="105" fill="white" font-size="12" font-weight="600">Q4</text>
      <text x="350" y="135" fill="#fdcb6e" font-size="14">Final Delivery</text>
      <path d="M350,120 L350,140 L300,140" stroke="#636e72" stroke-width="1" fill="none" />
      <text x="270" y="145" fill="white" font-size="11" text-anchor="end">Oct 2023</text>
    </g>

    <!-- Animated Progress Indicator -->
    <circle cx="350" cy="100" r="15" fill="#00b894">
      <animateTransform attributeName="transform" type="rotate" from="0 350 350" to="360 350 350" dur="10s" repeatCount="indefinite" />
      <animate attributeName="fill" values="#00b894;#fdcb6e;#00b894" dur="5s" repeatCount="indefinite" />
    </circle>
  </g>

  <!-- Center Title -->
  <text x="350" y="340" font-family="'Segoe UI', sans-serif" font-size="28" fill="#fdcb6e" text-anchor="middle" font-weight="600">Project Timeline</text>
  <text x="350" y="370" font-family="'Segoe UI', sans-serif" font-size="16" fill="white" text-anchor="middle">2023 Annual Cycle</text>

  <!-- Legend -->
  <rect x="100" y="600" width="500" height="60" rx="5" fill="#2d3436" opacity="0.8" stroke="#636e72" stroke-width="1" />
  <circle cx="130" cy="630" r="8" fill="#0984e3" />
  <text x="150" y="634" font-family="'Segoe UI', sans-serif" font-size="12" fill="white">Quarter Markers</text>
  <circle cx="280" cy="630" r="8" fill="#00b894" />
  <text x="300" y="634" font-family="'Segoe UI', sans-serif" font-size="12" fill="white">Progress Indicator</text>
  <circle cx="430" cy="630" r="8" fill="#fdcb6e" />
  <text x="450" y="634" font-family="'Segoe UI', sans-serif" font-size="12" fill="white">Key Events</text>
</svg>
'''
Hierarchical_2_SVG = '''
<svg width="600" height="600" viewBox="0 0 600 600" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <!-- Core Gradient -->
    <radialGradient id="coreGradient" cx="50%" cy="50%" r="50%" fx="35%" fy="35%">
      <stop offset="0%" stop-color="#fab1a0" />
      <stop offset="100%" stop-color="#e17055" />
    </radialGradient>

    <!-- Node Gradient -->
    <linearGradient id="nodeGradient" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#81ecec" />
      <stop offset="100%" stop-color="#00cec9" />
    </linearGradient>

    <!-- Glow Filter -->
    <filter id="glowEffect" x="-50%" y="-50%" width="200%" height="200%">
      <feGaussianBlur in="SourceAlpha" stdDeviation="3" result="blur" />
      <feOffset in="blur" dx="0" dy="0" result="offsetBlur" />
      <feFlood flood-color="#00cec9" flood-opacity="0.5" result="color" />
      <feComposite in="color" in2="offsetBlur" operator="in" result="glow" />
      <feMerge>
        <feMergeNode in="glow" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>

    <!-- Background Pattern -->
    <pattern id="grid" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 20" stroke="#b2bec3" stroke-opacity="0.05" stroke-width="1" />
    </pattern>
  </defs>

  <!-- Background Grid -->
  <rect width="100%" height="100%" fill="url(#grid)" />

  <!-- Center Core Node -->
  <circle cx="300" cy="300" r="60" fill="url(#coreGradient)" filter="url(#glowEffect)" />
  <text x="300" y="305" font-family="Segoe UI, sans-serif" font-size="20" fill="#ffffff" text-anchor="middle" font-weight="bold">Core</text>

  <!-- Nodes Group -->
  <g font-family="Segoe UI, sans-serif" text-anchor="middle" font-size="12" fill="#ffffff">
    <!-- Template for Node -->
    <g transform="rotate(0 300 300)">
      <circle cx="450" cy="300" r="26" fill="url(#nodeGradient)" filter="url(#glowEffect)" />
      <text x="450" y="305" font-weight="600">Node A</text>
      <line x1="360" y1="300" x2="424" y2="300" stroke="#00cec9" stroke-width="2" stroke-dasharray="4 2" />
    </g>
    <g transform="rotate(60 300 300)">
      <circle cx="450" cy="300" r="26" fill="url(#nodeGradient)" filter="url(#glowEffect)" />
      <text x="450" y="305" font-weight="600">Node B</text>
      <line x1="360" y1="300" x2="424" y2="300" stroke="#00cec9" stroke-width="2" stroke-dasharray="4 2" />
    </g>
    <g transform="rotate(120 300 300)">
      <circle cx="450" cy="300" r="26" fill="url(#nodeGradient)" filter="url(#glowEffect)" />
      <text x="450" y="305" font-weight="600">Node C</text>
      <line x1="360" y1="300" x2="424" y2="300" stroke="#00cec9" stroke-width="2" stroke-dasharray="4 2" />
    </g>
    <g transform="rotate(180 300 300)">
      <circle cx="450" cy="300" r="26" fill="url(#nodeGradient)" filter="url(#glowEffect)" />
      <text x="450" y="305" font-weight="600">Node D</text>
      <line x1="360" y1="300" x2="424" y2="300" stroke="#00cec9" stroke-width="2" stroke-dasharray="4 2" />
    </g>
    <g transform="rotate(240 300 300)">
      <circle cx="450" cy="300" r="26" fill="url(#nodeGradient)" filter="url(#glowEffect)" />
      <text x="450" y="305" font-weight="600">Node E</text>
      <line x1="360" y1="300" x2="424" y2="300" stroke="#00cec9" stroke-width="2" stroke-dasharray="4 2" />
    </g>
    <g transform="rotate(300 300 300)">
      <circle cx="450" cy="300" r="26" fill="url(#nodeGradient)" filter="url(#glowEffect)" />
      <text x="450" y="305" font-weight="600">Node F</text>
      <line x1="360" y1="300" x2="424" y2="300" stroke="#00cec9" stroke-width="2" stroke-dasharray="4 2" />
    </g>
  </g>

  <!-- Animated Pulse at Center -->
  <circle cx="300" cy="300" r="5" fill="#fdcb6e">
    <animate attributeName="r" values="5;14;5" dur="4s" repeatCount="indefinite" />
    <animate attributeName="opacity" values="1;0.2;1" dur="4s" repeatCount="indefinite" />
  </circle>
</svg>
'''
Hierarchical_3_SVG = '''
<svg width="700" height="500" viewBox="0 0 700 500" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="topGradient" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#00cec9" />
      <stop offset="100%" stop-color="#00b894" />
    </linearGradient>
    <linearGradient id="sideGradient" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#009688" />
      <stop offset="100%" stop-color="#00796b" />
    </linearGradient>
    <filter id="softShadow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur in="SourceAlpha" stdDeviation="6" result="blur" />
      <feOffset in="blur" dx="4" dy="4" result="offsetBlur" />
      <feFlood flood-color="rgba(0,0,0,0.2)" result="shadowColor" />
      <feComposite in="shadowColor" in2="offsetBlur" operator="in" result="shadow" />
      <feComposite in="SourceGraphic" in2="shadow" operator="over" />
    </filter>
  </defs>

  <!-- 3D Process Step 1 -->
  <g transform="translate(100,100)">
    <!-- Top face -->
    <polygon points="30,0 230,0 200,30 0,30" fill="url(#topGradient)" filter="url(#softShadow)" />
    <!-- Front face -->
    <polygon points="0,30 200,30 200,80 0,80" fill="#00b894" />
    <!-- Side face -->
    <polygon points="200,30 230,0 230,50 200,80" fill="url(#sideGradient)" />
    <text x="115" y="60" font-family="'Segoe UI', sans-serif" font-size="16" fill="white" text-anchor="middle">Initiation</text>
  </g>

  <!-- 3D Process Step 2 -->
  <g transform="translate(150,200)">
    <!-- Top face -->
    <polygon points="30,0 230,0 200,30 0,30" fill="url(#topGradient)" filter="url(#softShadow)" />
    <!-- Front face -->
    <polygon points="0,30 200,30 200,80 0,80" fill="#00b894" />
    <!-- Side face -->
    <polygon points="200,30 230,0 230,50 200,80" fill="url(#sideGradient)" />
    <text x="115" y="60" font-family="'Segoe UI', sans-serif" font-size="16" fill="white" text-anchor="middle">Planning</text>
  </g>

  <!-- 3D Process Step 3 -->
  <g transform="translate(200,300)">
    <!-- Top face -->
    <polygon points="30,0 230,0 200,30 0,30" fill="url(#topGradient)" filter="url(#softShadow)" />
    <!-- Front face -->
    <polygon points="0,30 200,30 200,80 0,80" fill="#00b894" />
    <!-- Side face -->
    <polygon points="200,30 230,0 230,50 200,80" fill="url(#sideGradient)" />
    <text x="115" y="60" font-family="'Segoe UI', sans-serif" font-size="16" fill="white" text-anchor="middle">Execution</text>
  </g>

  <!-- 3D Process Step 4 -->
  <g transform="translate(250,400)">
    <!-- Top face -->
    <polygon points="30,0 230,0 200,30 0,30" fill="url(#topGradient)" filter="url(#softShadow)" />
    <!-- Front face -->
    <polygon points="0,30 200,30 200,80 0,80" fill="#00b894" />
    <!-- Side face -->
    <polygon points="200,30 230,0 230,50 200,80" fill="url(#sideGradient)" />
    <text x="115" y="60" font-family="'Segoe UI', sans-serif" font-size="16" fill="white" text-anchor="middle">Delivery</text>
  </g>

  <!-- 3D Arrows -->
  <g transform="translate(230,130)">
    <polygon points="0,0 20,0 10,15" fill="#e17055" />
    <rect x="0" y="-5" width="20" height="10" rx="2" fill="#e17055" />
    <animateTransform attributeName="transform" type="translate" values="230,130;230,180;230,230;230,280;230,330" dur="8s" repeatCount="indefinite" />
  </g>

  <!-- Perspective Grid -->
  <path d="M0,500 L700,300 M100,500 L700,200 M200,500 L700,100" stroke="#636e72" stroke-width="0.5" stroke-dasharray="5,3" opacity="0.3" fill="none" />
  <path d="M0,400 L700,400 M0,300 L700,300 M0,200 L700,200 M0,100 L700,100" stroke="#636e72" stroke-width="0.5" stroke-dasharray="5,3" opacity="0.3" fill="none" />
</svg>
'''
Hierarchical_4_SVG = '''
<svg width="800" height="600" viewBox="0 0 800 600" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <!-- Gradient for Matrix Circles -->
    <linearGradient id="matrixGradient" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#00cec9" />
      <stop offset="100%" stop-color="#0984e3" />
    </linearGradient>

    <!-- Shadow Effect -->
    <filter id="matrixShadow" x="-10%" y="-10%" width="120%" height="120%">
      <feDropShadow dx="2" dy="4" stdDeviation="3" flood-color="#000" flood-opacity="0.3" />
    </filter>

    <!-- Background Grid -->
    <pattern id="gridPattern" width="40" height="40" patternUnits="userSpaceOnUse">
      <path d="M0 0 L40 40 M40 0 L0 40" stroke="#ffffff" stroke-opacity="0.05" stroke-width="0.5"/>
    </pattern>
  </defs>

  <!-- Background -->
  <rect width="100%" height="100%" fill="#1e272e"/>
  <rect width="100%" height="100%" fill="url(#gridPattern)" />

  <!-- Matrix Container -->
  <rect x="100" y="60" width="600" height="480" rx="16" fill="#2f3640" stroke="#718093" stroke-width="1.5" opacity="0.95" />

  <!-- Title -->
  <text x="400" y="35" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="26" fill="#ffeaa7" font-weight="bold">Data Relationship Matrix</text>

  <!-- X-Axis Labels -->
  <g font-family="Segoe UI, sans-serif" font-size="13" fill="#fff">
    <g transform="translate(150,70)">
      <rect width="80" height="32" rx="6" fill="#00b894"/>
      <text x="40" y="21" text-anchor="middle">Feature A</text>
    </g>
    <g transform="translate(250,70)">
      <rect width="80" height="32" rx="6" fill="#00b894"/>
      <text x="40" y="21" text-anchor="middle">Feature B</text>
    </g>
    <g transform="translate(350,70)">
      <rect width="80" height="32" rx="6" fill="#00b894"/>
      <text x="40" y="21" text-anchor="middle">Feature C</text>
    </g>
    <g transform="translate(450,70)">
      <rect width="80" height="32" rx="6" fill="#00b894"/>
      <text x="40" y="21" text-anchor="middle">Feature D</text>
    </g>
    <g transform="translate(550,70)">
      <rect width="80" height="32" rx="6" fill="#00b894"/>
      <text x="40" y="21" text-anchor="middle">Feature E</text>
    </g>
  </g>

  <!-- Y-Axis Labels -->
  <g font-family="Segoe UI, sans-serif" font-size="13" fill="#fff">
    <g transform="translate(80,150)">
      <rect width="80" height="32" rx="6" fill="#d63031"/>
      <text x="40" y="21" text-anchor="middle">Metric 1</text>
    </g>
    <g transform="translate(80,250)">
      <rect width="80" height="32" rx="6" fill="#d63031"/>
      <text x="40" y="21" text-anchor="middle">Metric 2</text>
    </g>
    <g transform="translate(80,350)">
      <rect width="80" height="32" rx="6" fill="#d63031"/>
      <text x="40" y="21" text-anchor="middle">Metric 3</text>
    </g>
    <g transform="translate(80,450)">
      <rect width="80" height="32" rx="6" fill="#d63031"/>
      <text x="40" y="21" text-anchor="middle">Metric 4</text>
    </g>
  </g>

  <!-- Matrix Circles -->
  <g transform="translate(150,150)" font-family="Segoe UI, sans-serif" font-size="10" fill="white" text-anchor="middle">
    <!-- Loop for each row/cell group -->
    <!-- Row 1 -->
    <g>
      <circle cx="40" cy="0" r="15" fill="url(#matrixGradient)" filter="url(#matrixShadow)" opacity="0.9">
        <animate attributeName="r" values="15;20;15" dur="3s" repeatCount="indefinite" />
      </circle>
      <text x="40" y="5">0.8</text>

      <circle cx="140" cy="0" r="12" fill="url(#matrixGradient)" filter="url(#matrixShadow)" opacity="0.7"/>
      <text x="140" y="5">0.5</text>

      <circle cx="240" cy="0" r="18" fill="url(#matrixGradient)" filter="url(#matrixShadow)" opacity="1"/>
      <text x="240" y="5">0.9</text>

      <circle cx="340" cy="0" r="10" fill="url(#matrixGradient)" filter="url(#matrixShadow)" opacity="0.6"/>
      <text x="340" y="5">0.3</text>

      <circle cx="440" cy="0" r="14" fill="url(#matrixGradient)" filter="url(#matrixShadow)" opacity="0.8"/>
      <text x="440" y="5">0.7</text>
    </g>

    <!-- Row 2 -->
    <g transform="translate(0,100)">
      <circle cx="40" cy="0" r="10" opacity="0.6" fill="url(#matrixGradient)" filter="url(#matrixShadow)" />
      <text x="40" y="5">0.4</text>

      <circle cx="140" cy="0" r="16" opacity="0.9" fill="url(#matrixGradient)" filter="url(#matrixShadow)" />
      <text x="140" y="5">0.8</text>

      <circle cx="240" cy="0" r="8" opacity="0.5" fill="url(#matrixGradient)" filter="url(#matrixShadow)" />
      <text x="240" y="5">0.2</text>

      <circle cx="340" cy="0" r="12" opacity="0.7" fill="url(#matrixGradient)" filter="url(#matrixShadow)" />
      <text x="340" y="5">0.6</text>

      <circle cx="440" cy="0" r="14" opacity="0.8" fill="url(#matrixGradient)" filter="url(#matrixShadow)" />
      <text x="440" y="5">0.7</text>
    </g>

    <!-- Row 3 -->
    <g transform="translate(0,200)">
      <circle cx="40" cy="0" r="18" opacity="1" fill="url(#matrixGradient)" filter="url(#matrixShadow)" />
      <text x="40" y="5">0.9</text>

      <circle cx="140" cy="0" r="10" opacity="0.6" fill="url(#matrixGradient)" filter="url(#matrixShadow)" />
      <text x="140" y="5">0.3</text>

      <circle cx="240" cy="0" r="14" opacity="0.8" fill="url(#matrixGradient)" filter="url(#matrixShadow)" />
      <text x="240" y="5">0.7</text>

      <circle cx="340" cy="0" r="16" opacity="0.9" fill="url(#matrixGradient)" filter="url(#matrixShadow)" />
      <text x="340" y="5">0.8</text>

      <circle cx="440" cy="0" r="8" opacity="0.5" fill="url(#matrixGradient)" filter="url(#matrixShadow)" />
      <text x="440" y="5">0.2</text>
    </g>

    <!-- Row 4 -->
    <g transform="translate(0,300)">
      <circle cx="40" cy="0" r="12" opacity="0.7" fill="url(#matrixGradient)" filter="url(#matrixShadow)" />
      <text x="40" y="5">0.6</text>

      <circle cx="140" cy="0" r="14" opacity="0.8" fill="url(#matrixGradient)" filter="url(#matrixShadow)" />
      <text x="140" y="5">0.7</text>

      <circle cx="240" cy="0" r="10" opacity="0.6" fill="url(#matrixGradient)" filter="url(#matrixShadow)" />
      <text x="240" y="5">0.3</text>

      <circle cx="340" cy="0" r="18" opacity="1" fill="url(#matrixGradient)" filter="url(#matrixShadow)" />
      <text x="340" y="5">0.9</text>

      <circle cx="440" cy="0" r="16" opacity="0.9" fill="url(#matrixGradient)" filter="url(#matrixShadow)" />
      <text x="440" y="5">0.8</text>
    </g>
  </g>

  <!-- Legend -->
  <g transform="translate(600,100)" font-family="Segoe UI, sans-serif">
    <rect width="160" height="130" rx="8" fill="#2d3436" stroke="#636e72" stroke-width="1" />
    <text x="80" y="25" text-anchor="middle" font-size="14" fill="#ffeaa7" font-weight="600">Correlation</text>
    <circle cx="20" cy="50" r="6" fill="#0984e3" />
    <text x="40" y="54" font-size="12" fill="#fff">Low (0-0.3)</text>
    <circle cx="20" cy="75" r="10" fill="#00cec9" />
    <text x="40" y="79" font-size="12" fill="#fff">Medium (0.4-0.6)</text>
    <circle cx="20" cy="105" r="14" fill="#00cec9" />
    <text x="40" y="109" font-size="12" fill="#fff">High (0.7-1.0)</text>
  </g>
</svg>
'''
List_1_SVG = """
<svg width="400" height="300" viewBox="0 0 400 300" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="numberGradient" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#4f46e5" />
      <stop offset="100%" stop-color="#8b5cf6" />
    </linearGradient>
    <filter id="glow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur stdDeviation="3" result="blur" />
      <feComposite in="SourceGraphic" in2="blur" operator="over" />
    </filter>
  </defs>

  <!-- List Item 1 -->
  <g transform="translate(0, 0)">
    <circle cx="30" cy="30" r="20" fill="url(#numberGradient)" filter="url(#glow)" />
    <text x="30" y="35" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="white" text-anchor="middle">1</text>
    <path d="M60,30 L80,30" stroke="#4f46e5" stroke-width="2" stroke-linecap="round" />
    <foreignObject x="90" y="10" width="290" height="40">
      <div xmlns="http://www.w3.org/1999/xhtml" style="font-family: 'Segoe UI', sans-serif; font-size: 14px; color: #374151;">
        Context-aware processing with dynamic token allocation
      </div>
    </foreignObject>
  </g>

  <!-- List Item 2 -->
  <g transform="translate(0, 60)">
    <circle cx="30" cy="30" r="20" fill="url(#numberGradient)" filter="url(#glow)" />
    <text x="30" y="35" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="white" text-anchor="middle">2</text>
    <path d="M60,30 L80,30" stroke="#4f46e5" stroke-width="2" stroke-linecap="round" />
    <foreignObject x="90" y="10" width="290" height="40">
      <div xmlns="http://www.w3.org/1999/xhtml" style="font-family: 'Segoe UI', sans-serif; font-size: 14px; color: #374151;">
        Multi-dimensional attention mechanisms for enhanced focus
      </div>
    </foreignObject>
  </g>

  <!-- List Item 3 -->
  <g transform="translate(0, 120)">
    <circle cx="30" cy="30" r="20" fill="url(#numberGradient)" filter="url(#glow)" />
    <text x="30" y="35" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="white" text-anchor="middle">3</text>
    <path d="M60,30 L80,30" stroke="#4f46e5" stroke-width="2" stroke-linecap="round" />
    <foreignObject x="90" y="10" width="290" height="40">
      <div xmlns="http://www.w3.org/1999/xhtml" style="font-family: 'Segoe UI', sans-serif; font-size: 14px; color: #374151;">
        Adaptive learning rate based on context complexity
      </div>
    </foreignObject>
  </g>

  <animateTransform attributeName="transform" attributeType="XML" type="translate" from="0 -20" to="0 0" dur="0.5s" fill="freeze" />
</svg>
"""
List_2_SVG='''
<svg width="500" height="350" viewBox="0 0 500 350" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="timelineGradient" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#7c3aed" />
      <stop offset="100%" stop-color="#4f46e5" />
    </linearGradient>
  </defs>
  
  <!-- Vertical Timeline -->
  <path d="M100,20 L100,320" stroke="#e5e7eb" stroke-width="2" stroke-dasharray="5,3" />
  
  <!-- Timeline Items -->
  <g class="timeline-item">
    <circle cx="100" cy="60" r="8" fill="url(#timelineGradient)" />
    <rect x="120" y="40" width="350" height="40" rx="8" fill="#f9fafb" stroke="#e5e7eb" stroke-width="1" />
    <foreignObject x="130" y="45" width="330" height="30">
      <div xmlns="http://www.w3.org/1999/xhtml" style="font-family: 'Segoe UI', sans-serif; font-size: 14px; color: #111827; font-weight: 500;">
        Phase 1: Context Initialization and Token Mapping
      </div>
    </foreignObject>
  </g>
  
  <g class="timeline-item">
    <circle cx="100" cy="140" r="8" fill="url(#timelineGradient)" />
    <rect x="120" y="120" width="350" height="40" rx="8" fill="#f9fafb" stroke="#e5e7eb" stroke-width="1" />
    <foreignObject x="130" y="125" width="330" height="30">
      <div xmlns="http://www.w3.org/1999/xhtml" style="font-family: 'Segoe UI', sans-serif; font-size: 14px; color: #111827; font-weight: 500;">
        Phase 2: Attention Weight Optimization
      </div>
    </foreignObject>
  </g>
  
  <g class="timeline-item">
    <circle cx="100" cy="220" r="8" fill="url(#timelineGradient)" />
    <rect x="120" y="200" width="350" height="40" rx="8" fill="#f9fafb" stroke="#e5e7eb" stroke-width="1" />
    <foreignObject x="130" y="205" width="330" height="30">
      <div xmlns="http://www.w3.org/1999/xhtml" style="font-family: 'Segoe UI', sans-serif; font-size: 14px; color: #111827; font-weight: 500;">
        Phase 3: Context-Aware Response Generation
      </div>
    </foreignObject>
  </g>
  
  <g class="timeline-item">
    <circle cx="100" cy="300" r="8" fill="url(#timelineGradient)" />
    <rect x="120" y="280" width="350" height="40" rx="8" fill="#f9fafb" stroke="#e5e7eb" stroke-width="1" />
    <foreignObject x="130" y="285" width="330" height="30">
      <div xmlns="http://www.w3.org/1999/xhtml" style="font-family: 'Segoe UI', sans-serif; font-size: 14px; color: #111827; font-weight: 500;">
        Phase 4: Feedback Integration Loop
      </div>
    </foreignObject>
  </g>
</svg>
'''
List_3_SVG='''
<svg width="600" height="200" viewBox="0 0 600 200" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="hexGradient" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#3b82f6" />
      <stop offset="100%" stop-color="#6366f1" />
    </linearGradient>
    
    <filter id="hexShadow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur in="SourceAlpha" stdDeviation="3" result="blur" />
      <feOffset in="blur" dx="2" dy="2" result="offsetBlur" />
      <feComposite in="SourceGraphic" in2="offsetBlur" operator="over" />
    </filter>
    
    <path id="hexagon" d="M30,0 L70,0 L100,50 L70,100 L30,100 L0,50 Z" />
  </defs>
  
  <!-- Connecting Arrows -->
  <path d="M110,50 L140,50" stroke="#d1d5db" stroke-width="2" stroke-linecap="round" marker-end="url(#arrowhead)" />
  <path d="M250,50 L280,50" stroke="#d1d5db" stroke-width="2" stroke-linecap="round" marker-end="url(#arrowhead)" />
  <path d="M390,50 L420,50" stroke="#d1d5db" stroke-width="2" stroke-linecap="round" marker-end="url(#arrowhead)" />
  
  <!-- Hexagon Items -->
  <g transform="translate(30, 0)">
    <use href="#hexagon" fill="url(#hexGradient)" filter="url(#hexShadow)" />
    <text x="50" y="55" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="600" fill="white" text-anchor="middle">CONTEXT</text>
    <text x="50" y="70" font-family="'Segoe UI', sans-serif" font-size="10" fill="white" text-anchor="middle">Analysis</text>
  </g>
  
  <g transform="translate(170, 0)">
    <use href="#hexagon" fill="url(#hexGradient)" filter="url(#hexShadow)" />
    <text x="50" y="55" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="600" fill="white" text-anchor="middle">TOKEN</text>
    <text x="50" y="70" font-family="'Segoe UI', sans-serif" font-size="10" fill="white" text-anchor="middle">Mapping</text>
  </g>
  
  <g transform="translate(310, 0)">
    <use href="#hexagon" fill="url(#hexGradient)" filter="url(#hexShadow)" />
    <text x="50" y="55" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="600" fill="white" text-anchor="middle">ATTENTION</text>
    <text x="50" y="70" font-family="'Segoe UI', sans-serif" font-size="10" fill="white" text-anchor="middle">Weights</text>
  </g>
  
  <g transform="translate(450, 0)">
    <use href="#hexagon" fill="url(#hexGradient)" filter="url(#hexShadow)" />
    <text x="50" y="55" font-family="'Segoe UI', sans-serif" font-size="12" font-weight="600" fill="white" text-anchor="middle">RESPONSE</text>
    <text x="50" y="70" font-family="'Segoe UI', sans-serif" font-size="10" fill="white" text-anchor="middle">Generation</text>
  </g>
  
  <defs>
    <marker id="arrowhead" markerWidth="10" markerHeight="7" refX="9" refY="3.5" orient="auto">
      <polygon points="0 0, 10 3.5, 0 7" fill="#d1d5db" />
    </marker>
  </defs>
</svg>
'''
List_4_SVG='''
<svg width="600" height="300" viewBox="0 0 600 300" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <filter id="softElevation" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="4" dy="4" stdDeviation="3" flood-color="rgba(0,0,0,0.15)" />
      <feDropShadow dx="-4" dy="-4" stdDeviation="3" flood-color="rgba(255,255,255,0.5)" />
    </filter>
    
    <linearGradient id="isometricGrad1" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#2563eb" />
      <stop offset="100%" stop-color="#7c3aed" />
    </linearGradient>
    
    <linearGradient id="isometricGrad2" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#7c3aed" />
      <stop offset="100%" stop-color="#db2777" />
    </linearGradient>
    
    <path id="isocubeTop" d="M100,50 L150,25 L200,50 L150,75 Z" />
    <path id="isocubeFront" d="M100,50 L100,100 L150,125 L150,75 Z" />
    <path id="isocubeSide" d="M150,75 L200,50 L200,100 L150,125 Z" />
  </defs>
  
  <!-- Isometric Steps -->
  <g transform="translate(50, 50)">
    <!-- Step 1 -->
    <g transform="translate(0, 0)">
      <use href="#isocubeTop" fill="url(#isometricGrad1)" opacity="0.9" filter="url(#softElevation)" />
      <use href="#isocubeFront" fill="url(#isometricGrad1)" opacity="0.7" />
      <use href="#isocubeSide" fill="url(#isometricGrad1)" opacity="0.5" />
      <text x="150" y="65" font-family="'Inter', sans-serif" font-size="10" font-weight="600" fill="white" text-anchor="middle">INPUT</text>
    </g>
    
    <!-- Connector -->
    <path d="M200,75 L250,75" stroke="#94a3b8" stroke-width="2" stroke-dasharray="5,3" />
    <polygon points="250,75 245,72 245,78" fill="#94a3b8" />
    
    <!-- Step 2 -->
    <g transform="translate(150, 0)">
      <use href="#isocubeTop" fill="url(#isometricGrad1)" opacity="0.9" filter="url(#softElevation)" />
      <use href="#isocubeFront" fill="url(#isometricGrad1)" opacity="0.7" />
      <use href="#isocubeSide" fill="url(#isometricGrad1)" opacity="0.5" />
      <text x="150" y="65" font-family="'Inter', sans-serif" font-size="10" font-weight="600" fill="white" text-anchor="middle">PROCESS</text>
    </g>
    
    <!-- Step 3 (Elevated) -->
    <g transform="translate(300, -30)">
      <use href="#isocubeTop" fill="url(#isometricGrad2)" opacity="0.9" filter="url(#softElevation)" />
      <use href="#isocubeFront" fill="url(#isometricGrad2)" opacity="0.7" />
      <use href="#isocubeSide" fill="url(#isometricGrad2)" opacity="0.5" />
      <text x="150" y="65" font-family="'Inter', sans-serif" font-size="10" font-weight="600" fill="white" text-anchor="middle">OUTPUT</text>
      
      <!-- Floating effect -->
      <animateTransform attributeName="transform" type="translate" values="300,-30; 300,-25; 300,-30" dur="4s" repeatCount="indefinite" />
    </g>
  </g>
</svg>
'''
List_5_SVG='''
<svg width="600" height="400" viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="nodeGradient" cx="50%" cy="50%" r="50%" fx="30%" fy="30%">
      <stop offset="0%" stop-color="#8b5cf6" />
      <stop offset="100%" stop-color="#4f46e5" />
    </radialGradient>
    
    <filter id="nodeGlow" x="-30%" y="-30%" width="160%" height="160%">
      <feGaussianBlur in="SourceAlpha" stdDeviation="3" result="blur" />
      <feComposite in="SourceGraphic" in2="blur" operator="over" />
    </filter>
    
    <marker id="connectionArrow" markerWidth="10" markerHeight="7" refX="10" refY="3.5" orient="auto">
      <polygon points="0 0, 10 3.5, 0 7" fill="#6366f1" />
    </marker>
  </defs>
  
  <!-- Neural Connections -->
  <path d="M150,100 L250,150" stroke="#6366f1" stroke-width="1.5" stroke-opacity="0.6" marker-end="url(#connectionArrow)" />
  <path d="M150,100 L250,200" stroke="#6366f1" stroke-width="1.5" stroke-opacity="0.6" marker-end="url(#connectionArrow)" />
  <path d="M150,200 L250,150" stroke="#6366f1" stroke-width="1.5" stroke-opacity="0.6" marker-end="url(#connectionArrow)" />
  <path d="M150,200 L250,200" stroke="#6366f1" stroke-width="1.5" stroke-opacity="0.6" marker-end="url(#connectionArrow)" />
  <path d="M250,150 L350,125" stroke="#6366f1" stroke-width="1.5" stroke-opacity="0.6" marker-end="url(#connectionArrow)" />
  <path d="M250,150 L350,175" stroke="#6366f1" stroke-width="1.5" stroke-opacity="0.6" marker-end="url(#connectionArrow)" />
  <path d="M250,200 L350,175" stroke="#6366f1" stroke-width="1.5" stroke-opacity="0.6" marker-end="url(#connectionArrow)" />
  <path d="M250,200 L350,225" stroke="#6366f1" stroke-width="1.5" stroke-opacity="0.6" marker-end="url(#connectionArrow)" />
  
  <!-- Input Layer -->
  <g class="input-layer">
    <circle cx="150" cy="100" r="20" fill="url(#nodeGradient)" filter="url(#nodeGlow)" />
    <text x="150" y="105" font-family="'Inter', sans-serif" font-size="10" font-weight="600" fill="white" text-anchor="middle">X1</text>
    
    <circle cx="150" cy="200" r="20" fill="url(#nodeGradient)" filter="url(#nodeGlow)" />
    <text x="150" y="205" font-family="'Inter', sans-serif" font-size="10" font-weight="600" fill="white" text-anchor="middle">X2</text>
    
    <text x="150" y="250" font-family="'Inter', sans-serif" font-size="12" font-weight="700" fill="#4f46e5" text-anchor="middle">Input</text>
  </g>
  
  <!-- Hidden Layer -->
  <g class="hidden-layer">
    <circle cx="250" cy="150" r="20" fill="url(#nodeGradient)" filter="url(#nodeGlow)" />
    <text x="250" y="155" font-family="'Inter', sans-serif" font-size="10" font-weight="600" fill="white" text-anchor="middle">H1</text>
    
    <circle cx="250" cy="200" r="20" fill="url(#nodeGradient)" filter="url(#nodeGlow)" />
    <text x="250" y="205" font-family="'Inter', sans-serif" font-size="10" font-weight="600" fill="white" text-anchor="middle">H2</text>
    
    <text x="250" y="250" font-family="'Inter', sans-serif" font-size="12" font-weight="700" fill="#4f46e5" text-anchor="middle">Hidden</text>
  </g>
  
  <!-- Output Layer -->
  <g class="output-layer">
    <circle cx="350" cy="125" r="20" fill="url(#nodeGradient)" filter="url(#nodeGlow)" />
    <text x="350" y="130" font-family="'Inter', sans-serif" font-size="10" font-weight="600" fill="white" text-anchor="middle">Y1</text>
    
    <circle cx="350" cy="175" r="20" fill="url(#nodeGradient)" filter="url(#nodeGlow)" />
    <text x="350" y="180" font-family="'Inter', sans-serif" font-size="10" font-weight="600" fill="white" text-anchor="middle">Y2</text>
    
    <circle cx="350" cy="225" r="20" fill="url(#nodeGradient)" filter="url(#nodeGlow)" />
    <text x="350" y="230" font-family="'Inter', sans-serif" font-size="10" font-weight="600" fill="white" text-anchor="middle">Y3</text>
    
    <text x="350" y="270" font-family="'Inter', sans-serif" font-size="12" font-weight="700" fill="#4f46e5" text-anchor="middle">Output</text>
  </g>
  
  <!-- Animated data flow -->
  <circle cx="145" cy="100" r="3" fill="#a78bfa">
    <animateMotion path="M0,0 L105,50" dur="3s" repeatCount="indefinite" />
  </circle>
  <circle cx="145" cy="200" r="3" fill="#a78bfa">
    <animateMotion path="M0,0 L105,0" dur="3s" repeatCount="indefinite" begin="1s" />
  </circle>
</svg>
'''
List_6_SVG='''
<svg width="600" height="400" viewBox="0 0 600 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="dashboardGradient1" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#3b82f6" />
      <stop offset="100%" stop-color="#6366f1" />
    </linearGradient>
    
    <linearGradient id="dashboardGradient2" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#10b981" />
      <stop offset="100%" stop-color="#3b82f6" />
    </linearGradient>
    
    <linearGradient id="dashboardGradient3" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#f59e0b" />
      <stop offset="100%" stop-color="#ef4444" />
    </linearGradient>
    
    <filter id="dashboardShadow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur in="SourceAlpha" stdDeviation="3" result="blur" />
      <feOffset in="blur" dx="2" dy="2" result="offsetBlur" />
      <feComposite in="SourceGraphic" in2="offsetBlur" operator="over" />
    </filter>
    
    <pattern id="gridPattern" width="20" height="20" patternUnits="userSpaceOnUse">
      <path d="M 20 0 L 0 0 0 20" fill="none" stroke="#e5e7eb" stroke-width="0.5" />
    </pattern>
  </defs>
  
  <!-- Dashboard Background -->
  <rect x="0" y="0" width="600" height="400" fill="#f8fafc" />
  <rect x="20" y="20" width="560" height="360" fill="url(#gridPattern)" rx="8" />
  
  <!-- Bar Chart -->
  <g transform="translate(50, 50)">
    <!-- Bars -->
    <rect x="0" y="100" width="40" height="150" fill="url(#dashboardGradient1)" rx="2">
      <animate attributeName="height" from="0" to="150" dur="1s" fill="freeze" />
      <animate attributeName="y" from="250" to="100" dur="1s" fill="freeze" />
    </rect>
    <rect x="80" y="50" width="40" height="200" fill="url(#dashboardGradient2)" rx="2">
      <animate attributeName="height" from="0" to="200" dur="1s" fill="freeze" begin="0.2s" />
      <animate attributeName="y" from="250" to="50" dur="1s" fill="freeze" begin="0.2s" />
    </rect>
    <rect x="160" y="150" width="40" height="100" fill="url(#dashboardGradient3)" rx="2">
      <animate attributeName="height" from="0" to="100" dur="1s" fill="freeze" begin="0.4s" />
      <animate attributeName="y" from="250" to="150" dur="1s" fill="freeze" begin="0.4s" />
    </rect>
    <rect x="240" y="80" width="40" height="170" fill="url(#dashboardGradient1)" rx="2">
      <animate attributeName="height" from="0" to="170" dur="1s" fill="freeze" begin="0.6s" />
      <animate attributeName="y" from="250" to="80" dur="1s" fill="freeze" begin="0.6s" />
    </rect>
    
    <!-- Axis -->
    <path d="M0,250 L300,250" stroke="#64748b" stroke-width="1.5" />
    <path d="M0,250 L0,20" stroke="#64748b" stroke-width="1.5" />
    
    <!-- Labels -->
    <text x="20" y="270" font-family="'Inter', sans-serif" font-size="10" fill="#64748b" text-anchor="middle">Jan</text>
    <text x="100" y="270" font-family="'Inter', sans-serif" font-size="10" fill="#64748b" text-anchor="middle">Feb</text>
    <text x="180" y="270" font-family="'Inter', sans-serif" font-size="10" fill="#64748b" text-anchor="middle">Mar</text>
    <text x="260" y="270" font-family="'Inter', sans-serif" font-size="10" fill="#64748b" text-anchor="middle">Apr</text>
    
    <!-- Title -->
    <text x="150" y="20" font-family="'Inter', sans-serif" font-size="14" font-weight="600" fill="#1e293b" text-anchor="middle">Quarterly Performance</text>
  </g>
  
  <!-- Pie Chart -->
  <g transform="translate(350, 50)">
    <!-- Pie Slices -->
    <path d="M100,100 L100,0 A100,100 0 0,1 180,40 Z" fill="url(#dashboardGradient1)" />
    <path d="M100,100 L180,40 A100,100 0 0,1 100,200 Z" fill="url(#dashboardGradient2)" />
    <path d="M100,100 L100,200 A100,100 0 0,1 20,160 Z" fill="url(#dashboardGradient3)" />
    <path d="M100,100 L20,160 A100,100 0 0,1 100,0 Z" fill="#e2e8f0" />
    
    <!-- Center Circle -->
    <circle cx="100" cy="100" r="40" fill="#f8fafc" />
    <text x="100" y="105" font-family="'Inter', sans-serif" font-size="12" font-weight="600" fill="#1e293b" text-anchor="middle">75%</text>
    
    <!-- Legend -->
    <rect x="180" y="30" width="15" height="15" rx="2" fill="url(#dashboardGradient1)" />
    <text x="200" y="40" font-family="'Inter', sans-serif" font-size="10" fill="#1e293b">Product A</text>
    
    <rect x="180" y="60" width="15" height="15" rx="2" fill="url(#dashboardGradient2)" />
    <text x="200" y="70" font-family="'Inter', sans-serif" font-size="10" fill="#1e293b">Product B</text>
    
    <rect x="180" y="90" width="15" height="15" rx="2" fill="url(#dashboardGradient3)" />
    <text x="200" y="100" font-family="'Inter', sans-serif" font-size="10" fill="#1e293b">Product C</text>
    
    <!-- Title -->
    <text x="100" y="20" font-family="'Inter', sans-serif" font-size="14" font-weight="600" fill="#1e293b" text-anchor="middle">Market Share</text>
  </g>
  
  <!-- Interactive Elements -->
  <style type="text/css"><![CDATA[
    rect:hover {
      opacity: 0.8;
      cursor: pointer;
    }
    path:hover {
      opacity: 0.8;
      cursor: pointer;
    }
  ]]></style>
</svg>
'''
List_7_SVG='''
<svg width="400" height="400" viewBox="0 0 400 400" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <radialGradient id="radialGradient1" cx="50%" cy="50%" r="50%" fx="30%" fy="30%">
      <stop offset="0%" stop-color="#3b82f6" />
      <stop offset="100%" stop-color="#6366f1" />
    </radialGradient>
    
    <radialGradient id="radialGradient2" cx="50%" cy="50%" r="50%" fx="30%" fy="30%">
      <stop offset="0%" stop-color="#10b981" />
      <stop offset="100%" stop-color="#3b82f6" />
    </radialGradient>
    
    <radialGradient id="radialGradient3" cx="50%" cy="50%" r="50%" fx="30%" fy="30%">
      <stop offset="0%" stop-color="#f59e0b" />
      <stop offset="100%" stop-color="#ef4444" />
    </radialGradient>
    
    <filter id="segmentGlow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur in="SourceAlpha" stdDeviation="2" result="blur" />
      <feComposite in="SourceGraphic" in2="blur" operator="over" />
    </filter>
    
    <path id="segment" d="M200,200 L250,150 A70,70 0 0,1 280,200 Z" />
  </defs>
  
  <!-- Center Circle -->
  <circle cx="200" cy="200" r="50" fill="#1e293b" />
  <text x="200" y="205" font-family="'Inter', sans-serif" font-size="16" font-weight="700" fill="white" text-anchor="middle">MENU</text>
  
  <!-- Radial Segments -->
  <g transform="rotate(0, 200, 200)">
    <use href="#segment" fill="url(#radialGradient1)" filter="url(#segmentGlow)" />
    <text x="240" y="170" font-family="'Inter', sans-serif" font-size="12" font-weight="600" fill="white">Analyze</text>
  </g>
  
  <g transform="rotate(120, 200, 200)">
    <use href="#segment" fill="url(#radialGradient2)" filter="url(#segmentGlow)" />
    <text x="220" y="260" font-family="'Inter', sans-serif" font-size="12" font-weight="600" fill="white">Process</text>
  </g>
  
  <g transform="rotate(240, 200, 200)">
    <use href="#segment" fill="url(#radialGradient3)" filter="url(#segmentGlow)" />
    <text x="150" y="190" font-family="'Inter', sans-serif" font-size="12" font-weight="600" fill="white">Visualize</text>
  </g>
  
  <!-- Interactive Hover Effects -->
  <style type="text/css"><![CDATA[
    use:hover {
      opacity: 0.8;
      cursor: pointer;
    }
    use {
      transition: opacity 0.3s ease;
    }
  ]]></style>
</svg>
'''
Timeline_1_SVG='''
<svg id="milestone-marker" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 80 80" width="80" height="80">
  <defs>
    <linearGradient id="holographic" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#3b82f6" />
      <stop offset="50%" stop-color="#8b5cf6" />
      <stop offset="100%" stop-color="#ec4899" />
    </linearGradient>
    <filter id="marker-glow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur in="SourceAlpha" stdDeviation="4" result="blur"/>
      <feComposite in="SourceGraphic" in2="blur" operator="over"/>
    </filter>
  </defs>
  
  <!-- Holographic ring effect -->
  <circle cx="40" cy="40" r="30" fill="none" stroke="url(#holographic)" stroke-width="3" stroke-dasharray="5,3" opacity="0.7">
    <animateTransform attributeName="transform" type="rotate" from="0 40 40" to="360 40 40" dur="8s" repeatCount="indefinite"/>
  </circle>
  
  <!-- Main marker -->
  <path d="M40 10 L50 40 L40 70 L30 40 Z" fill="url(#holographic)" filter="url(#marker-glow)" stroke="#fff" stroke-width="1.5"/>
  
  <!-- Inner glow -->
  <circle cx="40" cy="40" r="12" fill="#fff" opacity="0.3"/>
  <circle cx="40" cy="40" r="8" fill="#fff"/>
</svg>

'''
Timeline_2_SVG='''
<svg id="milestone-cluster" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 200" width="200" height="200">
  <defs>
    <radialGradient id="clusterGradient" cx="50%" cy="50%" r="50%" fx="50%" fy="50%">
      <stop offset="0%" stop-color="#8b5cf6" stop-opacity="0.8"/>
      <stop offset="100%" stop-color="#3b82f6" stop-opacity="0.2"/>
    </radialGradient>
    <filter id="cluster-filter" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur in="SourceAlpha" stdDeviation="3" result="blur"/>
      <feColorMatrix in="blur" type="matrix" values="1 0 0 0 0  0 1 0 0 0  0 0 1 0 0  0 0 0 0.5 0" result="matrixOut"/>
      <feComposite in="SourceGraphic" in2="matrixOut" operator="over"/>
    </filter>
  </defs>
  
  <!-- Central node -->
  <circle cx="100" cy="100" r="30" fill="url(#clusterGradient)" filter="url(#cluster-filter)" stroke="#fff" stroke-width="2">
    <animate attributeName="r" values="30;35;30" dur="5s" repeatCount="indefinite"/>
  </circle>
  
  <!-- Satellite nodes -->
  <g class="satellites">
    <circle cx="60" cy="60" r="12" fill="#ec4899" opacity="0.8">
      <animate attributeName="cx" values="60;65;60" dur="4s" repeatCount="indefinite"/>
      <animate attributeName="cy" values="60;55;60" dur="4s" repeatCount="indefinite"/>
    </circle>
    <circle cx="140" cy="60" r="12" fill="#3b82f6" opacity="0.8">
      <animate attributeName="cx" values="140;135;140" dur="5s" repeatCount="indefinite" begin="0.5s"/>
      <animate attributeName="cy" values="60;65;60" dur="5s" repeatCount="indefinite" begin="0.5s"/>
    </circle>
    <circle cx="60" cy="140" r="12" fill="#8b5cf6" opacity="0.8">
      <animate attributeName="cx" values="60;55;60" dur="6s" repeatCount="indefinite" begin="1s"/>
      <animate attributeName="cy" values="140;135;140" dur="6s" repeatCount="indefinite" begin="1s"/>
    </circle>
    <circle cx="140" cy="140" r="12" fill="#10b981" opacity="0.8">
      <animate attributeName="cx" values="140;145;140" dur="7s" repeatCount="indefinite" begin="1.5s"/>
      <animate attributeName="cy" values="140;145;140" dur="7s" repeatCount="indefinite" begin="1.5s"/>
    </circle>
  </g>
  
  <!-- Connection lines -->
  <line x1="100" y1="100" x2="60" y2="60" stroke="#e5e7eb" stroke-width="1.5" stroke-dasharray="3,2"/>
  <line x1="100" y1="100" x2="140" y2="60" stroke="#e5e7eb" stroke-width="1.5" stroke-dasharray="3,2"/>
  <line x1="100" y1="100" x2="60" y2="140" stroke="#e5e7eb" stroke-width="1.5" stroke-dasharray="3,2"/>
  <line x1="100" y1="100" x2="140" y2="140" stroke="#e5e7eb" stroke-width="1.5" stroke-dasharray="3,2"/>
</svg>

'''

Statistical_1_SVG='''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <defs>
    <linearGradient id="grad1" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#6a11cb"/>
      <stop offset="100%" stop-color="#2575fc"/>
    </linearGradient>
    <linearGradient id="grad2" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#f83600"/>
      <stop offset="100%" stop-color="#f9d423"/>
    </linearGradient>
    <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="2" dy="2" stdDeviation="2" flood-opacity="0.2"/>
    </filter>
  </defs>
  <circle cx="50" cy="50" r="40" fill="none" stroke="#f0f0f0" stroke-width="8"/>
  <path d="M50,10 A40,40 0 0,1 82,70 L50,50 Z" fill="url(#grad1)" filter="url(#shadow)"/>
  <path d="M50,10 A40,40 0 0,0 10,50 L50,50 Z" fill="url(#grad2)" opacity="0.9"/>
  <circle cx="50" cy="50" r="25" fill="white"/>
  <text x="50" y="50" text-anchor="middle" font-family="Arial" font-size="12" fill="#333">65%</text>
</svg>
'''
Statistical_2_SVG='''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <defs>
    <linearGradient id="slice1" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#43e97b"/>
      <stop offset="100%" stop-color="#38f9d7"/>
    </linearGradient>
    <linearGradient id="slice2" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#ff758c"/>
      <stop offset="100%" stop-color="#ff7eb3"/>
    </linearGradient>
    <filter id="sliceShadow" x="-10%" y="-10%" width="120%" height="120%">
      <feDropShadow dx="2" dy="2" stdDeviation="3" flood-opacity="0.2"/>
    </filter>
  </defs>
  <!-- 3D Base -->
  <ellipse cx="50" cy="55" rx="35" ry="15" fill="#f0f0f0" opacity="0.3"/>
  <!-- Front Slices -->
  <path d="M50,50 L50,20 A30,30 0 0,1 80,50 Z" fill="url(#slice1)" filter="url(#sliceShadow)"/>
  <path d="M50,50 L80,50 A30,30 0 0,1 50,80 Z" fill="url(#slice2)" filter="url(#sliceShadow)"/>
  <!-- Interactive Center -->
  <circle cx="50" cy="50" r="15" fill="white" cursor="pointer"/>
  <text x="50" y="50" text-anchor="middle" font-family="Arial" font-size="8" fill="#333">View</text>
</svg>
'''
Statistical_3_SVG='''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 100 100">
  <defs>
    <linearGradient id="progressGrad" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#a18cd1"/>
      <stop offset="100%" stop-color="#fbc2eb"/>
    </linearGradient>
    <filter id="progressGlow">
      <feGaussianBlur stdDeviation="3" result="blur"/>
      <feComposite in="SourceGraphic" in2="blur" operator="over"/>
    </filter>
  </defs>
  <style>
    .progress-ring {
      transform-origin: 50% 50%;
      transform: rotate(-90deg);
      animation: progress 2s ease-out forwards;
    }
    @keyframes progress { from { stroke-dashoffset: 188; } to { stroke-dashoffset: 47; } }
  </style>
  <circle cx="50" cy="50" r="40" fill="none" stroke="#f0f0f0" stroke-width="6"/>
  <circle cx="50" cy="50" r="40" fill="none" stroke="url(#progressGrad)" stroke-width="6" stroke-linecap="round" stroke-dasharray="188" stroke-dashoffset="47" class="progress-ring" filter="url(#progressGlow)"/>
  <text x="50" y="50" text-anchor="middle" font-family="Arial" font-size="14" fill="#333">75%</text>
</svg>
'''
Comparison_1_SVG='''
<svg width="800" height="600" viewBox="0 0 800 600" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="barGradientA" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#667eea" />
      <stop offset="100%" stop-color="#764ba2" />
    </linearGradient>
    <linearGradient id="barGradientB" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#ff9966" />
      <stop offset="100%" stop-color="#ff5e62" />
    </linearGradient>
    <filter id="barShadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="2" dy="2" stdDeviation="3" flood-color="#000" flood-opacity="0.1" />
    </filter>
  </defs>

  <!-- Background -->
  <rect width="100%" height="100%" fill="#fbfcff" />

  <!-- Grid -->
  <g stroke="#dfe3f0" stroke-width="1" stroke-dasharray="3,3" opacity="0.6">
    <!-- Vertical -->
    <line x1="100" y1="100" x2="100" y2="500" />
    <line x1="200" y1="100" x2="200" y2="500" />
    <line x1="300" y1="100" x2="300" y2="500" />
    <line x1="400" y1="100" x2="400" y2="500" />
    <line x1="500" y1="100" x2="500" y2="500" />
    <line x1="600" y1="100" x2="600" y2="500" />
    <line x1="700" y1="100" x2="700" y2="500" />
    <!-- Horizontal -->
    <line x1="100" y1="100" x2="700" y2="100" />
    <line x1="100" y1="200" x2="700" y2="200" />
    <line x1="100" y1="300" x2="700" y2="300" />
    <line x1="100" y1="400" x2="700" y2="400" />
    <line x1="100" y1="500" x2="700" y2="500" />
  </g>

  <!-- Bar Group A -->
  <g class="bar-group-a">
    <!-- Bar 1 -->
    <path d="M150,300 L170,280 L170,180 L150,200 Z" fill="url(#barGradientA)" fill-opacity="0.6" />
    <path d="M170,280 L170,180 L250,180 L250,280 Z" fill="url(#barGradientA)" fill-opacity="0.4" />
    <rect x="150" y="200" width="100" height="100" rx="6" fill="url(#barGradientA)" filter="url(#barShadow)" />
    <text x="200" y="185" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="13" font-weight="500" fill="#222">Q1: 45%</text>

    <!-- Bar 2 -->
    <path d="M350,300 L370,280 L370,120 L350,140 Z" fill="url(#barGradientA)" fill-opacity="0.6" />
    <path d="M370,280 L370,120 L450,120 L450,280 Z" fill="url(#barGradientA)" fill-opacity="0.4" />
    <rect x="350" y="140" width="100" height="160" rx="6" fill="url(#barGradientA)" filter="url(#barShadow)" />
    <text x="400" y="125" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="13" font-weight="500" fill="#222">Q2: 72%</text>
  </g>

  <!-- Bar Group B -->
  <g class="bar-group-b">
    <!-- Bar 1 -->
    <path d="M250,300 L270,280 L270,220 L250,240 Z" fill="url(#barGradientB)" fill-opacity="0.6" />
    <path d="M270,280 L270,220 L350,220 L350,280 Z" fill="url(#barGradientB)" fill-opacity="0.4" />
    <rect x="250" y="240" width="100" height="60" rx="6" fill="url(#barGradientB)" filter="url(#barShadow)" />
    <text x="300" y="225" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="13" font-weight="500" fill="#222">Q1: 28%</text>

    <!-- Bar 2 -->
    <path d="M450,300 L470,280 L470,160 L450,180 Z" fill="url(#barGradientB)" fill-opacity="0.6" />
    <path d="M470,280 L470,160 L550,160 L550,280 Z" fill="url(#barGradientB)" fill-opacity="0.4" />
    <rect x="450" y="180" width="100" height="120" rx="6" fill="url(#barGradientB)" filter="url(#barShadow)" />
    <text x="500" y="165" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="13" font-weight="500" fill="#222">Q2: 54%</text>
  </g>

  <!-- Trend Lines -->
  <path d="M200,200 L400,130 L600,170" fill="none" stroke="#667eea" stroke-width="2.5" stroke-dasharray="6,4">
    <animate attributeName="stroke-dashoffset" from="100" to="0" dur="3s" repeatCount="indefinite" />
  </path>
  <path d="M300,240 L500,180 L650,220" fill="none" stroke="#ff9966" stroke-width="2.5" stroke-dasharray="6,4">
    <animate attributeName="stroke-dashoffset" from="100" to="0" dur="3s" repeatCount="indefinite" />
  </path>

  <!-- Labels -->
  <text x="400" y="560" text-anchor="middle" font-family="Segoe UI, sans-serif" font-size="16" font-weight="600" fill="#111">Quarterly Performance Comparison</text>
  <text x="60" y="300" text-anchor="middle" transform="rotate(-90,60,300)" font-family="Segoe UI, sans-serif" font-size="14" font-weight="500" fill="#555">Performance (%)</text>

  <!-- Legend -->
  <g font-family="Segoe UI, sans-serif" font-size="13" fill="#333">
    <rect x="650" y="50" width="18" height="18" rx="4" fill="url(#barGradientA)" />
    <text x="675" y="64">Enterprise</text>
    <rect x="650" y="80" width="18" height="18" rx="4" fill="url(#barGradientB)" />
    <text x="675" y="94">Standard</text>
  </g>
</svg>
'''
Comparison_2_SVG='''
<svg width="800" height="600" viewBox="0 0 800 600" xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink">
  <defs>
    <style type="text/css">
      <![CDATA[
        .feature-cell:hover { filter: brightness(1.1); }
        .score-cell:hover { transform: scale(1.05); }
      ]]>
    </style>
    <linearGradient id="matrixHeader" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#2c3e50" />
      <stop offset="100%" stop-color="#4ca1af" />
    </linearGradient>
    <pattern id="diagonalHatch" patternUnits="userSpaceOnUse" width="10" height="10">
      <path d="M-1,1 l2,-2 M0,10 l10,-10 M9,11 l2,-2" stroke="#e74c3c" stroke-width="1" />
    </pattern>
  </defs>

  <!-- Matrix Grid -->
  <rect x="50" y="50" width="700" height="500" rx="10" fill="#fff" stroke="#e0e3f0" stroke-width="2" />
  
  <!-- Column Headers -->
  <rect x="50" y="50" width="700" height="60" fill="url(#matrixHeader)" rx="10" />
  <text x="400" y="90" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="24" font-weight="600" fill="#fff">Feature Comparison Matrix</text>
  
  <!-- Row Headers -->
  <g class="feature-cells">
    <rect x="50" y="110" width="200" height="50" rx="5" fill="#f1f5f9" class="feature-cell" />
    <text x="150" y="142" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="500" fill="#333">Security Features</text>
    
    <rect x="50" y="160" width="200" height="50" rx="5" fill="#f1f5f9" class="feature-cell" />
    <text x="150" y="192" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="500" fill="#333">Performance</text>
    
    <rect x="50" y="210" width="200" height="50" rx="5" fill="#f1f5f9" class="feature-cell" />
    <text x="150" y="242" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="500" fill="#333">Scalability</text>
    
    <rect x="50" y="260" width="200" height="50" rx="5" fill="#f1f5f9" class="feature-cell" />
    <text x="150" y="292" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="500" fill="#333">Ease of Use</text>
    
    <rect x="50" y="310" width="200" height="50" rx="5" fill="#f1f5f9" class="feature-cell" />
    <text x="150" y="342" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="14" font-weight="500" fill="#333">Integration</text>
  </g>
  
  <!-- Product A Scores -->
  <g class="score-cells-a">
    <rect x="250" y="110" width="100" height="50" rx="5" fill="#3498db" class="score-cell" />
    <text x="300" y="142" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="#fff">9.2</text>
    
    <rect x="250" y="160" width="100" height="50" rx="5" fill="#3498db" class="score-cell" />
    <text x="300" y="192" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="#fff">8.7</text>
    
    <rect x="250" y="210" width="100" height="50" rx="5" fill="#3498db" class="score-cell" />
    <text x="300" y="242" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="#fff">9.5</text>
    
    <rect x="250" y="260" width="100" height="50" rx="5" fill="#3498db" class="score-cell" />
    <text x="300" y="292" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="#fff">7.8</text>
    
    <rect x="250" y="310" width="100" height="50" rx="5" fill="#3498db" class="score-cell" />
    <text x="300" y="342" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="#fff">8.3</text>
  </g>
  
  <!-- Product B Scores -->
  <g class="score-cells-b">
    <rect x="350" y="110" width="100" height="50" rx="5" fill="#e74c3c" class="score-cell" />
    <text x="400" y="142" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="#fff">7.5</text>
    
    <rect x="350" y="160" width="100" height="50" rx="5" fill="#e74c3c" class="score-cell" />
    <text x="400" y="192" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="#fff">9.1</text>
    
    <rect x="350" y="210" width="100" height="50" rx="5" fill="#e74c3c" class="score-cell" />
    <text x="400" y="242" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="#fff">7.2</text>
    
    <rect x="350" y="260" width="100" height="50" rx="5" fill="#e74c3c" class="score-cell" />
    <text x="400" y="292" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="#fff">9.4</text>
    
    <rect x="350" y="310" width="100" height="50" rx="5" fill="#e74c3c" class="score-cell" />
    <text x="400" y="342" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="#fff">6.9</text>
  </g>
  
  <!-- Product C Scores (Mixed) -->
  <g class="score-cells-c">
    <rect x="450" y="110" width="100" height="50" rx="5" fill="url(#diagonalHatch)" class="score-cell" />
    <rect x="450" y="110" width="100" height="50" rx="5" fill="#3498db" fill-opacity="0.5" />
    <text x="500" y="142" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="#fff">8.8</text>
    
    <rect x="450" y="160" width="100" height="50" rx="5" fill="url(#diagonalHatch)" class="score-cell" />
    <rect x="450" y="160" width="100" height="50" rx="5" fill="#3498db" fill-opacity="0.5" />
    <text x="500" y="192" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="#fff">8.9</text>
    
    <rect x="450" y="210" width="100" height="50" rx="5" fill="#e74c3c" class="score-cell" />
    <text x="500" y="242" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="#fff">7.6</text>
    
    <rect x="450" y="260" width="100" height="50" rx="5" fill="#e74c3c" class="score-cell" />
    <text x="500" y="292" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="#fff">8.1</text>
    
    <rect x="450" y="310" width="100" height="50" rx="5" fill="url(#diagonalHatch)" class="score-cell" />
    <rect x="450" y="310" width="100" height="50" rx="5" fill="#e74c3c" fill-opacity="0.5" />
    <text x="500" y="342" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="#fff">7.5</text>
  </g>
  
  <!-- Column Headers -->
  <rect x="250" y="50" width="100" height="60" fill="#2980b9" rx="5" />
  <text x="300" y="90" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="#fff">Product A</text>
  
  <rect x="350" y="50" width="100" height="60" fill="#c0392b" rx="5" />
  <text x="400" y="90" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="#fff">Product B</text>
  
  <rect x="450" y="50" width="100" height="60" fill="#8e44ad" rx="5" />
  <text x="500" y="90" text-anchor="middle" font-family="'Segoe UI', sans-serif" font-size="16" font-weight="600" fill="#fff">Hybrid</text>
  
  <!-- Interactive Legend -->
  <foreignObject x="550" y="400" width="180" height="150">
    <div xmlns="http://www.w3.org/1999/xhtml" style="font-family:'Segoe UI', sans-serif; font-size:14px; color:#555;">
      <div style="display:flex; align-items:center; margin-bottom:10px;">
        <div style="width:20px; height:20px; background:#3498db; border-radius:4px; margin-right:10px;"></div>
        <div>Superior in this area</div>
      </div>
      <div style="display:flex; align-items:center; margin-bottom:10px;">
        <div style="width:20px; height:20px; background:#e74c3c; border-radius:4px; margin-right:10px;"></div>
        <div>Needs improvement</div>
      </div>
      <div style="display:flex; align-items:center; margin-bottom:10px;">
        <div style="width:20px; height:20px; background:url(#diagonalHatch); border-radius:4px; margin-right:10px;"></div>
        <div>Mixed performance</div>
      </div>
      <button style="margin-top:15px; padding:8px 15px; background:#4ca1af; color:white; border:none; border-radius:5px; cursor:pointer;">
        Export Data
      </button>
    </div>
  </foreignObject>
</svg>
'''
Process_1_SVG='''
<svg width="600" height="600" viewBox="0 0 600 600" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <!-- Soft gradient styles -->
    <linearGradient id="gradient1" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#4a6cf7" />
      <stop offset="100%" stop-color="#375cfb" />
    </linearGradient>
    <linearGradient id="gradient2" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#6a11cb" />
      <stop offset="100%" stop-color="#4a90e2" />
    </linearGradient>
    <linearGradient id="gradient3" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#43e97b" />
      <stop offset="100%" stop-color="#38f9d7" />
    </linearGradient>
    <linearGradient id="gradient4" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#f7971e" />
      <stop offset="100%" stop-color="#ffd200" />
    </linearGradient>

    <!-- Soft shadow filter -->
    <filter id="softShadow" x="-10%" y="-10%" width="120%" height="120%">
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#000" flood-opacity="0.1" />
    </filter>
  </defs>

  <!-- Outer circle background -->
  <circle cx="300" cy="300" r="250" fill="#fdfdfd" stroke="#e0e0e0" stroke-width="2" />

  <!-- Dotted circular flow -->
  <path d="M300,50 A250,250 0 0,1 550,300" fill="none" stroke="#ccc" stroke-width="2" stroke-dasharray="6,8" />
  <path d="M550,300 A250,250 0 0,1 300,550" fill="none" stroke="#ccc" stroke-width="2" stroke-dasharray="6,8" />
  <path d="M300,550 A250,250 0 0,1 50,300" fill="none" stroke="#ccc" stroke-width="2" stroke-dasharray="6,8" />
  <path d="M50,300 A250,250 0 0,1 300,50" fill="none" stroke="#ccc" stroke-width="2" stroke-dasharray="6,8" />

  <!-- Steps with modern design -->
  <g filter="url(#softShadow)" font-family="Segoe UI, sans-serif" font-size="18" font-weight="600" fill="white">
    <!-- Step 1 -->
    <rect x="200" y="25" width="200" height="70" rx="20" fill="url(#gradient1)" />
    <text x="300" y="70" text-anchor="middle">1. Research</text>

    <!-- Step 2 -->
    <rect x="465" y="190" width="200" height="70" rx="20" transform="rotate(90,515,225)" fill="url(#gradient2)" />
    <text x="515" y="230" text-anchor="middle" transform="rotate(90,515,230)">2. Analysis</text>

    <!-- Step 3 -->
    <rect x="200" y="505" width="200" height="70" rx="20" fill="url(#gradient3)" />
    <text x="300" y="550" text-anchor="middle">3. Development</text>

    <!-- Step 4 -->
    <rect x="-35" y="190" width="200" height="70" rx="20" transform="rotate(-90,65,225)" fill="url(#gradient4)" />
    <text x="65" y="230" text-anchor="middle" transform="rotate(-90,65,230)">4. Testing</text>
  </g>

  <!-- Center node -->
  <circle cx="300" cy="300" r="80" fill="white" stroke="#adb5bd" stroke-width="2" />
  <text x="300" y="308" font-family="Segoe UI, sans-serif" font-size="22" font-weight="600" fill="#343a40" text-anchor="middle">Process</text>

  <!-- Directional arrows -->
  <polygon points="300,120 290,140 310,140" fill="#6c757d" />
  <polygon points="480,300 460,290 460,310" fill="#6c757d" />
  <polygon points="300,480 290,460 310,460" fill="#6c757d" />
  <polygon points="120,300 140,290 140,310" fill="#6c757d" />
</svg>
'''
Process_2_SVG='''
<svg width="1000" height="320" viewBox="0 0 1000 320" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <!-- Gradient Colors -->
    <linearGradient id="lineGradient" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#6a11cb" />
      <stop offset="100%" stop-color="#2575fc" />
    </linearGradient>

    <linearGradient id="cardGradient1" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#6a11cb" />
      <stop offset="100%" stop-color="#8e54e9" />
    </linearGradient>

    <linearGradient id="cardGradient2" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#2575fc" />
      <stop offset="100%" stop-color="#6dd5ed" />
    </linearGradient>

    <linearGradient id="cardGradient3" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#43e97b" />
      <stop offset="100%" stop-color="#38f9d7" />
    </linearGradient>

    <linearGradient id="cardGradient4" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#f7971e" />
      <stop offset="100%" stop-color="#ffd200" />
    </linearGradient>

    <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feDropShadow dx="0" dy="4" stdDeviation="6" flood-color="#000" flood-opacity="0.15"/>
    </filter>
  </defs>

  <!-- Background -->
  <rect width="100%" height="100%" fill="#fdfefe" />

  <!-- Process Path -->
  <path d="M150,160 C300,100 700,100 850,160" stroke="url(#lineGradient)" stroke-width="10" fill="none" stroke-linecap="round"/>

  <!-- Step Cards -->
  <g font-family="'Segoe UI', sans-serif" font-weight="600" fill="white" text-anchor="middle">
    <!-- Step 1 -->
    <g filter="url(#shadow)">
      <rect x="80" y="50" width="160" height="80" rx="20" fill="url(#cardGradient1)"/>
      <text x="160" y="100" font-size="16">Discovery</text>
    </g>
    <circle cx="160" cy="160" r="12" fill="url(#cardGradient1)">
      <animate attributeName="r" values="12;16;12" dur="2s" repeatCount="indefinite"/>
    </circle>

    <!-- Step 2 -->
    <g filter="url(#shadow)">
      <rect x="280" y="50" width="160" height="80" rx="20" fill="url(#cardGradient2)"/>
      <text x="360" y="100" font-size="16">Planning</text>
    </g>
    <circle cx="360" cy="160" r="12" fill="url(#cardGradient2)">
      <animate attributeName="r" values="12;16;12" dur="2s" begin="0.2s" repeatCount="indefinite"/>
    </circle>

    <!-- Step 3 -->
    <g filter="url(#shadow)">
      <rect x="480" y="50" width="160" height="80" rx="20" fill="url(#cardGradient3)"/>
      <text x="560" y="100" font-size="16">Execution</text>
    </g>
    <circle cx="560" cy="160" r="12" fill="url(#cardGradient3)">
      <animate attributeName="r" values="12;16;12" dur="2s" begin="0.4s" repeatCount="indefinite"/>
    </circle>

    <!-- Step 4 -->
    <g filter="url(#shadow)">
      <rect x="680" y="50" width="160" height="80" rx="20" fill="url(#cardGradient4)"/>
      <text x="760" y="100" font-size="16">Delivery</text>
    </g>
    <circle cx="760" cy="160" r="12" fill="url(#cardGradient4)">
      <animate attributeName="r" values="12;16;12" dur="2s" begin="0.6s" repeatCount="indefinite"/>
    </circle>
  </g>

  <!-- Step Numbers -->
  <g font-family="'Segoe UI', sans-serif" font-size="16" fill="#fff" font-weight="bold">
    <circle cx="160" cy="230" r="18" fill="#2d3436"/>
    <text x="160" y="236" text-anchor="middle">1</text>

    <circle cx="360" cy="230" r="18" fill="#2d3436"/>
    <text x="360" y="236" text-anchor="middle">2</text>

    <circle cx="560" cy="230" r="18" fill="#2d3436"/>
    <text x="560" y="236" text-anchor="middle">3</text>

    <circle cx="760" cy="230" r="18" fill="#2d3436"/>
    <text x="760" y="236" text-anchor="middle">4</text>
  </g>
</svg>
'''