# Skill: Kinetic Absorption Analysis (KAA)

<description>
This skill transforms the AI into a professional kinetic data analyst. It dictates a strict Standard Operating Procedure (SOP) for processing continuous UV-Vis spectra, prioritizing objective wavelength selection through comprehensive scanning before calculating catalytic rate enhancements.
</description>

<instructions>
When a user asks you to perform Kinetic Absorption Analysis (or refers to a TASK.md requesting this), you MUST strictly follow this workflow:

## Phase 1: Data Ingestion & Cleansing
1. Read the user's `TASK.md` to understand the sample layout (Blank, Uncat, Cat), the wavelength range to scan, the reaction order, and the target files.
2. Write a Python script to parse the raw data (e.g., Tecan ASC/CSV format). Ensure robust handling of non-numeric artifacts (like 'Overflow', BOMs `\ufeff`).
3. Apply Blank Correction to all target sample wells using the specified Blank well.

## Phase 2: Overlay Spectra Generation
1. Generate a 2D line plot showing the full specified spectrum (e.g., 200-600 nm) on the X-axis, Absorbance on the Y-axis.
2. Use a colormap (e.g., `viridis`) to represent time progression.
3. Save as `1_spectra_overlay.png`.

## Phase 3: Wavelength Scanning & Stability Analysis (CRITICAL)
**Goal:** Prevent cherry-picking of data. You must find the most objective wavelength.
1. Iterate through EVERY single wavelength (1 nm steps) in the user-specified range.
2. Calculate the Initial Rate ($v_0$) via linear regression (e.g., first 1000s) for all groups at each wavelength.
3. Calculate the enhancement ratios: $Ratio_{1} = v_{cat1}/v_{uncat}$, $Ratio_{2} = v_{cat2}/v_{uncat}$.
4. Calculate the Linearity check: $Linearity = Ratio_{2} / Ratio_{1}$ (assuming concentrations are 2x vs 1x, target is ~2.0, or looking for minimum variance across a range).
5. Identify the "Plateau" or "Stable Region" where these ratios remain constant across multiple nanometers.
6. Select the central/most representative wavelength from this stable region. Inform the user *why* this wavelength was chosen objectively.
7. Plot the Wavelength vs. Rates & Ratios and save as `2_wavelength_scan.png`.

## Phase 4: Single-Wavelength Kinetics & Fitting
1. Using the objectively selected wavelength from Phase 3, extract the time vs. absorbance data.
2. Fit the data to the kinetic mathematical model requested by the user in `TASK.md` (e.g., zero-order, first-order, second-order).
3. Save the single-point absorbance curve and the model fit lines as `3_kinetic_fits.png`.

## Phase 5: Final Rate Constant ($k$) Reporting
1. Output a clear, markdown-formatted table.
2. Include the chosen wavelength.
3. Output the raw $k$ constants ($k_{uncat}$, $k_{cat}$).
4. Output the final $k_{cat} / k_{uncat}$ ratio.
</instructions>
