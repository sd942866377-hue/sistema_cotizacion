# Design System Strategy: Vigilant Sophistication

## 1. Overview & Creative North Star: "The Digital Sentinel"
The Creative North Star for this design system is **"The Digital Sentinel."** We are moving away from the "utility-grade" look of traditional security websites toward a high-end, editorial experience that feels both impenetrable and effortless. 

This system breaks the standard "corporate grid" by leveraging **Commanding Asymmetry**. By utilizing heavy, oversized typography against expansive white space and overlapping deep-black elements with the signature Prosegur yellow, we create a sense of focused authority. The UI should not feel like a website; it should feel like a high-tech command center—premium, intentional, and reassuringly robust.

---

## 2. Colors: Tonal Authority
We treat color not as decoration, but as a hierarchy of security. The interaction between the high-energy `primary` (Yellow) and the grounding `on_background` (Black) creates a high-contrast environment that demands attention.

*   **The "No-Line" Rule:** Under no circumstances are 1px solid borders to be used for sectioning. Structural definition is achieved through background shifts. For example, a `surface_container_low` section should sit directly against a `surface` background. The transition of tone is the boundary.
*   **Surface Hierarchy & Nesting:** Use surface tiers to create "Security Zones." 
    *   **Zone 0 (Foundation):** `surface` (#fcf9f8).
    *   **Zone 1 (Information):** `surface_container_low` for secondary content.
    *   **Zone 2 (Action):** `surface_container_highest` for critical user interaction modules (like the Quote Generator).
*   **The "Glass & Gradient" Rule:** To avoid a flat, "budget" feel, floating utility panels should utilize Glassmorphism. Use `surface_container_lowest` at 80% opacity with a `24px` backdrop blur.
*   **Signature Textures:** Main CTAs should not be flat. Use a subtle linear gradient from `primary_fixed` to `primary` at a 135-degree angle to give the yellow a "metallic" or "carbon-fiber" depth.

---

## 3. Typography: The Editorial Guard
Our typography pairs the architectural strength of **Manrope** for displays with the hyper-legible precision of **Inter** for data and functional text.

*   **Display-LG (Manrope, 3.5rem):** Reserved for high-impact value propositions. Use tight letter-spacing (-0.02em) to create a "wall of text" effect that feels solid and unshakeable.
*   **Headline-MD (Manrope, 1.75rem):** Used for section headers. In the Quote Generator, these should be paired with `primary` (Yellow) accents (like a 4px vertical bar to the left) to draw the eye instantly.
*   **Body-LG (Inter, 1rem):** Our standard for trust-building copy. It provides the "clean" feel requested, ensuring high-security details are never obscured.
*   **Label-MD (Inter, 0.75rem):** Always in `secondary` or `on_surface_variant` to keep the UI quiet until the user needs specific data.

---

## 4. Elevation & Depth: Tonal Layering
Traditional shadows are a sign of "off-the-shelf" design. In this system, we use **Tonal Layering** to convey importance.

*   **The Layering Principle:** Place a `surface_container_lowest` card (Pure White) on a `surface_container_low` background. This creates a "soft lift" that feels natural and premium.
*   **Ambient Shadows:** For "floating" elements like floating action buttons or modal quote previews, use an extra-diffused shadow: `box-shadow: 0 20px 40px rgba(27, 27, 27, 0.06)`. This mimics soft gallery lighting rather than harsh digital shadows.
*   **The "Ghost Border" Fallback:** If a border is required for input clarity, use `outline_variant` at 15% opacity. High-contrast black borders are strictly forbidden as they clutter the visual field.

---

## 5. Components: Precision Engineered

### Buttons
*   **Primary:** `primary_container` (Yellow) background with `on_primary_container` text. No border. Use `md` (0.375rem) roundedness.
*   **Secondary:** `surface_container_highest` background. It should feel like it's carved out of the page.
*   **Tertiary:** Text only in `primary` with a `2px` underline that expands on hover.

### Input Fields (The Quote Generator)
*   **State Styling:** Fields use `surface_container_low` as a background. Upon focus, the background shifts to `surface_container_lowest` (bright white) and a `2px` "Ghost Border" of `primary` appears. 
*   **Validation:** Error states use `error` (#ba1a1a) but only for the helper text and a subtle 2px bottom-accent—never outline the entire box in red, which induces panic.

### Cards & Lists
*   **No Dividers:** Lists within the quote summary must use vertical white space (from the `1.5rem` spacing scale) or a 50% opacity `surface_variant` background on alternating rows.

### Signature Component: The "Security Progress Rail"
A custom vertical stepper for the quote generator using `primary` yellow for completed steps and a semi-transparent `outline_variant` for upcoming steps, creating a sense of a "secure journey."

---

## 6. Do's and Don'ts

### Do:
*   **Do** use extreme white space. A high-security feel comes from the confidence to leave parts of the screen empty.
*   **Do** use "In-Context" help. Place `label-sm` tips directly under inputs in `secondary` color.
*   **Do** overlap elements. Having a high-quality product image of a security camera slightly overlapping a `primary_container` color block creates an award-winning editorial feel.

### Don't:
*   **Don't** use 1px solid black borders. It makes the UI look like an Excel sheet.
*   **Don't** use pure black (#000000) for text. Use `on_background` (#1b1b1b) for a softer, more expensive-looking contrast.
*   **Don't** use standard "Success" green. Use the `tertiary` (#006a69) teal for a more sophisticated, "tech-safe" affirmation.