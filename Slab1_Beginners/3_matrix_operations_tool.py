"""
Matrix Operations Tool using NumPy
Interactive tool for performing matrix operations including:
- Addition, Subtraction, Multiplication
- Transpose, Determinant, Inverse
- Eigenvalues, QR Decomposition, SVD
"""

import numpy as np
from numpy.linalg import det, inv, eig, qr, svd
import os
from typing import Union, Tuple

class MatrixOperationsTool:
    """Interactive Matrix Operations Tool"""
    
    def __init__(self):
        self.matrices = {}
        self.history = []
        
    def clear_screen(self):
        """Clear console screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def display_menu(self):
        """Display main menu"""
        print("\n" + "="*60)
        print("╔════════════════════════════════════════════════════════╗")
        print("║          MATRIX OPERATIONS TOOL                         ║")
        print("╚════════════════════════════════════════════════════════╝")
        print("\n1.  Create/Input Matrix")
        print("2.  Display Matrix")
        print("3.  Matrix Addition")
        print("4.  Matrix Subtraction")
        print("5.  Matrix Multiplication")
        print("6.  Matrix Transpose")
        print("7.  Matrix Determinant")
        print("8.  Matrix Inverse")
        print("9.  Eigenvalues & Eigenvectors")
        print("10. QR Decomposition")
        print("11. Singular Value Decomposition (SVD)")
        print("12. Scalar Multiplication")
        print("13. View All Matrices")
        print("14. Clear Matrices")
        print("15. View History")
        print("16. Exit")
        print("="*60)
    
    def get_matrix_input(self, name: str) -> np.ndarray:
        """Get matrix input from user"""
        print(f"\nEnter dimensions for matrix '{name}':")
        rows = int(input("Number of rows: "))
        cols = int(input("Number of columns: "))
        
        print(f"Enter elements for {rows}x{cols} matrix (row by row):")
        matrix_data = []
        
        for i in range(rows):
            row = []
            for j in range(cols):
                element = float(input(f"Element [{i}][{j}]: "))
                row.append(element)
            matrix_data.append(row)
        
        matrix = np.array(matrix_data)
        self.matrices[name] = matrix
        self.history.append(f"Created matrix '{name}' with shape {matrix.shape}")
        return matrix
    
    def display_matrix(self, name: str):
        """Display a stored matrix"""
        if name not in self.matrices:
            print(f"✗ Matrix '{name}' not found!")
            return
        
        print(f"\nMatrix '{name}':")
        print(f"Shape: {self.matrices[name].shape}")
        print(f"Data type: {self.matrices[name].dtype}")
        print("\nContent:")
        print(self.matrices[name])
    
    def add_matrices(self):
        """Add two matrices"""
        name1 = input("Enter first matrix name: ")
        name2 = input("Enter second matrix name: ")
        result_name = input("Enter name for result matrix: ")
        
        if name1 not in self.matrices or name2 not in self.matrices:
            print("✗ One or both matrices not found!")
            return
        
        matrix1 = self.matrices[name1]
        matrix2 = self.matrices[name2]
        
        if matrix1.shape != matrix2.shape:
            print(f"✗ Matrices must have same shape! {matrix1.shape} vs {matrix2.shape}")
            return
        
        result = matrix1 + matrix2
        self.matrices[result_name] = result
        
        print(f"\n✓ Addition Result (stored as '{result_name}'):")
        print(result)
        self.history.append(f"Added '{name1}' + '{name2}' = '{result_name}'")
    
    def subtract_matrices(self):
        """Subtract two matrices"""
        name1 = input("Enter first matrix name: ")
        name2 = input("Enter second matrix name: ")
        result_name = input("Enter name for result matrix: ")
        
        if name1 not in self.matrices or name2 not in self.matrices:
            print("✗ One or both matrices not found!")
            return
        
        matrix1 = self.matrices[name1]
        matrix2 = self.matrices[name2]
        
        if matrix1.shape != matrix2.shape:
            print(f"✗ Matrices must have same shape! {matrix1.shape} vs {matrix2.shape}")
            return
        
        result = matrix1 - matrix2
        self.matrices[result_name] = result
        
        print(f"\n✓ Subtraction Result (stored as '{result_name}'):")
        print(result)
        self.history.append(f"Subtracted '{name1}' - '{name2}' = '{result_name}'")
    
    def multiply_matrices(self):
        """Multiply two matrices"""
        name1 = input("Enter first matrix name: ")
        name2 = input("Enter second matrix name: ")
        result_name = input("Enter name for result matrix: ")
        
        if name1 not in self.matrices or name2 not in self.matrices:
            print("✗ One or both matrices not found!")
            return
        
        matrix1 = self.matrices[name1]
        matrix2 = self.matrices[name2]
        
        if matrix1.shape[1] != matrix2.shape[0]:
            print(f"✗ Cannot multiply! Columns of first ({matrix1.shape[1]}) ≠ "
                  f"rows of second ({matrix2.shape[0]})")
            return
        
        result = np.dot(matrix1, matrix2)
        self.matrices[result_name] = result
        
        print(f"\n✓ Multiplication Result (stored as '{result_name}'):")
        print(result)
        self.history.append(f"Multiplied '{name1}' × '{name2}' = '{result_name}'")
    
    def transpose_matrix(self):
        """Transpose a matrix"""
        name = input("Enter matrix name: ")
        
        if name not in self.matrices:
            print("✗ Matrix not found!")
            return
        
        matrix = self.matrices[name]
        result = matrix.T
        
        print(f"\n✓ Transpose of '{name}':")
        print(result)
        
        save = input("Save as new matrix? (y/n): ").lower()
        if save == 'y':
            result_name = input("Enter name for result: ")
            self.matrices[result_name] = result
            self.history.append(f"Transposed '{name}' → '{result_name}'")
    
    def determinant_matrix(self):
        """Calculate matrix determinant"""
        name = input("Enter matrix name: ")
        
        if name not in self.matrices:
            print("✗ Matrix not found!")
            return
        
        matrix = self.matrices[name]
        
        if matrix.shape[0] != matrix.shape[1]:
            print("✗ Matrix must be square to calculate determinant!")
            return
        
        try:
            det_value = det(matrix)
            print(f"\n✓ Determinant of '{name}': {det_value:.6f}")
            self.history.append(f"Calculated determinant of '{name}' = {det_value:.6f}")
        except np.linalg.LinAlgError:
            print("✗ Cannot calculate determinant (singular matrix)")
    
    def inverse_matrix(self):
        """Calculate matrix inverse"""
        name = input("Enter matrix name: ")
        result_name = input("Enter name for result matrix: ")
        
        if name not in self.matrices:
            print("✗ Matrix not found!")
            return
        
        matrix = self.matrices[name]
        
        if matrix.shape[0] != matrix.shape[1]:
            print("✗ Matrix must be square to calculate inverse!")
            return
        
        try:
            result = inv(matrix)
            self.matrices[result_name] = result
            print(f"\n✓ Inverse of '{name}' (stored as '{result_name}'):")
            print(result)
            self.history.append(f"Calculated inverse of '{name}' → '{result_name}'")
        except np.linalg.LinAlgError:
            print("✗ Matrix is singular (not invertible)")
    
    def eigenvalues_eigenvectors(self):
        """Calculate eigenvalues and eigenvectors"""
        name = input("Enter matrix name: ")
        
        if name not in self.matrices:
            print("✗ Matrix not found!")
            return
        
        matrix = self.matrices[name]
        
        if matrix.shape[0] != matrix.shape[1]:
            print("✗ Matrix must be square!")
            return
        
        try:
            eigenvalues, eigenvectors = eig(matrix)
            
            print(f"\n✓ Eigenvalues of '{name}':")
            for i, eigenvalue in enumerate(eigenvalues):
                print(f"  λ{i+1} = {eigenvalue}")
            
            print(f"\nEigenvectors:")
            print(eigenvectors)
            self.history.append(f"Calculated eigenvalues and eigenvectors of '{name}'")
        except np.linalg.LinAlgError:
            print("✗ Error calculating eigenvalues")
    
    def qr_decomposition(self):
        """Perform QR decomposition"""
        name = input("Enter matrix name: ")
        
        if name not in self.matrices:
            print("✗ Matrix not found!")
            return
        
        matrix = self.matrices[name]
        
        try:
            Q, R = qr(matrix)
            
            print(f"\n✓ QR Decomposition of '{name}':")
            print("\nQ matrix (Orthogonal):")
            print(Q)
            print("\nR matrix (Upper Triangular):")
            print(R)
            
            self.matrices[f"{name}_Q"] = Q
            self.matrices[f"{name}_R"] = R
            print(f"\n✓ Matrices saved as '{name}_Q' and '{name}_R'")
            self.history.append(f"Performed QR decomposition on '{name}'")
        except np.linalg.LinAlgError:
            print("✗ Error during QR decomposition")
    
    def svd_decomposition(self):
        """Perform Singular Value Decomposition"""
        name = input("Enter matrix name: ")
        
        if name not in self.matrices:
            print("✗ Matrix not found!")
            return
        
        matrix = self.matrices[name]
        
        try:
            U, S, Vt = svd(matrix)
            
            print(f"\n✓ SVD of '{name}':")
            print("\nU matrix:")
            print(U)
            print("\nSingular values (S):")
            print(S)
            print("\nV^T matrix:")
            print(Vt)
            
            self.matrices[f"{name}_U"] = U
            self.matrices[f"{name}_S"] = np.diag(S)
            self.matrices[f"{name}_Vt"] = Vt
            print(f"\n✓ Matrices saved as '{name}_U', '{name}_S', and '{name}_Vt'")
            self.history.append(f"Performed SVD on '{name}'")
        except np.linalg.LinAlgError:
            print("✗ Error during SVD")
    
    def scalar_multiplication(self):
        """Multiply matrix by scalar"""
        name = input("Enter matrix name: ")
        scalar = float(input("Enter scalar value: "))
        result_name = input("Enter name for result: ")
        
        if name not in self.matrices:
            print("✗ Matrix not found!")
            return
        
        result = self.matrices[name] * scalar
        self.matrices[result_name] = result
        
        print(f"\n✓ Scalar multiplication result (stored as '{result_name}'):")
        print(result)
        self.history.append(f"Multiplied '{name}' by scalar {scalar} → '{result_name}'")
    
    def view_all_matrices(self):
        """Display all stored matrices"""
        if not self.matrices:
            print("\n✗ No matrices stored!")
            return
        
        print("\n" + "="*60)
        print("STORED MATRICES")
        print("="*60)
        
        for name, matrix in self.matrices.items():
            print(f"\n'{name}' - Shape: {matrix.shape}")
            print(matrix)
    
    def clear_matrices(self):
        """Clear all matrices"""
        confirm = input("Are you sure? (y/n): ").lower()
        if confirm == 'y':
            self.matrices.clear()
            print("✓ All matrices cleared!")
    
    def view_history(self):
        """View operation history"""
        if not self.history:
            print("\n✗ No history!")
            return
        
        print("\n" + "="*60)
        print("OPERATION HISTORY")
        print("="*60)
        
        for i, operation in enumerate(self.history, 1):
            print(f"{i}. {operation}")
    
    def run(self):
        """Main loop"""
        while True:
            self.display_menu()
            choice = input("\nEnter your choice (1-16): ").strip()
            
            if choice == '1':
                name = input("Enter matrix name: ")
                self.get_matrix_input(name)
            elif choice == '2':
                name = input("Enter matrix name: ")
                self.display_matrix(name)
            elif choice == '3':
                self.add_matrices()
            elif choice == '4':
                self.subtract_matrices()
            elif choice == '5':
                self.multiply_matrices()
            elif choice == '6':
                self.transpose_matrix()
            elif choice == '7':
                self.determinant_matrix()
            elif choice == '8':
                self.inverse_matrix()
            elif choice == '9':
                self.eigenvalues_eigenvectors()
            elif choice == '10':
                self.qr_decomposition()
            elif choice == '11':
                self.svd_decomposition()
            elif choice == '12':
                self.scalar_multiplication()
            elif choice == '13':
                self.view_all_matrices()
            elif choice == '14':
                self.clear_matrices()
            elif choice == '15':
                self.view_history()
            elif choice == '16':
                print("\n✓ Thank you for using Matrix Operations Tool!")
                break
            else:
                print("✗ Invalid choice! Please try again.")
            
            input("\nPress Enter to continue...")

def main():
    """Main function"""
    tool = MatrixOperationsTool()
    tool.run()

if __name__ == "__main__":
    main()
