#project introduction
import csv
print("================================")
print("            LOGLENS             ")
print("================================")
print("System Log Analysis Tool")
print("Ready to analyse system logs!")

print("\n")

#reading file that contains the logs
try:
    file = open("data/sample_logs.txt", "r")
    contents = file.read()
    file.close()

except FileNotFoundError:
    print("Error: Log file not found.")

else:
    lines = contents.splitlines()


    #initializing the counter variables

    error_count = 0
    warning_count = 0
    info_count = 0 
    unknown_count = 0

    #analzing the log entries
    error_messages = {}
    print(" \n")
    for line in lines:
        #introduced strip to handle blank lines
        if line.strip() == "":
            continue
        if "ERROR" in line:
            print("ERROR:",line)
            error_count += 1

            parts = line.split()
            error_message = " ".join(parts[3:])
            if error_message in error_messages:
                error_messages[error_message] += 1
            else:
                error_messages[error_message] = 1

        elif "WARNING" in line:
            print("WARNING:", line)
            warning_count += 1
        elif "INFO" in line:
            print("INFO:", line)
            info_count += 1
        else:
            print("UNKNOWN:", line)
            unknown_count += 1


    #identifying most frequent errors 
    most_common_error = ""
    highest_count = 0

    for error, count in error_messages.items():
        if count > highest_count:
            highest_count = count
            most_common_error = error
            
    print("\nMost Frequent Error:")
    print(most_common_error)
    print("Occurrences:", highest_count)

    #identifying recurring errors
    print("\nRecurring Errors:")
    for error, count in error_messages.items():
        print(error, ":", count)

    print("\n")
    print("ERROR Entries: ",error_count)
    print("WARNING Entries: ", warning_count)
    print("INFO Entries: ", info_count)
    print("UNKNOWN Entries: ", unknown_count)

    print("\n")
    #adding the entries
    total_count = error_count + unknown_count + warning_count + info_count
    print("Total entries:", total_count)

    #displaying analysis results in a summary
    print("\n================================")
    print("          LOGLENS SUMMARY")
    print("================================")
    print("Total log entries:", total_count)
    print("Errors:", error_count)
    print("Warnings:", warning_count)
    print("Info messages:", info_count)
    print("Unknown entries:", unknown_count)
    print("Most frequent error:", most_common_error)
    print("Occurrences:", highest_count)
    print("================================")

    with open("reports/loglens_report.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Log Category", "Count"])
        writer.writerow(["Errors", error_count])
        writer.writerow(["Warnings", warning_count])
        writer.writerow(["Info", info_count])
        writer.writerow(["Unknown", unknown_count])
        writer.writerow(["Total", total_count])
        print("CSV report generated successfully!")