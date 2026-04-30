# ResearchLens — Premium Redesign Walkthrough

## Overview

Transformed the Academic Research Paper Trend Mapper from a generic, AI-generated-looking dashboard into a **human-crafted, startup-grade SaaS product** inspired by Linear, Stripe, and Apple design systems.

---

## Screenshots

### Landing Page — Split Hero with Floating Dashboard Preview
![Hero section with left copy, right floating analytics preview, aurora blobs, social proof stats](C:/Users/sohan/.gemini/antigravity/brain/e38b00f7-248d-4c35-8240-f65be26cbd58/hero.png)

### Dashboard — Asymmetric Bento Grid
![Dashboard overview with branded sidebar, KPI cards, line chart, bar chart, word cloud, donut chart](C:/Users/sohan/.gemini/antigravity/brain/e38b00f7-248d-4c35-8240-f65be26cbd58/dashboard.png)

### Trend Analytics — Network Graph & Heatmap
![Trends tab with area chart, heat scores, topic network, keyword heatmap](C:/Users/sohan/.gemini/antigravity/brain/e38b00f7-248d-4c35-8240-f65be26cbd58/trends.png)

---

## Design Decisions

### Color Palette
| Token | Value | Usage |
|-------|-------|-------|
| `--bg` | `#070B14` | Deep navy base |
| `--bg-card` | `rgba(20,24,40,0.72)` | Glass cards |
| `--border` | `rgba(255,255,255,0.08)` | Fine borders |
| `--primary` | `#7C5CFF` | Rich violet accent |
| `--secondary` | `#3BA3FF` | Electric blue |
| `--accent` | `#9C7BFF` | Glow effects |

### Typography
- **Headings**: Inter 800, letter-spacing -2px
- **Body**: Inter 400/500, 13-14px
- **Mono**: JetBrains Mono for counters and data
- **Labels**: 10-11px uppercase with 1-2px tracking

### Layout Philosophy
- **Asymmetric bento grids** — `1.15fr / 0.85fr` instead of equal columns
- **Intentional whitespace** — different padding per section
- **Visual hierarchy** — muted labels → dim body → bright values
- **No emojis in headers** — clean, professional card titles

---

## Files Modified (10 total)

| File | Key Changes |
|------|-------------|
| [index.html](file:///d:/RESEARCH/frontend/index.html) | SVG gradient favicon, deep navy theme-color |
| [index.css](file:///d:/RESEARCH/frontend/src/index.css) | Complete rewrite — new palette, aurora blobs, bento grid, sidebar, glass cards |
| [LandingPage.jsx](file:///d:/RESEARCH/frontend/src/pages/LandingPage.jsx) | Split hero (left copy + right floating preview), SVG chart mockup, social proof |
| [DashboardPage.jsx](file:///d:/RESEARCH/frontend/src/pages/DashboardPage.jsx) | Branded SVG logo, bento layout, status footer, clean tab structure |
| [TrendCharts.jsx](file:///d:/RESEARCH/frontend/src/components/TrendCharts.jsx) | Glass tooltips, gradient bar fills, animated pulse dots, no grid lines |
| [KPICards.jsx](file:///d:/RESEARCH/frontend/src/components/KPICards.jsx) | Icons, mono counters, quartic ease-out animation |
| [WordCloud.jsx](file:///d:/RESEARCH/frontend/src/components/WordCloud.jsx) | Violet palette, spring hover, background glow |
| [NetworkGraph.jsx](file:///d:/RESEARCH/frontend/src/components/NetworkGraph.jsx) | SVG radial glow, edge highlighting, interactive hover |
| [HeatmapChart.jsx](file:///d:/RESEARCH/frontend/src/components/HeatmapChart.jsx) | Violet intensity scale, hover zoom with glow |
| [InsightsPanel.jsx](file:///d:/RESEARCH/frontend/src/components/InsightsPanel.jsx) | Bento layout, staggered animations |
| [KeywordTable.jsx](file:///d:/RESEARCH/frontend/src/components/KeywordTable.jsx) | New tag colors, clean table styling |
| [RecommendationPanel.jsx](file:///d:/RESEARCH/frontend/src/components/RecommendationPanel.jsx) | New palette classes |

---

## How to Run

```bash
# Backend (terminal 1)
cd d:\RESEARCH\backend
python -m uvicorn app.main:app --reload
# → http://localhost:8000

# Frontend (terminal 2)  
cd d:\RESEARCH\frontend
npm run dev
# → http://localhost:5173
```

## Verification

- ✅ Landing page loads with split hero, aurora blobs, floating preview cards
- ✅ "Try with sample data" loads 578 papers in ~3 seconds
- ✅ Dashboard shows asymmetric bento grid with all 5 tabs working
- ✅ Charts render with glass tooltips and gradient fills
- ✅ All interactive features (search, keyword table, recommendations) functional
- ✅ No console errors
