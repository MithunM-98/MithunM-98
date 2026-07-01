# NC-AFM qPlus Schematic

Publication-quality vector schematic for non-contact AFM with a qPlus quartz tuning-fork sensor and CO-functionalized tip.

## Outputs

| File | Format | Use |
|------|--------|-----|
| `figures/nc_afm_qplus_schematic.svg` | SVG | Editable vector (Keynote, PowerPoint, Inkscape) |
| `figures/nc_afm_qplus_schematic.pdf` | PDF | LaTeX / print |
| `figures/nc_afm_qplus_schematic.png` | PNG | Quick preview (300 dpi) |

## Regenerate

```bash
pip install -r requirements.txt
python3 scripts/create_nc_afm_schematic.py
```

## Schematic elements

- **qPlus sensor**: fixed mount, paired quartz prongs, piezoelectric electrodes, free prong with metal apex
- **CO tip**: carbon bonded to apex, oxygen pointing toward sample (C-down orientation)
- **Laser / detector**: beam deflection monitoring of prong oscillation
- **Sample**: terrace surface with target adatom
- **Force interaction**: attractive (van der Waals) and repulsive (Pauli) contributions, with \(\Delta f \propto F_z\) annotation
