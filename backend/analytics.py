class VehicleAnalytics:
    def __init__(self):
        self.vehicle_counts = {
            "car": 0,
            "motorcycle": 0,
            "bus": 0,
            "truck": 0
        }
        self.total_vehicles = 0
        self.counted_ids = set()
        self.previous_positions = {}
        self.in_count = 0
        self.out_count = 0
        self.crossed_ids = set()

    def count_vehicle(self, vehicle_id, vehicle_type):
        if vehicle_id not in self.counted_ids:
            self.counted_ids.add(vehicle_id)
            if vehicle_type in self.vehicle_counts:
                self.vehicle_counts[vehicle_type] += 1
            self.total_vehicles += 1
        return self.vehicle_counts

    def check_line_crossing(
        self, vehicle_id, current_y, line_y=300
    ):
        direction = None
        previous_y = self.previous_positions.get(vehicle_id)
        if vehicle_id not in self.crossed_ids:
            if previous_y is not None:
                if previous_y < line_y and current_y >= line_y:
                    direction = "IN"
                    self.in_count += 1
                elif previous_y > line_y and current_y <= line_y:
                    direction = "OUT"
                    self.out_count += 1
                if direction is not None:
                    self.crossed_ids.add(vehicle_id)
        self.previous_positions[vehicle_id] = current_y
        return direction

    def get_analytics(self):
        return {
            "total_vehicles": self.total_vehicles,
            "vehicle_counts": self.vehicle_counts,
            "in_count": self.in_count,
            "out_count": self.out_count
        }

if __name__ == "__main__":
    analytics = VehicleAnalytics()
    analytics.count_vehicle(1, "car")
    analytics.count_vehicle(2, "motorcycle")
    print(analytics.check_line_crossing(1, 250))
    print(analytics.check_line_crossing(1, 320))
    print(analytics.get_analytics())