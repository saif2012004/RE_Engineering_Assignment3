#!/usr/bin/env python3
"""
Dependency Analysis Script for Apache Commons IO
Analyzes package dependencies, circular dependencies, and coupling
"""

import os
import re
from pathlib import Path
from collections import defaultdict
import json

class DependencyAnalyzer:
    def __init__(self, root_dir):
        self.root_dir = Path(root_dir)
        self.dependencies = defaultdict(set)  # package -> set of dependencies
        self.reverse_dependencies = defaultdict(set)  # package -> set of dependents
        self.file_dependencies = defaultdict(set)  # file -> set of imported files
        
    def extract_package(self, content):
        """Extract package name from Java file"""
        package_pattern = r'package\s+([\w\.]+);'
        match = re.search(package_pattern, content)
        return match.group(1) if match else 'default'
    
    def extract_imports(self, content):
        """Extract import statements"""
        import_pattern = r'import\s+([\w\.]+(?:\.\w+)*);'
        imports = re.findall(import_pattern, content)
        return imports
    
    def analyze_dependencies(self):
        """Analyze package dependencies"""
        print("Analyzing package dependencies...")
        
        java_files = list(self.root_dir.rglob('*.java'))
        print(f"Found {len(java_files)} Java files")
        
        # First pass: map classes to packages
        class_to_package = {}
        for file_path in java_files:
            try:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                
                package = self.extract_package(content)
                
                # Extract class names
                class_pattern = r'(?:public|private|protected|\s)*(?:abstract|final|\s)*\s*(?:class|interface|enum)\s+(\w+)'
                classes = re.findall(class_pattern, content)
                
                for class_name in classes:
                    class_to_package[class_name] = package
                    
            except Exception as e:
                print(f"Error processing {file_path}: {e}")
        
        # Second pass: analyze dependencies
        for file_path in java_files:
            try:
                with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
                    content = f.read()
                
                package = self.extract_package(content)
                imports = self.extract_imports(content)
                
                for import_stmt in imports:
                    # Extract package from import
                    import_parts = import_stmt.split('.')
                    
                    # Check if it's importing from commons-io
                    if 'org.apache.commons.io' in import_stmt:
                        # Extract the package portion
                        if len(import_parts) > 4:  # org.apache.commons.io.XXX
                            imported_package = '.'.join(import_parts[:5])
                        else:
                            imported_package = import_stmt
                        
                        if imported_package != package:
                            self.dependencies[package].add(imported_package)
                            self.reverse_dependencies[imported_package].add(package)
                            
            except Exception as e:
                print(f"Error analyzing dependencies in {file_path}: {e}")
        
        return self.dependencies
    
    def find_circular_dependencies(self):
        """Find circular dependencies between packages"""
        circular = []
        
        for pkg1 in self.dependencies:
            for pkg2 in self.dependencies[pkg1]:
                if pkg1 in self.dependencies.get(pkg2, set()):
                    pair = tuple(sorted([pkg1, pkg2]))
                    if pair not in circular:
                        circular.append(pair)
        
        return circular
    
    def calculate_coupling(self):
        """Calculate coupling metrics for each package"""
        coupling_metrics = {}
        
        for package in self.dependencies:
            efferent = len(self.dependencies[package])  # Outgoing dependencies
            afferent = len(self.reverse_dependencies[package])  # Incoming dependencies
            
            total_coupling = efferent + afferent
            
            # Instability: I = Ce / (Ce + Ca)
            instability = efferent / (efferent + afferent) if (efferent + afferent) > 0 else 0
            
            coupling_metrics[package] = {
                'efferent': efferent,
                'afferent': afferent,
                'total': total_coupling,
                'instability': instability
            }
        
        return coupling_metrics
    
    def generate_dependency_report(self, output_file='dependency_report.txt'):
        """Generate dependency analysis report"""
        self.analyze_dependencies()
        circular = self.find_circular_dependencies()
        coupling = self.calculate_coupling()
        
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write("=" * 80 + "\n")
            f.write("DEPENDENCY ANALYSIS REPORT\n")
            f.write("=" * 80 + "\n\n")
            
            # Package Dependencies
            f.write("1. PACKAGE DEPENDENCIES\n")
            f.write("-" * 80 + "\n")
            for package, deps in sorted(self.dependencies.items()):
                f.write(f"\nPackage: {package}\n")
                f.write(f"Dependencies ({len(deps)}):\n")
                for dep in sorted(deps):
                    f.write(f"  -> {dep}\n")
            
            # Coupling Metrics
            f.write("\n\n2. COUPLING METRICS\n")
            f.write("-" * 80 + "\n")
            sorted_coupling = sorted(coupling.items(), 
                                   key=lambda x: x[1]['total'], reverse=True)
            
            f.write(f"\n{'Package':<50} {'Efferent':<10} {'Afferent':<10} {'Total':<10} {'Instability':<10}\n")
            f.write("-" * 90 + "\n")
            
            for package, metrics in sorted_coupling:
                f.write(f"{package:<50} {metrics['efferent']:<10} "
                       f"{metrics['afferent']:<10} {metrics['total']:<10} "
                       f"{metrics['instability']:<10.2f}\n")
            
            # Most Coupled Packages
            f.write("\n\n3. TOP 10 MOST COUPLED PACKAGES\n")
            f.write("-" * 80 + "\n")
            for i, (package, metrics) in enumerate(sorted_coupling[:10], 1):
                f.write(f"{i}. {package}\n")
                f.write(f"   Total Coupling: {metrics['total']}\n")
                f.write(f"   Efferent (Outgoing): {metrics['efferent']}\n")
                f.write(f"   Afferent (Incoming): {metrics['afferent']}\n")
                f.write(f"   Instability: {metrics['instability']:.2f}\n\n")
            
            # Circular Dependencies
            f.write("\n4. CIRCULAR DEPENDENCIES\n")
            f.write("-" * 80 + "\n")
            if circular:
                f.write(f"Found {len(circular)} circular dependencies:\n\n")
                for i, (pkg1, pkg2) in enumerate(circular, 1):
                    f.write(f"{i}. {pkg1} <-> {pkg2}\n")
                    f.write(f"   Resolution Suggestion: Consider extracting common functionality\n")
                    f.write(f"   into a separate package or use dependency inversion.\n\n")
            else:
                f.write("No circular dependencies found!\n")
        
        print(f"\nDependency report saved to {output_file}")
        
        # Export to JSON
        json_data = {
            'dependencies': {k: list(v) for k, v in self.dependencies.items()},
            'coupling_metrics': coupling,
            'circular_dependencies': [{'package1': p1, 'package2': p2} for p1, p2 in circular]
        }
        
        with open('dependency_metrics.json', 'w', encoding='utf-8') as f:
            json.dump(json_data, f, indent=2)
        
        print(f"Dependency metrics exported to dependency_metrics.json")


def main():
    print("Apache Commons IO Dependency Analysis")
    print("=" * 80)
    
    analyzer = DependencyAnalyzer('commons-io/src/main/java')
    analyzer.generate_dependency_report('dependency_report.txt')
    
    print("\n" + "=" * 80)
    print("Dependency analysis complete!")
    print("=" * 80)


if __name__ == '__main__':
    main()

