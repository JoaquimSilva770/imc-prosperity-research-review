# Round 5 product families

I grouped the 50 products by name, then compared their returns across days 2 to 4. Each product name combines the family and the suffix shown below. The averages come from the [family summary](family_summary.csv).

| Family | Product suffixes | Spread | Top depth | Mid-change volatility | Within-family return correlation |
|---|---|---:|---:|---:|---:|
| `GALAXY_SOUNDS` | BLACK_HOLES, DARK_MATTER, PLANETARY_RINGS, SOLAR_FLAMES, SOLAR_WINDS | 13.725 | 36.513 | 10.847646 | 0.0040 |
| `MICROCHIP` | CIRCLE, OVAL, RECTANGLE, SQUARE, TRIANGLE | 8.790 | 13.660 | 14.010829 | 0.0062 |
| `OXYGEN_SHAKE` | CHOCOLATE, EVENING_BREATH, GARLIC, MINT, MORNING_BREATH | 12.895 | 36.513 | 10.774502 | 0.0071 |
| `PANEL` | 1X2, 1X4, 2X2, 2X4, 4X4 | 9.399 | 25.786 | 9.875962 | 0.0044 |
| `PEBBLES` | L, M, S, XL, XS | 12.814 | 25.210 | 18.109222 | -0.1961 |
| `ROBOT` | DISHES, IRONING, LAUNDRY, MOPPING, VACUUMING | 7.126 | 15.861 | 11.685414 | -0.0012 |
| `SLEEP_POD` | COTTON, LAMB_WOOL, NYLON, POLYESTER, SUEDE | 9.652 | 22.084 | 11.064504 | 0.0027 |
| `SNACKPACK` | CHOCOLATE, PISTACHIO, RASPBERRY, STRAWBERRY, VANILLA | 16.787 | 58.991 | 6.910266 | -0.1600 |
| `TRANSLATOR` | ASTRO_BLACK, ECLIPSE_CHARCOAL, GRAPHITE_MIST, SPACE_GRAY, VOID_BLUE | 8.781 | 22.931 | 9.938633 | 0.0045 |
| `UV_VISOR` | AMBER, MAGENTA, ORANGE, RED, YELLOW | 13.129 | 36.518 | 10.340936 | 0.0060 |

PEBBLES and SNACKPACK had the strongest negative correlations. For the other eight families the average was close to zero. A family average can still hide a strongly related pair, so I also checked [individual correlations](correlation_stability.csv).
