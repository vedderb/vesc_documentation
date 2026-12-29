#!/usr/bin/env python3
"""Simulates the rides in examples/logs, and writes them as a VESC Express with the package LogUI does.

An electric scooter with a hub motor and a 13s battery rides on real roads with their hills. The rider keeps to the speed limit,
brakes for curves and stops at some crossings. The same logs come out every time. VESC Tool puts them on the memory card of the
simulated VESC Express, so they should stay below 1 MB each.

The roads are from OpenStreetMap (https://www.openstreetmap.org/copyright), and their heights from EU-DEM of Copernicus.
"""
import math, os, random

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "examples", "logs")

# line is an encoded polyline, and heights are in m with 100 m between them. Distances are in m from the start.
RIDES = {
    # Stop and go, with bad reception between high buildings
    "city_ride": {
        "line": r"u_f_JyhahAtBlVL`AvAbPjAnNdCOlAe@xAy@RCvIwDLd@r@`EFFrBq@nCuA[}DIe@{AoA]Qc@GKDi@j@sAxBOL_ElB{@L{@`@aAt"
              r"@_AZEHmAn@mCn@_KpEItAvAd@SnC|ArBp@l@nBFxAt@v@BpAj@r@tAFVBr@RrAx@p@`C`FjApBhA|A^Pj@FnAb@v@f@H\JBHG|E`"
              r"DjB~@HHHXJi@Vk@LmCXMxBr@v@_MyBs@RkR?iBEsA@qCDoATyABaBu@kJsAeOtR{Ia@kEKcBUiRIi@_@cBoEkNCi@Qy@IO{ByHO{"
              r"@Ce@BYnC{G~@mC{AgFwDsLhAsBDw@Os@g@HMCQKM[QaBOeE",
        "heights": [7, 7, 7, 4, 1, 1, 0, 14, 16, 14, 12, 11, 7, 7, 11, 13, 16, 16, 0, 10, 12, 11, 5, 3, 0, 13, 12, 12, 5, 8,
                 6, 6, 8, 10, 11, 9, 8, 7, 9, 11, 12, 13, 16, 21, 22, 28, 30, 28, 29, 30, 27, 22, 16, 15, 17, 17, 18, 16,
                 14, 11],
        "start": 7.7, "soc": 0.86, "limit": 45, "stops": 9, "bad_gnss": (3000, 3300)},
    # Starts with a warm motor, which gets so hot that its current is reduced. The way back down charges the battery.
    "hill_climb": {
        "line": r"wizlJwge`AkBFoARwDrAsAv@}AfB{BrDaJjN_@b@y@l@mAZcGd@mCr@}At@{AdAsH~FmAd@k@FkBCq@d@_@|@YhAgA~GOdBEjBDn"
              r"QEdAK`AUx@e@p@eDjCeAnAe@fAq@hDGFYFQEMWIo@Ac@f@aDV}D@yACeA[wCg@_DGeAGqDAmGGwA_@qCk@}COi@OIQ@OLCP@`@Xv"
              r"CDdA?fAG\WRQKYiAq@qEOOO@Qf@?jBIbASnAi@rB[j@uAn@Wp@i@~CQvBSlHMxBW`Bw@vDM`AOdBS`@YIG_@AwECs@Mo@_@{@q@g"
              r"@c@u@Mk@Gs@BeAC{BMaAWs@Se@{@mAkC_D_E}C",
        "heights": [102, 108, 113, 117, 120, 123, 123, 127, 132, 131, 134, 134, 138, 144, 152, 164, 166, 172, 177, 186, 195,
                 199, 207, 211, 225, 227, 234, 241, 244, 252, 256, 262, 276, 283, 284, 290, 297, 306, 311, 319, 327, 332],
        "start": 13.2, "soc": 0.74, "motor_temp": 52.0, "limit": 42, "stops": 0, "back": True},
    # The battery is nearly empty, so the current is reduced when the voltage drops, and there are three faults
    "low_battery": {
        "line": r"icd_JmshhA?d@vC@F~CTtDh@dHFh@JVQX_@`AQ~@InABlAFv@V`BBxATlE?^_BpI}@~D?Xw@B[HUOm@ASj@SXg@R{@Be@KEIa@SG"
              r"@wAuB{A_B{@mBy@wEm@wAoBcCcDiD{@oAs@sAkEwGg@e@m@STeCWMkDq@yLuCcAiAOCEfCQV?ZE@oEA{Gf@KEu@@cFm@e@@qCj@u"
              r"@r@m@~@wB~E]j@aA~@mDfBOBEEcBqCq@yBOCSFYl@Oj@Gl@Bl@Lf@pAz@jAZ",
        "heights": [31, 34, 32, 31, 31, 24, 16, 14, 14, 19, 26, 32, 27, 26, 32, 33, 35, 36, 33, 36, 39, 39, 39, 42, 41, 39,
                 35, 31, 29, 25, 20, 23, 23, 24, 25],
        "start": 17.4, "soc": 0.13, "limit": 45, "stops": 5, "faults": [700, 1500, 2300]},
}

DT, LOG_STEPS, GNSS_STEPS = 0.02, 10, 50
STEP = 2.0  # m between the points of the road
MASS, WHEEL_R, POLE_PAIRS = 125.0, 0.127, 15
FLUX, MOTOR_R, MOTOR_L = 0.0155, 0.055, 90e-6
KT = 1.5 * POLE_PAIRS * FLUX
CURRENT_MAX, REGEN_MAX, INPUT_MAX, DUTY_MAX = 80.0, 35.0, 45.0, 0.95
CELLS, PACK_AH, PACK_R = 13, 20.0, 0.06
OCV = [(0, 3.0), (0.05, 3.3), (0.1, 3.45), (0.2, 3.55), (0.4, 3.66), (0.6, 3.82), (0.8, 4.0), (1, 4.18)]
FAULT_ABS_OVER_CURRENT = 4

def clamp(x, low, high):
    return min(max(x, low), high)

def interpolate(points, x):
    for (x0, y0), (x1, y1) in zip(points, points[1:]):
        if x <= x1:
            return y0 + (y1 - y0) * (x - x0) / (x1 - x0)
    return points[-1][1]

def decode(line):
    values, value, shift = [], 0, 0
    for c in line:
        value |= ((ord(c) - 63) & 31) << shift
        shift += 5
        if ord(c) - 63 < 32:
            values.append(~(value >> 1) if value & 1 else value >> 1)
            value = shift = 0
    lat = lon = 0
    for d_lat, d_lon in zip(values[::2], values[1::2]):
        lat, lon = lat + d_lat, lon + d_lon
        yield lat / 1e5, lon / 1e5

class Road:
    """Points with STEP between them: position in m, height, slope, heading, curvature and how fast to ride there"""
    def __init__(self, ride, rnd):
        points = list(decode(ride["line"]))
        self.lat0, self.lon0 = points[0]
        self.lon_m = 111320 * math.cos(math.radians(self.lat0))
        points = [((lon - self.lon0) * self.lon_m, (lat - self.lat0) * 111320) for lat, lon in points]
        if "back" in ride:
            points += points[-2::-1]

        self.pos, left = [points[0]], STEP
        for (x0, y0), (x1, y1) in zip(points, points[1:]):
            length = math.hypot(x1 - x0, y1 - y0)
            while left <= length:
                self.pos.append((x0 + (x1 - x0) * left / length, y0 + (y1 - y0) * left / length))
                left += STEP
            left -= length
        self.pos = self.smooth(self.pos, 4)
        n = len(self.pos)

        heights = [(i * 100, h) for i, h in enumerate(ride["heights"])]
        turn = n // 2 if "back" in ride else n
        self.height = [interpolate(heights, min(i, 2 * turn - i) * STEP) for i in range(n)]
        self.height = [h for h, _ in self.smooth([(h, 0) for h in self.height], 75)]
        self.slope = [(self.height[min(i + 5, n - 1)] - self.height[max(i - 5, 0)]) / (10 * STEP) for i in range(n)]

        self.heading = [math.atan2(self.pos[min(i + 3, n - 1)][0] - self.pos[max(i - 3, 0)][0],
                                   self.pos[min(i + 3, n - 1)][1] - self.pos[max(i - 3, 0)][1]) for i in range(n)]
        turned = [math.remainder(self.heading[min(i + 2, n - 1)] - self.heading[max(i - 2, 0)], math.tau) for i in range(n)]
        self.curve = [clamp(t / (4 * STEP), -0.2, 0.2) for t in turned]

        self.stops = [(0, 3.0)] + ([(turn, 25.0)] if "back" in ride else [])
        for i in range(ride["stops"]):
            at = (i + rnd.uniform(0.7, 1.3)) * n / (ride["stops"] + 0.7)
            self.stops.append((int(at), rnd.uniform(4, 28)))
        self.stops.append((n - 5, 6.0))

        self.speed = [min(ride["limit"] / 3.6, math.sqrt(2.5 / max(abs(c), 1e-3))) for c in self.curve]
        for at, _ in self.stops:
            self.speed[at] = 0.0
        for i in range(n - 2, -1, -1):
            self.speed[i] = min(self.speed[i], math.sqrt(self.speed[i + 1] ** 2 + 2 * 1.3 * STEP))

    @staticmethod
    def smooth(points, k):
        parts = [points[max(i - k, 0):i + k + 1] for i in range(len(points))]
        return [(sum(p[0] for p in part) / len(part), sum(p[1] for p in part) / len(part)) for part in parts]

class Wander:
    """Noise that changes slowly, with about the standard deviation 1"""
    def __init__(self, rnd, seconds):
        self.rnd, self.keep, self.value = rnd, math.exp(-DT / seconds), rnd.gauss(0, 1)

    def step(self):
        self.value = self.value * self.keep + self.rnd.gauss(0, 1) * math.sqrt(1 - self.keep ** 2)
        return self.value

def simulate(name, ride):
    rnd = random.Random(name)
    road = Road(ride, rnd)
    rider, error_x, error_y, sky = (Wander(rnd, s) for s in (5, 25, 25, 40))
    stops, faults = list(road.stops), list(ride.get("faults", []))
    t = dist = speed = iq = sag = fault_time = spike = wait = 0.0
    ah = ah_chg = wh = wh_chg = 0.0
    soc, t_fet, t_winding, t_motor = ride["soc"], 24.0, ride.get("motor_temp", 22.0), ride.get("motor_temp", 22.0)
    v_in = CELLS * interpolate(OCV, soc)
    rows, step = [], 0

    while stops:
        i = min(int(dist / STEP), len(road.pos) - 1)
        slope, curve = road.slope[i], road.curve[i]

        # The rider
        goal = max(road.speed[min(int((dist + 0.4 * speed) / STEP), len(road.pos) - 1)], 0.7) * (1 + 0.02 * rider.step())
        if i >= stops[0][0]:
            goal, wait = 0.0, wait + DT
            if wait > stops[0][1]:
                stops.pop(0)
                wait = 0.0
        resistance = MASS * 9.81 * (0.014 + slope) + 0.36 * speed ** 2
        force = MASS * clamp(goal - speed, -2.2, 1.4) + resistance

        # The motor, with the limits of the firmware
        erpm = speed / WHEEL_R * 60 / math.tau * POLE_PAIRS
        omega = erpm / 60 * math.tau
        limit = CURRENT_MAX * clamp((105 - t_winding) / 20, 0, 1) * clamp((v_in - 39.0) / 2.6, 0, 1)
        limit = min(limit, INPUT_MAX * v_in / (1.5 * (omega * FLUX + MOTOR_R * iq) + 0.1),
                    (DUTY_MAX * v_in / math.sqrt(3) - omega * FLUX) / MOTOR_R)
        throttle = clamp(force * WHEEL_R / KT, -REGEN_MAX * clamp(speed - 0.5, 0, 1), CURRENT_MAX) if goal else 0.0
        if faults and dist > faults[0] and iq > 50:
            faults.pop(0)
            fault_time, spike = 0.5, rnd.uniform(150, 175)
        fault_time -= DT
        iq = 0.0 if fault_time > 0 else iq + (min(throttle, limit) - iq) * DT / 0.15
        duty = math.hypot(MOTOR_R * iq + omega * FLUX, omega * MOTOR_L * iq) * math.sqrt(3) / v_in

        # The battery
        power = 1.5 * iq * (MOTOR_R * iq + omega * FLUX) + 0.12 * abs(iq) + 3.0
        i_in = power / v_in
        sag += (i_in * 0.05 - sag) * DT / 25
        v_in += (CELLS * interpolate(OCV, soc) - i_in * PACK_R - sag - v_in) * DT / 0.1
        soc -= i_in * DT / 3600 / PACK_AH
        if i_in > 0:
            ah, wh = ah + i_in * DT / 3600, wh + power * DT / 3600
        else:
            ah_chg, wh_chg = ah_chg - i_in * DT / 3600, wh_chg - power * DT / 3600

        t_fet += (3 + 0.0025 * iq ** 2 + 0.2 * abs(iq) - (t_fet - 24) / 1.1) * DT / 200
        to_motor = (t_winding - t_motor) / 0.17
        t_winding += (1.5 * MOTOR_R * iq ** 2 - to_motor) * DT / 500
        t_motor += (to_motor + 2.5 * speed - (t_motor - 18) / 0.4) * DT / 2200

        # The brake of the wheel does what the motor can not
        drive = iq * KT / WHEEL_R
        brake = min(force - drive, 0.0) if force < 0 else 0.0
        accel = (drive + brake - resistance) / MASS
        if speed + accel * DT <= 0 or (not goal and speed < 0.3):
            speed = accel = 0.0
        speed += accel * DT
        dist += speed * DT

        # Both are updated in every step, so that the noise does not depend on the reception
        dop = 0.75 + 0.1 * sky.step()
        x_error, y_error = error_x.step(), error_y.step()
        if step % LOG_STEPS == 0:
            shake = 0.004 + 0.0012 * speed
            now = ride["start"] * 3600 + t
            current = spike or iq + rnd.gauss(0, 0.25 + 0.012 * abs(iq))
            spike = 0.0
            row = ["%.2f" % (v_in + rnd.gauss(0, 0.03)), "%.2f" % current, "%.2f" % (i_in + rnd.gauss(0, 0.08)),
                   "%.2f" % (duty if speed else 0), "%.2f" % (erpm + (rnd.gauss(0, 12) if speed else 0)),
                   "%.1f" % (t_fet + rnd.gauss(0, 0.1)), "%.1f" % (t_winding + rnd.gauss(0, 0.15)), "%.2f" % (soc * 100),
                   "%.2f" % (speed * 3.6), "%.2f" % (math.atan(speed ** 2 * curve / 9.81) + rnd.gauss(0, shake)),
                   "%.2f" % (math.atan(slope) + 0.03 * accel + rnd.gauss(0, shake)), "%.2f" % road.heading[i],
                   "%.2f" % (FAULT_ABS_OVER_CURRENT if fault_time > 0 else 0), "%.2f" % dist, "%.2f" % dist,
                   "%.2f" % ah, "%.2f" % wh, "%.2f" % ah_chg, "%.2f" % wh_chg,
                   "%.2f" % (0.84 + 2.4 * max(throttle, 0) / CURRENT_MAX + rnd.gauss(0, 0.004)), "%.3f" % now]
            # The receiver has a new position every second, and the columns are empty between them
            if step % GNSS_STEPS == 0:
                low, high = ride.get("bad_gnss", (0, 0))
                if low < dist < high:
                    dop *= 9
                x, y = road.pos[i][0] + x_error * dop * 2, road.pos[i][1] + y_error * dop * 2
                row += ["%.3f" % (now - 0.12), "%.7f" % (road.lat0 + y / 111320), "%.7f" % (road.lon0 + x / road.lon_m),
                        "%.2f" % (road.height[i] + 2 * y_error * dop), "%.2f" % (dop * 4),
                        "%.2f" % max(speed * 3.6 + rnd.gauss(0, 0.3), 0)]
            else:
                row += [""] * 6
            rows.append(";".join(row))
        t += DT
        step += 1

    fields = [("Input Voltage", "V"), ("Current", "A"), ("Current In", "A"), ("Duty", ""), ("RPM", ""), ("Temp Fet", "degC", 1),
              ("Temp Motor", "degC", 1), ("Batt", "%"), ("kmh_vesc:Speed VESC", "km/h"), ("roll", ""), ("pitch", ""), ("yaw", ""),
              ("fault", ""), ("trip_vesc", "m"), ("trip_vesc_abs", "m"), ("cnt_ah:Amp Hours", "Ah"), ("cnt_wh:Watt Hours", "Wh"),
              ("cnt_ah_chg:Ah Chg", "Ah"), ("cnt_wh_chg:Wh Chg", "Wh"), ("ADC1", "V")]
    header = ["%s:%s:%d:0:0" % (n if ":" in n else n + ":" + n, unit, precision[0] if precision else 2)
              for n, unit, *precision in fields]
    header += ["t_day:Time:s:3:0:1", "t_day_pos:Time GNSS:s:3:0:1", "gnss_lat:Latitude:deg:7:0:0", "gnss_lon:Longitude:deg:7:0:0",
               "gnss_alt:Altitude:m:2:0:0", "gnss_h_acc:H. Accuracy GNSS:m:2:0:0", "gnss_h_vel:H. Speed GNSS:km/h:2:0:0"]
    return "\n".join([";".join(header)] + rows) + "\n"

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for name, ride in RIDES.items():
        with open(os.path.join(OUT, name + ".csv"), "w", newline="\n") as f:
            f.write(simulate(name, ride))
