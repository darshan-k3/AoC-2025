
NUM_DIGITS_TO_SELECT = 12

if __name__ == '__main__':
    total_output_joltage = 0
    with open('../input.txt') as file:
        for battery in file.readlines():            
            battery_new = ""
            for digit in battery:
                if digit != '\n':
                    battery_new += digit
            id = 0
            num_digits_left = NUM_DIGITS_TO_SELECT
            best_battery = ""
            for i in range(NUM_DIGITS_TO_SELECT):
                max_digit = 0
                for j in range(id, len(battery_new) - (NUM_DIGITS_TO_SELECT - i) + 1):
                    # max_digit = max(max_digit, int(battery_without_newline[search_index]))
                    if int(battery_new[j]) > max_digit:
                        max_digit = int(battery_new[j])
                        id = j + 1
                best_battery += str(max_digit)
            total_output_joltage += int(best_battery)
        print(f'Answer: {total_output_joltage}')