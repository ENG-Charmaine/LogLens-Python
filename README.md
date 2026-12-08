#LogLens

1. Project Overview:
LogLens is a Python-based system log analysis tool designed to read, analyse, and summarise system log files.

2. Problem Statement:

Software applications and computer systems create log files to record their activities, system events, warnings and errors. These log files can become very large and hard to interpret, especially when users are trying to identify which problems or errors happen most often.

Manually reviewing these files can be time-consuming, inefficient and prone to human error. Also, many events occurring in a large volume of text can cause missing information that is important.

So, there is a need for a simple automated tool to process log files, categorise recorded events, identify recurring errors and present the findings in an organized format.

3. Proposed Solution:

LogLens identifies important events recorded by software systems such as informational messages, warnings and errors. It automatically organises log entries, calculates how frequent types of events show up and identifies recurring errors while generating a readable summary report.

4. Features:

- Reads text-based system log files.
- Classifies entries as INFO, WARNING, ERROR or UNKNOWN.
- Counts entries in each category.
- Identifies recurring error messages.
- Determines the most frequently occurring error.
- Ignores blank lines.
- Handles missing and empty log files.
- Displays an analysis summary in the terminal.
- Exports analysis results into a CSV file.

5. Technologies Used:

- Programming Language: Python
- CSV Processing: Python's built-in csv module
- Development Environment: Visual Studio Code
- Data Storage: Text files and CSV files

6. Project Structure:

        LogLens/
        ├── data/
        │   ├── sample_logs.txt
        │   └── empty_logs.txt
        │
        ├── reports/
        │   └── loglens_report.csv
        │
        ├── src/
        │   └── loglens.py
        │
        ├── tests/
        │   └── test_cases.md
        │
        ├── .gitignore
        ├── README.md
        └── requirements.txt

7. How To Run The Project:
    What you need to have:
    Python installed on your computer.
    Visual Studio Code or another Python development environment.

    Running LogLens: 
    1. Download or clone the repository.
    2. Open the project folder.
    3. Open a terminal in the main LogLens directory.
    4. Run the following command:
        python src/loglens.py

    What will happen(Observation):
    The program will read the sample log file, analyse its contents and display the results in the terminal.
    The CSV report will be generated inside the reports folder.

8. Testing

LogLens was tested manually using different test scenarios to check how it handles different types of input.

  The testing included:
- Missing log files.
- Empty log files.
- Blank lines.
- Unrecognised log levels.
- Recurring error messages.
- Log category counting.
- CSV report generation.

The documented test cases and their results can be found in tests/test_cases.md.

9. Learning Outcomes

Through developing LogLens, I gained practical experience in:

- Python file handling.
- Conditional statements and loops.
- Dictionaries and data processing.
- Exception handling.
- Counting and analysing data.
- CSV file generation.
- Manual testing and debugging.

10. Future Improvements

Possible improvements include:
    1. Supporting additional log formats.
    2. Improving how log levels are identified.
    3. Allowing users to select different input files.
    4. Expanding the analysis and reporting capabilities.


