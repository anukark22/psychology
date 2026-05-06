---
name: Serene Psychology Interface
colors:
  surface: '#f9faf7'
  surface-dim: '#d9dad8'
  surface-bright: '#f9faf7'
  surface-container-lowest: '#ffffff'
  surface-container-low: '#f3f4f2'
  surface-container: '#edeeec'
  surface-container-high: '#e7e8e6'
  surface-container-highest: '#e1e3e0'
  on-surface: '#191c1b'
  on-surface-variant: '#404946'
  inverse-surface: '#2e3130'
  inverse-on-surface: '#f0f1ef'
  outline: '#707975'
  outline-variant: '#c0c8c4'
  surface-tint: '#35675b'
  primary: '#316357'
  on-primary: '#ffffff'
  primary-container: '#4a7c6f'
  on-primary-container: '#e7fff6'
  inverse-primary: '#9dd1c2'
  secondary: '#5d5f5b'
  on-secondary: '#ffffff'
  secondary-container: '#e0e0db'
  on-secondary-container: '#62635f'
  tertiary: '#804c44'
  on-tertiary: '#ffffff'
  tertiary-container: '#9c645b'
  on-tertiary-container: '#fff7f6'
  error: '#ba1a1a'
  on-error: '#ffffff'
  error-container: '#ffdad6'
  on-error-container: '#93000a'
  primary-fixed: '#b8edde'
  primary-fixed-dim: '#9dd1c2'
  on-primary-fixed: '#00201a'
  on-primary-fixed-variant: '#1b4f44'
  secondary-fixed: '#e3e3de'
  secondary-fixed-dim: '#c6c7c2'
  on-secondary-fixed: '#1a1c19'
  on-secondary-fixed-variant: '#454744'
  tertiary-fixed: '#ffdad4'
  tertiary-fixed-dim: '#fab6ab'
  on-tertiary-fixed: '#35100a'
  on-tertiary-fixed-variant: '#693a32'
  background: '#f9faf7'
  on-background: '#191c1b'
  surface-variant: '#e1e3e0'
typography:
  headline-lg:
    fontFamily: Manrope
    fontSize: 28px
    fontWeight: '700'
    lineHeight: 36px
    letterSpacing: -0.02em
  headline-md:
    fontFamily: Manrope
    fontSize: 22px
    fontWeight: '600'
    lineHeight: 28px
  body-lg:
    fontFamily: Manrope
    fontSize: 17px
    fontWeight: '400'
    lineHeight: 26px
  body-md:
    fontFamily: Manrope
    fontSize: 15px
    fontWeight: '400'
    lineHeight: 22px
  label-lg:
    fontFamily: Manrope
    fontSize: 14px
    fontWeight: '600'
    lineHeight: 20px
    letterSpacing: 0.1px
  label-sm:
    fontFamily: Manrope
    fontSize: 12px
    fontWeight: '500'
    lineHeight: 16px
rounded:
  sm: 0.25rem
  DEFAULT: 0.5rem
  md: 0.75rem
  lg: 1rem
  xl: 1.5rem
  full: 9999px
spacing:
  container-max-width: 720px
  base-unit: 8px
  gutter: 16px
  margin-mobile: 16px
  margin-tablet: 24px
  touch-target-min: 48px
---

## Brand & Style

This design system is built on the principles of **calm clarity and empathetic depth**. It leverages a **Corporate/Modern** aesthetic refined with organic tones to support psychological wellness. 

The personality is professional yet approachable, utilizing heavy whitespace and a restricted color palette to reduce cognitive load. The design style blends the structural integrity of Material Design 3 with the refined translucency and depth of Apple’s Human Interface Guidelines. The goal is to evoke a sense of safety and focused presence, ensuring the user feels heard within a structured, reliable environment.

## Colors

The palette is anchored by **Sage Green**, a color chosen for its grounding and restorative properties. It is reserved for user-originated content and primary calls to action. 

- **Primary:** Sage Green (#4A7C6F) serves as the "active" voice.
- **Surface:** Warm Off-White (#F5F5F0) distinguishes assistant responses, providing a softer, non-clinical contrast.
- **Background:** A very light neutral gray (#F9F9F9) provides the necessary canvas for white surfaces and headers to sit upon.
- **Neutral:** Pure White is reserved for elevated surfaces like headers and input containers to denote high-level interaction points.

## Typography

**Manrope** is selected for its balanced, geometric yet friendly proportions, offering the modern legibility of Inter with a slightly warmer character. 

The hierarchy prioritizes the reading experience of long-form text. Body copy uses a generous 17px base to ensure accessibility for all age groups. Line heights are kept airy to prevent visual "crowding" during sensitive therapeutic conversations. Headlines use a tighter letter spacing and heavier weight to provide clear structural anchoring.

## Layout & Spacing

The design system employs a **Fixed Grid** philosophy for tablet and desktop viewports, capping the main content area at **720dp** to maintain an ideal line length for readability and focus.

Spacing follows an 8dp linear scale. The rhythm is dictated by the chat experience: 
- Side margins of 16dp on mobile, expanding to 24dp on tablets.
- A vertical rhythm that prioritizes grouping; message bubbles within a single cluster are spaced at 4dp, while shifts in speakers are spaced at 16dp.
- All interactive elements adhere to a strict 48dp minimum touch target to ensure physical ease of use.

## Elevation & Depth

This design system uses a combination of **Ambient Shadows** and **Tonal Layers** to establish hierarchy:

1.  **Level 0 (Background):** The neutral gray base.
2.  **Level 1 (Assistant Bubbles):** Flat, Warm Off-White surfaces sitting flush on the background.
3.  **Level 2 (Header):** Pure White with a 4dp elevation. The shadow is highly diffused (12px blur, 8% opacity) with a subtle Sage Green tint to maintain color harmony.
4.  **Level 3 (Input Field):** A soft shadow or subtle inner-glow to suggest an "interactive well," distinguishing the input area from the static message history.

Transitions use a consistent 200ms easing (cubic-bezier 0.4, 0, 0.2, 1) for all state changes, providing a responsive but gentle feel.

## Shapes

The shape language is defined by **Rounded (0.5rem / 8px)** foundations, escalating to pill-shaped extremes for specific interactive components.

Message bubbles use a 16px corner radius for most corners, with a smaller 4px radius on the "tail" corner to indicate the speaker. Pill-shaped buttons (chips) and the primary text input use the `rounded-xl` (24px+) setting to create a friendly, organic appearance that contrasts with the more structured rectangular layout.

## Components

- **Message Bubbles:**
  - **User:** Sage Green background, white text, 16px horizontal padding.
  - **Assistant:** Warm Off-White background, dark neutral text, 16px horizontal padding.
- **Pill Buttons (Chips):** Outlined with 1px Sage Green borders. Transparent background in default state, shifting to a 10% Sage Green fill on tap. Used for quick-replies or suggested topics.
- **Text Input:** A fully rounded container with a Pure White background. Includes subtle icon triggers for attachments (left) and send (right), inspired by the Gemini clean input model.
- **Header:** Fixed at the top, Pure White, with 4dp elevation. Displays the assistant's name/status and a "close" or "profile" action.
- **Lists:** Clean, borderless rows with 16px vertical padding and subtle dividers when used in settings or history views.
- **Cards:** Used for therapeutic exercises or resources; white background with the standard 16px radius and a Level 1 ambient shadow.