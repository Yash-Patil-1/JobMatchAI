# UI/UX Design Brief
## JobMatchAI — Resend-Inspired Obsidian Terminal Design

---

## Design System: Obsidian Terminal

Inspired by [Resend](https://resend.com) — pure black canvas, hairline borders, electric blue accents.
Every surface reads like polished black glass. No shadows. No gradients on cards. Border-based elevation only.

**Source:** https://styles.refero.design/style/0d914ef0-fa84-4c60-a9aa-cef0b5eb6e5d

---

## Color Palette

### Brand
| Name | Hex | Usage |
|------|-----|-------|
| Electric Blue | `#3b9eff` | Primary action, buttons, links, focus states |
| Violet | `#9281f7` | Code highlights, decorative accents |

### Accent (Status)
| Name | Hex | Usage |
|------|-----|-------|
| Green | `#3ad389` | Matched skills, success |
| Red | `#ff9592` | Missing skills, errors |
| Yellow | `#ffca16` | Warnings, partial matches |
| Blue | `#70b8ff` | Info states |
| Lavender | `#baa7ff` | Bonus skills |

### Neutrals (Obsidian Scale)
| Name | Hex | Usage |
|------|-----|-------|
| Void | `#000000` | Page canvas, card backgrounds |
| Surface | `#0b0e14` | Subtle surface lift |
| Rail | `#292d30` | Borders, dividers, hairlines |
| Smoke | `#464a4d` | Secondary borders |
| Ash | `#6c6c6c` | Tertiary text |
| Steel | `#6e727a` | Secondary body text |
| Fog | `#a1a4a5` | Primary muted text |
| Mist | `#abafb4` | Brighter secondary text |
| Frost | `#f0f0f0` | Primary content text |
| Pure | `#ffffff` | Maximum emphasis |

---

## Typography

| Role | Font | Weight | Sizes |
|------|------|--------|-------|
| UI (all chrome) | Inter | 400, 500, 600 | 12-24px |
| Code/Skills | JetBrains Mono | 400, 500 | 12-14px |
| Display | Inter | 400, 500 | 56-96px |

### Type Scale (Major Third 1.25)
- display: 96px / 1 / -0.01em
- display-sm: 56px / 1.2 / -0.02em
- heading-lg: 48px / 1.1 / -0.02em
- heading: 24px / 1.5 / -0.01em
- heading-sm: 20px / 1.4
- subheading: 18px / 1.5
- body: 16px / 1.5
- body-sm: 14px / 1.43
- caption: 12px / 1.33 / +0.01em

---

## Spacing & Shape

| Token | Value |
|-------|-------|
| Base unit | 4px |
| Max width | 1200px |
| Section gap | 80-120px |
| Card padding | 32px |
| Element gap | 16px |

### Border Radius
| Element | Radius |
|---------|--------|
| Badges | 6px |
| Buttons | 6px |
| Tags | 10px |
| Cards | 16px |
| Modals | 16px |

---

## Design Rules

### DO
- Use `#000000` as default background for every surface
- Use 1px `#292d30` borders for elevation — never shadows
- Keep buttons outlined (border only) or ghost — never filled backgrounds except primary CTA
- Use JetBrains Mono for all code, skills, and technical tokens
- Maintain card padding at 32px with 1px solid border

### DON'T
- Never use drop shadows on cards
- Never use colored backgrounds for sections
- Never use more than one accent color per component
- Never use gradients on cards or buttons
- Never use white/light backgrounds

---

## Components

| Component | Style |
|-----------|-------|
| Cards | `bg-void border border-rail rounded-card p-8` |
| Primary Button | Outlined: `border border-brand-blue text-brand-blue` |
| Solid Button | Filled: `bg-brand-blue text-void` (CTA only) |
| Ghost Button | `border border-rail text-fog` |
| Input | `bg-void border border-rail rounded-btn` |
| Skill Tags | `border rounded-tag font-mono text-caption` with status colors |
| Nav | Fixed top, `border-b border-rail bg-void/90 backdrop-blur-sm` |
