
# Counts items one by one because the project avoids using len().
def manual_len(items):
    """Count items in a list or string without using len()."""
    count = 0
    for _ in items:
        count = count + 1
    return count
# Compares two values and returns the smaller one without using min().
def manual_min(a, b):
    """Return the smaller of two numbers without using min()."""
    if a < b:
        return a
    return b
# Compares two values and returns the larger one without using max().
def manual_max(a, b):
    """Return the larger of two numbers without using max()."""
    if a > b:
        return a
    return b


# Makes a negative number positive while keeping positive numbers unchanged.
def manual_abs(x):
    """Return absolute value of a number without using abs()."""
    if x < 0:
        return -x
    return x


# Keeps a value inside a permitted range (below the limit or above the limit is corrected).
def manual_clamp(val, low, high):
    """Clamp a value between low and high manually."""
    if val < low:
        return low
    if val > high:
        return high
    return val


# Creates a decimal factor (10, 100, etc.) and uses it to round the value manually.
def manual_round(val, decimals=2):
    """Round a float manually using arithmetic (no built-in round())."""
    factor = 1
    i = 0
    while i < decimals:
        factor = factor * 10
        i = i + 1
    if val >= 0:
        return int(val * factor + 0.5) / factor
    return -int((-val) * factor + 0.5) / factor


# Keeps asking until the user enters text instead of leaving the input blank.
def get_non_empty_str(prompt):
    """Prompt until user enters a non-empty string."""
    while True:
        text = input(prompt).strip()
        if manual_len(text) > 0:
            return text
        print("  [!] Input cannot be empty. Please try again.")


# Checks that numeric input is valid and, when limits are given, falls inside the allowed range.
def get_valid_float(prompt, min_val=None, max_val=None, allow_zero=True):
    """Prompt until user enters a valid float within optional bounds."""
    while True:
        raw = input(prompt).strip()
        try:
            val = float(raw)
        except ValueError:
            print("  [!] Please enter a valid number.")
            continue

        if not allow_zero and val == 0:
            print("  [!] Value cannot be zero.")
            continue
        if min_val is not None and val < min_val:
            print("  [!] Value must be at least " + str(min_val) + ".")
            continue
        if max_val is not None and val > max_val:
            print("  [!] Value must be at most " + str(max_val) + ".")
            continue
        return val


# Similar to the float validator, but accepts whole numbers only.
def get_valid_int(prompt, min_val=None, max_val=None):
    """Prompt until user enters a valid integer within optional bounds."""
    while True:
        raw = input(prompt).strip()
        try:
            val = int(raw)
        except ValueError:
            print("  [!] Please enter a valid whole number.")
            continue

        if min_val is not None and val < min_val:
            print("  [!] Value must be at least " + str(min_val) + ".")
            continue
        if max_val is not None and val > max_val:
            print("  [!] Value must be at most " + str(max_val) + ".")
            continue
        return val


# Removes characters that could break the pipe-separated format used in the save file.
def clean_text_for_file(text):
    """Replace pipe/newline characters so text-file records stay intact."""
    cleaned = ""
    for ch in str(text):
        if ch == "|" or ch == "\n" or ch == "\r":
            cleaned = cleaned + " "
        else:
            cleaned = cleaned + ch
    return cleaned


# Separates a line into fields manually whenever the chosen separator is found.
def split_by_char(line, sep):
    """Split a string by a separator character manually."""
    parts = []
    current = ""
    for ch in line:
        if ch == sep:
            parts.append(current)
            current = ""
        else:
            current = current + ch
    parts.append(current)
    return parts


# ==============================================================================
# MODULE 1: USER PROFILE MANAGEMENT
# ==============================================================================

# Handles the household details and lets the user change whether grid electricity is available.
def manage_user_profile(profile):
    """Create or view the household profile."""
    while True:
        print("\n--- MODULE 1: USER PROFILE MANAGEMENT ---")
        print("1. View Household Profile")
        print("2. Create / Update Household Profile")
        print("3. Toggle Grid Availability Status")
        print("0. Back to Main Menu")
        choice = input("Select option: ").strip()

        if choice == "1":
            print("\n  User Name      : " + profile["user_name"])
            print("  Household Name : " + profile["household_name"])
            print("  City / Area    : " + profile["location"])
            print("  Grid Status    : " + ("ONLINE" if profile["grid_online"] else "OFFLINE (Load-Shedding)"))
        elif choice == "2":
            profile["user_name"] = get_non_empty_str("  Enter your name: ")
            profile["household_name"] = get_non_empty_str("  Enter household name: ")
            profile["location"] = get_non_empty_str("  Enter city/area: ")
            grid_in = input("  Is grid power currently ONLINE? (y/n): ").strip().lower()
            profile["grid_online"] = (grid_in == "y" or grid_in == "yes")
            print("  [+] Profile updated successfully.")
        elif choice == "3":
            profile["grid_online"] = not profile["grid_online"]
            status_str = "ONLINE" if profile["grid_online"] else "OFFLINE"
            print("  [+] Grid status switched to: " + status_str)
        elif choice == "0":
            break
        else:
            print("  [!] Invalid option.")


# ==============================================================================
# MODULE 2: BATTERY REGISTRATION
# ==============================================================================

# Collects the battery's technical specifications so later calculations use the household's actual battery.
def register_battery(battery):
    """Register or update battery specifications."""
    print("\n--- MODULE 2: BATTERY REGISTRATION ---")
    print("Current: " + str(battery["voltage"]) + "V, "
          + str(battery["rated_ah"]) + "Ah, Age "
          + str(battery["age_years"]) + " yrs, SOH "
          + str(battery["soh_percent"]) + "%, Discharge Limit "
          + str(battery["discharge_limit_percent"]) + "%")

    update = input("Do you want to update battery specs? (y/n): ").strip().lower()
    if update != "y" and update != "yes":
        return

    battery["voltage"] = get_valid_float("  Enter Battery Voltage (e.g., 12, 24, 48): ", min_val=1.0)
    battery["rated_ah"] = get_valid_float("  Enter Rated Capacity (Ah): ", min_val=1.0)
    battery["age_years"] = get_valid_float("  Enter Battery Age (years): ", min_val=0.0)
    battery["soh_percent"] = get_valid_float("  Enter Estimated State of Health - SOH (0-100%): ", min_val=1.0, max_val=100.0)
    battery["discharge_limit_percent"] = get_valid_float("  Enter Usable Discharge Limit (e.g., 50 for 50% DoD): ", min_val=10.0, max_val=100.0)
    battery["inverter_efficiency"] = get_valid_float("  Enter Inverter Efficiency (0.50 to 1.00, e.g., 0.85): ", min_val=0.5, max_val=1.0)
    print("  [+] Battery specifications registered.")


# ==============================================================================
# MODULE 3: BATTERY CAPACITY & HEALTH ANALYZER
# ==============================================================================

# Converts battery health and discharge limit percentages into usable capacity and energy.
def analyze_battery_health(battery):
    """Compute effective capacity, capacity loss, usable energy, and health tier."""
    soh_fraction = battery["soh_percent"] / 100.0
    dod_fraction = battery["discharge_limit_percent"] / 100.0

    # SOH is the percentage of original capacity the battery can still hold.
    effective_ah = battery["rated_ah"] * soh_fraction
    capacity_loss_ah = battery["rated_ah"] - effective_ah
    # Only the allowed discharge percentage is treated as usable capacity.
    usable_ah = effective_ah * dod_fraction
    # Voltage multiplied by amp-hours gives the available energy in watt-hours.
    usable_wh = battery["voltage"] * usable_ah
    effective_wh = battery["voltage"] * effective_ah

    soh = battery["soh_percent"]
    if soh >= 85.0:
        tier = "Healthy"
    elif soh >= 65.0:
        tier = "Moderate"
    elif soh >= 40.0:
        tier = "Degraded"
    else:
        tier = "Critical (Replace Soon)"

    return {
        "effective_ah": effective_ah,
        "capacity_loss_ah": capacity_loss_ah,
        "usable_ah": usable_ah,
        "usable_wh": usable_wh,
        "effective_wh": effective_wh,
        "health_tier": tier
    }


# Shows the calculated battery condition in a readable form.
def display_battery_analysis(battery):
    """Print battery capacity & health analysis."""
    res = analyze_battery_health(battery)
    print("\n--- MODULE 3: BATTERY CAPACITY & HEALTH ANALYZER ---")
    print("  Rated Capacity     : " + f"{battery['rated_ah']:.2f}" + " Ah (" + str(battery["voltage"]) + "V)")
    print("  Effective Capacity : " + f"{res['effective_ah']:.2f}" + " Ah (SOH: " + f"{battery['soh_percent']:.1f}" + "%)")
    print("  Capacity Loss      : " + f"{res['capacity_loss_ah']:.2f}" + " Ah")
    print("  Usable Capacity    : " + f"{res['usable_ah']:.2f}" + " Ah (" + f"{battery['discharge_limit_percent']:.0f}" + "% DoD)")
    print("  Usable Energy      : " + f"{res['usable_wh']:.2f}" + " Wh")
    print("  Health Condition   : " + res["health_tier"])


# ==============================================================================
# MODULE 4: SOLAR SYSTEM CONFIGURATION
# ==============================================================================

# Provides preset weather factors that estimate how much solar power is available.
def get_weather_profiles():
    """Return standard weather efficiency profiles as a list of dictionaries."""
    return [
        {"name": "Sunny", "factor": 0.85},
        {"name": "Partly Cloudy", "factor": 0.50},
        {"name": "Overcast / Cloudy", "factor": 0.20},
        {"name": "Night", "factor": 0.00}
    ]


# Reduces the panel's rated power according to the selected weather factor.
def calculate_solar_output_w(solar):
    """Calculate active solar output in Watts."""
    return solar["panel_watts"] * solar["weather_factor"]


# Lets the user enter panel capacity, sunlight hours, and the current weather condition.
def configure_solar_system(solar):
    """Configure solar panel capacity, peak sun hours, and weather profile."""
    print("\n--- MODULE 4: SOLAR SYSTEM CONFIGURATION ---")
    print("Current: " + str(solar["panel_watts"]) + "W panels, "
          + str(solar["peak_sun_hours"]) + " peak sun hrs, Weather: "
          + solar["weather_name"] + " (Factor: " + str(solar["weather_factor"]) + ")")

    update = input("Do you want to update solar settings? (y/n): ").strip().lower()
    if update != "y" and update != "yes":
        return

    solar["panel_watts"] = get_valid_float("  Enter Solar Panel Capacity (Watts): ", min_val=0.0)
    solar["peak_sun_hours"] = get_valid_float("  Enter Peak Sunlight Hours per day: ", min_val=0.0, max_val=16.0)

    profiles = get_weather_profiles()
    print("\n  Select Weather Condition:")
    idx = 1
    for p in profiles:
        print("    " + str(idx) + ". " + p["name"] + " (Factor: " + str(p["factor"]) + ")")
        idx = idx + 1
    print("    5. Custom Weather Factor")

    w_choice = get_valid_int("  Choice (1-5): ", min_val=1, max_val=5)
    if w_choice <= 4:
        selected = profiles[w_choice - 1]
        solar["weather_name"] = selected["name"]
        solar["weather_factor"] = selected["factor"]
    else:
        solar["weather_name"] = "Custom"
        solar["weather_factor"] = get_valid_float("  Enter custom weather factor (0.0 to 1.0): ", min_val=0.0, max_val=1.0)

    output_w = calculate_solar_output_w(solar)
    print("  [+] Solar updated. Estimated active output: " + f"{output_w:.2f}" + " W")


# ==============================================================================
# MODULE 5: APPLIANCE MANAGEMENT
# ==============================================================================

# Prints the appliance list with each item's quantity, power rating, priority, and daily use.
def display_appliances(appliances):
    """Display all appliances using a manual counter loop."""
    if manual_len(appliances) == 0:
        print("  No appliances registered yet.")
        return
    print("\n  #  | Appliance Name       | Qty | Watts | Priority | Daily Hrs")
    print("  ---+----------------------+-----+-------+----------+----------")
    count = 1
    for app in appliances:
        prio_label = "High(1)" if app["priority"] == 1 else ("Med(2)" if app["priority"] == 2 else "Low(3)")
        print("  " + str(count).ljust(2) + " | "
              + app["name"][:20].ljust(20) + " | "
              + str(app["qty"]).rjust(3) + " | "
              + str(app["watt"]).rjust(5) + " | "
              + prio_label.ljust(8) + " | "
              + f"{app['hours']:.1f}".rjust(8))
        count = count + 1


# Provides the menu for adding, viewing, editing, and removing household appliances.
def manage_appliances(appliances):
    """Add, view, update, or remove appliances."""
    while True:
        print("\n--- MODULE 5: APPLIANCE MANAGEMENT ---")
        print("1. View Appliances")
        print("2. Add Appliance")
        print("3. Update Appliance")
        print("4. Remove Appliance")
        print("0. Back to Main Menu")
        choice = input("Select option: ").strip()

        if choice == "1":
            display_appliances(appliances)
        elif choice == "2":
            name = get_non_empty_str("  Appliance Name: ")
            qty = get_valid_int("  Quantity: ", min_val=1)
            watt = get_valid_float("  Wattage per unit (W): ", min_val=1.0)
            prio = get_valid_int("  Priority (1=Essential/High, 2=Medium, 3=Low): ", min_val=1, max_val=3)
            hrs = get_valid_float("  Estimated Daily Operating Hours (0-24): ", min_val=0.0, max_val=24.0)
            appliances.append({
                "name": name,
                "qty": qty,
                "watt": watt,
                "priority": prio,
                "hours": hrs
            })
            print("  [+] Appliance added.")
        elif choice == "3":
            display_appliances(appliances)
            total = manual_len(appliances)
            if total == 0:
                continue
            idx = get_valid_int("  Enter appliance # to update: ", min_val=1, max_val=total) - 1
            app = appliances[idx]
            print("  Updating: " + app["name"])
            app["qty"] = get_valid_int("  New Quantity: ", min_val=1)
            app["watt"] = get_valid_float("  New Wattage (W): ", min_val=1.0)
            app["priority"] = get_valid_int("  New Priority (1=High, 2=Med, 3=Low): ", min_val=1, max_val=3)
            app["hours"] = get_valid_float("  New Daily Operating Hours (0-24): ", min_val=0.0, max_val=24.0)
            print("  [+] Appliance updated.")
        elif choice == "4":
            display_appliances(appliances)
            total = manual_len(appliances)
            if total == 0:
                continue
            idx = get_valid_int("  Enter appliance # to remove: ", min_val=1, max_val=total) - 1
            removed = appliances.pop(idx)
            print("  [-] Removed: " + removed["name"])
        elif choice == "0":
            break
        else:
            print("  [!] Invalid option.")


# ==============================================================================
# MODULE 6: CONNECTED LOAD CALCULATOR
# ==============================================================================

# Adds the wattage of every appliance, including its quantity, to find the total load.
def calculate_connected_load(appliances):
    """Calculate total connected electrical load in Watts without sum()."""
    total_load = 0.0
    for app in appliances:
        total_load = total_load + (app["qty"] * app["watt"])
    return total_load


# ==============================================================================
# MODULE 7: BACKUP TIME PREDICTOR
# ==============================================================================

# Estimates how long the battery can support the appliances after solar generation is subtracted.
def predict_backup_time(battery, solar, appliances):
    """Estimate backup duration in hours after accounting for solar offset."""
    health = analyze_battery_health(battery)
    usable_wh = health["usable_wh"]
    inv_eff = battery["inverter_efficiency"]
    total_load = calculate_connected_load(appliances)
    solar_w = calculate_solar_output_w(solar)
    # Solar generation offsets the appliance demand; the battery covers the difference.
    net_load = total_load - solar_w

    if total_load <= 0:
        return {
            "usable_wh": usable_wh,
            "total_load": 0.0,
            "solar_w": solar_w,
            "net_load": -solar_w,
            "backup_hours": 999.0,
            "status": "No connected load."
        }

    if net_load <= 0:
        return {
            "usable_wh": usable_wh,
            "total_load": total_load,
            "solar_w": solar_w,
            "net_load": net_load,
            "backup_hours": 999.0,
            "status": "Solar covers 100% of load (Surplus: " + f"{-net_load:.1f}" + " W)."
        }

    # Estimated runtime is available energy after inverter losses divided by the remaining load.
    backup_hours = (usable_wh * inv_eff) / net_load
    return {
        "usable_wh": usable_wh,
        "total_load": total_load,
        "solar_w": solar_w,
        "net_load": net_load,
        "backup_hours": backup_hours,
        "status": "Discharging at net load " + f"{net_load:.1f}" + " W."
    }


# Displays the load, solar contribution, usable battery energy, and estimated backup time.
def display_backup_prediction(battery, solar, appliances):
    """Display Module 6 & Module 7 results."""
    pred = predict_backup_time(battery, solar, appliances)
    print("\n--- MODULE 6 & 7: CONNECTED LOAD & BACKUP TIME PREDICTOR ---")
    print("  Total Connected Load : " + f"{pred['total_load']:.2f}" + " W")
    print("  Active Solar Output  : " + f"{pred['solar_w']:.2f}" + " W (" + solar["weather_name"] + ")")
    print("  Net Battery Load     : " + f"{pred['net_load']:.2f}" + " W")
    print("  Usable Battery Energy: " + f"{pred['usable_wh']:.2f}" + " Wh")
    if pred["backup_hours"] >= 999.0:
        print("  Estimated Backup Time: Unlimited (Solar >= Load)")
    else:
        print("  Estimated Backup Time: " + f"{pred['backup_hours']:.2f}" + " hours")
    print("  Status               : " + pred["status"])


# ==============================================================================
# MODULE 8: LOAD-SHEDDING SCHEDULER
# ==============================================================================

# Stores expected power-cut durations and checks whether the predicted backup can cover them.
def manage_outage_schedules(schedules, battery, solar, appliances):
    """Enter expected outage schedules and compare with predicted backup."""
    while True:
        print("\n--- MODULE 8: LOAD-SHEDDING SCHEDULER ---")
        print("1. View Outage Schedules & Sufficiency Check")
        print("2. Add Outage Schedule")
        print("3. Remove Outage Schedule")
        print("0. Back to Main Menu")
        choice = input("Select option: ").strip()

        if choice == "1":
            if manual_len(schedules) == 0:
                print("  No outage schedules recorded.")
                continue
            pred = predict_backup_time(battery, solar, appliances)
            backup_hrs = pred["backup_hours"]
            count = 1
            for sch in schedules:
                if backup_hrs >= sch["duration_hours"]:
                    verdict = "SUFFICIENT"
                else:
                    shortfall = sch["duration_hours"] - backup_hrs
                    verdict = "INSUFFICIENT (Short by " + f"{shortfall:.2f}" + " hrs)"
                print("  " + str(count) + ". " + sch["title"]
                      + " | Window: " + sch["window"]
                      + " | Duration: " + f"{sch['duration_hours']:.2f}" + " hrs"
                      + " | Status: " + verdict)
                count = count + 1
        elif choice == "2":
            title = get_non_empty_str("  Schedule Label (e.g., Afternoon Outage): ")
            window = get_non_empty_str("  Time Window (e.g., 14:00 - 17:00): ")
            dur = get_valid_float("  Expected Duration (hours): ", min_val=0.1, max_val=24.0)
            schedules.append({"title": title, "window": window, "duration_hours": dur})
            print("  [+] Outage schedule added.")
        elif choice == "3":
            total = manual_len(schedules)
            if total == 0:
                print("  No schedules to remove.")
                continue
            count = 1
            for sch in schedules:
                print("  " + str(count) + ". " + sch["title"] + " (" + str(sch["duration_hours"]) + " hrs)")
                count = count + 1
            idx = get_valid_int("  Enter schedule # to remove: ", min_val=1, max_val=total) - 1
            removed = schedules.pop(idx)
            print("  [-] Removed: " + removed["title"])
        elif choice == "0":
            break
        else:
            print("  [!] Invalid option.")


# ==============================================================================
# MODULE 9 & 10: HYBRID BATTERY DISCHARGE SIMULATOR & DEEP-DISCHARGE DETECTION
# ==============================================================================

# Simulates battery energy changes over time as the household load and solar generation interact.
def run_hybrid_simulation(battery, solar, appliances, discharge_events, sim_hours=None, step_hours=0.5, deep_threshold_pct=25.0, quiet=False):
    """
    Simulate battery charge/discharge interval by interval using a while loop.
    Logs unique deep-discharge state-transition events into discharge_events.
    """
    health = analyze_battery_health(battery)
    effective_wh = health["effective_wh"]
    usable_wh = health["usable_wh"]
    min_allowed_wh = effective_wh - usable_wh
    if min_allowed_wh < 0:
        min_allowed_wh = 0.0
    threshold_wh = effective_wh * (deep_threshold_pct / 100.0)
    if threshold_wh < min_allowed_wh:
        threshold_wh = min_allowed_wh

    total_load = calculate_connected_load(appliances)
    solar_w = calculate_solar_output_w(solar)
    inv_eff = battery["inverter_efficiency"]

    if sim_hours is None:
        sim_hours = get_valid_float("  Enter simulation duration (hours, e.g., 4): ", min_val=0.5, max_val=24.0)

    current_wh = effective_wh
    elapsed = 0.0
    in_deep_discharge = False
    deep_risk_triggered = False
    new_events_count = 0

    if not quiet:
        print("\n--- MODULE 9 & 10: HYBRID BATTERY DISCHARGE SIMULATOR ---")
        print("  Load: " + f"{total_load:.1f}" + "W | Solar: " + f"{solar_w:.1f}" + "W (" + solar["weather_name"] + ")")
        print("  Effective Wh: " + f"{effective_wh:.1f}" + " | Discharge Floor: " + f"{min_allowed_wh:.1f}" + " Wh")
        print("  Deep-Discharge Alert Threshold: " + f"{threshold_wh:.1f}" + " Wh (" + f"{deep_threshold_pct:.0f}" + "%)\n")
        print("  Time(h) | Remaining Wh | Charge % | Event")
        print("  --------+--------------+----------+----------------------------")

    # Advance through the outage in small time intervals and update the battery each time.
    while elapsed < sim_hours:
        net_w = total_load - solar_w
        event_note = "Normal"

        if net_w > 0:
            # Battery supplies net load (accounting for inverter efficiency)
            energy_draw = (net_w / inv_eff) * step_hours
            current_wh = current_wh - energy_draw
            if current_wh <= min_allowed_wh:
                current_wh = min_allowed_wh
                event_note = "Discharge Limit Reached!"
        elif net_w < 0:
            # Solar surplus recharges battery manually capped at effective_wh
            surplus_w = -net_w
            energy_gain = surplus_w * 0.90 * step_hours
            current_wh = current_wh + energy_gain
            if current_wh > effective_wh:
                current_wh = effective_wh
                event_note = "Fully Charged (Capped)"
            else:
                event_note = "Recharging from Solar"

        elapsed = elapsed + step_hours
        pct = (current_wh / effective_wh) * 100.0 if effective_wh > 0 else 0.0

        # Module 10: State-transition flag avoids duplicate alerts per tick
        # This condition records only the moment the battery first enters the warning zone.
        if current_wh <= threshold_wh and not in_deep_discharge:
            in_deep_discharge = True
            deep_risk_triggered = True
            new_events_count = new_events_count + 1
            discharge_events.append({
                "time_hr": elapsed,
                "remaining_wh": current_wh,
                "percent": pct,
                "weather": solar["weather_name"],
                "load_w": total_load
            })
            event_note = "ALERT: Deep-Discharge Crossed!"
        elif current_wh > threshold_wh and in_deep_discharge:
            in_deep_discharge = False
            event_note = "Recovered above threshold"

        if not quiet:
            print("  " + f"{elapsed:.1f}".rjust(7) + " | "
                  + f"{current_wh:.1f}".rjust(12) + " | "
                  + (f"{pct:.1f}" + "%").rjust(8) + " | "
                  + event_note)

        if current_wh <= min_allowed_wh and net_w > 0:
            if not quiet:
                print("  [!] Simulation stopped: battery reached discharge limit at " + f"{elapsed:.1f}" + " hrs.")
            break

    return {
        "simulated_hours": elapsed,
        "ending_wh": current_wh,
        "deep_risk": deep_risk_triggered,
        "new_events": new_events_count
    }


# Shows the recorded moments when battery charge crossed the deep-discharge warning threshold.
def view_discharge_events(discharge_events):
    """Display logged deep-discharge crossing events (Module 10)."""
    print("\n--- MODULE 10: DEEP-DISCHARGE EVENT HISTORY ---")
    if manual_len(discharge_events) == 0:
        print("  No deep-discharge events recorded.")
        return
    count = 1
    for ev in discharge_events:
        print("  " + str(count) + ". At " + f"{ev['time_hr']:.1f}" + " hrs | Remaining: "
              + f"{ev['remaining_wh']:.1f}" + " Wh (" + f"{ev['percent']:.1f}" + "%) | Load: "
              + f"{ev['load_w']:.1f}" + "W | Weather: " + ev["weather"])
        count = count + 1


# ==============================================================================
# MODULE 11 & 12: GREEN METER TRACKER & TARIFF / NET CREDIT ESTIMATOR
# ==============================================================================

# Totals exported and imported electricity units and calculates the net unit balance.
def calculate_green_meter_totals(green_logs):
    """Accumulate total exported and imported kWh manually without sum()."""
    total_exp = 0.0
    total_imp = 0.0
    for entry in green_logs:
        total_exp = total_exp + entry["exported_kwh"]
        total_imp = total_imp + entry["imported_kwh"]
    return total_exp, total_imp, (total_exp - total_imp)


# Records grid import/export sessions and estimates their cost or credit using entered tariff rates.
def manage_green_meter_and_tariff(profile, solar, appliances, green_logs, tariff):
    """Log bidirectional Green Meter units and estimate net billing in PKR."""
    while True:
        print("\n--- MODULE 11 & 12: GREEN METER TRACKER & TARIFF ESTIMATOR ---")
        print("1. Log New Green Meter Session")
        print("2. View Green Meter Logs & Net Unit Balance")
        print("3. Configure Import/Export Tariff Rates (PKR)")
        print("4. Estimate Net Billing Impact (PKR)")
        print("0. Back to Main Menu")
        choice = input("Select option: ").strip()

        if choice == "1":
            if not profile["grid_online"]:
                print("  [!] Grid is currently OFFLINE. Green Meter only tracks units when Grid is ON.")
                continue
            dur = get_valid_float("  Enter session duration (hours): ", min_val=0.1, max_val=24.0)
            is_peak = input("  Is this Peak Hours? (y/n): ").strip().lower()
            period = "Peak" if (is_peak == "y" or is_peak == "yes") else "Off-Peak"

            total_load = calculate_connected_load(appliances)
            solar_w = calculate_solar_output_w(solar)

            exported_kwh = 0.0
            imported_kwh = 0.0
            if solar_w > total_load:
                exported_kwh = ((solar_w - total_load) * dur) / 1000.0
            elif total_load > solar_w:
                imported_kwh = ((total_load - solar_w) * dur) / 1000.0

            green_logs.append({
                "duration_hr": dur,
                "period": period,
                "exported_kwh": exported_kwh,
                "imported_kwh": imported_kwh
            })
            print("  [+] Logged: Exported " + f"{exported_kwh:.3f}" + " kWh | Imported " + f"{imported_kwh:.3f}" + " kWh (" + period + ")")

        elif choice == "2":
            if manual_len(green_logs) == 0:
                print("  No Green Meter sessions logged.")
                continue
            count = 1
            for entry in green_logs:
                print("  " + str(count) + ". " + f"{entry['duration_hr']:.1f}" + " hrs (" + entry["period"] + ")"
                      + " | Exported: " + f"{entry['exported_kwh']:.3f}" + " kWh"
                      + " | Imported: " + f"{entry['imported_kwh']:.3f}" + " kWh")
                count = count + 1
            exp_t, imp_t, net_t = calculate_green_meter_totals(green_logs)
            print("  ----------------------------------------------------")
            print("  Total Exported : " + f"{exp_t:.3f}" + " kWh")
            print("  Total Imported : " + f"{imp_t:.3f}" + " kWh")
            print("  Net Balance    : " + f"{net_t:.3f}" + " kWh (" + ("Net Credit" if net_t >= 0 else "Net Import") + ")")

        elif choice == "3":
            tariff["import_offpeak_pkr"] = get_valid_float("  Import Off-Peak Rate (PKR/kWh): ", min_val=0.0)
            tariff["import_peak_pkr"] = get_valid_float("  Import Peak Rate (PKR/kWh): ", min_val=0.0)
            tariff["export_pkr"] = get_valid_float("  Export Credit Rate (PKR/kWh): ", min_val=0.0)
            print("  [+] Tariff rates updated.")

        elif choice == "4":
            total_import_cost = 0.0
            total_export_credit = 0.0
            for entry in green_logs:
                if entry["period"] == "Peak":
                    rate_in = tariff["import_peak_pkr"]
                else:
                    rate_in = tariff["import_offpeak_pkr"]
                total_import_cost = total_import_cost + (entry["imported_kwh"] * rate_in)
                total_export_credit = total_export_credit + (entry["exported_kwh"] * tariff["export_pkr"])

            net_bill = total_import_cost - total_export_credit
            print("\n  Import Cost   : PKR " + f"{total_import_cost:.2f}")
            print("  Export Credit : PKR " + f"{total_export_credit:.2f}")
            if net_bill > 0:
                print("  Net Payable   : PKR " + f"{net_bill:.2f}")
            elif net_bill < 0:
                print("  Net Credit    : PKR " + f"{-net_bill:.2f}")
            else:
                print("  Net Balance   : PKR 0.00 (Break-even)")
        elif choice == "0":
            break
        else:
            print("  [!] Invalid option.")


# ==============================================================================
# MODULE 13: APPLIANCE PRIORITY ADVISER (Manual Load-Shedding Loop)
# ==============================================================================

# Suggests which lower-priority appliances to switch off until the backup target is achievable.
def run_priority_adviser(battery, solar, appliances):
    """
    Iteratively shed lowest-priority appliances without min()/sorted()
    until predicted backup meets the expected outage duration.
    """
    print("\n--- MODULE 13: APPLIANCE PRIORITY ADVISER ---")
    if manual_len(appliances) == 0:
        print("  No appliances registered.")
        return

    target_hours = get_valid_float("  Enter expected outage duration (hours): ", min_val=0.1, max_val=24.0)
    pred = predict_backup_time(battery, solar, appliances)
    if pred["backup_hours"] >= target_hours:
        print("  [+] Current setup already meets target (" + f"{pred['backup_hours']:.2f}" + " hrs >= " + f"{target_hours:.2f}" + " hrs). No shedding needed!")
        return

    # Copy appliance list manually so original list stays untouched
    remaining = []
    for app in appliances:
        remaining.append({
            "name": app["name"],
            "qty": app["qty"],
            "watt": app["watt"],
            "priority": app["priority"],
            "hours": app["hours"]
        })

    shed_list = []
    while manual_len(remaining) > 0:
        # Manually find lowest priority item (highest priority number; tie-break highest total watts)
        worst_idx = 0
        i = 1
        total_rem = manual_len(remaining)
        while i < total_rem:
            curr = remaining[i]
            worst = remaining[worst_idx]
            curr_w = curr["qty"] * curr["watt"]
            worst_w = worst["qty"] * worst["watt"]
            if curr["priority"] > worst["priority"]:
                worst_idx = i
            elif curr["priority"] == worst["priority"] and curr_w > worst_w:
                worst_idx = i
            i = i + 1

        removed = remaining.pop(worst_idx)
        shed_list.append(removed)
        new_pred = predict_backup_time(battery, solar, remaining)

        print("  -> Turn OFF: " + removed["name"] + " (Priority " + str(removed["priority"]) + ", "
              + f"{removed['qty'] * removed['watt']:.0f}" + "W)"
              + " | New Backup: " + ("Unlimited" if new_pred["backup_hours"] >= 999 else f"{new_pred['backup_hours']:.2f} hrs"))

        if new_pred["backup_hours"] >= target_hours:
            print("\n  [+] Target met! Keep these appliances ON:")
            for keep in remaining:
                print("      - " + keep["name"] + " (" + str(keep["qty"]) + "x " + str(keep["watt"]) + "W)")
            return

    print("\n  [!] Even after shedding all appliances, target could not be met.")


# ==============================================================================
# MODULE 14: SCENARIO COMPARISON (SURVIVAL TEST)
# ==============================================================================

# Saves household setups and compares their estimated performance under different conditions.
def manage_scenarios(battery, solar, appliances, discharge_events, green_logs, scenarios):
    """Save current household state as a scenario and compare two scenarios side by side."""
    while True:
        print("\n--- MODULE 14: SCENARIO COMPARISON (SURVIVAL TEST) ---")
        print("1. Save Current Setup as a Scenario")
        print("2. Compare Two Saved Scenarios Side by Side")
        print("3. View All Saved Scenarios")
        print("0. Back to Main Menu")
        choice = input("Select option: ").strip()

        if choice == "1":
            name = get_non_empty_str("  Scenario Name (e.g., Daytime Cloudy vs Night): ")
            test_hrs = get_valid_float("  Outage Test Duration (hours): ", min_val=0.5, max_val=24.0)
            pred = predict_backup_time(battery, solar, appliances)
            sim = run_hybrid_simulation(battery, solar, appliances, discharge_events, sim_hours=test_hrs, quiet=True)
            _, _, net_kwh = calculate_green_meter_totals(green_logs)
            scenarios.append({
                "name": name,
                "weather": solar["weather_name"],
                "load_w": pred["total_load"],
                "solar_w": pred["solar_w"],
                "backup_hrs": pred["backup_hours"],
                "deep_risk": sim["deep_risk"],
                "net_kwh": net_kwh
            })
            print("  [+] Scenario '" + name + "' saved.")

        elif choice == "2":
            total = manual_len(scenarios)
            if total < 2:
                print("  [!] Please save at least 2 scenarios first.")
                continue
            count = 1
            for sc in scenarios:
                print("  " + str(count) + ". " + sc["name"] + " (" + sc["weather"] + ")")
                count = count + 1
            idx1 = get_valid_int("  Select First Scenario #: ", min_val=1, max_val=total) - 1
            idx2 = get_valid_int("  Select Second Scenario #: ", min_val=1, max_val=total) - 1
            s1 = scenarios[idx1]
            s2 = scenarios[idx2]

            print("\n  === SIDE-BY-SIDE SCENARIO COMPARISON ===")
            print("  Metric            | " + s1["name"][:18].ljust(18) + " | " + s2["name"][:18].ljust(18))
            print("  ------------------+--------------------+-------------------")
            print("  Weather           | " + s1["weather"][:18].ljust(18) + " | " + s2["weather"][:18].ljust(18))
            print("  Connected Load    | " + (f"{s1['load_w']:.1f} W").ljust(18) + " | " + (f"{s2['load_w']:.1f} W").ljust(18))
            print("  Solar Output      | " + (f"{s1['solar_w']:.1f} W").ljust(18) + " | " + (f"{s2['solar_w']:.1f} W").ljust(18))
            b1 = "Unlimited" if s1["backup_hrs"] >= 999 else f"{s1['backup_hrs']:.2f} hrs"
            b2 = "Unlimited" if s2["backup_hrs"] >= 999 else f"{s2['backup_hrs']:.2f} hrs"
            print("  Backup Hours      | " + b1.ljust(18) + " | " + b2.ljust(18))
            r1 = "YES (Risk)" if s1["deep_risk"] else "NO (Safe)"
            r2 = "YES (Risk)" if s2["deep_risk"] else "NO (Safe)"
            print("  Deep-Discharge    | " + r1.ljust(18) + " | " + r2.ljust(18))
            print("  Green Meter Net   | " + (f"{s1['net_kwh']:.2f} kWh").ljust(18) + " | " + (f"{s2['net_kwh']:.2f} kWh").ljust(18))

            if s1["backup_hrs"] > s2["backup_hrs"]:
                print("  Winner (Runtime)  : " + s1["name"])
            elif s2["backup_hrs"] > s1["backup_hrs"]:
                print("  Winner (Runtime)  : " + s2["name"])
            else:
                print("  Winner (Runtime)  : Tie")

        elif choice == "3":
            if manual_len(scenarios) == 0:
                print("  No scenarios saved.")
                continue
            count = 1
            for sc in scenarios:
                b_str = "Unlimited" if sc["backup_hrs"] >= 999 else f"{sc['backup_hrs']:.2f} hrs"
                print("  " + str(count) + ". " + sc["name"] + " | " + sc["weather"]
                      + " | Load: " + f"{sc['load_w']:.0f}" + "W | Backup: " + b_str)
                count = count + 1
        elif choice == "0":
            break
        else:
            print("  [!] Invalid option.")


# ==============================================================================
# MODULE 17: DAILY ENERGY CONSUMPTION PLANNER
# ==============================================================================

# Calculates each appliance's daily energy use and manually ranks the biggest consumers.
def calculate_daily_consumption(appliances):
    """Calculate appliance-wise and total daily kWh without sum() or sorted()."""
    records = []
    total_kwh = 0.0
    for app in appliances:
        kwh = (app["watt"] * app["qty"] * app["hours"]) / 1000.0
        total_kwh = total_kwh + kwh
        records.append({
            "name": app["name"],
            "qty": app["qty"],
            "watt": app["watt"],
            "hours": app["hours"],
            "kwh": kwh
        })

    # Manual selection sort (descending by kWh) to rank high-consumption appliances
    n = manual_len(records)
    i = 0
    while i < n:
        max_idx = i
        j = i + 1
        while j < n:
            if records[j]["kwh"] > records[max_idx]["kwh"]:
                max_idx = j
            j = j + 1
        temp = records[i]
        records[i] = records[max_idx]
        records[max_idx] = temp
        i = i + 1

    return records, total_kwh


# Presents daily and estimated monthly consumption, starting with the highest-consuming appliance.
def display_daily_consumption_planner(appliances):
    """Display ranked daily and monthly household energy consumption."""
    records, total_kwh = calculate_daily_consumption(appliances)
    print("\n--- MODULE 17: DAILY ENERGY CONSUMPTION PLANNER ---")
    if manual_len(records) == 0:
        print("  No appliances registered.")
        return

    print("  Rank | Appliance            | Daily kWh | Monthly kWh (30d)")
    print("  -----+----------------------+-----------+------------------")
    rank = 1
    for rec in records:
        print("  " + str(rank).rjust(4) + " | "
              + rec["name"][:20].ljust(20) + " | "
              + f"{rec['kwh']:.2f}".rjust(9) + " | "
              + f"{rec['kwh'] * 30.0:.2f}".rjust(17))
        rank = rank + 1

    print("  ---------------------------------------------------------------")
    print("  Total Daily Consumption   : " + f"{total_kwh:.2f}" + " kWh")
    print("  Total Monthly Consumption : " + f"{total_kwh * 30.0:.2f}" + " kWh")
    print("  Highest Consumer          : " + records[0]["name"] + " (" + f"{records[0]['kwh']:.2f}" + " kWh/day)")


# ==============================================================================
# MODULE 15: SOLAR PERFORMANCE & EFFICIENCY ANALYZER
# ==============================================================================

# Compares estimated daily solar generation with household consumption under different weather conditions.
def display_solar_performance(solar, appliances):
    """Evaluate daily solar generation vs household consumption across weather profiles."""
    _, daily_load_kwh = calculate_daily_consumption(appliances)
    active_solar_kwh = (solar["panel_watts"] * solar["peak_sun_hours"] * solar["weather_factor"]) / 1000.0
    utilised_kwh = manual_min(active_solar_kwh, daily_load_kwh)
    surplus_kwh = manual_max(0.0, active_solar_kwh - daily_load_kwh)

    print("\n--- MODULE 15: SOLAR PERFORMANCE & EFFICIENCY ANALYZER ---")
    print("  Current Weather (" + solar["weather_name"] + "):")
    print("    Daily Solar Generation : " + f"{active_solar_kwh:.2f}" + " kWh")
    print("    Daily Household Load   : " + f"{daily_load_kwh:.2f}" + " kWh")
    print("    Utilised Directly      : " + f"{utilised_kwh:.2f}" + " kWh")
    print("    Surplus Available      : " + f"{surplus_kwh:.2f}" + " kWh")

    print("\n  Weather Comparison Table:")
    print("  Weather           | Factor | Daily Gen (kWh) | Self-Sufficiency")
    print("  ------------------+--------+-----------------+-------------------------")
    for prof in get_weather_profiles():
        if prof["factor"] == 0.0:
            continue
        gen = (solar["panel_watts"] * solar["peak_sun_hours"] * prof["factor"]) / 1000.0
        surp = gen - daily_load_kwh
        if daily_load_kwh <= 0:
            status = "No Load"
        elif surp >= 0:
            status = "100% + " + f"{surp:.2f}" + " kWh surplus"
        else:
            pct = (gen / daily_load_kwh) * 100.0
            status = f"{pct:.1f}" + "% covered"
        print("  " + prof["name"].ljust(17) + " | "
              + f"{prof['factor']:.2f}".rjust(6) + " | "
              + f"{gen:.2f}".rjust(15) + " | " + status)


# ==============================================================================
# MODULE 18: BATTERY RECHARGE & RECOVERY PLANNER
# ==============================================================================

# Estimates the energy and time needed to recharge the battery from solar surplus or a grid charger.
def plan_battery_recharge(battery, solar, appliances, recharge_sessions):
    """Estimate energy and time needed to recharge battery after an outage."""
    health = analyze_battery_health(battery)
    effective_wh = health["effective_wh"]
    usable_wh = health["usable_wh"]
    min_wh = effective_wh - usable_wh

    print("\n--- MODULE 18: BATTERY RECHARGE & RECOVERY PLANNER ---")
    print("  Effective Capacity: " + f"{effective_wh:.1f}" + " Wh | Minimum Floor: " + f"{min_wh:.1f}" + " Wh")

    current_pct = get_valid_float("  Enter current battery charge % (0-100): ", min_val=0.0, max_val=100.0)
    target_pct = get_valid_float("  Enter target battery charge % (e.g., 100): ", min_val=current_pct, max_val=100.0)

    current_wh = effective_wh * (current_pct / 100.0)
    target_wh = effective_wh * (target_pct / 100.0)
    energy_needed_wh = target_wh - current_wh

    if energy_needed_wh <= 0:
        print("  [+] Battery is already at or above target charge.")
        return

    print("\n  Select Charging Source:")
    print("    1. Solar Surplus Only")
    print("    2. Grid Charging")
    src = get_valid_int("  Choice (1-2): ", min_val=1, max_val=2)

    if src == 1:
        source_name = "Solar Surplus"
        solar_w = calculate_solar_output_w(solar)
        load_w = calculate_connected_load(appliances)
        raw_power_w = solar_w - load_w
        if raw_power_w <= 0:
            print("  [!] No solar surplus available (" + f"{solar_w:.1f}" + "W solar vs " + f"{load_w:.1f}" + "W load). Cannot recharge from solar.")
            return
    else:
        source_name = "Grid Charger"
        raw_power_w = get_valid_float("  Enter Grid Charger Power (Watts, e.g., 500): ", min_val=0.0)
        if raw_power_w <= 0:
            print("  [!] Zero charging power entered. Cannot recharge.")
            return

    max_charger_limit = get_valid_float("  Enter Inverter Max Charging Power Limit (Watts, e.g., 1000): ", min_val=1.0)
    charge_eff = get_valid_float("  Enter Charging Efficiency (0.50 to 1.00, e.g., 0.85): ", min_val=0.5, max_val=1.0)

    actual_power_w = manual_min(raw_power_w, max_charger_limit)
    effective_charge_w = actual_power_w * charge_eff
    estimated_hours = energy_needed_wh / effective_charge_w

    # Simulate charging intervals with a while loop
    sim_wh = current_wh
    step = 0.5
    elapsed = 0.0
    while sim_wh < target_wh:
        sim_wh = sim_wh + (effective_charge_w * step)
        elapsed = elapsed + step
        if sim_wh >= target_wh:
            sim_wh = target_wh
            break

    recharge_sessions.append({
        "source": source_name,
        "needed_wh": energy_needed_wh,
        "power_w": actual_power_w,
        "hours": estimated_hours
    })

    print("\n  Energy Needed          : " + f"{energy_needed_wh:.2f}" + " Wh (" + f"{energy_needed_wh / 1000.0:.3f}" + " kWh)")
    print("  Effective Charge Power : " + f"{effective_charge_w:.2f}" + " W (capped at " + f"{actual_power_w:.1f}" + " W)")
    print("  Estimated Recharge Time: " + f"{estimated_hours:.2f}" + " hours")
    print("  [+] Recharge session logged.")


# ==============================================================================
# MODULE 16: ENERGY, SOLAR & HEALTH REPORT (With File Export)
# ==============================================================================

# Collects the main household, battery, solar, load, outage, and meter results into report lines.
def build_full_report_lines(profile, battery, solar, appliances, schedules, discharge_events, green_logs, tariff, recharge_sessions):
    """Build the comprehensive report as a list of formatted strings."""
    health = analyze_battery_health(battery)
    pred = predict_backup_time(battery, solar, appliances)
    _, daily_kwh = calculate_daily_consumption(appliances)
    daily_solar_kwh = (solar["panel_watts"] * solar["peak_sun_hours"] * solar["weather_factor"]) / 1000.0
    exp_t, imp_t, net_t = calculate_green_meter_totals(green_logs)

    lines = []
    lines.append("=================================================================")
    lines.append("       HOME BACKUP & BATTERY CARE PLANNER - FULL REPORT          ")
    lines.append("=================================================================")
    lines.append("User: " + profile["user_name"] + " | Household: " + profile["household_name"] + " | Area: " + profile["location"])
    lines.append("Grid Status: " + ("ONLINE" if profile["grid_online"] else "OFFLINE"))
    lines.append("")
    lines.append("1. BATTERY CAPACITY & HEALTH")
    lines.append("   Rated: " + f"{battery['rated_ah']:.1f} Ah @ {battery['voltage']}V | SOH: {battery['soh_percent']:.1f}% ({health['health_tier']})")
    lines.append("   Effective: " + f"{health['effective_ah']:.2f} Ah | Loss: {health['capacity_loss_ah']:.2f} Ah")
    lines.append("   Usable (" + f"{battery['discharge_limit_percent']:.0f}% DoD): {health['usable_ah']:.2f} Ah / {health['usable_wh']:.2f} Wh")
    lines.append("")
    lines.append("2. SOLAR & CONNECTED LOAD")
    lines.append("   Panels: " + f"{solar['panel_watts']:.0f}W | Weather: {solar['weather_name']} ({solar['weather_factor']})")
    lines.append("   Active Solar: " + f"{pred['solar_w']:.2f} W | Total Load: {pred['total_load']:.2f} W | Net Load: {pred['net_load']:.2f} W")
    b_str = "Unlimited" if pred["backup_hours"] >= 999 else f"{pred['backup_hours']:.2f} hours"
    lines.append("   Predicted Backup Time: " + b_str)
    lines.append("")
    lines.append("3. DAILY ENERGY & SOLAR EFFICIENCY")
    lines.append("   Daily Consumption: " + f"{daily_kwh:.2f} kWh | Daily Solar Gen: {daily_solar_kwh:.2f} kWh")
    lines.append("   Solar Utilised: " + f"{manual_min(daily_solar_kwh, daily_kwh):.2f} kWh | Surplus: {manual_max(0.0, daily_solar_kwh - daily_kwh):.2f} kWh")
    lines.append("")
    lines.append("4. OUTAGE SCHEDULES (" + str(manual_len(schedules)) + " recorded)")
    for sch in schedules:
        ok = "SUFFICIENT" if pred["backup_hours"] >= sch["duration_hours"] else "INSUFFICIENT"
        lines.append("   - " + sch["title"] + " (" + sch["window"] + ", " + f"{sch['duration_hours']:.1f}h) -> " + ok)
    lines.append("")
    lines.append("5. DEEP-DISCHARGE EVENTS (" + str(manual_len(discharge_events)) + " logged)")
    for ev in discharge_events:
        lines.append("   - At " + f"{ev['time_hr']:.1f}h: {ev['remaining_wh']:.1f} Wh ({ev['percent']:.1f}%) under {ev['weather']}")
    lines.append("")
    lines.append("6. GREEN METER & TARIFF SUMMARY")
    lines.append("   Exported: " + f"{exp_t:.3f} kWh | Imported: {imp_t:.3f} kWh | Net Balance: {net_t:.3f} kWh")
    lines.append("   Recharge Sessions Logged: " + str(manual_len(recharge_sessions)))
    lines.append("=================================================================")
    return lines


# Prints the full report and gives the user the option to save it as a text file.
def generate_and_export_report(profile, battery, solar, appliances, schedules, discharge_events, green_logs, tariff, recharge_sessions):
    """Display Module 16 report and optionally save it to a .txt file."""
    lines = build_full_report_lines(profile, battery, solar, appliances, schedules, discharge_events, green_logs, tariff, recharge_sessions)
    print("")
    for line in lines:
        print(line)

    save_choice = input("\nExport this report to 'energy_solar_health_report.txt'? (y/n): ").strip().lower()
    if save_choice == "y" or save_choice == "yes":
        try:
            f = open("energy_solar_health_report.txt", "w")
            for line in lines:
                f.write(line + "\n")
            f.close()
            print("  [+] Report saved to energy_solar_health_report.txt")
        except OSError:
            print("  [!] Error writing report file.")


# ==============================================================================
# FILE HANDLING: SAVE & LOAD SYSTEM DATA (Pure Python Text File)
# ==============================================================================

# Writes the current dictionaries and lists to a text file so the household data can be used later.
def save_data_to_file(filename, profile, battery, solar, appliances, schedules, discharge_events, green_logs, tariff, scenarios, recharge_sessions):
    """Save all lists and dictionaries to a structured text file."""
    try:
        # Write mode creates the save file or replaces its previous contents.
        f = open(filename, "w")
        f.write("PROFILE|" + clean_text_for_file(profile["user_name"]) + "|"
                + clean_text_for_file(profile["household_name"]) + "|"
                + clean_text_for_file(profile["location"]) + "|"
                + ("1" if profile["grid_online"] else "0") + "\n")

        f.write("BATTERY|" + str(battery["voltage"]) + "|" + str(battery["rated_ah"]) + "|"
                + str(battery["age_years"]) + "|" + str(battery["soh_percent"]) + "|"
                + str(battery["discharge_limit_percent"]) + "|" + str(battery["inverter_efficiency"]) + "\n")

        f.write("SOLAR|" + str(solar["panel_watts"]) + "|" + str(solar["peak_sun_hours"]) + "|"
                + clean_text_for_file(solar["weather_name"]) + "|" + str(solar["weather_factor"]) + "\n")

        f.write("TARIFF|" + str(tariff["import_offpeak_pkr"]) + "|"
                + str(tariff["import_peak_pkr"]) + "|" + str(tariff["export_pkr"]) + "\n")

        for app in appliances:
            f.write("APPLIANCE|" + clean_text_for_file(app["name"]) + "|" + str(app["qty"]) + "|"
                    + str(app["watt"]) + "|" + str(app["priority"]) + "|" + str(app["hours"]) + "\n")

        for sch in schedules:
            f.write("SCHEDULE|" + clean_text_for_file(sch["title"]) + "|"
                    + clean_text_for_file(sch["window"]) + "|" + str(sch["duration_hours"]) + "\n")

        for ev in discharge_events:
            f.write("DISCHARGE|" + str(ev["time_hr"]) + "|" + str(ev["remaining_wh"]) + "|"
                    + str(ev["percent"]) + "|" + clean_text_for_file(ev["weather"]) + "|" + str(ev["load_w"]) + "\n")

        for g in green_logs:
            f.write("GREEN|" + str(g["duration_hr"]) + "|" + clean_text_for_file(g["period"]) + "|"
                    + str(g["exported_kwh"]) + "|" + str(g["imported_kwh"]) + "\n")

        for sc in scenarios:
            f.write("SCENARIO|" + clean_text_for_file(sc["name"]) + "|" + clean_text_for_file(sc["weather"]) + "|"
                    + str(sc["load_w"]) + "|" + str(sc["solar_w"]) + "|" + str(sc["backup_hrs"]) + "|"
                    + ("1" if sc["deep_risk"] else "0") + "|" + str(sc["net_kwh"]) + "\n")

        for rc in recharge_sessions:
            f.write("RECHARGE|" + clean_text_for_file(rc["source"]) + "|" + str(rc["needed_wh"]) + "|"
                    + str(rc["power_w"]) + "|" + str(rc["hours"]) + "\n")

        f.close()
        print("  [+] All data saved to " + filename)
    except OSError:
        print("  [!] Failed to save data file.")


# Reads saved records, identifies each record type, and rebuilds the program's dictionaries and lists.
def load_data_from_file(filename, profile, battery, solar, appliances, schedules, discharge_events, green_logs, tariff, scenarios, recharge_sessions):
    """Load all lists and dictionaries from a structured text file."""
    try:
        # Read mode opens the saved file so the program can restore the previous data.
        f = open(filename, "r")
        lines = f.readlines()
        f.close()
    except FileNotFoundError:
        print("  [!] Save file '" + filename + "' not found.")
        return False
    except OSError:
        print("  [!] Error reading '" + filename + "'.")
        return False

    appliances.clear()
    schedules.clear()
    discharge_events.clear()
    green_logs.clear()
    scenarios.clear()
    recharge_sessions.clear()

    for raw_line in lines:
        line = raw_line.strip()
        if manual_len(line) == 0:
            continue
        # The first field identifies which type of information this saved line contains.
        parts = split_by_char(line, "|")
        tag = parts[0]

        if tag == "PROFILE" and manual_len(parts) >= 5:
            profile["user_name"] = parts[1]
            profile["household_name"] = parts[2]
            profile["location"] = parts[3]
            profile["grid_online"] = (parts[4] == "1")
        elif tag == "BATTERY" and manual_len(parts) >= 7:
            battery["voltage"] = float(parts[1])
            battery["rated_ah"] = float(parts[2])
            battery["age_years"] = float(parts[3])
            battery["soh_percent"] = float(parts[4])
            battery["discharge_limit_percent"] = float(parts[5])
            battery["inverter_efficiency"] = float(parts[6])
        elif tag == "SOLAR" and manual_len(parts) >= 5:
            solar["panel_watts"] = float(parts[1])
            solar["peak_sun_hours"] = float(parts[2])
            solar["weather_name"] = parts[3]
            solar["weather_factor"] = float(parts[4])
        elif tag == "TARIFF" and manual_len(parts) >= 4:
            tariff["import_offpeak_pkr"] = float(parts[1])
            tariff["import_peak_pkr"] = float(parts[2])
            tariff["export_pkr"] = float(parts[3])
        elif tag == "APPLIANCE" and manual_len(parts) >= 6:
            appliances.append({
                "name": parts[1], "qty": int(parts[2]), "watt": float(parts[3]),
                "priority": int(parts[4]), "hours": float(parts[5])
            })
        elif tag == "SCHEDULE" and manual_len(parts) >= 4:
            schedules.append({"title": parts[1], "window": parts[2], "duration_hours": float(parts[3])})
        elif tag == "DISCHARGE" and manual_len(parts) >= 6:
            discharge_events.append({
                "time_hr": float(parts[1]), "remaining_wh": float(parts[2]),
                "percent": float(parts[3]), "weather": parts[4], "load_w": float(parts[5])
            })
        elif tag == "GREEN" and manual_len(parts) >= 5:
            green_logs.append({
                "duration_hr": float(parts[1]), "period": parts[2],
                "exported_kwh": float(parts[3]), "imported_kwh": float(parts[4])
            })
        elif tag == "SCENARIO" and manual_len(parts) >= 8:
            scenarios.append({
                "name": parts[1], "weather": parts[2], "load_w": float(parts[3]),
                "solar_w": float(parts[4]), "backup_hrs": float(parts[5]),
                "deep_risk": (parts[6] == "1"), "net_kwh": float(parts[7])
            })
        elif tag == "RECHARGE" and manual_len(parts) >= 5:
            recharge_sessions.append({
                "source": parts[1], "needed_wh": float(parts[2]),
                "power_w": float(parts[3]), "hours": float(parts[4])
            })

    print("  [+] Data loaded from " + filename)
    return True


# ==============================================================================
# MAIN CONSOLE APPLICATION LOOP
# ==============================================================================

# Creates the starting profile, battery, solar, appliance, and tracking data for a new user.
def setup_new_household(profile, battery, solar, appliances, schedules):
    """Collect fresh user profile, battery, solar, and appliance data at startup."""
    appliances.clear()
    schedules.clear()

    print("\n--- STEP 1: USER PROFILE ---")
    profile["user_name"] = get_non_empty_str("  Enter your name: ")
    profile["household_name"] = get_non_empty_str("  Enter household name: ")
    profile["location"] = get_non_empty_str("  Enter city/area: ")
    grid_in = input("  Is grid power currently ONLINE? (y/n): ").strip().lower()
    profile["grid_online"] = (grid_in == "y" or grid_in == "yes")

    print("\n--- STEP 2: BATTERY REGISTRATION ---")
    battery["voltage"] = get_valid_float("  Enter Battery Voltage (e.g., 12, 24, 48): ", min_val=1.0)
    battery["rated_ah"] = get_valid_float("  Enter Rated Capacity (Ah): ", min_val=1.0)
    battery["age_years"] = get_valid_float("  Enter Battery Age (years): ", min_val=0.0)
    battery["soh_percent"] = get_valid_float("  Enter Estimated State of Health - SOH (1-100%): ", min_val=1.0, max_val=100.0)
    battery["discharge_limit_percent"] = get_valid_float("  Enter Usable Discharge Limit (e.g., 50 for 50% DoD): ", min_val=10.0, max_val=100.0)
    battery["inverter_efficiency"] = get_valid_float("  Enter Inverter Efficiency (0.50 to 1.00, e.g., 0.85): ", min_val=0.5, max_val=1.0)

    print("\n--- STEP 3: SOLAR SYSTEM CONFIGURATION ---")
    solar["panel_watts"] = get_valid_float("  Enter Solar Panel Capacity (Watts, 0 if none): ", min_val=0.0)
    solar["peak_sun_hours"] = get_valid_float("  Enter Peak Sunlight Hours per day: ", min_val=0.0, max_val=16.0)
    profiles = get_weather_profiles()
    print("  Select Current Weather:")
    idx = 1
    for p in profiles:
        print("    " + str(idx) + ". " + p["name"] + " (Factor: " + str(p["factor"]) + ")")
        idx = idx + 1
    w_choice = get_valid_int("  Choice (1-4): ", min_val=1, max_val=4)
    solar["weather_name"] = profiles[w_choice - 1]["name"]
    solar["weather_factor"] = profiles[w_choice - 1]["factor"]

    print("\n--- STEP 4: ADD APPLIANCES ---")
    while True:
        add_app = input("  Add an appliance? (y/n): ").strip().lower()
        if add_app != "y" and add_app != "yes":
            break
        name = get_non_empty_str("    Appliance Name: ")
        qty = get_valid_int("    Quantity: ", min_val=1)
        watt = get_valid_float("    Wattage per unit (W): ", min_val=1.0)
        prio = get_valid_int("    Priority (1=Essential/High, 2=Medium, 3=Low): ", min_val=1, max_val=3)
        hrs = get_valid_float("    Daily Operating Hours (0-24): ", min_val=0.0, max_val=24.0)
        appliances.append({
            "name": name,
            "qty": qty,
            "watt": watt,
            "priority": prio,
            "hours": hrs
        })
        print("    [+] Added " + name)

    print("\n[+] Initial setup complete!")


# Starts the program, loads saved information when available, and routes menu choices to the right modules.
def main():
    DATA_FILE = "backup_planner_data.txt"

    # Default initial state (matches proposal example so user can test right away)
    profile = {
        "user_name": "Faiq",
        "household_name": "BDA-A Household",
        "location": "Lahore",
        "grid_online": True
    }
    battery = {
        "voltage": 12.0,
        "rated_ah": 150.0,
        "age_years": 1.5,
        "soh_percent": 85.0,
        "discharge_limit_percent": 50.0,
        "inverter_efficiency": 0.85
    }
    solar = {
        "panel_watts": 1000.0,
        "peak_sun_hours": 5.0,
        "weather_name": "Sunny",
        "weather_factor": 0.85
    }
    tariff = {
        "import_offpeak_pkr": 38.0,
        "import_peak_pkr": 48.0,
        "export_pkr": 22.0
    }

    appliances = [
        {"name": "Ceiling Fan", "qty": 2, "watt": 75.0, "priority": 1, "hours": 10.0},
        {"name": "LED Lights", "qty": 4, "watt": 12.0, "priority": 1, "hours": 8.0},
        {"name": "Wi-Fi Router", "qty": 1, "watt": 15.0, "priority": 1, "hours": 24.0},
        {"name": "Refrigerator", "qty": 1, "watt": 165.0, "priority": 2, "hours": 5.0}
    ]
    schedules = [
        {"title": "Evening Peak Outage", "window": "18:00 - 20:00", "duration_hours": 2.0}
    ]
    discharge_events = []
    green_logs = []
    scenarios = []
    recharge_sessions = []

    print("============================================================")
    print("       HOME BACKUP & BATTERY CARE PLANNER (BACKEND)         ")
    print("============================================================")
    loaded = False
    load_prompt = input("Load saved data from '" + DATA_FILE + "' if available? (y/n): ").strip().lower()
    if load_prompt == "y" or load_prompt == "yes":
        loaded = load_data_from_file(DATA_FILE, profile, battery, solar, appliances, schedules, discharge_events, green_logs, tariff, scenarios, recharge_sessions)

    if not loaded:
        print("\nHow would you like to start?")
        print("  1. Enter my own Profile, Battery, Solar & Appliances")
        print("  2. Use sample demo data (for quick testing)")
        start_choice = get_valid_int("Select (1 or 2): ", min_val=1, max_val=2)
        if start_choice == 1:
            setup_new_household(profile, battery, solar, appliances, schedules)

    while True:
        pred = predict_backup_time(battery, solar, appliances)
        b_text = "Unlimited" if pred["backup_hours"] >= 999 else f"{pred['backup_hours']:.2f} hrs"
        print("\n============================================================")
        print("User: " + profile["user_name"] + " | Grid: " + ("ONLINE" if profile["grid_online"] else "OFFLINE")
              + " | Load: " + f"{pred['total_load']:.0f}W | Solar: " + f"{pred['solar_w']:.0f}W | Backup: " + b_text)
        print("------------------------------------------------------------")
        print(" 1. User Profile Management             (Module 1)")
        print(" 2. Battery Registration                (Module 2)")
        print(" 3. Battery Capacity & Health Analyzer  (Module 3)")
        print(" 4. Solar System Configuration          (Module 4)")
        print(" 5. Appliance Management                (Module 5)")
        print(" 6. Connected Load & Backup Predictor   (Modules 6 & 7)")
        print(" 7. Load-Shedding Scheduler             (Module 8)")
        print(" 8. Hybrid Discharge Simulator          (Module 9)")
        print(" 9. Deep-Discharge Event History        (Module 10)")
        print("10. Green Meter & Tariff Estimator      (Modules 11 & 12)")
        print("11. Appliance Priority Adviser          (Module 13)")
        print("12. Scenario Comparison (Survival Test) (Module 14)")
        print("13. Solar Performance & Efficiency      (Module 15)")
        print("14. Daily Energy Consumption Planner    (Module 17)")
        print("15. Battery Recharge & Recovery Planner (Module 18)")
        print("16. Generate & Export Full Report       (Module 16)")
        print("17. Save All Data to File")
        print("18. Load Data from File")
        print(" 0. Save & Exit")
        print("============================================================")

        choice = input("Enter your choice (0-18): ").strip()

        if choice == "1":
            manage_user_profile(profile)
        elif choice == "2":
            register_battery(battery)
        elif choice == "3":
            display_battery_analysis(battery)
        elif choice == "4":
            configure_solar_system(solar)
        elif choice == "5":
            manage_appliances(appliances)
        elif choice == "6":
            display_backup_prediction(battery, solar, appliances)
        elif choice == "7":
            manage_outage_schedules(schedules, battery, solar, appliances)
        elif choice == "8":
            run_hybrid_simulation(battery, solar, appliances, discharge_events)
        elif choice == "9":
            view_discharge_events(discharge_events)
        elif choice == "10":
            manage_green_meter_and_tariff(profile, solar, appliances, green_logs, tariff)
        elif choice == "11":
            run_priority_adviser(battery, solar, appliances)
        elif choice == "12":
            manage_scenarios(battery, solar, appliances, discharge_events, green_logs, scenarios)
        elif choice == "13":
            display_solar_performance(solar, appliances)
        elif choice == "14":
            display_daily_consumption_planner(appliances)
        elif choice == "15":
            plan_battery_recharge(battery, solar, appliances, recharge_sessions)
        elif choice == "16":
            generate_and_export_report(profile, battery, solar, appliances, schedules, discharge_events, green_logs, tariff, recharge_sessions)
        elif choice == "17":
            save_data_to_file(DATA_FILE, profile, battery, solar, appliances, schedules, discharge_events, green_logs, tariff, scenarios, recharge_sessions)
        elif choice == "18":
            load_data_from_file(DATA_FILE, profile, battery, solar, appliances, schedules, discharge_events, green_logs, tariff, scenarios, recharge_sessions)
        elif choice == "0":
            save_data_to_file(DATA_FILE, profile, battery, solar, appliances, schedules, discharge_events, green_logs, tariff, scenarios, recharge_sessions)
            print("Goodbye!")
            break
        else:
            print("  [!] Invalid choice. Please enter a number from 0 to 18.")


if __name__ == "__main__":
    main()
