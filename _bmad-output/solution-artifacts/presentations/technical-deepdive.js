const pptxgen = require("pptxgenjs");
const React = require("react");
const ReactDOMServer = require("react-dom/server");
const sharp = require("sharp");
const {
  FaShieldAlt, FaProjectDiagram, FaCogs, FaDatabase, FaCloud,
  FaLock, FaChartBar, FaExchangeAlt, FaBolt, FaServer,
  FaClipboardCheck, FaRobot, FaBrain, FaNetworkWired, FaCheckCircle,
  FaExclamationTriangle, FaUserShield, FaLayerGroup, FaStream,
  FaQuestionCircle, FaRocket, FaArrowRight, FaEye, FaHandPaper
} = require("react-icons/fa");

// === THEME: Ocean Gradient (Banking Trust) ===
const C = {
  deepBlue:   "065A82",
  teal:       "1C7293",
  midnight:   "21295C",
  white:      "FFFFFF",
  offWhite:   "F0F4F8",
  lightBlue:  "D6EAF8",
  accent:     "00B4D8",
  accentDark: "0077B6",
  text:       "1B2A4A",
  textLight:  "4A6FA5",
  muted:      "7B8FA8",
  cardBg:     "FFFFFF",
  tableBorder:"B0C4DE",
  tableHead:  "0B3D6B",
  tableAlt:   "EBF2FA",
  darkOverlay:"0A1929",
  success:    "0D9488",
  warning:    "F59E0B",
  danger:     "EF4444",
};

const FONT = { header: "Georgia", body: "Calibri", mono: "Consolas" };

// Icon rendering
function renderIconSvg(IconComponent, color, size = 256) {
  return ReactDOMServer.renderToStaticMarkup(
    React.createElement(IconComponent, { color, size: String(size) })
  );
}
async function iconToBase64Png(IconComponent, color, size = 256) {
  const svg = renderIconSvg(IconComponent, color, size);
  const pngBuffer = await sharp(Buffer.from(svg)).png().toBuffer();
  return "image/png;base64," + pngBuffer.toString("base64");
}

// Helper: fresh shadow factory
const makeShadow = () => ({ type: "outer", blur: 6, offset: 2, angle: 135, color: "000000", opacity: 0.12 });

// Helper: add a card with left accent
function addCard(slide, x, y, w, h, accentColor) {
  slide.addShape(slide._slideLayout ? "rect" : "rect", {
    x, y, w, h,
    fill: { color: C.cardBg },
    shadow: makeShadow(),
  });
  // Use pres shapes
}

async function main() {
  const pres = new pptxgen();
  pres.layout = "LAYOUT_16x9";
  pres.author = "Hieutran";
  pres.title = "Technical Deep-Dive: AI Agentic Platform for Banking";

  // Pre-render icons
  const icons = {};
  const iconMap = {
    shield: [FaShieldAlt, C.accent],
    diagram: [FaProjectDiagram, C.accent],
    cogs: [FaCogs, C.accent],
    database: [FaDatabase, C.accent],
    cloud: [FaCloud, C.accent],
    lock: [FaLock, C.accent],
    chart: [FaChartBar, C.accent],
    exchange: [FaExchangeAlt, C.accent],
    bolt: [FaBolt, C.accent],
    server: [FaServer, C.accent],
    clipboard: [FaClipboardCheck, C.accent],
    robot: [FaRobot, C.white],
    brain: [FaBrain, C.white],
    network: [FaNetworkWired, C.accent],
    check: [FaCheckCircle, C.success],
    warning: [FaExclamationTriangle, C.warning],
    userShield: [FaUserShield, C.accent],
    layers: [FaLayerGroup, C.accent],
    stream: [FaStream, C.accent],
    question: [FaQuestionCircle, C.accent],
    rocket: [FaRocket, C.white],
    arrow: [FaArrowRight, C.accent],
    eye: [FaEye, C.accent],
    hand: [FaHandPaper, C.accent],
    shieldWhite: [FaShieldAlt, C.white],
    diagramWhite: [FaProjectDiagram, C.white],
    lockWhite: [FaLock, C.white],
    chartWhite: [FaChartBar, C.white],
    exchangeWhite: [FaExchangeAlt, C.white],
    networkWhite: [FaNetworkWired, C.white],
  };
  for (const [key, [comp, color]] of Object.entries(iconMap)) {
    icons[key] = await iconToBase64Png(comp, `#${color}`);
  }

  // =====================================================
  // SLIDE 1: Title Slide
  // =====================================================
  let slide = pres.addSlide();
  slide.background = { color: C.midnight };

  // Subtle geometric accent — large translucent circle
  slide.addShape(pres.shapes.OVAL, {
    x: 6.5, y: -1.5, w: 5, h: 5,
    fill: { color: C.deepBlue, transparency: 60 },
  });
  slide.addShape(pres.shapes.OVAL, {
    x: 7.5, y: 2.5, w: 4, h: 4,
    fill: { color: C.teal, transparency: 70 },
  });

  slide.addImage({ data: icons.brain, x: 0.8, y: 1.0, w: 0.7, h: 0.7 });

  slide.addText("Technical Deep-Dive", {
    x: 0.8, y: 1.8, w: 7, h: 0.9,
    fontSize: 40, fontFace: FONT.header, color: C.white, bold: true, margin: 0,
  });
  slide.addText("AI Agentic Platform for Banking", {
    x: 0.8, y: 2.7, w: 7, h: 0.6,
    fontSize: 22, fontFace: FONT.header, color: C.accent, margin: 0,
  });

  // Thin separator
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 0.8, y: 3.5, w: 3, h: 0.04,
    fill: { color: C.accent },
  });

  slide.addText("Architecture, Integration, NFRs & Technology Rationale", {
    x: 0.8, y: 3.75, w: 7, h: 0.4,
    fontSize: 14, fontFace: FONT.body, color: C.muted, margin: 0,
  });

  slide.addText([
    { text: "Technical Leadership & Implementation Team", options: { breakLine: true } },
    { text: "February 2026", options: {} },
  ], {
    x: 0.8, y: 4.5, w: 5, h: 0.7,
    fontSize: 12, fontFace: FONT.body, color: C.textLight, margin: 0,
  });

  // =====================================================
  // SLIDE 2: Agenda
  // =====================================================
  slide = pres.addSlide();
  slide.background = { color: C.offWhite };

  slide.addText("Agenda", {
    x: 0.8, y: 0.4, w: 8, h: 0.7,
    fontSize: 32, fontFace: FONT.header, color: C.midnight, bold: true, margin: 0,
  });
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 0.8, y: 1.1, w: 1.5, h: 0.04,
    fill: { color: C.accent },
  });

  const agendaItems = [
    { icon: icons.diagram, title: "Technical Context", desc: "Architecture drivers, constraints & design philosophy", time: "30 min" },
    { icon: icons.layers, title: "Architecture Walkthrough", desc: "C4 views — context, container, component", time: "" },
    { icon: icons.exchange, title: "Integration Architecture", desc: "8 integration points, patterns, event schemas", time: "20 min" },
    { icon: icons.shield, title: "NFR Strategy & Evidence", desc: "Performance, security, reliability, scalability", time: "20 min" },
    { icon: icons.cogs, title: "Technology Rationale", desc: "Selection decisions, risk assessment", time: "20 min" },
    { icon: icons.question, title: "Open Questions", desc: "Implementation priorities & key patterns", time: "" },
  ];

  agendaItems.forEach((item, i) => {
    const rowY = 1.5 + i * 0.62;
    // Card background
    slide.addShape(pres.shapes.RECTANGLE, {
      x: 0.8, y: rowY, w: 8.4, h: 0.52,
      fill: { color: i % 2 === 0 ? C.cardBg : C.offWhite },
      shadow: i % 2 === 0 ? makeShadow() : undefined,
    });
    // Number circle
    slide.addShape(pres.shapes.OVAL, {
      x: 1.0, y: rowY + 0.06, w: 0.4, h: 0.4,
      fill: { color: C.deepBlue },
    });
    slide.addText(String(i + 1), {
      x: 1.0, y: rowY + 0.06, w: 0.4, h: 0.4,
      fontSize: 14, fontFace: FONT.body, color: C.white, align: "center", valign: "middle", bold: true, margin: 0,
    });
    // Icon
    slide.addImage({ data: item.icon, x: 1.6, y: rowY + 0.08, w: 0.36, h: 0.36 });
    // Title + desc
    slide.addText(item.title, {
      x: 2.15, y: rowY + 0.02, w: 4.5, h: 0.28,
      fontSize: 14, fontFace: FONT.body, color: C.midnight, bold: true, margin: 0,
    });
    slide.addText(item.desc, {
      x: 2.15, y: rowY + 0.27, w: 4.5, h: 0.22,
      fontSize: 10, fontFace: FONT.body, color: C.muted, margin: 0,
    });
    // Time
    if (item.time) {
      slide.addText(item.time, {
        x: 7.8, y: rowY + 0.06, w: 1.2, h: 0.4,
        fontSize: 11, fontFace: FONT.body, color: C.textLight, align: "right", valign: "middle", margin: 0,
      });
    }
  });

  slide.addText("~90 minutes total", {
    x: 0.8, y: 5.1, w: 8.4, h: 0.3,
    fontSize: 11, fontFace: FONT.body, color: C.muted, align: "right", margin: 0,
  });

  // =====================================================
  // SLIDE 3: Architecture Drivers
  // =====================================================
  slide = pres.addSlide();
  slide.background = { color: C.offWhite };

  slide.addText("Architecture Drivers", {
    x: 0.8, y: 0.4, w: 8, h: 0.7,
    fontSize: 32, fontFace: FONT.header, color: C.midnight, bold: true, margin: 0,
  });
  slide.addText("6 primary drivers — 3 regulatory, 3 technical", {
    x: 0.8, y: 1.0, w: 8, h: 0.35,
    fontSize: 13, fontFace: FONT.body, color: C.muted, margin: 0,
  });

  const drivers = [
    { icon: icons.hand, title: "HITL Mandatory", desc: "Consequential decisions require human approval (GDPR Art. 22)", tag: "Regulatory" },
    { icon: icons.clipboard, title: "Immutable Audit Trail", desc: "All AI decisions logged — SOX, AML/BSA compliance", tag: "Regulatory" },
    { icon: icons.lock, title: "PII Protection", desc: "PII never reaches external LLM APIs — tokenization required", tag: "Regulatory" },
    { icon: icons.bolt, title: "P95 < 3s Latency", desc: "End-to-end response with per-component performance budget", tag: "Technical" },
    { icon: icons.server, title: "99.99% Availability", desc: "Multi-AZ deployment, graceful degradation to human agents", tag: "Technical" },
    { icon: icons.chart, title: "5,000 Concurrent Sessions", desc: "Horizontal scaling target for Year 2 growth", tag: "Technical" },
  ];

  // 2x3 grid
  drivers.forEach((d, i) => {
    const col = i % 2;
    const row = Math.floor(i / 2);
    const cx = 0.8 + col * 4.5;
    const cy = 1.55 + row * 1.3;

    slide.addShape(pres.shapes.RECTANGLE, {
      x: cx, y: cy, w: 4.1, h: 1.15,
      fill: { color: C.cardBg },
      shadow: makeShadow(),
    });
    // Left accent bar
    slide.addShape(pres.shapes.RECTANGLE, {
      x: cx, y: cy, w: 0.06, h: 1.15,
      fill: { color: d.tag === "Regulatory" ? C.accentDark : C.success },
    });
    // Icon
    slide.addImage({ data: d.icon, x: cx + 0.25, y: cy + 0.15, w: 0.4, h: 0.4 });
    // Tag
    slide.addShape(pres.shapes.RECTANGLE, {
      x: cx + 2.65, y: cy + 0.12, w: 1.1, h: 0.22,
      fill: { color: d.tag === "Regulatory" ? C.accentDark : C.success },
    });
    slide.addText(d.tag, {
      x: cx + 2.65, y: cy + 0.12, w: 1.1, h: 0.22,
      fontSize: 8, fontFace: FONT.body, color: C.white, align: "center", valign: "middle", bold: true, margin: 0,
    });
    // Title
    slide.addText(d.title, {
      x: cx + 0.8, y: cy + 0.15, w: 1.7, h: 0.3,
      fontSize: 12, fontFace: FONT.body, color: C.midnight, bold: true, margin: 0,
    });
    // Desc
    slide.addText(d.desc, {
      x: cx + 0.8, y: cy + 0.5, w: 3.1, h: 0.55,
      fontSize: 10, fontFace: FONT.body, color: C.muted, margin: 0,
    });
  });

  // =====================================================
  // SLIDE 4: Design Philosophy
  // =====================================================
  slide = pres.addSlide();
  slide.background = { color: C.midnight };

  slide.addText("Design Philosophy", {
    x: 0.8, y: 0.4, w: 8, h: 0.7,
    fontSize: 32, fontFace: FONT.header, color: C.white, bold: true, margin: 0,
  });
  slide.addText("Microservices + Event-Driven + Multi-Agent Orchestration", {
    x: 0.8, y: 1.0, w: 8, h: 0.35,
    fontSize: 14, fontFace: FONT.body, color: C.accent, margin: 0,
  });

  const principles = [
    { icon: icons.shieldWhite, title: "Compliance by Design", desc: "Regulatory controls are architectural components" },
    { icon: icons.brain, title: "Knowledge-Grounded AI", desc: "Every response grounded in retrieved documents" },
    { icon: icons.rocket, title: "Graceful Degradation", desc: "AI failure → seamless human handoff" },
    { icon: icons.lockWhite, title: "Data Sovereignty", desc: "PII tokenized before external API calls" },
    { icon: icons.diagramWhite, title: "Observable by Default", desc: "Every decision traceable end-to-end" },
    { icon: icons.networkWhite, title: "Separation of Concerns", desc: "Banking logic / platform logic / infrastructure" },
  ];

  // 3x2 grid
  principles.forEach((p, i) => {
    const col = i % 3;
    const row = Math.floor(i / 3);
    const cx = 0.6 + col * 3.1;
    const cy = 1.7 + row * 1.8;

    // Card with dark theme
    slide.addShape(pres.shapes.RECTANGLE, {
      x: cx, y: cy, w: 2.8, h: 1.5,
      fill: { color: C.deepBlue, transparency: 40 },
      line: { color: C.teal, width: 1 },
    });
    // Icon in circle
    slide.addShape(pres.shapes.OVAL, {
      x: cx + 0.2, y: cy + 0.2, w: 0.5, h: 0.5,
      fill: { color: C.teal, transparency: 30 },
    });
    slide.addImage({ data: p.icon, x: cx + 0.27, y: cy + 0.27, w: 0.36, h: 0.36 });
    // Number
    slide.addText(String(i + 1), {
      x: cx + 2.2, y: cy + 0.15, w: 0.4, h: 0.3,
      fontSize: 20, fontFace: FONT.header, color: C.teal, bold: true, align: "right", margin: 0,
    });
    // Title
    slide.addText(p.title, {
      x: cx + 0.2, y: cy + 0.8, w: 2.4, h: 0.3,
      fontSize: 13, fontFace: FONT.body, color: C.white, bold: true, margin: 0,
    });
    // Desc
    slide.addText(p.desc, {
      x: cx + 0.2, y: cy + 1.1, w: 2.4, h: 0.35,
      fontSize: 10, fontFace: FONT.body, color: C.lightBlue, margin: 0,
    });
  });

  // =====================================================
  // SLIDE 5: C4 Context View
  // =====================================================
  slide = pres.addSlide();
  slide.background = { color: C.offWhite };

  slide.addText("System Context (C4 Level 1)", {
    x: 0.8, y: 0.4, w: 8, h: 0.7,
    fontSize: 32, fontFace: FONT.header, color: C.midnight, bold: true, margin: 0,
  });

  // Central platform box
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 3.2, y: 1.8, w: 3.6, h: 1.4,
    fill: { color: C.deepBlue },
    shadow: makeShadow(),
  });
  slide.addImage({ data: icons.robot, x: 4.75, y: 1.9, w: 0.4, h: 0.4 });
  slide.addText("AI Agentic Platform", {
    x: 3.4, y: 2.35, w: 3.2, h: 0.35,
    fontSize: 14, fontFace: FONT.body, color: C.white, bold: true, align: "center", valign: "middle", margin: 0,
  });
  slide.addText("Multi-agent orchestration\nRAG, HITL, Audit Trail", {
    x: 3.4, y: 2.7, w: 3.2, h: 0.4,
    fontSize: 9, fontFace: FONT.body, color: C.lightBlue, align: "center", margin: 0,
  });

  // Users (top)
  const users = [
    { label: "Customer", x: 0.5 },
    { label: "Bank Staff", x: 2.6 },
    { label: "HITL Reviewer", x: 4.7 },
    { label: "Platform Admin", x: 6.8 },
  ];
  users.forEach(u => {
    slide.addShape(pres.shapes.OVAL, {
      x: u.x + 0.4, y: 1.05, w: 0.45, h: 0.45,
      fill: { color: C.teal },
    });
    slide.addText(u.label, {
      x: u.x, y: 1.5, w: 1.5, h: 0.25,
      fontSize: 9, fontFace: FONT.body, color: C.text, align: "center", margin: 0,
    });
  });

  // External systems (bottom) — 2 rows of 4
  const extSystems = [
    { label: "Core Banking\n(CBS)", x: 0.3, y: 3.6 },
    { label: "CRM\nSystem", x: 2.2, y: 3.6 },
    { label: "Loan\nOrigination", x: 4.1, y: 3.6 },
    { label: "Tx\nMonitoring", x: 6.0, y: 3.6 },
    { label: "Document\nMgmt", x: 0.3, y: 4.55 },
    { label: "AWS\nBedrock", x: 2.2, y: 4.55 },
    { label: "Identity\nProvider", x: 4.1, y: 4.55 },
    { label: "Enterprise\nMonitoring", x: 6.0, y: 4.55 },
  ];
  extSystems.forEach(s => {
    slide.addShape(pres.shapes.RECTANGLE, {
      x: s.x, y: s.y, w: 1.6, h: 0.75,
      fill: { color: C.cardBg },
      line: { color: C.tableBorder, width: 1 },
    });
    slide.addText(s.label, {
      x: s.x, y: s.y, w: 1.6, h: 0.75,
      fontSize: 9, fontFace: FONT.body, color: C.text, align: "center", valign: "middle", margin: 0,
    });
  });

  // Legend
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 8.2, y: 3.6, w: 1.5, h: 1.7,
    fill: { color: C.cardBg },
    shadow: makeShadow(),
  });
  slide.addText("Legend", {
    x: 8.2, y: 3.65, w: 1.5, h: 0.3,
    fontSize: 10, fontFace: FONT.body, color: C.midnight, bold: true, align: "center", margin: 0,
  });
  // Person
  slide.addShape(pres.shapes.OVAL, {
    x: 8.4, y: 4.05, w: 0.25, h: 0.25,
    fill: { color: C.teal },
  });
  slide.addText("Person", {
    x: 8.75, y: 4.05, w: 0.85, h: 0.25,
    fontSize: 8, fontFace: FONT.body, color: C.text, margin: 0,
  });
  // Platform
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 8.4, y: 4.4, w: 0.25, h: 0.2,
    fill: { color: C.deepBlue },
  });
  slide.addText("Platform", {
    x: 8.75, y: 4.4, w: 0.85, h: 0.2,
    fontSize: 8, fontFace: FONT.body, color: C.text, margin: 0,
  });
  // External
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 8.4, y: 4.7, w: 0.25, h: 0.2,
    fill: { color: C.cardBg },
    line: { color: C.tableBorder, width: 1 },
  });
  slide.addText("External", {
    x: 8.75, y: 4.7, w: 0.85, h: 0.2,
    fontSize: 8, fontFace: FONT.body, color: C.text, margin: 0,
  });

  // =====================================================
  // SLIDE 6: Container View — 14 Containers
  // =====================================================
  slide = pres.addSlide();
  slide.background = { color: C.offWhite };

  slide.addText("Container View (C4 Level 2)", {
    x: 0.8, y: 0.3, w: 8, h: 0.6,
    fontSize: 28, fontFace: FONT.header, color: C.midnight, bold: true, margin: 0,
  });
  slide.addText("14 containers across 4 tiers", {
    x: 0.8, y: 0.85, w: 8, h: 0.3,
    fontSize: 12, fontFace: FONT.body, color: C.muted, margin: 0,
  });

  const containers = [
    // Row 1: Entry
    [
      { name: "API Gateway", tech: "Kong / ALB", w: 2.2 },
      { name: "Admin Console", tech: "React SPA", w: 2.2 },
    ],
    // Row 2: Core services
    [
      { name: "Agent\nOrchestrator", tech: "LangGraph", w: 1.7 },
      { name: "RAG\nService", tech: "FastAPI", w: 1.5 },
      { name: "LLM\nGateway", tech: "FastAPI", w: 1.5 },
      { name: "HITL\nService", tech: "FastAPI", w: 1.5 },
      { name: "Audit\nTrail", tech: "FastAPI", w: 1.5 },
    ],
    // Row 3: Support
    [
      { name: "KB Manager", tech: "FastAPI", w: 1.5 },
      { name: "Agent\nRegistry", tech: "FastAPI", w: 1.5 },
      { name: "Integration\nLayer", tech: "FastAPI", w: 1.7 },
      { name: "Monitoring", tech: "LangFuse", w: 1.5 },
    ],
    // Row 4: Data
    [
      { name: "Event Bus", tech: "Amazon MSK", w: 2.0 },
      { name: "Vector DB", tech: "Qdrant Cloud", w: 2.0 },
      { name: "State Store", tech: "Redis + RDS", w: 2.2 },
    ],
  ];

  const tierLabels = ["Entry", "Core Services", "Supporting Services", "Data & Infrastructure"];
  const tierColors = [C.teal, C.deepBlue, C.accentDark, C.midnight];

  containers.forEach((row, ri) => {
    const baseY = 1.25 + ri * 1.05;
    // Tier label (horizontal, above containers)
    slide.addShape(pres.shapes.RECTANGLE, {
      x: 0.5, y: baseY - 0.01, w: 0.06, h: 0.87,
      fill: { color: tierColors[ri] },
    });
    slide.addText(tierLabels[ri], {
      x: 0.65, y: baseY - 0.02, w: 1.5, h: 0.2,
      fontSize: 8, fontFace: FONT.body, color: tierColors[ri], bold: true, margin: 0,
    });

    const totalW = row.reduce((s, c) => s + c.w + 0.15, -0.15);
    let startX = 0.8 + (8.4 - totalW) / 2;
    row.forEach(c => {
      slide.addShape(pres.shapes.RECTANGLE, {
        x: startX, y: baseY, w: c.w, h: 0.85,
        fill: { color: C.cardBg },
        line: { color: tierColors[ri], width: 1.5 },
      });
      slide.addText(c.name, {
        x: startX, y: baseY + 0.08, w: c.w, h: 0.45,
        fontSize: 10, fontFace: FONT.body, color: C.midnight, align: "center", valign: "middle", bold: true, margin: 0,
      });
      slide.addText(c.tech, {
        x: startX, y: baseY + 0.55, w: c.w, h: 0.25,
        fontSize: 8, fontFace: FONT.mono, color: C.teal, align: "center", margin: 0,
      });
      startX += c.w + 0.15;
    });
  });

  // =====================================================
  // SLIDE 7: Key Components Deep-Dive
  // =====================================================
  slide = pres.addSlide();
  slide.background = { color: C.offWhite };

  slide.addText("Key Components", {
    x: 0.8, y: 0.3, w: 8, h: 0.6,
    fontSize: 28, fontFace: FONT.header, color: C.midnight, bold: true, margin: 0,
  });

  // Agent Orchestrator box
  const compSections = [
    {
      title: "Agent Orchestrator", subtitle: "9 Components", color: C.deepBlue, x: 0.5, w: 3.0,
      items: ["Supervisor Agent", "Agent Runtime", "State Manager", "Workflow Engine", "Agent Comm Bus", "Prompt Manager", "Confidence Scorer", "Fallback Handler", "Metrics Emitter"],
    },
    {
      title: "LLM Gateway", subtitle: "6 Components", color: C.teal, x: 3.7, w: 2.8,
      items: ["PII Tokenizer", "PII De-tokenizer", "Model Router", "Cost Tracker", "Response Cache", "Rate Limiter"],
    },
    {
      title: "RAG Service", subtitle: "5 Components", color: C.accentDark, x: 6.7, w: 2.8,
      items: ["Query Processor", "Retrieval Engine", "Relevance Scorer", "Context Assembler", "Evaluation Engine"],
    },
  ];

  compSections.forEach(s => {
    // Header
    slide.addShape(pres.shapes.RECTANGLE, {
      x: s.x, y: 1.05, w: s.w, h: 0.5,
      fill: { color: s.color },
    });
    slide.addText(s.title, {
      x: s.x + 0.15, y: 1.05, w: s.w - 0.3, h: 0.3,
      fontSize: 12, fontFace: FONT.body, color: C.white, bold: true, margin: 0,
    });
    slide.addText(s.subtitle, {
      x: s.x + 0.15, y: 1.3, w: s.w - 0.3, h: 0.2,
      fontSize: 9, fontFace: FONT.body, color: C.lightBlue, margin: 0,
    });
    // Body
    slide.addShape(pres.shapes.RECTANGLE, {
      x: s.x, y: 1.55, w: s.w, h: s.items.length * 0.38 + 0.15,
      fill: { color: C.cardBg },
      line: { color: s.color, width: 1 },
    });
    s.items.forEach((item, i) => {
      const iy = 1.65 + i * 0.38;
      slide.addShape(pres.shapes.RECTANGLE, {
        x: s.x + 0.15, y: iy, w: s.w - 0.3, h: 0.3,
        fill: { color: i % 2 === 0 ? C.offWhite : C.cardBg },
      });
      slide.addText(item, {
        x: s.x + 0.25, y: iy, w: s.w - 0.5, h: 0.3,
        fontSize: 9, fontFace: FONT.body, color: C.text, valign: "middle", margin: 0,
      });
    });
  });

  // =====================================================
  // SLIDE 8: Architecture Decision Records
  // =====================================================
  slide = pres.addSlide();
  slide.background = { color: C.offWhite };

  slide.addText("Architecture Decision Records", {
    x: 0.8, y: 0.4, w: 8, h: 0.7,
    fontSize: 28, fontFace: FONT.header, color: C.midnight, bold: true, margin: 0,
  });

  const adrs = [
    { id: "ADR-001", decision: "LangGraph for Agent Orchestration", rationale: "Native HITL checkpoints; stateful workflow management; Python ecosystem", rejected: "CrewAI, AutoGen, Custom" },
    { id: "ADR-002", decision: "Qdrant Cloud for Vector Database", rationale: "Best retrieval performance; GDPR deletion; managed + self-hosted fallback", rejected: "Pinecone, Weaviate, pgvector" },
    { id: "ADR-003", decision: "LangGraph Checkpoints for HITL", rationale: "Cleanest state preservation; single orchestration paradigm; custom banking UX", rejected: "Temporal, SQS polling" },
    { id: "ADR-004", decision: "Semantic/Structure-Aware Chunking", rationale: "Banking docs too structured for fixed-size; section-aware preserves regulatory clauses", rejected: "Fixed-size, Parent-child" },
  ];

  // Table header
  const tHeaderOpts = { fill: { color: C.tableHead }, color: C.white, fontSize: 10, fontFace: FONT.body, bold: true, align: "left", valign: "middle", margin: 4 };
  const tCellOpts = (alt) => ({ fill: { color: alt ? C.tableAlt : C.cardBg }, color: C.text, fontSize: 9, fontFace: FONT.body, align: "left", valign: "middle", margin: 4 });

  const tableRows = [
    [
      { text: "ADR", options: tHeaderOpts },
      { text: "Decision", options: tHeaderOpts },
      { text: "Key Rationale", options: tHeaderOpts },
      { text: "Rejected Alternatives", options: tHeaderOpts },
    ],
    ...adrs.map((a, i) => [
      { text: a.id, options: { ...tCellOpts(i % 2 === 0), bold: true, color: C.deepBlue } },
      { text: a.decision, options: { ...tCellOpts(i % 2 === 0), bold: true } },
      { text: a.rationale, options: tCellOpts(i % 2 === 0) },
      { text: a.rejected, options: { ...tCellOpts(i % 2 === 0), color: C.muted } },
    ]),
  ];

  slide.addTable(tableRows, {
    x: 0.5, y: 1.3,
    colW: [1.0, 2.2, 3.5, 2.3],
    border: { pt: 0.5, color: C.tableBorder },
    rowH: [0.4, 0.7, 0.7, 0.7, 0.7],
  });

  // =====================================================
  // SLIDE 9: Integration Landscape
  // =====================================================
  slide = pres.addSlide();
  slide.background = { color: C.offWhite };

  slide.addText("Integration Architecture", {
    x: 0.8, y: 0.4, w: 8, h: 0.7,
    fontSize: 32, fontFace: FONT.header, color: C.midnight, bold: true, margin: 0,
  });
  slide.addText("8 integration points using 5 patterns", {
    x: 0.8, y: 1.0, w: 8, h: 0.3,
    fontSize: 13, fontFace: FONT.body, color: C.muted, margin: 0,
  });

  // Integration patterns — 5 cards in a row
  const patterns = [
    { label: "REST API\n(sync)", icon: icons.exchange },
    { label: "CDC via\nKafka Connect", icon: icons.stream },
    { label: "Event-Driven\n(Kafka)", icon: icons.bolt },
    { label: "Batch\nImport", icon: icons.database },
    { label: "Webhook", icon: icons.network },
  ];

  patterns.forEach((p, i) => {
    const px = 0.5 + i * 1.9;
    slide.addShape(pres.shapes.RECTANGLE, {
      x: px, y: 1.5, w: 1.7, h: 1.15,
      fill: { color: C.cardBg },
      shadow: makeShadow(),
    });
    slide.addImage({ data: p.icon, x: px + 0.6, y: 1.6, w: 0.4, h: 0.4 });
    slide.addText(p.label, {
      x: px + 0.1, y: 2.05, w: 1.5, h: 0.5,
      fontSize: 10, fontFace: FONT.body, color: C.text, align: "center", margin: 0,
    });
  });

  // Integration points table
  const intRows = [
    [
      { text: "ID", options: tHeaderOpts },
      { text: "Source → Target", options: tHeaderOpts },
      { text: "Pattern", options: tHeaderOpts },
      { text: "Criticality", options: tHeaderOpts },
      { text: "Sensitivity", options: tHeaderOpts },
    ],
    ...([
      ["INT-01", "Platform → CBS", "CDC + REST/SOAP", "Mission-Critical", "Highly Sensitive"],
      ["INT-02", "Platform → CRM", "REST API", "High", "Sensitive (PII)"],
      ["INT-03", "Platform → LOS", "REST API", "High", "Highly Sensitive"],
      ["INT-04", "Platform → Tx Monitoring", "Batch + Webhook", "High", "Highly Sensitive"],
      ["INT-05", "Platform → DMS", "Batch + REST", "Medium", "Internal"],
      ["INT-06", "Platform → Bedrock", "REST API", "Mission-Critical", "Tokenized only"],
      ["INT-07", "Platform → IdP", "OIDC", "Mission-Critical", "Auth tokens"],
      ["INT-08", "Platform → Monitoring", "Push API", "Medium", "Operational"],
    ].map((row, i) => row.map((cell, ci) => {
      let opts = tCellOpts(i % 2 === 0);
      if (ci === 3) {
        if (cell === "Mission-Critical") opts = { ...opts, color: C.danger, bold: true };
        else if (cell === "High") opts = { ...opts, color: C.warning, bold: true };
      }
      return { text: cell, options: opts };
    }))),
  ];

  slide.addTable(intRows, {
    x: 0.3, y: 2.85,
    colW: [0.8, 2.3, 1.8, 1.7, 1.7],
    border: { pt: 0.5, color: C.tableBorder },
    rowH: [0.3, 0.28, 0.28, 0.28, 0.28, 0.28, 0.28, 0.28, 0.28],
    fontSize: 9,
  });

  // =====================================================
  // SLIDE 10: CBS Integration Pattern
  // =====================================================
  slide = pres.addSlide();
  slide.background = { color: C.offWhite };

  slide.addText("CBS Integration Pattern", {
    x: 0.8, y: 0.4, w: 8, h: 0.6,
    fontSize: 28, fontFace: FONT.header, color: C.midnight, bold: true, margin: 0,
  });
  slide.addText("Most complex integration — Anti-Corruption Layer", {
    x: 0.8, y: 0.95, w: 8, h: 0.3,
    fontSize: 12, fontFace: FONT.body, color: C.muted, margin: 0,
  });

  // Flow diagram boxes
  // Top: Agent Platform
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 3.0, y: 1.5, w: 4.0, h: 0.8,
    fill: { color: C.deepBlue },
    shadow: makeShadow(),
  });
  slide.addText("Agent Platform (REST Client)", {
    x: 3.0, y: 1.5, w: 4.0, h: 0.45,
    fontSize: 12, fontFace: FONT.body, color: C.white, bold: true, align: "center", valign: "middle", margin: 0,
  });
  slide.addText("Clean Domain Model (JSON)", {
    x: 3.0, y: 1.9, w: 4.0, h: 0.35,
    fontSize: 9, fontFace: FONT.body, color: C.lightBlue, align: "center", margin: 0,
  });

  // Arrow down
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 4.9, y: 2.3, w: 0.2, h: 0.4,
    fill: { color: C.accent },
  });

  // Middle: Anti-Corruption Layer
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 2.5, y: 2.7, w: 5.0, h: 1.0,
    fill: { color: C.accentDark },
    shadow: makeShadow(),
  });
  slide.addText("CBS Adapter (Anti-Corruption Layer)", {
    x: 2.5, y: 2.75, w: 5.0, h: 0.45,
    fontSize: 13, fontFace: FONT.body, color: C.white, bold: true, align: "center", valign: "middle", margin: 0,
  });
  slide.addText("Translates SOAP ↔ REST  •  Maps legacy COBOL-era fields", {
    x: 2.5, y: 3.2, w: 5.0, h: 0.4,
    fontSize: 10, fontFace: FONT.body, color: C.lightBlue, align: "center", margin: 0,
  });

  // Two arrows down
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 3.8, y: 3.7, w: 0.15, h: 0.4,
    fill: { color: C.accent },
  });
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 6.0, y: 3.7, w: 0.15, h: 0.4,
    fill: { color: C.accent },
  });

  // Bottom left: SOAP API
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 2.8, y: 4.1, w: 2.0, h: 0.65,
    fill: { color: C.cardBg },
    line: { color: C.tableBorder, width: 1.5 },
  });
  slide.addText("SOAP API", {
    x: 2.8, y: 4.1, w: 2.0, h: 0.35,
    fontSize: 11, fontFace: FONT.body, color: C.text, bold: true, align: "center", valign: "middle", margin: 0,
  });
  slide.addText("Sync requests", {
    x: 2.8, y: 4.4, w: 2.0, h: 0.3,
    fontSize: 9, fontFace: FONT.body, color: C.muted, align: "center", margin: 0,
  });

  // Bottom right: Kafka Connect
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 5.2, y: 4.1, w: 2.0, h: 0.65,
    fill: { color: C.cardBg },
    line: { color: C.tableBorder, width: 1.5 },
  });
  slide.addText("Kafka Connect", {
    x: 5.2, y: 4.1, w: 2.0, h: 0.35,
    fontSize: 11, fontFace: FONT.body, color: C.text, bold: true, align: "center", valign: "middle", margin: 0,
  });
  slide.addText("Debezium CDC", {
    x: 5.2, y: 4.4, w: 2.0, h: 0.3,
    fontSize: 9, fontFace: FONT.body, color: C.muted, align: "center", margin: 0,
  });

  // Bottom: CBS
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 3.2, y: 4.95, w: 3.6, h: 0.55,
    fill: { color: C.midnight },
  });
  slide.addText("Core Banking System (CBS)", {
    x: 3.2, y: 4.95, w: 3.6, h: 0.55,
    fontSize: 12, fontFace: FONT.body, color: C.white, bold: true, align: "center", valign: "middle", margin: 0,
  });

  // Arrows from SOAP/Kafka to CBS
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 3.75, y: 4.75, w: 0.15, h: 0.2,
    fill: { color: C.accent },
  });
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 6.1, y: 4.75, w: 0.15, h: 0.2,
    fill: { color: C.accent },
  });

  // Callout
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 0.4, y: 2.0, w: 2.2, h: 1.8,
    fill: { color: C.cardBg },
    shadow: makeShadow(),
  });
  slide.addText("Key Points", {
    x: 0.5, y: 2.05, w: 2.0, h: 0.3,
    fontSize: 10, fontFace: FONT.body, color: C.midnight, bold: true, margin: 0,
  });
  slide.addText([
    { text: "ACL isolates legacy complexity", options: { bullet: true, breakLine: true } },
    { text: "COBOL-era fields mapped to JSON", options: { bullet: true, breakLine: true } },
    { text: "CDC for near-real-time feeds", options: { bullet: true, breakLine: true } },
    { text: "Batch fallback if CDC infeasible", options: { bullet: true } },
  ], {
    x: 0.5, y: 2.35, w: 2.0, h: 1.4,
    fontSize: 9, fontFace: FONT.body, color: C.text, margin: 0,
  });

  // =====================================================
  // SLIDE 11: Event Schema & Kafka Topics
  // =====================================================
  slide = pres.addSlide();
  slide.background = { color: C.midnight };

  slide.addText("Event Schema Standard", {
    x: 0.8, y: 0.4, w: 8, h: 0.6,
    fontSize: 28, fontFace: FONT.header, color: C.white, bold: true, margin: 0,
  });
  slide.addText("CloudEvents envelope  •  {domain}.{entity}.{action} naming", {
    x: 0.8, y: 0.95, w: 8, h: 0.3,
    fontSize: 12, fontFace: FONT.body, color: C.accent, margin: 0,
  });

  // Code block
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 0.5, y: 1.4, w: 5.0, h: 3.6,
    fill: { color: C.darkOverlay },
    line: { color: C.teal, width: 1 },
  });
  slide.addText([
    { text: '{\n  "specversion": "1.0",\n  "type": "platform.agent\n          .decision.completed",\n  "source": "/agents/loan-processing",\n  "id": "uuid-v4",\n  "data": {\n    "agentId": "loan-processing",\n    "decisionType": "loan-eligibility",\n    "outcome": "approved",\n    "confidence": 0.92,\n    "hitlRequired": true,\n    "sourceDocuments": [...],\n    "auditEventId": "audit-uuid"\n  }\n}', options: {} },
  ], {
    x: 0.7, y: 1.5, w: 4.6, h: 3.4,
    fontSize: 9, fontFace: FONT.mono, color: C.accent, margin: 0,
  });

  // Kafka topics on right
  slide.addText("Key Kafka Topics", {
    x: 5.8, y: 1.4, w: 4, h: 0.35,
    fontSize: 14, fontFace: FONT.body, color: C.white, bold: true, margin: 0,
  });

  const topics = [
    { topic: "cbs.transactions.created", desc: "CDC transaction events" },
    { topic: "cbs.accounts.updated", desc: "CDC account changes" },
    { topic: "platform.agent.decision.completed", desc: "Agent decision events" },
    { topic: "platform.audit-events", desc: "Immutable audit stream" },
    { topic: "platform.hitl.items.created", desc: "HITL approval requests" },
    { topic: "platform.documents.indexed", desc: "KB indexing events" },
  ];

  topics.forEach((t, i) => {
    const ty = 1.95 + i * 0.55;
    slide.addShape(pres.shapes.RECTANGLE, {
      x: 5.8, y: ty, w: 3.8, h: 0.45,
      fill: { color: C.deepBlue, transparency: 40 },
      line: { color: C.teal, width: 0.5 },
    });
    slide.addText(t.topic, {
      x: 5.95, y: ty + 0.02, w: 3.6, h: 0.22,
      fontSize: 8, fontFace: FONT.mono, color: C.accent, margin: 0,
    });
    slide.addText(t.desc, {
      x: 5.95, y: ty + 0.23, w: 3.6, h: 0.18,
      fontSize: 8, fontFace: FONT.body, color: C.muted, margin: 0,
    });
  });

  // =====================================================
  // SLIDE 12: Loan Processing Sequence (Simplified)
  // =====================================================
  slide = pres.addSlide();
  slide.background = { color: C.offWhite };

  slide.addText("Loan Processing with HITL", {
    x: 0.8, y: 0.3, w: 8, h: 0.6,
    fontSize: 28, fontFace: FONT.header, color: C.midnight, bold: true, margin: 0,
  });
  slide.addText("End-to-end sequence: request → assessment → HITL review → decision", {
    x: 0.8, y: 0.85, w: 8, h: 0.25,
    fontSize: 11, fontFace: FONT.body, color: C.muted, margin: 0,
  });

  // Simplified sequence as numbered steps
  const seqSteps = [
    { step: "1", label: "Loan Officer", desc: "POST /v1/agents/loan/assess", color: C.teal },
    { step: "2", label: "Supervisor → Loan Agent", desc: "Route & execute assessment workflow", color: C.deepBlue },
    { step: "3", label: "CBS Data Fetch", desc: "Account balances, history", color: C.accentDark },
    { step: "4", label: "RAG Policy Retrieval", desc: "Lending eligibility criteria + citations", color: C.accentDark },
    { step: "5", label: "LLM Inference", desc: "PII tokenized → Bedrock → recommendation", color: C.accentDark },
    { step: "6", label: "Audit Trail Write", desc: "Decision, rationale, sources logged", color: C.accentDark },
    { step: "7", label: "HITL Decision Gate", desc: "Auto-approve or queue for human review", color: C.deepBlue },
    { step: "8", label: "Reviewer Approval", desc: "Context review → approve/reject with rationale", color: C.teal },
  ];

  // Two columns of 4
  seqSteps.forEach((s, i) => {
    const col = i < 4 ? 0 : 1;
    const row = i % 4;
    const sx = 0.5 + col * 4.8;
    const sy = 1.25 + row * 1.02;

    // Step circle
    slide.addShape(pres.shapes.OVAL, {
      x: sx, y: sy + 0.1, w: 0.5, h: 0.5,
      fill: { color: s.color },
    });
    slide.addText(s.step, {
      x: sx, y: sy + 0.1, w: 0.5, h: 0.5,
      fontSize: 16, fontFace: FONT.body, color: C.white, align: "center", valign: "middle", bold: true, margin: 0,
    });

    // Content
    slide.addText(s.label, {
      x: sx + 0.65, y: sy + 0.05, w: 3.8, h: 0.3,
      fontSize: 12, fontFace: FONT.body, color: C.midnight, bold: true, margin: 0,
    });
    slide.addText(s.desc, {
      x: sx + 0.65, y: sy + 0.35, w: 3.8, h: 0.3,
      fontSize: 10, fontFace: FONT.body, color: C.muted, margin: 0,
    });

    // Connecting line (not for last in column)
    if (row < 3) {
      slide.addShape(pres.shapes.RECTANGLE, {
        x: sx + 0.22, y: sy + 0.6, w: 0.06, h: 0.42,
        fill: { color: C.tableBorder },
      });
    }
  });

  // Arrow between columns
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 4.7, y: 3.5, w: 0.6, h: 0.06,
    fill: { color: C.accent },
  });

  // =====================================================
  // SLIDE 13: Performance Architecture
  // =====================================================
  slide = pres.addSlide();
  slide.background = { color: C.offWhite };

  slide.addText("Performance Architecture", {
    x: 0.8, y: 0.3, w: 8, h: 0.6,
    fontSize: 28, fontFace: FONT.header, color: C.midnight, bold: true, margin: 0,
  });

  // Performance budget table
  const perfRows = [
    [
      { text: "Component", options: tHeaderOpts },
      { text: "P50", options: tHeaderOpts },
      { text: "P95", options: tHeaderOpts },
      { text: "Mechanism", options: tHeaderOpts },
    ],
    ...([
      ["API Gateway", "50ms", "100ms", "Kong + JWT cache"],
      ["Agent Orchestrator", "100ms", "200ms", "In-memory registry"],
      ["RAG Pipeline", "300ms", "500ms", "Cohere + Qdrant HNSW"],
      ["PII Tokenization", "50ms", "100ms", "Local regex + NER"],
      ["LLM Inference", "1,200ms", "1,500ms", "Sonnet default + streaming"],
      ["Context Assembly", "50ms", "100ms", "Pre-compiled templates"],
    ].map((row, i) => row.map(cell => ({ text: cell, options: tCellOpts(i % 2 === 0) })))),
    // Total row
    [
      { text: "TOTAL", options: { fill: { color: C.deepBlue }, color: C.white, fontSize: 10, fontFace: FONT.body, bold: true, margin: 4 } },
      { text: "1,750ms", options: { fill: { color: C.deepBlue }, color: C.accent, fontSize: 10, fontFace: FONT.body, bold: true, margin: 4 } },
      { text: "2,500ms", options: { fill: { color: C.deepBlue }, color: C.accent, fontSize: 10, fontFace: FONT.body, bold: true, margin: 4 } },
      { text: "Target: P95 < 3.0s", options: { fill: { color: C.deepBlue }, color: C.white, fontSize: 10, fontFace: FONT.body, bold: true, margin: 4 } },
    ],
  ];

  slide.addTable(perfRows, {
    x: 0.3, y: 1.0,
    colW: [1.6, 0.8, 0.8, 2.3],
    border: { pt: 0.5, color: C.tableBorder },
    rowH: [0.32, 0.28, 0.28, 0.28, 0.28, 0.28, 0.28, 0.35],
  });

  // Model tiering on right
  slide.addText("Model Tiering", {
    x: 6.2, y: 1.0, w: 3.5, h: 0.35,
    fontSize: 14, fontFace: FONT.body, color: C.midnight, bold: true, margin: 0,
  });

  const tiers = [
    { model: "Claude Haiku", use: "Intent classification, entity extraction", latency: "200ms", color: C.success },
    { model: "Claude Sonnet", use: "Customer service, doc summarization", latency: "800ms", color: C.accentDark },
    { model: "Claude Opus", use: "Loan assessment, regulatory interpretation", latency: "2,000ms", color: C.deepBlue },
  ];

  tiers.forEach((t, i) => {
    const ty = 1.5 + i * 1.1;
    slide.addShape(pres.shapes.RECTANGLE, {
      x: 6.2, y: ty, w: 3.4, h: 0.9,
      fill: { color: C.cardBg },
      shadow: makeShadow(),
    });
    slide.addShape(pres.shapes.RECTANGLE, {
      x: 6.2, y: ty, w: 0.06, h: 0.9,
      fill: { color: t.color },
    });
    slide.addText(t.model, {
      x: 6.45, y: ty + 0.05, w: 2.0, h: 0.25,
      fontSize: 11, fontFace: FONT.body, color: C.midnight, bold: true, margin: 0,
    });
    slide.addText(t.latency, {
      x: 8.5, y: ty + 0.05, w: 1.0, h: 0.25,
      fontSize: 11, fontFace: FONT.mono, color: t.color, align: "right", bold: true, margin: 0,
    });
    slide.addText(t.use, {
      x: 6.45, y: ty + 0.35, w: 3.0, h: 0.45,
      fontSize: 9, fontFace: FONT.body, color: C.muted, margin: 0,
    });
  });

  // Caching strategy
  slide.addText("Caching Strategy", {
    x: 0.3, y: 3.95, w: 3, h: 0.3,
    fontSize: 12, fontFace: FONT.body, color: C.midnight, bold: true, margin: 0,
  });
  const cacheItems = [
    "Response cache: semantic similarity (15-min TTL)",
    "Embedding cache: frequent terms (1-hour TTL)",
    "CBS data cache: per session (session TTL)",
    "RAG result cache: query+filter hash (5-min TTL)",
  ];
  slide.addText(
    cacheItems.map((c, i) => ({ text: c, options: { bullet: true, breakLine: i < cacheItems.length - 1 } })),
    {
      x: 0.3, y: 4.3, w: 5.5, h: 1.2,
      fontSize: 9, fontFace: FONT.body, color: C.text, margin: 0,
    }
  );

  // =====================================================
  // SLIDE 14: Security Architecture
  // =====================================================
  slide = pres.addSlide();
  slide.background = { color: C.midnight };

  slide.addText("Security Architecture", {
    x: 0.8, y: 0.3, w: 8, h: 0.6,
    fontSize: 28, fontFace: FONT.header, color: C.white, bold: true, margin: 0,
  });
  slide.addText("Defense-in-Depth — 5 Layers", {
    x: 0.8, y: 0.85, w: 8, h: 0.3,
    fontSize: 13, fontFace: FONT.body, color: C.accent, margin: 0,
  });

  const secLayers = [
    { layer: "Network", items: "WAF + DDoS • VPC private subnets • K8s NetworkPolicy • mTLS", color: C.deepBlue },
    { layer: "Auth & AuthZ", items: "OIDC enterprise IdP • mTLS service mesh • RBAC (4 roles) • JWT", color: C.teal },
    { layer: "Data Protection", items: "AES-256 at rest • TLS 1.3 • PII tokenization • Column-level encryption", color: C.accentDark },
    { layer: "Application", items: "Input sanitization • Output validation • Prompt hardening • Rate limiting", color: C.accent },
    { layer: "Audit & Monitor", items: "Immutable audit trail • Anomaly detection • Auth monitoring • PII leak detection", color: C.success },
  ];

  secLayers.forEach((l, i) => {
    const ly = 1.3 + i * 0.78;
    const indent = i * 0.15;

    // Layer bar
    slide.addShape(pres.shapes.RECTANGLE, {
      x: 0.5 + indent, y: ly, w: 9.0 - indent * 2, h: 0.62,
      fill: { color: l.color, transparency: 25 },
      line: { color: l.color, width: 1 },
    });
    // Layer number + label
    slide.addText(`Layer ${i + 1}`, {
      x: 0.7 + indent, y: ly + 0.02, w: 0.9, h: 0.22,
      fontSize: 9, fontFace: FONT.body, color: C.white, bold: true, margin: 0,
    });
    slide.addText(l.layer, {
      x: 0.7 + indent, y: ly + 0.22, w: 1.5, h: 0.3,
      fontSize: 13, fontFace: FONT.body, color: C.white, bold: true, margin: 0,
    });
    // Items
    slide.addText(l.items, {
      x: 2.5 + indent, y: ly + 0.05, w: 6.5 - indent * 2, h: 0.52,
      fontSize: 10, fontFace: FONT.body, color: C.lightBlue, valign: "middle", margin: 0,
    });
  });

  // Threat model summary at bottom
  slide.addText("Top Threats Mitigated:", {
    x: 0.6, y: 5.2, w: 2.2, h: 0.2,
    fontSize: 9, fontFace: FONT.body, color: C.lightBlue, bold: true, margin: 0,
  });
  slide.addText("Prompt Injection (Low)  •  Data Exfiltration (Low)  •  Insider Threat (Medium)  •  RAG Poisoning (Low)  •  DDoS (Low)", {
    x: 2.7, y: 5.2, w: 6.8, h: 0.2,
    fontSize: 8, fontFace: FONT.body, color: C.lightBlue, margin: 0,
  });

  // =====================================================
  // SLIDE 15: Reliability & Scalability
  // =====================================================
  slide = pres.addSlide();
  slide.background = { color: C.offWhite };

  slide.addText("Reliability & Scalability", {
    x: 0.8, y: 0.3, w: 8, h: 0.6,
    fontSize: 28, fontFace: FONT.header, color: C.midnight, bold: true, margin: 0,
  });

  // Left: Reliability
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 0.5, y: 1.05, w: 4.4, h: 0.4,
    fill: { color: C.deepBlue },
  });
  slide.addText("Reliability Mechanisms", {
    x: 0.6, y: 1.05, w: 4.2, h: 0.4,
    fontSize: 13, fontFace: FONT.body, color: C.white, bold: true, valign: "middle", margin: 0,
  });

  const relItems = [
    { title: "Multi-AZ Deployment", desc: "EKS 3 AZs, RDS, ElastiCache, MSK multi-AZ", target: "99.99%" },
    { title: "Graceful Degradation", desc: "Agent failure → automatic human handoff", target: "Zero errors" },
    { title: "Circuit Breakers", desc: "Resilience4j on all external calls", target: "Cascading prevention" },
    { title: "LLM Failover", desc: "Claude primary → Azure OpenAI fallback", target: "Provider resilience" },
    { title: "DR Strategy", desc: "Cross-region replica, S3 archive, Terraform", target: "RPO<1h RTO<4h" },
  ];

  relItems.forEach((r, i) => {
    const ry = 1.55 + i * 0.72;
    slide.addShape(pres.shapes.RECTANGLE, {
      x: 0.5, y: ry, w: 4.4, h: 0.62,
      fill: { color: i % 2 === 0 ? C.cardBg : C.offWhite },
    });
    slide.addText(r.title, {
      x: 0.65, y: ry + 0.05, w: 2.5, h: 0.25,
      fontSize: 11, fontFace: FONT.body, color: C.midnight, bold: true, margin: 0,
    });
    slide.addText(r.target, {
      x: 3.2, y: ry + 0.05, w: 1.6, h: 0.25,
      fontSize: 9, fontFace: FONT.mono, color: C.success, align: "right", bold: true, margin: 0,
    });
    slide.addText(r.desc, {
      x: 0.65, y: ry + 0.32, w: 4.1, h: 0.25,
      fontSize: 9, fontFace: FONT.body, color: C.muted, margin: 0,
    });
  });

  // Right: Scalability
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 5.2, y: 1.05, w: 4.5, h: 0.4,
    fill: { color: C.teal },
  });
  slide.addText("Scalability Targets", {
    x: 5.3, y: 1.05, w: 4.3, h: 0.4,
    fontSize: 13, fontFace: FONT.body, color: C.white, bold: true, valign: "middle", margin: 0,
  });

  const scaleRows = [
    [
      { text: "Dimension", options: { ...tHeaderOpts, fill: { color: C.teal } } },
      { text: "Current", options: { ...tHeaderOpts, fill: { color: C.teal } } },
      { text: "Y2", options: { ...tHeaderOpts, fill: { color: C.teal } } },
    ],
    ...([
      ["Concurrent sessions", "1,000", "5,000"],
      ["RAG queries/sec", "100", "500"],
      ["LLM requests/sec", "50", "200"],
      ["Kafka events/sec", "10K", "50K"],
      ["KB documents", "100K", "500K"],
      ["Audit events/day", "500K", "2.5M"],
    ].map((row, i) => row.map(cell => ({ text: cell, options: tCellOpts(i % 2 === 0) })))),
  ];

  slide.addTable(scaleRows, {
    x: 5.2, y: 1.55,
    colW: [2.2, 1.1, 1.1],
    border: { pt: 0.5, color: C.tableBorder },
    rowH: [0.3, 0.28, 0.28, 0.28, 0.28, 0.28, 0.28],
  });

  // =====================================================
  // SLIDE 16: Technology Stack
  // =====================================================
  slide = pres.addSlide();
  slide.background = { color: C.offWhite };

  slide.addText("Technology Stack Rationale", {
    x: 0.8, y: 0.3, w: 8, h: 0.6,
    fontSize: 28, fontFace: FONT.header, color: C.midnight, bold: true, margin: 0,
  });

  const techRows = [
    [
      { text: "Category", options: tHeaderOpts },
      { text: "Selected", options: tHeaderOpts },
      { text: "Score", options: tHeaderOpts },
      { text: "Runner-Up", options: tHeaderOpts },
      { text: "Why Selected", options: tHeaderOpts },
    ],
    ...([
      ["Agent Orchestration", "LangGraph", "8.55", "CrewAI (7.10)", "Native HITL; stateful graphs"],
      ["LLM Provider", "Claude / Bedrock", "7.85", "Azure OpenAI (7.45)", "Sovereign deployment; reasoning"],
      ["Vector DB", "Qdrant Cloud", "8.40", "Pinecone (7.90)", "Self-hosted fallback; GDPR"],
      ["Embeddings", "Cohere v3", "8.00", "OpenAI Ada (7.50)", "Multilingual; private deployment"],
      ["Event Streaming", "Amazon MSK", "8.15", "Confluent (8.30)", "AWS-native; simpler ops"],
      ["Observability", "LangFuse", "7.80", "LangSmith (8.00)", "Full data control; self-hosted"],
      ["Container Platform", "Amazon EKS", "8.50", "Self-managed (7.00)", "Managed; sovereign region"],
      ["IaC", "Terraform", "8.40", "Pulumi (7.80)", "Mature AWS provider; familiarity"],
    ].map((row, i) => row.map((cell, ci) => {
      let opts = tCellOpts(i % 2 === 0);
      if (ci === 1) opts = { ...opts, bold: true, color: C.deepBlue };
      if (ci === 2) opts = { ...opts, align: "center", bold: true };
      return { text: cell, options: opts };
    }))),
  ];

  slide.addTable(techRows, {
    x: 0.3, y: 1.0,
    colW: [1.6, 1.5, 0.7, 1.8, 3.0],
    border: { pt: 0.5, color: C.tableBorder },
    rowH: [0.32, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35, 0.35],
  });

  // Risk callout at bottom
  slide.addShape(pres.shapes.RECTANGLE, {
    x: 0.3, y: 4.35, w: 9.4, h: 0.4,
    fill: { color: C.deepBlue },
  });
  slide.addText("Key Risks: LangGraph breaking changes (High prob, Low impact) • Bedrock deprecation (Low prob, High impact) • Qdrant outage (Low prob, High impact)", {
    x: 0.5, y: 4.35, w: 9.0, h: 0.4,
    fontSize: 9, fontFace: FONT.body, color: C.lightBlue, valign: "middle", margin: 0,
  });

  // =====================================================
  // SLIDE 17: Open Questions & Implementation Priorities
  // =====================================================
  slide = pres.addSlide();
  slide.background = { color: C.offWhite };

  slide.addText("Open Questions & Next Steps", {
    x: 0.8, y: 0.3, w: 8, h: 0.6,
    fontSize: 28, fontFace: FONT.header, color: C.midnight, bold: true, margin: 0,
  });

  // Open questions
  slide.addText("Open Technical Questions", {
    x: 0.5, y: 1.0, w: 4.5, h: 0.35,
    fontSize: 14, fontFace: FONT.body, color: C.midnight, bold: true, margin: 0,
  });

  const questions = [
    { q: "CBS database type for Debezium CDC", when: "Month 1" },
    { q: "Qdrant HNSW parameters for banking embeddings", when: "PoC" },
    { q: "Claude context window usage patterns", when: "PoC" },
    { q: "PII tokenization precision (IBAN, SWIFT)", when: "Sprint 3" },
    { q: "LangGraph checkpoint storage at scale", when: "Sprint 4" },
  ];

  questions.forEach((q, i) => {
    const qy = 1.45 + i * 0.52;
    slide.addShape(pres.shapes.RECTANGLE, {
      x: 0.5, y: qy, w: 4.5, h: 0.42,
      fill: { color: i % 2 === 0 ? C.cardBg : C.offWhite },
      shadow: i % 2 === 0 ? makeShadow() : undefined,
    });
    slide.addText(`${i + 1}. ${q.q}`, {
      x: 0.65, y: qy + 0.02, w: 3.3, h: 0.38,
      fontSize: 10, fontFace: FONT.body, color: C.text, valign: "middle", margin: 0,
    });
    slide.addText(q.when, {
      x: 3.9, y: qy + 0.08, w: 1.0, h: 0.26,
      fontSize: 8, fontFace: FONT.mono, color: C.teal, align: "center", valign: "middle", margin: 0,
    });
  });

  // Sprint priorities on right
  slide.addText("Sprint 1-3 Priorities", {
    x: 5.3, y: 1.0, w: 4.5, h: 0.35,
    fontSize: 14, fontFace: FONT.body, color: C.midnight, bold: true, margin: 0,
  });

  const sprints = [
    { sprint: "Sprint 1", focus: "Platform Foundation", items: "EKS cluster, LangGraph agent, PostgreSQL + Redis, CI/CD" },
    { sprint: "Sprint 2", focus: "RAG Pipeline Core", items: "Doc ingestion, Cohere embedding, Qdrant, retrieval API" },
    { sprint: "Sprint 3", focus: "LLM Gateway", items: "Bedrock integration, PII tokenization, model routing, cost tracking" },
  ];

  sprints.forEach((s, i) => {
    const sy = 1.45 + i * 1.05;
    slide.addShape(pres.shapes.RECTANGLE, {
      x: 5.3, y: sy, w: 4.3, h: 0.9,
      fill: { color: C.cardBg },
      shadow: makeShadow(),
    });
    slide.addShape(pres.shapes.RECTANGLE, {
      x: 5.3, y: sy, w: 0.06, h: 0.9,
      fill: { color: [C.success, C.accentDark, C.deepBlue][i] },
    });
    slide.addText(s.sprint, {
      x: 5.55, y: sy + 0.05, w: 1.2, h: 0.25,
      fontSize: 11, fontFace: FONT.body, color: [C.success, C.accentDark, C.deepBlue][i], bold: true, margin: 0,
    });
    slide.addText(s.focus, {
      x: 6.8, y: sy + 0.05, w: 2.7, h: 0.25,
      fontSize: 11, fontFace: FONT.body, color: C.midnight, bold: true, margin: 0,
    });
    slide.addText(s.items, {
      x: 5.55, y: sy + 0.38, w: 3.9, h: 0.45,
      fontSize: 9, fontFace: FONT.body, color: C.muted, margin: 0,
    });
  });

  // Key implementation patterns at bottom
  slide.addText("Key Implementation Patterns", {
    x: 0.5, y: 4.2, w: 9, h: 0.3,
    fontSize: 12, fontFace: FONT.body, color: C.midnight, bold: true, margin: 0,
  });
  const patternItems = [
    "Agent as LangGraph StateGraph — typed state, declarative transitions",
    "HITL via interrupt_before/after — full state serialized to PostgreSQL",
    "Audit-First — synchronous audit write on critical path, never fire-and-forget",
    "PII Tokenization — deterministic tokens ([CUST_NAME_1]) before all LLM calls",
    "Graceful Degradation — every agent defines fallback to human agent with context",
  ];
  slide.addText(
    patternItems.map((p, i) => ({ text: p, options: { bullet: true, breakLine: i < patternItems.length - 1 } })),
    {
      x: 0.5, y: 4.5, w: 9.2, h: 1.0,
      fontSize: 9, fontFace: FONT.body, color: C.text, margin: 0,
    }
  );

  // =====================================================
  // SLIDE 18: Closing
  // =====================================================
  slide = pres.addSlide();
  slide.background = { color: C.midnight };

  slide.addShape(pres.shapes.OVAL, {
    x: -1, y: -1, w: 4, h: 4,
    fill: { color: C.deepBlue, transparency: 60 },
  });
  slide.addShape(pres.shapes.OVAL, {
    x: 7, y: 3, w: 5, h: 5,
    fill: { color: C.teal, transparency: 70 },
  });

  slide.addImage({ data: icons.rocket, x: 4.5, y: 1.0, w: 0.8, h: 0.8 });

  slide.addText("Ready for Implementation", {
    x: 1.5, y: 2.0, w: 7, h: 0.7,
    fontSize: 34, fontFace: FONT.header, color: C.white, bold: true, align: "center", margin: 0,
  });

  slide.addShape(pres.shapes.RECTANGLE, {
    x: 3.5, y: 2.85, w: 3, h: 0.04,
    fill: { color: C.accent },
  });

  slide.addText("14 containers  •  8 integrations  •  43 NFRs  •  4 ADRs", {
    x: 1, y: 3.1, w: 8, h: 0.4,
    fontSize: 14, fontFace: FONT.body, color: C.accent, align: "center", margin: 0,
  });

  slide.addText("AI Agentic Platform for Banking", {
    x: 1, y: 3.7, w: 8, h: 0.4,
    fontSize: 16, fontFace: FONT.body, color: C.lightBlue, align: "center", margin: 0,
  });

  slide.addText("Questions & Discussion", {
    x: 1, y: 4.5, w: 8, h: 0.4,
    fontSize: 18, fontFace: FONT.header, color: C.white, align: "center", margin: 0,
  });

  // =====================================================
  // SAVE
  // =====================================================
  const outPath = "/Users/hieutran/projects/nexus-sdlc-platform/_bmad-output/solution-artifacts/presentations/technical-deepdive.pptx";
  await pres.writeFile({ fileName: outPath });
  console.log("Presentation saved to: " + outPath);
}

main().catch(err => { console.error(err); process.exit(1); });
