#!/usr/bin/env python3
"""
Apache Commons IO Project Analysis Script
Analyzes Java codebase for metrics, complexity, and code quality
"""

import os
import re
from pathlib import Path
from collections import defaultdict
import json

class JavaCodeAnalyzer:
    def __init__(self, root_dir):
        self.root_dir = Path(root_dir)
        self.java_files = []
        self.metrics = {
            'total_files': 0,
            'total_lines': 0,
            'total_code_lines': 0,
            'total_comment_lines': 0,
            'total_blank_lines': 0,
            'classes': [],
            'methods': [],
            'packages': defaultdict(list),
            'file_metrics': []
        }
        
    def find_java_files(self):
        """Find all Java files in the project"""
        for file_path in self.root_dir.rglob('*.java'):
            if 'test' not in str(file_path):  # Exclude test files for main analysis
                self.java_files.append(file_path)
        self.metrics['total_files'] = len(self.java_files)
        return self.java_files
    
    def count_lines(self, file_path):
        """Count different types of lines in a file"""
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
                lines = content.split('\n')
                
            total_lines = len(lines)
            comment_lines = 0
            blank_lines = 0
            in_block_comment = False
            
            for line in lines:
                stripped = line.strip()
                
                if not stripped:
                    blank_lines += 1
                    continue
                
                # Check for block comments
                if '/*' in stripped:
                    in_block_comment = True
                    comment_lines += 1
                    if '*/' in stripped:
                        in_block_comment = False
                    continue
                
                if in_block_comment:
                    comment_lines += 1
                    if '*/' in stripped:
                        in_block_comment = False
                    continue
                
                # Check for single-line comments
                if stripped.startswith('//'):
                    comment_lines += 1
                    continue
            
            code_lines = total_lines - comment_lines - blank_lines
            
            return {
                'total': total_lines,
                'code': code_lines,
                'comment': comment_lines,
                'blank': blank_lines,
                'comment_ratio': comment_lines / total_lines if total_lines > 0 else 0
            }
        except Exception as e:
            print(f"Error reading {file_path}: {e}")
            return None
    
    def calculate_cyclomatic_complexity(self, content):
        """Calculate cyclomatic complexity for Java code"""
        # Simplified cyclomatic complexity calculation
        # CC = Number of decision points + 1
        decision_keywords = [
            r'\bif\s*\(',
            r'\bwhile\s*\(',
            r'\bfor\s*\(',
            r'\bcase\s+',
            r'\bcatch\s*\(',
            r'\b\?\s*',  # ternary operator
            r'\&\&',
            r'\|\|'
        ]
        
        complexity = 1  # Base complexity
        for keyword in decision_keywords:
            complexity += len(re.findall(keyword, content))
        
        return complexity
    
    def extract_methods(self, file_path, content):
        """Extract method information from Java file"""
        methods = []
        
        # Pattern to match Java methods
        # This is a simplified pattern
        method_pattern = r'(?:public|private|protected|static|\s)+[\w\<\>\[\]]+\s+(\w+)\s*\([^\)]*\)\s*(?:throws\s+[\w\s,]+)?\s*\{'
        
        matches = re.finditer(method_pattern, content)
        
        for match in matches:
            method_name = match.group(1)
            start_pos = match.start()
            
            # Find the method body
            brace_count = 1
            pos = content.find('{', start_pos)
            if pos == -1:
                continue
                
            pos += 1
            method_start = pos
            
            while brace_count > 0 and pos < len(content):
                if content[pos] == '{':
                    brace_count += 1
                elif content[pos] == '}':
                    brace_count -= 1
                pos += 1
            
            method_body = content[method_start:pos-1]
            method_lines = len(method_body.split('\n'))
            complexity = self.calculate_cyclomatic_complexity(method_body)
            
            methods.append({
                'name': method_name,
                'file': str(file_path),
                'lines': method_lines,
                'complexity': complexity
            })
        
        return methods
    
    def extract_classes(self, file_path, content):
        """Extract class information from Java file"""
        classes = []
        
        # Pattern to match Java classes
        class_pattern = r'(?:public|private|protected|\s)*(?:abstract|final|\s)*\s*class\s+(\w+)'
        
        matches = re.finditer(class_pattern, content)
        
        for match in matches:
            class_name = match.group(1)
            classes.append({
                'name': class_name,
                'file': str(file_path)
            })
        
        return classes
    
    def extract_imports(self, content):
        """Extract import statements"""
        import_pattern = r'import\s+([\w\.]+);'
        imports = re.findall(import_pattern, content)
        return imports
    
    def extract_package(self, content):
        """Extract package name"""
        package_pattern = r'package\s+([\w\.]+);'
        match = re.search(package_pattern, content)
        return match.group(1) if match else 'default'
    
    def analyze_file(self, file_path):
        """Analyze a single Java file"""
        try:
            with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                content = f.read()
            
            line_counts = self.count_lines(file_path)
            if not line_counts:
                return None
            
            methods = self.extract_methods(file_path, content)
            classes = self.extract_classes(file_path, content)
            imports = self.extract_imports(content)
            package = self.extract_package(content)
            
            file_complexity = self.calculate_cyclomatic_complexity(content)
            
            file_metrics = {
                'file': str(file_path.relative_to(self.root_dir)),
                'package': package,
                'lines': line_counts,
                'methods': len(methods),
                'classes': len(classes),
                'imports': len(imports),
                'complexity': file_complexity,
                'method_list': methods,
                'class_list': classes
            }
            
            # Update global metrics
            self.metrics['total_lines'] += line_counts['total']
            self.metrics['total_code_lines'] += line_counts['code']
            self.metrics['total_comment_lines'] += line_counts['comment']
            self.metrics['total_blank_lines'] += line_counts['blank']
            self.metrics['methods'].extend(methods)
            self.metrics['classes'].extend(classes)
            self.metrics['packages'][package].append(file_metrics)
            self.metrics['file_metrics'].append(file_metrics)
            
            return file_metrics
            
        except Exception as e:
            print(f"Error analyzing {file_path}: {e}")
            return None
    
    def analyze_all(self):
        """Analyze all Java files in the project"""
        print("Finding Java files...")
        self.find_java_files()
        print(f"Found {len(self.java_files)} Java source files")
        
        print("\nAnalyzing files...")
        for i, file_path in enumerate(self.java_files, 1):
            if i % 50 == 0:
                print(f"Processed {i}/{len(self.java_files)} files...")
            self.analyze_file(file_path)
        
        print(f"\nAnalysis complete!")
        return self.metrics
    
    def generate_report(self, output_file='analysis_report.txt'):
        """Generate a comprehensive analysis report"""
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("=" * 80 + "\n")
            f.write("APACHE COMMONS IO - CODE ANALYSIS REPORT\n")
            f.write("=" * 80 + "\n\n")
            
            # Project Overview
            f.write("1. PROJECT OVERVIEW\n")
            f.write("-" * 80 + "\n")
            f.write(f"Total Java Files: {self.metrics['total_files']}\n")
            f.write(f"Total Lines of Code: {self.metrics['total_lines']}\n")
            f.write(f"  - Code Lines: {self.metrics['total_code_lines']}\n")
            f.write(f"  - Comment Lines: {self.metrics['total_comment_lines']}\n")
            f.write(f"  - Blank Lines: {self.metrics['total_blank_lines']}\n")
            f.write(f"Total Classes: {len(self.metrics['classes'])}\n")
            f.write(f"Total Methods: {len(self.metrics['methods'])}\n")
            f.write(f"Total Packages: {len(self.metrics['packages'])}\n\n")
            
            # Largest files
            f.write("2. LARGEST FILES (by lines of code)\n")
            f.write("-" * 80 + "\n")
            sorted_files = sorted(self.metrics['file_metrics'], 
                                key=lambda x: x['lines']['total'], reverse=True)
            for i, fm in enumerate(sorted_files[:10], 1):
                f.write(f"{i}. {fm['file']}\n")
                f.write(f"   Lines: {fm['lines']['total']} (Code: {fm['lines']['code']}, "
                       f"Comments: {fm['lines']['comment']})\n")
                f.write(f"   Classes: {fm['classes']}, Methods: {fm['methods']}\n\n")
            
            # Complexity Analysis
            f.write("3. COMPLEXITY ANALYSIS\n")
            f.write("-" * 80 + "\n")
            if self.metrics['methods']:
                complexities = [m['complexity'] for m in self.metrics['methods']]
                avg_complexity = sum(complexities) / len(complexities)
                max_complexity = max(complexities)
                
                f.write(f"Average Method Complexity: {avg_complexity:.2f}\n")
                f.write(f"Maximum Method Complexity: {max_complexity}\n")
                f.write(f"Methods with Complexity > 10: "
                       f"{sum(1 for c in complexities if c > 10)}\n")
                f.write(f"Methods with Complexity > 15: "
                       f"{sum(1 for c in complexities if c > 15)}\n\n")
                
                # Most complex methods
                f.write("Top 10 Most Complex Methods:\n")
                sorted_methods = sorted(self.metrics['methods'], 
                                      key=lambda x: x['complexity'], reverse=True)
                for i, method in enumerate(sorted_methods[:10], 1):
                    f.write(f"{i}. {method['name']} (Complexity: {method['complexity']})\n")
                    f.write(f"   File: {method['file']}\n")
                    f.write(f"   Lines: {method['lines']}\n\n")
            
            # Package Structure
            f.write("4. PACKAGE STRUCTURE\n")
            f.write("-" * 80 + "\n")
            for package, files in sorted(self.metrics['packages'].items()):
                f.write(f"Package: {package}\n")
                f.write(f"  Files: {len(files)}\n")
                total_classes = sum(f['classes'] for f in files)
                total_methods = sum(f['methods'] for f in files)
                f.write(f"  Classes: {total_classes}, Methods: {total_methods}\n\n")
            
            # Comment Analysis
            f.write("5. COMMENT ANALYSIS\n")
            f.write("-" * 80 + "\n")
            comment_ratio = (self.metrics['total_comment_lines'] / 
                           self.metrics['total_lines'] * 100 if self.metrics['total_lines'] > 0 else 0)
            f.write(f"Overall Comment Ratio: {comment_ratio:.2f}%\n\n")
            
            # Least commented files
            f.write("Top 10 Least Commented Files:\n")
            sorted_by_comments = sorted(self.metrics['file_metrics'],
                                       key=lambda x: x['lines']['comment_ratio'])
            for i, fm in enumerate(sorted_by_comments[:10], 1):
                if fm['lines']['code'] > 50:  # Only files with substantial code
                    f.write(f"{i}. {fm['file']}\n")
                    f.write(f"   Comment Ratio: {fm['lines']['comment_ratio']*100:.2f}%\n")
                    f.write(f"   Code Lines: {fm['lines']['code']}, "
                           f"Comment Lines: {fm['lines']['comment']}\n\n")
        
        print(f"\nReport saved to {output_file}")
    
    def export_json(self, output_file='analysis_metrics.json'):
        """Export metrics as JSON"""
        # Convert to JSON-serializable format
        export_data = {
            'summary': {
                'total_files': self.metrics['total_files'],
                'total_lines': self.metrics['total_lines'],
                'total_code_lines': self.metrics['total_code_lines'],
                'total_comment_lines': self.metrics['total_comment_lines'],
                'total_blank_lines': self.metrics['total_blank_lines'],
                'total_classes': len(self.metrics['classes']),
                'total_methods': len(self.metrics['methods']),
                'total_packages': len(self.metrics['packages'])
            },
            'file_metrics': self.metrics['file_metrics'],
            'methods': self.metrics['methods'],
            'classes': self.metrics['classes']
        }
        
        with open(output_file, 'w', encoding='utf-8') as f:
            json.dump(export_data, f, indent=2)
        
        print(f"Metrics exported to {output_file}")


def main():
    print("Apache Commons IO Code Analysis")
    print("=" * 80)
    
    # Analyze the main source directory
    analyzer = JavaCodeAnalyzer('commons-io/src/main/java')
    metrics = analyzer.analyze_all()
    
    # Generate reports
    analyzer.generate_report('analysis_report.txt')
    analyzer.export_json('analysis_metrics.json')
    
    print("\n" + "=" * 80)
    print("Analysis complete! Check the following files:")
    print("  - analysis_report.txt: Detailed text report")
    print("  - analysis_metrics.json: JSON format metrics")
    print("=" * 80)


if __name__ == '__main__':
    main()

