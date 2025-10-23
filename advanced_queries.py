#!/usr/bin/env python3
"""
Advanced Code Queries for Apache Commons IO
Implements custom queries similar to UQL (Understand Query Language)
"""

import os
import re
from pathlib import Path
from collections import defaultdict

class AdvancedQueryEngine:
    def __init__(self, root_dir):
        self.root_dir = Path(root_dir)
        self.java_files = list(self.root_dir.rglob('*.java'))
        
    def query_public_methods_with_params_and_boolean_return(self, min_params=5):
        """
        Query 1: Find all public methods with more than N parameters and boolean return type
        """
        print(f"\nQuery 1: Public methods with >{min_params} parameters returning boolean")
        print("=" * 80)
        
        results = []
        pattern = r'public\s+(?:static\s+)?(?:final\s+)?boolean\s+(\w+)\s*\(([^)]*)\)'
        
        for file_path in self.java_files:
            try:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                    lines = content.split('\n')
                    
                matches = re.finditer(pattern, content)
                
                for match in matches:
                    method_name = match.group(1)
                    params = match.group(2)
                    
                    # Count parameters
                    if params.strip():
                        param_count = len([p for p in params.split(',') if p.strip()])
                    else:
                        param_count = 0
                    
                    if param_count > min_params:
                        # Find line number
                        line_num = content[:match.start()].count('\n') + 1
                        
                        results.append({
                            'file': str(file_path.relative_to(self.root_dir.parent)),
                            'method': method_name,
                            'param_count': param_count,
                            'parameters': params,
                            'line': line_num
                        })
                        
            except Exception as e:
                pass
        
        return results
    
    def query_empty_catch_blocks(self):
        """
        Query 2: Find all empty catch blocks or catch blocks with only comments
        """
        print("\nQuery 2: Empty or comment-only catch blocks")
        print("=" * 80)
        
        results = []
        
        for file_path in self.java_files:
            try:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                
                # Pattern to match catch blocks
                catch_pattern = r'catch\s*\([^)]+\)\s*\{([^}]*)\}'
                
                matches = re.finditer(catch_pattern, content, re.DOTALL)
                
                for match in matches:
                    catch_body = match.group(1)
                    
                    # Remove comments and whitespace
                    cleaned_body = re.sub(r'//.*?\n', '', catch_body)
                    cleaned_body = re.sub(r'/\*.*?\*/', '', cleaned_body, flags=re.DOTALL)
                    cleaned_body = cleaned_body.strip()
                    
                    if not cleaned_body or len(cleaned_body) < 5:
                        line_num = content[:match.start()].count('\n') + 1
                        
                        results.append({
                            'file': str(file_path.relative_to(self.root_dir.parent)),
                            'line': line_num,
                            'catch_body': match.group(1).strip()[:100]  # First 100 chars
                        })
                        
            except Exception as e:
                pass
        
        return results
    
    def query_comment_to_code_ratio(self):
        """
        Query 3: Calculate comment-to-code ratio for each file
        """
        print("\nQuery 3: Comment-to-code ratio analysis")
        print("=" * 80)
        
        results = []
        
        for file_path in self.java_files:
            try:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                    lines = content.split('\n')
                
                code_lines = 0
                comment_lines = 0
                in_block_comment = False
                
                for line in lines:
                    stripped = line.strip()
                    
                    if not stripped:
                        continue
                    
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
                    
                    if stripped.startswith('//'):
                        comment_lines += 1
                        continue
                    
                    code_lines += 1
                
                if code_lines > 0:
                    ratio = comment_lines / code_lines
                    results.append({
                        'file': str(file_path.relative_to(self.root_dir.parent)),
                        'code_lines': code_lines,
                        'comment_lines': comment_lines,
                        'ratio': ratio
                    })
                    
            except Exception as e:
                pass
        
        # Sort by ratio
        results.sort(key=lambda x: x['ratio'])
        
        return results
    
    def query_unused_methods(self):
        """
        Query 4: Identify potentially unused methods (not called anywhere)
        This is a simplified analysis - may have false positives
        """
        print("\nQuery 4: Potentially unused methods (dead code detection)")
        print("=" * 80)
        
        # First, collect all method definitions
        method_definitions = {}
        all_content = ""
        
        for file_path in self.java_files:
            try:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                    all_content += content
                
                # Find method definitions (public/protected/private)
                method_pattern = r'(?:public|private|protected)\s+(?:static\s+)?(?:\w+\s+)?(\w+)\s*\('
                
                matches = re.finditer(method_pattern, content)
                for match in matches:
                    method_name = match.group(1)
                    if method_name not in ['main', 'equals', 'hashCode', 'toString', 
                                          'clone', 'finalize']:  # Exclude common methods
                        if method_name not in method_definitions:
                            method_definitions[method_name] = []
                        
                        line_num = content[:match.start()].count('\n') + 1
                        method_definitions[method_name].append({
                            'file': str(file_path.relative_to(self.root_dir.parent)),
                            'line': line_num
                        })
                        
            except Exception as e:
                pass
        
        # Check which methods are never called
        unused_methods = []
        for method_name, locations in method_definitions.items():
            # Simple check: search for method calls
            call_pattern = rf'\b{method_name}\s*\('
            calls = len(re.findall(call_pattern, all_content))
            
            # If called less than 3 times (definition + 1-2 calls), might be unused
            # This is heuristic and may have false positives
            if calls <= len(locations) + 1:  # Just definition + maybe one call
                for location in locations:
                    unused_methods.append({
                        'method': method_name,
                        'file': location['file'],
                        'line': location['line'],
                        'call_count': calls - len(locations)
                    })
        
        return unused_methods
    
    def generate_query_report(self, output_file='advanced_queries_report.txt'):
        """Generate comprehensive query report"""
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("=" * 80 + "\n")
            f.write("ADVANCED CODE QUERIES REPORT\n")
            f.write("=" * 80 + "\n\n")
            
            # Query 1: Public methods with many parameters returning boolean
            f.write("QUERY 1: Public Methods with >5 Parameters Returning Boolean\n")
            f.write("-" * 80 + "\n")
            results1 = self.query_public_methods_with_params_and_boolean_return(5)
            
            if results1:
                f.write(f"Found {len(results1)} methods:\n\n")
                for r in results1:
                    f.write(f"Method: {r['method']}\n")
                    f.write(f"File: {r['file']}:{r['line']}\n")
                    f.write(f"Parameters ({r['param_count']}): {r['parameters'][:80]}...\n\n")
            else:
                f.write("No methods found matching this criteria.\n\n")
            
            f.write("\nWhy this matters: Methods with many parameters are harder to maintain\n")
            f.write("and understand. Consider using parameter objects or builder pattern.\n\n")
            
            # Query 2: Empty catch blocks
            f.write("\n" + "=" * 80 + "\n")
            f.write("QUERY 2: Empty or Comment-Only Catch Blocks\n")
            f.write("-" * 80 + "\n")
            results2 = self.query_empty_catch_blocks()
            
            if results2:
                f.write(f"Found {len(results2)} empty catch blocks:\n\n")
                for r in results2[:20]:  # Limit to first 20
                    f.write(f"File: {r['file']}:{r['line']}\n")
                    f.write(f"Catch body: {r['catch_body']}\n\n")
            else:
                f.write("No empty catch blocks found.\n\n")
            
            f.write("\nWhy this is bad practice:\n")
            f.write("- Silently swallows exceptions, hiding errors\n")
            f.write("- Makes debugging difficult\n")
            f.write("- Violates fail-fast principle\n")
            f.write("- At minimum, should log the exception\n\n")
            
            # Query 3: Comment-to-code ratio
            f.write("\n" + "=" * 80 + "\n")
            f.write("QUERY 3: Top 10 Least Commented Files\n")
            f.write("-" * 80 + "\n")
            results3 = self.query_comment_to_code_ratio()
            
            f.write(f"{'File':<60} {'Code':<10} {'Comments':<10} {'Ratio':<10}\n")
            f.write("-" * 90 + "\n")
            
            for r in results3[:10]:
                f.write(f"{r['file']:<60} {r['code_lines']:<10} "
                       f"{r['comment_lines']:<10} {r['ratio']:<10.2f}\n")
            
            f.write("\n\nTop 10 Most Commented Files:\n")
            f.write("-" * 80 + "\n")
            f.write(f"{'File':<60} {'Code':<10} {'Comments':<10} {'Ratio':<10}\n")
            f.write("-" * 90 + "\n")
            
            for r in results3[-10:]:
                f.write(f"{r['file']:<60} {r['code_lines']:<10} "
                       f"{r['comment_lines']:<10} {r['ratio']:<10.2f}\n")
            
            # Query 4: Unused methods
            f.write("\n\n" + "=" * 80 + "\n")
            f.write("QUERY 4: Potentially Unused Methods (Sample)\n")
            f.write("-" * 80 + "\n")
            f.write("Note: This is a simplified analysis and may have false positives.\n")
            f.write("Methods used via reflection or inheritance may be flagged.\n\n")
            
            results4 = self.query_unused_methods()
            
            if results4:
                f.write(f"Found {len(results4)} potentially unused methods (showing first 20):\n\n")
                for r in results4[:20]:
                    f.write(f"Method: {r['method']}\n")
                    f.write(f"File: {r['file']}:{r['line']}\n")
                    f.write(f"Call count: {r['call_count']}\n\n")
            else:
                f.write("Analysis could not identify unused methods.\n\n")
        
        print(f"\nAdvanced queries report saved to {output_file}")


def main():
    print("Apache Commons IO - Advanced Code Queries")
    print("=" * 80)
    
    query_engine = AdvancedQueryEngine('commons-io/src/main/java')
    query_engine.generate_query_report('advanced_queries_report.txt')
    
    print("\n" + "=" * 80)
    print("Query analysis complete!")
    print("=" * 80)


if __name__ == '__main__':
    main()

