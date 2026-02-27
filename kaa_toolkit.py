import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

class KAAToolkit:
    """
    Kinetic Absorption Analysis Toolkit.
    Provides reusable modules for parsing, scanning, and fitting UV-Vis data.
    """
    
    @staticmethod
    def parse_tecan_matrix(file_path):
        """Parses a Tecan ASC/CSV file where rows contain time and columns contain wavelengths."""
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        wells_data = {}
        current_well = None
        header = None
        for line in lines:
            if 'Time [s]' in line:
                parts = line.strip().split('	')
                current_well = parts[0].replace('\ufeff', '')
                header = parts[1:]
                wells_data[current_well] = []
            elif current_well and line.strip() and line.split('	')[0].isdigit():
                parts = line.strip().split('	')
                vals = []
                for p in parts[1:]:
                    if p == 'Overflow':
                        vals.append(np.nan)
                    else:
                        try:
                            vals.append(float(p))
                        except:
                            vals.append(np.nan)
                wells_data[current_well].append(vals)
        for well in wells_data:
            wells_data[well] = pd.DataFrame(wells_data[well], columns=header)
        return wells_data

    @staticmethod
    def scan_wavelengths(wells_data, blank_well, uncat_well, cat_wells, wl_range, time_limit=1000):
        """
        Scans a wavelength range to find stable regions using initial rate.
        cat_wells should be a dict: {'1x': ['A2', 'A3'], '2x': ['A4', 'A5']}
        """
        results = []
        blank_df = wells_data[blank_well]
        
        for wl in [str(w) for w in wl_range]:
            if wl not in blank_df.columns:
                continue
                
            rates = {}
            # Calc rate for all involved wells
            all_involved = [uncat_well] + [w for lst in cat_wells.values() for w in lst]
            
            for well in all_involved:
                df = wells_data[well]
                t = df['Time [s]'].values
                y = (df[wl] - blank_df[wl]).values
                mask = (~np.isnan(y)) & (t <= time_limit)
                t_init = t[mask]
                y_init = y[mask]
                
                if len(t_init) > 2:
                    slope, _ = np.polyfit(t_init, y_init, 1)
                    rates[well] = slope
                else:
                    rates[well] = np.nan
            
            # Aggregate
            v_u = rates.get(uncat_well, np.nan)
            res_row = {'wavelength': int(wl), 'v_uncat': v_u}
            
            for cat_label, well_list in cat_wells.items():
                v_cat_avg = np.nanmean([rates.get(w, np.nan) for w in well_list])
                res_row[f'v_{cat_label}'] = v_cat_avg
                res_row[f'ratio_{cat_label}'] = v_cat_avg / v_u if v_u != 0 else np.nan
                
            results.append(res_row)
            
        return pd.DataFrame(results)

    @staticmethod
    def second_order_model(t, Abs0, dAbs, k_prime):
        """Abs = Abs0 + dAbs * (k_prime * t) / (1 + k_prime * t)"""
        return Abs0 + dAbs * (k_prime * t) / (1 + k_prime * t)
