# PySpark Examples Collection

A comprehensive collection of 50 PySpark examples demonstrating various data processing and analytics capabilities.

## Prerequisites

- Apache Spark 3.x
- Python 3.7+
- PySpark library

## Installation

```bash
pip install pyspark
```

## Project Structure

The project contains 50 numbered Python files (1.py through 50.py), each demonstrating different PySpark features and functionalities:

### Data Processing Examples
- **Basic Operations**: DataFrame creation, transformations, and actions
- **Aggregations**: Group by, window functions, and statistical operations
- **Joins**: Various join types and optimization techniques
- **Data Cleaning**: Handling nulls, duplicates, and data quality issues

### Advanced Analytics
- **Machine Learning**: MLlib integration examples
- **Time Series**: Temporal data processing and window operations
- **Graph Processing**: GraphFrames and network analysis
- **Streaming**: Structured streaming examples

### Performance & Optimization
- **Partitioning**: Data partitioning strategies
- **Caching**: Memory management and persistence
- **Broadcast Variables**: Optimizing joins with broadcast
- **UDFs**: User-defined functions and their optimization

## Data Files

The examples use common data files located in the `common_data/` directory:
- `transactions.csv` - Sample transaction data
- Additional datasets as required by specific examples

## Running the Examples

To run any example:

```bash
python [example_number].py
```

For example:
```bash
python 1.py  # Runs the first example
python 25.py # Runs example 25
```

## Configuration

Each example initializes a SparkSession with appropriate configurations. The log level is set to ERROR to reduce verbosity:

```python
spark = SparkSession.builder.appName("ExampleName").getOrCreate()
spark.sparkContext.setLogLevel("ERROR")
```

## Common Patterns

All examples follow a similar structure:
1. Import necessary PySpark modules
2. Create a SparkSession
3. Load or create sample data
4. Perform transformations/analytics
5. Display results
6. Stop the SparkSession

## Notes

- Ensure Spark is properly installed and configured on your system
- Some examples may require additional dependencies or data files
- Memory settings may need adjustment for larger datasets
