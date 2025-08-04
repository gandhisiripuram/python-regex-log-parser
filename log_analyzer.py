#!/usr/bin/python3
import re
import csv
import operator 

# It's good practice to define the file path at the top
file = "syslog.log"

# Initialize all dictionaries
error_stats = {}
user_stats = {} # This will hold the combined INFO and ERROR counts per user

with open(file, 'r') as f:
    for line in f:
        # --- Check for ERROR lines ---
        error_result = re.search(r"ticky: ERROR ([\w ']*) \((\w+)\)", line)
        
        # --- Check for INFO lines ---
        info_result = re.search(r"ticky: INFO ([\w ']*)\s\[#\d+\]\s\((\w+)\)", line)

        # --- Process ERROR lines ---
        if error_result:
            error_message = error_result.group(1).strip()
            username = error_result.group(2).strip()
            
            error_stats[error_message] = error_stats.get(error_message, 0) + 1
            
            user_stats[username] = user_stats.get(username, {'INFO': 0, 'ERROR': 0})
            user_stats[username]['ERROR'] += 1

        # --- Process INFO lines ---
        elif info_result:
            username = info_result.group(2).strip()
            
            user_stats[username] = user_stats.get(username, {'INFO': 0, 'ERROR': 0})
            user_stats[username]['INFO'] += 1

# --- Sort and Prepare Final Data Structures ---
# Sorting the error statistics by count, descending
final_error_stats = sorted(error_stats.items(), key=operator.itemgetter(1), reverse=True)

# Sorting the user statistics alphabetically by username
final_user_stats = sorted(user_stats.items())


# --- Write the Error Statistics CSV ---
with open("error_message.csv", 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    # Write header
    writer.writerow(['Error', 'Count'])
    # Write data rows
    writer.writerows(final_error_stats)


# --- Write the User Statistics CSV ---
with open("user_statistics.csv", 'w', newline='') as csvfile:
    writer = csv.writer(csvfile)
    # Write header
    writer.writerow(['Username', 'INFO', 'ERROR'])
    # Iterate over the list of tuples to write the data rows
    for item in final_user_stats:
        username = item[0]
        stats = item[1]
        writer.writerow([username, stats['INFO'], stats['ERROR']])

print("Reports 'error_stats.csv' and 'user_stats.csv' generated successfully.")
