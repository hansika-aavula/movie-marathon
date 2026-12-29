# New Year's Eve Movie Marathon
# Write your program in this file. It's the one you turn in.
# Work in order: Level 1 first, then 2, 3, 4, 5. Run "python check.py" any time.
#
# My plan:
#

from data import CHART, EVENTS, SHOWS


# -------- Level 1 --------
# Every open seat, as a list of (row, seat).
def open_seats(chart):
    seats = []
    for row_number, row in enumerate(chart, start = 1):
        for seat_number, seat in enumerate(row, start = 1):
            if seat == "O":
                seats.append((row_number, seat_number))
    return seats


# -------- Level 2 --------
# Every way to seat `size` people side by side in one row.
# Each way is a list of (row, seat).
def all_spots(chart, size):
    if size <= 0:
        return []
    spots = []
    for row_number, row in enumerate(chart, start = 1):
        for start in range(len(row) - size + 1):
            if row[start : start + size] == "O" * size:
                spot = []
                for index in range(start, start + size):
                    spot.append((row_number, index + 1))
                spots.append(spot)
    return spots


# -------- Level 3 --------
# The (row, seat) of the leftmost seat of the best spot, or None.
# The README has the space rule, the distance rule and the tie rules.
def has_space(row, left_seat, size):
    left_index = left_seat - 1
    after_group = left_index + size
    left_clear = left_index == 0 or row[left_index - 1] == "O"
    right_clear = after_group == len(row) or row[after_group] == "O"
    return left_clear and right_clear

def best_spot(chart, size):
    middle_row = (len(chart) + 1) / 2
    best_position = None
    best_rank = None
    for spot in all_spots(chart, size):
        row_number, left_seat = spot[0]
        row = chart[row_number - 1]
        if not has_space(row, left_seat, size):
            continue
        middle_seat = (len(row) + 1) / 2
        group_middle = left_seat + (size - 1) / 2
        distance = abs(row_number - middle_row) + abs(group_middle - middle_seat)
        rank = (distance, -row_number, left_seat)
        if best_rank is None or rank < best_rank:
            best_rank = rank
            best_position = (row_number, left_seat)
    return best_position


# -------- Level 4 --------
# Run a night of bookings and cancellations.
# Returns (final_chart, seated, waitlist).
def run_night(chart, events):
    return None


# -------- Level 5 --------
# One spot per show for a group that stays all night, with the fewest moves.
def marathon_plan(shows, size):
    return None


if __name__ == "__main__":
    # Try your functions here.
    print(open_seats(CHART))
