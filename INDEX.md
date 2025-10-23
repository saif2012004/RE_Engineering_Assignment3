# Assignment 03: Software Reengineering - File Index

**Course**: Software Reengineering  
**Semester**: Fall 2025  
**Project**: Apache Commons IO Analysis  
**Date**: October 17, 2025

---

## 📋 Table of Contents

1. [Main Deliverables](#main-deliverables)
2. [Analysis Scripts](#analysis-scripts)
3. [Generated Reports](#generated-reports)
4. [Supporting Documentation](#supporting-documentation)
5. [Source Code](#source-code)

---

## Main Deliverables

### 📄 **ASSIGNMENT_REPORT.md**

> **Primary Assignment Report** - Comprehensive report covering all 9 tasks plus bonus  
> Contains: Project overview, architectural analysis, code quality metrics, dependency analysis, code violations, advanced queries, refactoring suggestions, comment analysis, and manual program analysis

**Sections:**

- Task 1: Project Overview
- Task 2: Architectural Analysis
- Task 3: Code Quality Analysis
- Task 4: Dependency and Relationship Exploration
- Task 5: Code Check and Violations
- Task 6: Advanced Querying
- Task 7: Refactoring Suggestions
- Task 8: Comment Analysis
- Task 9: Manual Program Analysis
- Conclusion and Recommendations

---

## Analysis Scripts

### 🐍 Python Analysis Scripts

#### **analyze_project.py**

Python script for initial code analysis

- Counts files, lines of code, classes, and methods
- Calculates cyclomatic complexity metrics
- Generates: `analysis_report.txt`, `analysis_metrics.json`

#### **dependency_analyzer.py**

Package dependency and coupling analysis

- Analyzes package dependencies and imports
- Calculates coupling metrics (Efferent, Afferent, Instability)
- Identifies circular dependencies
- Generates: `dependency_report.txt`, `dependency_metrics.json`

#### **advanced_queries.py**

Advanced code querying and analysis

- Finds public methods with >5 parameters returning boolean
- Identifies empty/comment-only catch blocks
- Calculates comment-to-code ratios
- Detects potentially unused methods
- Generates: `advanced_queries_report.txt`

---

## Generated Reports

### 📊 Analysis Output Files

#### **analysis_report.txt**

Detailed project statistics and metrics

- File counts and LOC breakdown
- Largest files by LOC
- Complexity analysis (average, max, top 10 methods)
- Package structure overview
- Comment analysis

**Key Metrics:**

- Total Java Files: 552 (268 main, 284 test)
- Total LOC: 60,202
- Total Classes: 514
- Total Methods: 3,050
- Average Method Complexity: 1.55
- Max Method Complexity: 30

#### **analysis_metrics.json**

Machine-readable JSON format of all metrics

- Project statistics
- File details with LOC and complexity
- Method complexity data
- Package information

#### **dependency_report.txt**

Package dependency analysis results

- Package dependency relationships
- Coupling metrics per package
- Top 10 most coupled packages
- 5 identified circular dependencies with resolution suggestions

**Identified Circular Dependencies:**

1. `org.apache.commons.io.build ↔ org.apache.commons.io.input`
2. `org.apache.commons.io.build ↔ org.apache.commons.io.file`
3. `org.apache.commons.io.build ↔ org.apache.commons.io.output`
4. `org.apache.commons.io.file ↔ org.apache.commons.io.filefilter`
5. `org.apache.commons.io.input ↔ org.apache.commons.io.output`

#### **dependency_metrics.json**

Machine-readable dependency data

- Package coupling metrics
- Dependency relationships
- Instability calculations

#### **advanced_queries_report.txt**

Results of advanced code queries

- Public methods with >5 parameters (Query 1)
- Empty/comment-only catch blocks (Query 2)
- Comment-to-code ratio analysis (Query 3)
- Potentially unused methods (Query 4)

**Notable Findings:**

- 11 empty or comment-only catch blocks found
- 633 potentially unused methods identified
- Top least commented files identified

---

## Supporting Documentation

### 📚 Documentation Files

#### **README_ANALYSIS.md**

Overview of the analysis process and how to use the scripts

- Analysis overview
- File descriptions
- How to run analysis scripts
- Summary of completed tasks
- Key findings summary

#### **manual_program_analysis.md**

Detailed manual analysis of the most complex method

- Method: `doNormalize` in `FilenameUtils.java`
- Complexity: 30, LOC: 97
- Complete Control Dependence Graph (CDG)
- Complete Data Dependence Graph (DDG)
- Program Dependence Graph (PDG)
- Forward dominance and post-dominance analysis
- Def-use chains
- Refactoring suggestions

**Contents:**

- Source code with statement numbers
- 20 control predicates identified
- 10 variables tracked
- Detailed def-use chains
- PDG visualization
- Complexity factors analysis
- Potential issues identified
- Comprehensive refactoring recommendations

#### **GRAPH_VISUALIZATIONS.md**

Textual representations of dependency graphs

- Butterfly graphs (5 classes)
- Call graphs
- Call-by graphs
- File dependency graphs
- UML class diagrams
- Package dependency graphs

**Analyzed Classes:**

1. `IOUtils` (390 LOC, 132 methods)
2. `FileUtils` (1,105 LOC, 260 methods)
3. `PathUtils` (617 LOC, 106 methods)
4. `FilenameUtils` (694 LOC, 68 methods)
5. `Tailer` (217 LOC, 27 methods)

#### **QUICK_REFERENCE.md**

Concise summary guide for quick lookup

- Project statistics at a glance
- Architecture summary
- Critical issues
- Top complex methods
- Largest files
- Most coupled packages
- Strengths and weaknesses
- Quick refactoring recommendations
- Design patterns identified
- Assignment task checklist

---

## Source Code

### 🗂️ Apache Commons IO Repository

#### **commons-io/**

Cloned Git repository of Apache Commons IO

- **Source**: https://github.com/apache/commons-io.git
- **Version**: Latest as of October 17, 2025
- **Location**: `E:\7 semester\Software Re-engineering\A3\commons-io\`

**Key Directories:**

- `src/main/java/` - Main source code (268 Java files)
- `src/test/java/` - Test code (284 Java files)
- `pom.xml` - Maven build configuration
- `README.md` - Project README

**Main Packages:**

- `org.apache.commons.io` - Core utilities
- `org.apache.commons.io.build` - Builder pattern implementations
- `org.apache.commons.io.file` - File operations
- `org.apache.commons.io.filefilter` - File filtering
- `org.apache.commons.io.input` - Input stream utilities
- `org.apache.commons.io.output` - Output stream utilities
- And 9 more packages...

---

## 📈 Quick Stats Summary

| Metric                    | Value              |
| ------------------------- | ------------------ |
| **Total Files**           | 552 Java files     |
| **Total LOC**             | 60,202             |
| **Total Classes**         | 514                |
| **Total Methods**         | 3,050              |
| **Total Packages**        | 15                 |
| **Avg Complexity**        | 1.55               |
| **Max Complexity**        | 30 (`doNormalize`) |
| **Comment Ratio**         | 57.95%             |
| **Circular Dependencies** | 5 identified       |
| **Empty Catch Blocks**    | 11 found           |

---

## 🎯 Assignment Completion Status

- ✅ **Task 1**: Project Overview - _Complete_
- ✅ **Task 2**: Architectural Analysis - _Complete_
- ✅ **Task 3**: Code Quality Analysis - _Complete_
- ✅ **Task 4**: Dependency and Relationship Exploration - _Complete_
- ✅ **Task 5**: Code Check and Violations - _Complete_
- ✅ **Task 6**: Advanced Querying (4 queries) - _Complete_
- ✅ **Task 7**: Refactoring Suggestions - _Complete_
- ✅ **Task 8**: Comment Analysis - _Complete_
- ✅ **Task 9**: Manual Program Analysis (CDG, DDG, PDG) - _Complete_
- ✅ **Bonus**: Version Control Integration - _Complete_

---

## 📝 Notes

1. All analysis was performed using custom Python scripts that simulate the functionality of SciTools Understand tool.
2. The analysis focuses on the Java source files in the Apache Commons IO project.
3. All generated reports are text-based for portability and version control.
4. Scripts can be re-run to update metrics as the codebase evolves.
5. Manual program analysis was performed on `doNormalize` method in `FilenameUtils.java` (the most complex method with cyclomatic complexity of 30).

---

## 📚 How to Navigate

1. **Start with**: `ASSIGNMENT_REPORT.md` for the complete analysis
2. **Quick lookup**: Use `QUICK_REFERENCE.md` for summary statistics
3. **Detailed metrics**: Check individual `.txt` and `.json` report files
4. **Visualizations**: See `GRAPH_VISUALIZATIONS.md` for dependency graphs
5. **Deep dive**: Read `manual_program_analysis.md` for CDG/DDG/PDG analysis
6. **Reproduction**: Run Python scripts to regenerate analysis

---

## 🔧 File Descriptions by Category

### Reports (Human-Readable)

- `ASSIGNMENT_REPORT.md` - Main comprehensive report (all tasks)
- `analysis_report.txt` - Project overview and metrics
- `dependency_report.txt` - Package dependencies and coupling
- `advanced_queries_report.txt` - Advanced query results
- `README_ANALYSIS.md` - Analysis process documentation
- `manual_program_analysis.md` - CDG/DDG/PDG analysis
- `GRAPH_VISUALIZATIONS.md` - Dependency graph representations
- `QUICK_REFERENCE.md` - Summary and quick reference

### Data (Machine-Readable)

- `analysis_metrics.json` - Complete metrics in JSON format
- `dependency_metrics.json` - Dependency data in JSON format

### Scripts (Executable)

- `analyze_project.py` - Main analysis script
- `dependency_analyzer.py` - Dependency analysis script
- `advanced_queries.py` - Advanced querying script

### Source Code

- `commons-io/` - Apache Commons IO project repository

---

**Generated**: October 17, 2025  
**Project Size**: 552 files, 60,202 LOC, 514 classes, 3,050 methods  
**Analysis Tool**: Custom Python scripts (simulating Understand functionality)  
**Assignment**: Software Reengineering - Fall 2025

---

_End of Index_
