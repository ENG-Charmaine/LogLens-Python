#Manual Testing: Running LogLens and inspecting output

Test Case 01: Missing Log File
    
Aim of the test: to verify that LogLes can handle a missing log file without crashing

Test Procedure:

1. Temporarily rename sample_logs.txt to a file name not used in the project
2. Run the LogLens Program
3. Observe the terminal output.

Expected results: 
An expected FileNotFound Error. The program should not display a Python traceback.

Actual result:

LogLens displayed "Error: Log file not found." without producing a Python traceback.

Status: PASSED


Test Case 02: Empty Log File
Aim of the test:
To verify that LogLens can process an empty log file.

Test procedure:

1. Create an empty log file in the data folder.
2. Replace the sample_logs.txt with name.txt
3. Run the LogLens program.
4. Observe the summary and counts.

Expected result:
All log category counts should be zero, and the program should complete without crashing.

Actual result:
LogLens processed the empty file successfully. All category counts were zero.

Status: PASSED

Test Case 03: Blank Lines in Log File

Aim of the test:

To verify that LogLens ignores blank lines when processing log entries.

Test procedure:
1. Add a blank line to the sample log file.
2. Run the program.
3. Check whether the blank line is counted as an unknown entry.

Expected result:
Blank lines should be ignored and should not affect the log category counts.

Actual result:
The blank line initially increased the unknown count. After implementing the blank-line check using strip() and continue, the blank line was successfully ignored.

Status: PASSED

Test Case 04: Unknown log levels

Aim of the test:
To verify that LogLens correctly identifies unrecognised log levels.

Test Procedure:

1. Add a DEBUG entry to the sample log file
2. Add a CRITICAL entry
3. Run the program and observe their classification

Expected result: 
Unrecognised log levels should be classified as UNKNOWN.

Actual result:
Both DEBUG and CRITICAL entries were correctly classified as UNKNOWN.


Status: PASSED

Test Case 05: Recurring Error Detection

Aim of the test:

To verify that LogLens correctly counts repeated error messages.

Test procedure:
1. Add another occurrence of an existing error message.
2. Run the program.
3. Observe the recurring error counts.

Expected result:
Repeated error messages should be grouped together, and their occurrence counts should increase correctly.

Actual result:
LogLens correctly counted both "Database connection failed" and "Authentication failed" three times each.

Status: PASSED

Test Case 06: Log Category Counting

Aim of the test:
To verify that LogLens correctly counts the different categories of log entries.

Test Procedure:

Run LogLens using the modified sample log file.

Compare the displayed category counts with the entries in the file.

Check the total number of entries.

Expected result:
The category counts should accurately reflect the log entries, and the total should equal the sum of all categories.

Actual result:

    LogLens correctly displayed:
            Errors: 6
            Warnings: 3
            Info: 7
            Unknown: 2

            Total entries: 18

Status: PASSED

Test Case 07: CSV Report Generation

Aim of the test:
To verify that LogLens exports its analysis results into a CSV file.

Test procedure:
1. Run the LogLens program.
2. Open the reports folder.
3. Locate loglens_report.csv.
4. Open the CSV file and inspect its contents.

Expected result:
A CSV file should be generated containing the log category headings and their corresponding counts.

Actual result:
LogLens successfully generated loglens_report.csv. The exported data was verified using Notepad and VS Code. The following values appears in both notepad and vs code as output:

Log Category,Count
Errors,6
Warnings,3
Info,7
Unknown,2
Total,18

Status: PASSED