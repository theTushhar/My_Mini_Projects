# ExcelParserAndAnalyser

## Overview

This Java Spring Boot application efficiently parses data from an Excel sheet, saves it to an H2 in-memory database, and performs insightful data analysis.

### Prerequisites

Ensure your system meets the following requirements before running the application:

- Java 17 or higher
- Maven

### Installation

Follow these steps to install and run the application:

1. Clone the repository to your local machine.
2. Navigate to the `ExcelParserAndAnalyser` directory in a terminal window.
3. Ensure the `Assignment_Timecard.xlsx` file is present in the project root directory.
4. Execute the following command to install the dependencies and compile the project:

```bash
mvn install
```

### Usage

To run the application and see the analysis:

1. Open a terminal window and navigate to the project directory.
2. Launch the application using:

```bash
mvn spring-boot:run
```

3. The application will:
   - Parse data from `Assignment_Timecard.xlsx`.
   - Save the data into an H2 in-memory database.
   - Perform analysis (Consecutive days, short breaks between shifts, and long shifts).
   - Print the results directly to the console.

### Database Configuration

The application is configured to use an **H2 In-Memory Database** by default for ease of testing and validation. You can access the H2 console (if the application is kept running) at `http://localhost:8080/h2-console` with the following credentials:

- **JDBC URL:** `jdbc:h2:mem:testdb`
- **User Name:** `sa`
- **Password:** `password`

### Code Overview

- **`YourApplication`**: The entry point that orchestrates the workflow.
- **`WorkEntryService`**: Handles Excel parsing using Apache POI and saves data to the repository.
- **`WorkEntryAnalysisService`**: Contains the logic for data analysis (consecutive days, break durations, and shift lengths).
- **`WorkEntry`**: The JPA entity representing a row in the timecard.

### Conclusion

ExcelParserAndAnalyser is a mini Java Spring Boot application showcasing efficient data parsing, database integration, and insightful analysis. Feel empowered to explore, analyze, and elevate your data!
